#!/usr/bin/env python3
"""Corre las pruebas del repo, un proceso por carpeta, y dice qué no corrió.

Uso: python3 tests/ci.py [carpeta o archivo ...]
"""
import argparse
import importlib
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import traceback
import unittest

EXCLUSIONES = "tests/ci-exclusiones.txt"
# Holgado a propósito: test_configurar solo tarda unos 4 minutos y supervisar/tests
# llegó a 20 en una máquina lenta.
TOPE = 2700
# Cuántas líneas de la salida de un proceso fallido se muestran.
COLA = 200
SIN_PRUEBAS = "no descubrió ninguna prueba"


def es_shell(path):
    return path.name.endswith("test.sh") or (
        path.parent.name == "tests" and path.suffix == ".sh")


def es_python(path):
    return path.name.startswith("test_") and path.suffix == ".py"


def descubrir(raiz):
    """Archivos de prueba y carpetas de pruebas, como rutas relativas."""
    archivos, carpetas = [], []
    for folder, subfolders, files in os.walk(raiz):
        folder = Path(folder)
        # Un `.git` adentro es otro repo o worktree: sus pruebas no son de este.
        subfolders[:] = sorted(
            name for name in subfolders
            if name not in (".git", "node_modules", "__pycache__")
            and not (folder / name / ".git").exists())
        # La lista de exclusiones sola no hace de su carpeta una de pruebas.
        if (folder != raiz and folder.name in ("test", "tests")
                and files != [Path(EXCLUSIONES).name]):
            carpetas.append(folder.relative_to(raiz))
        for name in sorted(files):
            path = folder.relative_to(raiz) / name
            if es_python(path) or es_shell(path):
                archivos.append(path)
    return archivos, carpetas


def leer_exclusiones(raiz):
    exclusiones, errores = {}, []
    path = raiz / EXCLUSIONES
    lines = path.read_text(encoding="utf-8").splitlines() if path.exists() else []
    for number, line in enumerate(lines, 1):
        if not line.strip() or line.startswith("#"):
            continue
        parts = [part.strip() for part in line.split("|", 2)]
        if len(parts) != 3 or not all(parts):
            errores.append(f"línea {number}: exclusión sin ruta, id o motivo")
        elif (parts[0], parts[1]) in exclusiones:
            errores.append(f"línea {number}: exclusión repetida de {parts[0]} {parts[1]}")
        else:
            exclusiones[parts[0], parts[1]] = parts[2]
    return exclusiones, errores


def casos(suite):
    for test in suite:
        if isinstance(test, unittest.TestSuite):
            yield from casos(test)
        else:
            yield test


def correr_carpeta(pedido):
    """Proceso hijo: corre los test_*.py de una carpeta y escribe el resultado."""
    pedido = json.loads(Path(pedido).read_text())
    sys.path[0] = os.path.abspath(pedido["carpeta"])
    salida = {"errores": [], "salteadas": [], "ids": {}, "corridas": 0}
    suite = unittest.TestSuite()
    origen = {}
    for archivo in pedido["archivos"]:
        nombre = Path(archivo).stem
        excluidas = set(pedido["excluidas"].get(archivo, ()))
        try:
            modulo = importlib.import_module(nombre)
            tests = list(casos(unittest.defaultTestLoader.loadTestsFromModule(modulo)))
        except unittest.SkipTest as exc:
            salida["salteadas"].append([archivo, "", str(exc)])
            continue
        except (Exception, SystemExit):
            traceback.print_exc()
            salida["errores"].append([archivo, "", "error de importación"])
            continue
        if not tests:
            salida["errores"].append([archivo, "", SIN_PRUEBAS])
        salida["ids"][archivo] = []
        for test in tests:
            corto = test.id().removeprefix(nombre + ".")
            salida["ids"][archivo].append(corto)
            origen[test.id()] = [archivo, corto]
            if corto not in excluidas:
                suite.addTest(test)
    resultado = unittest.TextTestRunner(verbosity=2).run(suite)
    salida["corridas"] = resultado.testsRun

    def ubicar(test):
        # Los errores de setUpClass o setUpModule no son un caso de la lista.
        parte = getattr(test, "test_case", test)
        archivo, corto = origen.get(parte.id(), ["", test.id()])
        return [archivo or pedido["carpeta"], corto]

    for test, motivo in resultado.skipped:
        salida["salteadas"].append([*ubicar(test), motivo])
    for test, detalle in resultado.failures + resultado.errors:
        salida["errores"].append([*ubicar(test), "falló"])
        print(f"--- {test.id()}\n{detalle}", file=sys.stderr)
    for test in resultado.unexpectedSuccesses:
        salida["errores"].append([*ubicar(test), "pasó y se esperaba que fallara"])
    Path(pedido["salida"]).write_text(json.dumps(salida))


def lanzar(comando, raiz, log, tope):
    """Devuelve el código de salida, o None si venció el tope."""
    env = {k: v for k, v in os.environ.items()
           if k not in ("GITHUB_ACTIONS", "GITHUB_STEP_SUMMARY")}
    with log.open("wb") as out, subprocess.Popen(
            comando, cwd=raiz, env=env, stdin=subprocess.DEVNULL,
            stdout=out, stderr=out, start_new_session=True) as process:
        try:
            return process.wait(timeout=tope)
        except subprocess.TimeoutExpired:
            return None
        finally:
            if process.poll() is None:
                os.killpg(process.pid, signal.SIGKILL)


def mostrar_log(titulo, log):
    lines = log.read_text(errors="replace").splitlines()
    print(f"=== {titulo}", *lines[-COLA:], sep="\n", file=sys.stderr, flush=True)


