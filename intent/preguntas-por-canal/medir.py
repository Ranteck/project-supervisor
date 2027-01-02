#!/usr/bin/env python3
"""Mide las respuestas dadas en el bot que no llegaron y las preguntas que quedaron solo en un chat (REQ-10).

Uso: python3 medir.py --desde AAAA-MM-DD --inbox inbox.json --items items.json [--repo <carpeta>] [<perfil>...]

inbox.json:
    orca orchestration inbox --full --json --limit 30000 > inbox.json
items.json, un `orca bot item show` por cada ítem del bot (correrlo con bash):
    c=; : > numeros
    while :; do
      orca bot item list --bot Supervisor --all --limit 100 ${c:+--cursor "$c"} --json > pagina.json
      jq -r '.result.items[].number' pagina.json >> numeros
      c=$(jq -r '.result.nextCursor // empty' pagina.json); [ -n "$c" ] || break
    done
    while read -r n; do orca bot item show "$n" --json; done < numeros | jq -s . > items.json
Los tres traen texto de las preguntas: van a una carpeta temporal, nunca al repo.

Una respuesta llegó si el hilo de su pregunta tiene un reply con el texto de la última elección y hora no anterior a ella. No imprime ningún texto.
Si la pregunta ya estaba reemplazada o anulada al contestar, se informa como retirada y no como perdida.
"""
import argparse
import datetime as dt
import json
import pathlib
import re
import subprocess
import sys

REEMPLAZA = r"\breemplaza a\s+(msg_[\w-]+(?:[\s,]+(?:y\s+)?msg_[\w-]+)*)"
PANEL = pathlib.Path(__file__).resolve().parents[1] / "archivo" / "preguntas-al-panel" / "medir.py"
# `optionButton` recorta a 150 y `fit` (supervisar-orca/src/bot.ts) nunca baja de la mitad (`cutAtWord` en pregunta.ts).
MIN_RECORTE = 75


def texto_comun(texto):
    """Como el plugin arma un botón: en una línea y con `¦` por `|`."""
    return " ".join(texto.split()).replace("|", "¦")


def mismo_texto(elegido, mandado):
    elegido, mandado = texto_comun(elegido), texto_comun(mandado)
    # El bot muestra recortadas las opciones largas, y el plugin manda la opción entera.
    return mandado == elegido or (
        elegido.endswith("…") and len(elegido[:-1]) >= MIN_RECORTE and mandado.startswith(elegido[:-1])
    )


def segundos(mensaje):
    return dt.datetime.fromisoformat(mensaje["created_at"].replace("Z", "+00:00")).timestamp()


def retiros(mensajes):
    """Cuándo se reemplazó o anuló cada pregunta, con el mismo criterio que `estado` de supervisar."""
    cuando = {}
    for m in mensajes:
        asunto = str(m.get("subject"))
        viejas = []
        if asunto.startswith("pregunta: "):
            for grupo in re.findall(REEMPLAZA, asunto.casefold()):
                viejas += re.findall(r"msg_[\w-]+", grupo)
        elif asunto.startswith("decisión: ") and re.match(r"anulada:", (m["body"] or "").strip(), re.IGNORECASE):
            viejas = [asunto.removeprefix("decisión: ").casefold()]
        for vieja in viejas:
            cuando[vieja] = min(segundos(m), cuando.get(vieja, float("inf")))
    return cuando


def leer(inbox, items):
    """Devuelve los ids del inbox, los replies y los retiros por pregunta y los ítems; lanza si no alcanza para revisar."""
    mensajes = json.loads(inbox.read_text(encoding="utf-8"))["result"]["messages"]
    vistos = json.loads(items.read_text(encoding="utf-8"))
    if not mensajes or not isinstance(vistos, list) or not vistos:
        raise ValueError("el inbox o la lista de ítems están vacíos")
    replies = {}
    for m in mensajes:
        if m.get("thread_id") and str(m.get("subject")).startswith("Re: "):
            replies.setdefault(m["thread_id"], []).append((segundos(m), m["body"] or ""))
    por_numero = {int(v["result"]["item"]["number"]): v["result"] for v in vistos}
    return {m["id"] for m in mensajes}, replies, retiros(mensajes), list(por_numero.values())


