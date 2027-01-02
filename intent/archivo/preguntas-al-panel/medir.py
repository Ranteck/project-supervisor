#!/usr/bin/env python3
"""Mide los turnos del supervisor y los orquestadores de un repo frente al control de preguntas (REQ-9).

Uso: orca orchestration inbox --limit 30000 --full --json > inbox.json
     python3 medir.py --desde AAAA-MM-DD --inbox inbox.json [--repo <carpeta principal>] [<perfil>...]
Perfiles por defecto: ~/.claude y ~/.claude-personal. No imprime texto de ninguna conversación.
"""
import argparse
import collections
import datetime as dt
import json
import pathlib
import re
import subprocess
import sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.dont_write_bytecode = True  # Medir no deja __pycache__ en el repo.
sys.path.insert(0, str(AQUI.parents[2] / "supervisar" / "skills" / "supervisar" / "scripts"))
import reconocer  # noqa: E402

# Pedidos que el control no frenaba en la medida: se buscan para leerlos a mano (desde el 2027-01-01 frena tres).
OTROS_PEDIDOS = re.compile(
    r"(?<!\w)(?:fijate|probá|mirá|revisá|elegí|contame|mandame|pasame|escribí|copiá)(?!\w)", re.IGNORECASE)


def lineas_json(ruta):
    with open(ruta, encoding="utf-8", errors="replace") as archivo:
        for linea in archivo:
            try:
                dato = json.loads(linea)
            except json.JSONDecodeError:
                continue  # líneas parciales de una sesión cortada
            if isinstance(dato, dict):
                yield dato


def leer(ruta):
    """Devuelve el título y {prompt_id: (hora, texto final, si mandó una pregunta desde el último freno)}."""
    titulo, actual, turnos, mandadas = "", None, {}, set()
    for e in lineas_json(ruta):
        titulo = e.get("customTitle") or e.get("agentName") or titulo
        if e.get("isSidechain"):
            continue
        if e.get("type") == "user":
            actual = e.get("promptId") or actual
            if "Stop hook feedback" in json.dumps(e.get("message")):
                mandadas.discard(actual)
            continue
        m = e.get("message")
        if isinstance(m, dict) and isinstance(m.get("content"), list) and any(
                b.get("type") == "tool_use" and "pregunta:" in str(b.get("input")) for b in m["content"]):
            mandadas.add(actual)
        if (e.get("type") != "assistant" or not actual or not isinstance(m, dict)
                or m.get("model") == "<synthetic>" or m.get("stop_reason") not in ("end_turn", "stop_sequence")):
            continue
        bloques = m.get("content") or []
        if isinstance(bloques, str):
            bloques = [{"type": "text", "text": bloques}]
        texto = "\n".join(b.get("text", "") for b in bloques if b.get("type") == "text")
        if texto:
            turnos[actual] = (dt.datetime.fromisoformat(e["timestamp"]).astimezone(), texto, actual in mandadas)
    return titulo, turnos


def codificar(ruta):
    """Nombre de la carpeta de transcripts que Claude Code usa para una carpeta de trabajo."""
    return re.sub(r"[^A-Za-z0-9]", "-", str(ruta))


def sesiones(perfiles, repo):
    """Transcripts de la carpeta principal y de sus worktrees de Orca, sin abrir los de otros repos."""
    # shortcut: las sesiones abiertas en una subcarpeta o en un worktree de otro lugar no entran; leer el
    # `cwd` de cada transcript obligaría a abrir los de otros proyectos.
    workspaces = pathlib.Path.home() / "orca" / "workspaces"
    propios = codificar(workspaces / repo.name) + "-"
    # La codificación confunde `demo/<rama>` con `demo-otro/<rama>`.
    ajenos = tuple(codificar(w) + "-" for w in workspaces.glob("*") if w.name.startswith(repo.name + "-"))
    for perfil in perfiles:
        for carpeta in (perfil / "projects").glob("*"):
            nombre = carpeta.name
            if nombre == codificar(repo) or (nombre.startswith(propios) and not nombre.startswith(ajenos)):
                yield from carpeta.glob("*.jsonl")


