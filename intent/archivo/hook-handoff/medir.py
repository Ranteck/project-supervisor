#!/usr/bin/env python3
"""Mide cuánto siguen las sesiones pasadas de 300 mil tokens de contexto, por rol.

Uso: orca orchestration inbox --limit 3000 --full --json > inbox.json
     python3 medir.py inbox.json <desde AAAA-MM-DD> <hasta, sin incluir> [<perfil>...]
Perfiles por defecto: ~/.claude-personal. Un turno es un message.id, sin subagentes.
"""
import datetime as dt
import json
import pathlib
import re
import statistics
import sys

UMBRAL = 300_000
CLAVES = ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens")


def eventos(ruta):
    with open(ruta, encoding="utf-8", errors="replace") as f:
        for linea in f:
            try:
                yield json.loads(linea)
            except json.JSONDecodeError:
                continue  # líneas parciales de una sesión cortada


def leer(ruta, desde, hasta):
    """Devuelve título, tokens de contexto por turno y (inicio, apertura, cierre, tokens) del traspaso."""
    titulo, turnos, orden = "", {}, {}
    inicio = apertura = cierre = None
    for e in eventos(ruta):
        titulo = e.get("customTitle") or e.get("agentName") or titulo
        m = e.get("message")
        if (e.get("isSidechain") or e.get("type") != "assistant" or not isinstance(m, dict)
                or not m.get("usage") or m.get("model") == "<synthetic>"
                or not desde <= e["timestamp"][:10] < hasta):
            continue
        n = orden.setdefault(m["id"], len(orden) + 1)
        turnos.setdefault(m["id"], sum(m["usage"].get(k) or 0 for k in CLAVES))
        for b in m.get("content") or []:
            if b.get("type") != "tool_use":
                continue
            pedido = json.dumps(b.get("input", {}))
            if b["name"] == "Skill" and "handoff-clear" in pedido:
                inicio, apertura, cierre = n, None, None
            elif inicio and "orca terminal create" in pedido and re.search(r"-n (orq|sup)-", pedido):
                apertura = n
            elif inicio and "terminal close" in pedido and "ORCA_TERMINAL_HANDLE" in pedido:
                cierre = n
    valores = list(turnos.values())
    traspaso = (inicio, apertura, cierre, valores[inicio - 1]) if inicio and cierre else None
    return titulo, valores, traspaso


def resumen(xs):
    xs = sorted(xs)
    return f"n={len(xs)} mediana={statistics.median(xs)} p90={xs[int(.9 * len(xs))]}" if xs else "n=0"


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    inbox, desde, hasta = sys.argv[1:4]
    for d in (desde, hasta):
        dt.date.fromisoformat(d)
    perfiles = sys.argv[4:] or [str(pathlib.Path.home() / ".claude-personal")]
    datos = json.loads(pathlib.Path(inbox).read_text(encoding="utf-8"))
    altas = {m[1] for x in datos["result"]["messages"] if x["subject"].startswith("alta:")
             if (m := re.search(r"sesi[oó]n: ([0-9a-f-]{36})", x["body"] or ""))}
    for perfil in perfiles:
        total, pasado, turnos, hasta_abrir, hasta_cerrar = 0, {}, {}, [], []
        for ruta in pathlib.Path(perfil).glob("projects/*/*.jsonl"):
            titulo, valores, traspaso = leer(ruta, desde, hasta)
            total += sum(valores)
            rol = ("supervisor" if titulo.startswith("sup-") else
                   "orquestador" if titulo.startswith("orq-") or ruta.stem in altas else "otra")
            sobre = [v for v in valores if v >= UMBRAL]
            if sobre:
                pasado[rol] = pasado.get(rol, 0) + sum(sobre)
                turnos.setdefault(rol, []).append(len(sobre))
            if traspaso and traspaso[3] >= 280_000:
                inicio, apertura, cierre, _ = traspaso
                hasta_cerrar.append(cierre - inicio + 1)
                if apertura:
                    hasta_abrir.append(apertura - inicio + 1)
        print(f"== {perfil} · {desde} a {hasta} (sin incluir)")
        print(f"gasto pasado del umbral: {100 * sum(pasado.values()) / max(total, 1):.1f} %")
        for rol, xs in sorted(turnos.items()):
            print(f"{rol}: {100 * pasado[rol] / sum(pasado.values()):.0f} % de ese gasto · turnos {resumen(xs)}")
        print("supervisor + orquestador: turnos",
              resumen(turnos.get("supervisor", []) + turnos.get("orquestador", [])))
        print("traspaso desde 280 mil: hasta abrir", resumen(hasta_abrir), "· hasta cerrar", resumen(hasta_cerrar))


if __name__ == "__main__":
    main()
