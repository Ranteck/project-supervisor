#!/usr/bin/env python3
"""Mide el contexto medio por llamada de las sesiones de Claude Code.

Excluye los subagentes (isSidechain): tienen su propio contexto, no el de la sesión. Cuenta
una vez cada message.id porque Claude Code escribe varios eventos por mensaje, con el mismo
uso, y las sesiones reanudadas lo repiten.
"""

import argparse
import json
from pathlib import Path
import sys


def medir(rutas):
    vistos = set()
    tokens = 0
    rotas = 0
    for ruta in sorted(rutas):
        with ruta.open(encoding="utf-8") as transcript:
            for linea in transcript:
                try:
                    evento = json.loads(linea)
                except json.JSONDecodeError:
                    rotas += bool(linea.strip())  # Las líneas parciales no son una llamada.
                    continue
                if evento.get("type") != "assistant" or evento.get("isSidechain"):
                    continue
                mensaje = evento.get("message", {})
                if mensaje.get("model") == "<synthetic>":
                    continue  # Claude Code genera estos mensajes sin llamar al modelo.
                id_mensaje = mensaje.get("id")
                uso = mensaje.get("usage")
                if not id_mensaje or id_mensaje in vistos or not isinstance(uso, dict):
                    continue
                vistos.add(id_mensaje)
                tokens += sum(uso.get(clave, 0) for clave in (
                    "input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"
                ))
    return len(vistos), tokens, rotas


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sesiones", nargs="+")
    args = parser.parse_args()
    rutas = set()
    try:
        for prefijo in args.sesiones:
            coincidencias = {
                ruta
                for perfil in (".claude", ".claude-personal")
                for ruta in (Path.home() / perfil / "projects").glob("*/*.jsonl")
                if ruta.stem.startswith(prefijo)
            }
            sesiones = {ruta.stem for ruta in coincidencias}
            if len(sesiones) != 1:
                print("Sesiones coincidentes:", len(sesiones), file=sys.stderr)
                return 1
            rutas.update(coincidencias)
        llamadas, tokens, rotas = medir(rutas)
    except (OSError, ValueError, TypeError, AttributeError):
        print("No se pudieron medir las sesiones.", file=sys.stderr)
        return 1
    if rotas:
        print(f"Líneas JSON rotas omitidas: {rotas}", file=sys.stderr)
    if not llamadas:
        print("Llamadas: 0")
        return 1
    print(f"Llamadas: {llamadas}")
    print(f"Promedio: {round(tokens / llamadas)} tokens")
    return 0


if __name__ == "__main__":
    sys.exit(main())