def correr(raiz, partes, tope):
    archivos, carpetas = descubrir(raiz)
    exclusiones, problemas = leer_exclusiones(raiz)

    def pedido(path):
        return not partes or any(path == p or p in path.parents for p in partes)

    elegidos = [path for path in archivos if pedido(path)]
    errores = [["", "", texto] for texto in problemas]
    errores += [[str(p), "", "no existe"] for p in partes if not (raiz / p).exists()]
    excluidas, salteadas, corridas = [], [], 0

    # Carpetas de pruebas y suites que el corredor no descubre.
    nombradas = {Path(ruta) for ruta, _ in exclusiones}
    for carpeta in carpetas:
        if (pedido(carpeta) and carpeta not in nombradas
                and not any(carpeta in path.parents for path in archivos)):
            errores.append([str(carpeta), "", SIN_PRUEBAS])
    por_archivo = {}
    for (ruta, ident), motivo in exclusiones.items():
        path = Path(ruta)
        if not pedido(path):
            continue
        if path in archivos and es_python(path):
            por_archivo.setdefault(ruta, {})[ident] = motivo
        elif (path in archivos and ident == "*") or (
                (raiz / path).is_dir() and not any(path in a.parents for a in archivos)):
            excluidas.append([ruta, ident, motivo])
        else:
            errores.append([ruta, ident, "exclusión que ya no existe"])
    if not elegidos and not excluidas:
        errores.append([" ".join(map(str, partes)), "", SIN_PRUEBAS])

    with tempfile.TemporaryDirectory(prefix="ci-") as temp:
        temp = Path(temp)
        por_carpeta = {}
        for path in filter(es_python, elegidos):
            por_carpeta.setdefault(str(path.parent), []).append(str(path))
        for numero, (carpeta, files) in enumerate(sorted(por_carpeta.items())):
            print(f"corriendo {carpeta}", file=sys.stderr, flush=True)
            entrada, salida, log = (temp / f"{numero}.{x}" for x in ("in", "out", "log"))
            entrada.write_text(json.dumps({
                "carpeta": carpeta, "archivos": files, "salida": str(salida),
                "excluidas": {f: list(por_archivo.get(f, ())) for f in files}}))
            status = lanzar([sys.executable, str(Path(__file__).resolve()),
                             "--hijo", str(entrada)], raiz, log, tope)
            if status != 0 or not salida.exists():
                causa = "tiempo agotado" if status is None else "terminó sin resultado"
                errores.append([carpeta, "", causa])
                mostrar_log(carpeta, log)
                continue
            hijo = json.loads(salida.read_text())
            corridas += hijo["corridas"]
            salteadas += hijo["salteadas"]
            errores += hijo["errores"]
            if hijo["errores"]:
                mostrar_log(carpeta, log)
            for archivo in files:
                for ident, motivo in por_archivo.get(archivo, {}).items():
                    # Sin ids el archivo no cargó, y eso ya es un rojo.
                    if archivo not in hijo["ids"]:
                        continue
                    if ident in hijo["ids"][archivo]:
                        excluidas.append([archivo, ident, motivo])
                    else:
                        errores.append([archivo, ident, "exclusión que ya no existe"])

        for numero, path in enumerate(filter(es_shell, elegidos)):
            ruta = str(path)
            if (ruta, "*") in exclusiones:
                continue
            print(f"corriendo {ruta}", file=sys.stderr, flush=True)
            log = temp / f"{numero}.sh.log"
            with (raiz / path).open(errors="replace") as file:
                shebang = file.readline()
            shell = "sh" if shebang.startswith("#!") and "bash" not in shebang else "bash"
            status = lanzar([shell, ruta], raiz, log, tope)
            corridas += 1
            salteadas += [[ruta, "", line[5:].strip()]
                          for line in log.read_text(errors="replace").splitlines()
                          if line.startswith("SKIP ")]
            if status != 0:
                causa = "tiempo agotado" if status is None else f"falló (exit {status})"
                errores.append([ruta, "", causa])
                mostrar_log(ruta, log)

    return corridas, len(por_carpeta), errores, excluidas, salteadas


def nombre(ruta, ident):
    return " ".join(filter(None, (ruta, ident))) or EXCLUSIONES


def resumen(corridas, carpetas, errores, excluidas, salteadas):
    lines = [f"resultado: {'ROJO' if errores else 'VERDE'}",
             f"corridas: {corridas} ({carpetas} carpetas de Python)"]
    for titulo, filas in (("fallas", errores), ("excluidas", excluidas),
                          ("salteadas", salteadas)):
        lines.append(f"{titulo}: {len(filas)}")
        lines += [f"- {nombre(ruta, ident)}: {motivo}" for ruta, ident, motivo in filas]
    return "\n".join(lines)


def escapar(text):
    return text.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("partes", nargs="*", type=Path, help="carpetas o archivos")
    parser.add_argument("--raiz", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--tope", type=float, default=TOPE,
                        help="segundos por carpeta o script")
    parser.add_argument("--hijo", help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.hijo:
        correr_carpeta(args.hijo)
        return 0
    corridas, carpetas, errores, excluidas, salteadas = correr(
        args.raiz.resolve(), args.partes, args.tope)
    text = resumen(corridas, carpetas, errores, excluidas, salteadas)
    print(text, flush=True)
    if os.environ.get("GITHUB_ACTIONS") == "true":
        for ruta, ident, motivo in errores:
            print(f"::error title=chequeos::{escapar(nombre(ruta, ident) + ': ' + motivo)}")
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as file:
            file.write(text.replace("\n", "  \n") + "\n")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