def principal():
    comun = subprocess.run(
        ["git", "-C", str(AQUI), "rev-parse", "--path-format=absolute", "--git-common-dir"],
        check=True, capture_output=True, text=True).stdout.strip()
    return pathlib.Path(comun).parent


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--desde", required=True, type=dt.date.fromisoformat)
    parser.add_argument("--inbox", required=True, type=pathlib.Path)
    parser.add_argument("--repo", type=pathlib.Path)
    parser.add_argument("perfiles", nargs="*", type=pathlib.Path)
    args = parser.parse_args()
    home = pathlib.Path.home()
    desde = dt.datetime.combine(args.desde, dt.time()).astimezone()
    datos = json.loads(args.inbox.read_text(encoding="utf-8"))
    altas = {m[1] for x in datos["result"]["messages"] if x["subject"].startswith("alta:")
             if (m := re.search(r"sesi[oó]n: ([0-9a-f-]{36})", x["body"] or ""))}

    registro = home / ".local" / "state" / "supervisar" / "sin-mandar.log"
    salidas = collections.defaultdict(set)
    varias = set()
    if registro.exists():
        for fila in lineas_json(registro):
            turno = fila.get("session_id"), fila.get("prompt_id")
            salidas[turno].add(fila.get("outcome"))
            if fila.get("outcome") == "frenado" and (fila.get("frases") or 0) > 1:
                varias.add(turno)

    conteos = {rol: collections.Counter() for rol in ("supervisor", "orquestador")}
    a_leer = []
    for ruta in sesiones(args.perfiles or [home / ".claude", home / ".claude-personal"], args.repo or principal()):
        if ruta.stat().st_mtime < desde.timestamp():
            continue
        titulo, turnos = leer(ruta)
        rol = ("supervisor" if titulo.startswith("sup-") else
               "orquestador" if titulo.startswith("orq-") or ruta.stem in altas else None)
        if not rol:
            continue
        for prompt_id, (hora, texto, mandada) in turnos.items():
            if hora < desde:
                continue
            salida = salidas.get((ruta.stem, prompt_id), set())
            # Terminó tras el freno sin mandar ninguna pregunta y sin aviso en el registro
            # (desde 2026-12-25 el control sí deja aviso; cuenta casos previos o una falla al avisar).
            callado = "frenado" in salida and "aviso" not in salida and not mandada
            conteos[rol].update(["turnos", *salida, *(["callado"] if callado else [])])
            motivos = [motivo for motivo, vale in (
                ("frases", not salida and reconocer.frases(texto)),
                ("sin_comprobar", "sin_comprobar" in salida and reconocer.frases(texto)),
                ("callado", callado),
                # Mandar una sola resuelve todas las frenadas: otra pudo quedar sin mandar.
                ("varias", (ruta.stem, prompt_id) in varias and "aviso" not in salida and not callado),
                ("pedido", OTROS_PEDIDOS.search(texto)),
            ) if vale]
            if motivos:
                a_leer.append((ruta.stem, hora, rol, "+".join(motivos)))

    print(f"Desde {args.desde}")
    if not registro.exists():
        print("Sin sin-mandar.log (el control no está instalado): frenado, aviso y sin_comprobar todavía no aplican.")
    for rol, c in conteos.items():
        print(f"{rol}: turnos={c['turnos']} frenado={c['frenado']} callado={c['callado']} aviso={c['aviso']} sin_comprobar={c['sin_comprobar']}")
    print(f"Para leer: {len(a_leer)} turnos de {len({s for s, *_ in a_leer})} sesiones")
    for sesion, hora, rol, motivo in sorted(a_leer):
        print(f"{sesion} {hora:%Y-%m-%d %H:%M:%S} {rol} {motivo}")


if __name__ == "__main__":
    main()