def revisar(desde, ids, replies, retiradas, items):
    """Clasifica cada ítem contestado desde `desde`: (número, pregunta, resultado)."""
    for dato in items:
        item, eventos = dato["item"], dato["events"]
        numero = int(item["number"])
        descripcion = item.get("description") or ""
        primera = (descripcion if descripcion.strip() else item.get("doneMeans") or "").split("\n", 1)[0]
        marca = re.fullmatch(r"Mensaje original: (msg_\w+)\s*", primera)
        msg = marca[1] if marca else "-"
        if item.get("lastEventId") and item["lastEventId"] not in {e["id"] for e in eventos}:
            yield numero, msg, "eventos_incompletos"
            continue
        elegidas = [(e["at"] / 1000, e["data"]["text"]) for e in eventos
                    if e["actor"]["kind"] == "owner" and e["data"].get("answers") and e["at"] / 1000 >= desde]
        if not elegidas:
            continue
        elegidas.sort(key=lambda e: e[0])
        momento, elegido = elegidas[-1]
        if not marca:
            yield numero, msg, "sin_mensaje"
        elif msg not in ids:
            yield numero, msg, "pregunta_fuera_del_inbox"
        # El inbox corta la hora al segundo.
        elif any(hora >= momento - 1 and mismo_texto(elegido, mandado) for hora, mandado in replies.get(msg, [])):
            yield numero, msg, "llego"
        elif any(hora < elegidas[0][0] - 1 for hora, _ in replies.get(msg, [])):
            yield numero, msg, "antes"
        elif retiradas.get(msg.casefold(), float("inf")) < elegidas[0][0] - 1:
            yield numero, msg, "retirada"
        else:
            yield numero, msg, "no_llego"


def medir_chats(args):
    """Corre la medida del panel; un rol sin turnos se informa como sin revisar y no como cero."""
    orden = [sys.executable, str(PANEL), "--desde", str(args.desde), "--inbox", str(args.inbox)]
    if args.repo:
        orden += ["--repo", str(args.repo)]
    proc = subprocess.run(orden + [str(p) for p in args.perfiles], capture_output=True, text=True)
    if proc.returncode:
        print(f"no pude revisar las preguntas solo en un chat: {PANEL} salió con {proc.returncode}; "
              "corrélo solo para ver la causa", file=sys.stderr)
        return 1
    salida = re.sub(r"^(\w+): turnos=0 .*$", r"\1: no pude revisar (sin turnos desde la fecha)",
                    proc.stdout, flags=re.MULTILINE)
    print("Preguntas solo en un chat:")
    for linea in salida.splitlines():
        if not linea.startswith(("Desde ", "Para leer: 0 ")):
            print(linea)
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--desde", required=True, type=dt.date.fromisoformat)
    parser.add_argument("--inbox", required=True, type=pathlib.Path)
    parser.add_argument("--items", required=True, type=pathlib.Path)
    parser.add_argument("--repo", type=pathlib.Path)
    parser.add_argument("perfiles", nargs="*", type=pathlib.Path)
    args = parser.parse_args()
    desde = dt.datetime.combine(args.desde, dt.time()).astimezone().timestamp()
    try:
        ids, replies, retiradas, items = leer(args.inbox, args.items)
        filas = sorted(revisar(desde, ids, replies, retiradas, items))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        # Solo el tipo: el mensaje de la excepción puede traer texto de una pregunta.
        print(f"no pude revisar: entrada ilegible o incompleta ({type(error).__name__}); ver --help", file=sys.stderr)
        return 1

    cuenta = {r: sum(f[2] == r for f in filas) for r in ("llego", "no_llego", "antes", "retirada")}
    revisadas = sum(cuenta.values())
    sin_revisar = len(filas) - revisadas
    print(f"Desde {args.desde}")
    if revisadas:
        print(f"Respuestas del bot: revisadas={revisadas} no_llegaron={cuenta['no_llego']} "
              f"antes_por_otra_via={cuenta['antes']} retiradas={cuenta['retirada']} sin_revisar={sin_revisar} (ítems: {len(items)})")
    elif sin_revisar:
        print(f"Respuestas del bot: no pude revisar ninguna, sin_revisar={sin_revisar} (ítems: {len(items)})")
    else:
        print(f"Respuestas del bot: no hubo ninguna desde {args.desde} (ítems: {len(items)})")
    for numero, msg, resultado in filas:
        if resultado == "no_llego":
            print(f"no llegó: ítem {numero} {msg}")
        elif resultado == "antes":
            print(f"antes por otra vía: ítem {numero} {msg}")
        elif resultado == "retirada":
            print(f"retirada antes: ítem {numero} {msg}")
        elif resultado != "llego":
            print(f"sin revisar: ítem {numero} {resultado}")
    chats = medir_chats(args)
    return chats or int(bool(sin_revisar and not revisadas))


if __name__ == "__main__":
    sys.exit(main())
