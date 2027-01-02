#!/usr/bin/env python3
"""Corre las pruebas del repo, un proceso por carpeta, y dice qué no corrió.

Uso: python3 tests/ci.py [carpeta o archivo ...]
"""
import argparse
import ast
import importlib
import inspect
import json
import os
from pathlib import Path
import re
import shlex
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
# Con varias fallas juntas, menos líneas cortan el detalle de las primeras.
COLA = 2000
SIN_PRUEBAS = "no descubrió ninguna prueba"
# Nombre de prueba: test_x, x_test, x-test, x.test o x.spec con extensión de código.
# `-spec` y `_spec` quedan afuera porque acá "spec" es también un artefacto de intent.
PRUEBA = re.compile(r"(test_.+|.+([._-]test|\.spec))\.(py|sh|bash|[cm]?[jt]s|[jt]sx|go|rs|rb)")
# Lo propio de quien corre, que GitHub no tiene: identidad de git, Orca, Claude y la
# configuración personal que lee el código del repo.
DE_LA_PC = re.compile(
    r"(GIT|ORCA|CLAUDE|ANTHROPIC|CODEX|SUPERVISAR)_.*|CLAUDECODE|EMAIL|ZDOTDIR"
    r"|XDG_(CONFIG|DATA|STATE|CACHE)_HOME|GH_CONFIG_DIR|UV_CACHE_DIR"
    r"|APAGADO_ESTADO_DIR|USO_CLAUDE_COMMAND|ESPEJOS_URL_BASE"
    # BASH_ENV y ENV cargan un archivo de la PC que puede anteponer otro `orca`.
    r"|BASH_ENV|ENV|OTEL_.*|GH_TOKEN|GITHUB_TOKEN|SSH_AUTH_SOCK")
# Las rutas van escritas adentro y el intérprete es absoluto: hay tests que lo lanzan con un
# entorno propio. Lo lanza /bin/sh porque un shebang no admite una ruta con espacios, y al
# fallar se sigue buscando en el PATH hasta dar con el real. JSON deja los argumentos en una
# línea.
ORCA_FALSO = """
import json, os, sys
with open(sys.argv[1], "a") as file:
    file.write(json.dumps([os.path.basename(sys.argv[2]), *sys.argv[3:]]) + "\\n")
sys.exit("orca: la corrida de pruebas no llega al Orca real")
"""


def es_shell(path):
    return path.name.endswith("test.sh") or (
        path.parent.name == "tests" and path.suffix == ".sh")


def es_python(path):
    return path.name.startswith("test_") and path.suffix == ".py"


def descubrir(raiz):
    """Pruebas que corre, carpetas de pruebas y pruebas que no sabe correr."""
    archivos, carpetas, ajenas = [], [], []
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
            elif PRUEBA.fullmatch(name):
                ajenas.append(path)
    return archivos, carpetas, ajenas


def comando_shell(shebang):
    """Intérprete de un script, con las opciones que pide su shebang."""
    words = shebang[2:].split() if shebang.startswith("#!") else []
    if words and Path(words[0]).name == "env":
        words = words[1:]
        while words and (words[0].startswith("-") or "=" in words[0]):
            words = words[1:]
    shell = "sh" if shebang.startswith("#!") and "bash" not in shebang else "bash"
    if words and Path(words[0]).name in ("sh", "bash", "dash"):
        return [shell, *words[1:]]
    return [shell]


def definido(path, ident):
    """Si el archivo define `Clase.metodo` a la vista; heredado o generado no se ve."""
    clase, _, metodo = ident.partition(".")
    return any(
        isinstance(node, ast.ClassDef) and node.name == clase
        and any(getattr(item, "name", None) == metodo for item in node.body)
        for node in ast.parse(path.read_bytes()).body)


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
        elif (parts[0] != os.path.normpath(parts[0]) or os.path.isabs(parts[0])
              or Path(parts[0]).parts[:1] == ("..",)):
            # Se compara como texto: escrita de otra forma, no se aplicaría.
            errores.append(f"línea {number}: exclusión con ruta sin normalizar "
                           f"o fuera del repo: {parts[0]}")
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


def sueltas(modulo):
    """Funciones test_* propias del módulo: unittest no las corre ni las cuenta."""
    if hasattr(modulo, "load_tests"):
        return []
    return [name for name, value in vars(modulo).items()
            if name.startswith("test_") and inspect.isfunction(value)
            and value.__module__ == modulo.__name__]


def no_se_espera(test):
    """Si el método es async y nadie lo espera: pasa sin ejecutar su cuerpo."""
    if (isinstance(test, unittest.IsolatedAsyncioTestCase)
            or getattr(test, "__unittest_skip__", False)):
        return False
    # El método cargado y no el fuente: un decorador puede envolverlo y sí correrlo.
    metodo = getattr(test, test._testMethodName)
    return inspect.iscoroutinefunction(metodo) or inspect.isasyncgenfunction(metodo)


def llamadas(anotadas, desde=0):
    return anotadas.read_text().splitlines()[desde:]


def correr_carpeta(pedido):
    """Proceso hijo: corre los test_*.py de una carpeta y escribe el resultado."""
    pedido = json.loads(Path(pedido).read_text())
    sys.path[0] = os.path.abspath(pedido["carpeta"])
    salida = {"errores": [], "salteadas": [], "sin_cargar": [], "ids": {},
              "corridas": 0}
    suite = unittest.TestSuite()
    origen = {}
    anotadas = Path(pedido["anotadas"])
    salida["leidas"] = 0

    def anotar(archivo, ident, donde=""):
        nuevas = llamadas(anotadas, salida["leidas"])
        salida["leidas"] += len(nuevas)
        salida["errores"] += [[archivo, ident, f"llamó a orca{donde}: {args}"]
                              for args in nuevas]

    anterior = ""

    class Resultado(unittest.TextTestResult):
        def startTest(self, test):
            # setUpClass, setUpModule o el cierre anterior: no hay un test al que cargarlo.
            siguiente = " ".join(origen[test.id()])
            hueco = f"entre {anterior} y {siguiente}" if anterior else f"antes de {siguiente}"
            anotar(pedido["carpeta"], "", f" fuera de un test, {hueco}")
            super().startTest(test)

        def stopTest(self, test):
            nonlocal anterior
            super().stopTest(test)
            anterior = " ".join(origen[test.id()])
            anotar(*origen[test.id()])

    for archivo in pedido["archivos"]:
        nombre = Path(archivo).stem
        excluidas = set(pedido["excluidas"].get(archivo, ()))
        try:
            modulo = importlib.import_module(nombre)
            tests = list(casos(unittest.defaultTestLoader.loadTestsFromModule(modulo)))
        except unittest.SkipTest as exc:
            salida["salteadas"].append([archivo, "", str(exc)])
            salida["sin_cargar"].append(archivo)
            continue
        except (Exception, SystemExit):
            traceback.print_exc()
            salida["errores"].append([archivo, "", "error de importación"])
            continue
        finally:
            anotar(archivo, "", " al importar")
        if not tests:
            salida["errores"].append([archivo, "", SIN_PRUEBAS])
        salida["errores"] += [[archivo, name, "función suelta: unittest no la corre"]
                              for name in sueltas(modulo)]
        salida["ids"][archivo] = []
        for test in tests:
            corto = test.id().removeprefix(nombre + ".")
            salida["ids"][archivo].append(corto)
            origen[test.id()] = [archivo, corto]
            if corto not in excluidas:
                suite.addTest(test)
                if no_se_espera(test):
                    salida["errores"].append(
                        [archivo, corto, "async fuera de IsolatedAsyncioTestCase"])
    resultado = unittest.TextTestRunner(verbosity=2, resultclass=Resultado).run(suite)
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


def preparar(caja):
    """Entorno limpio de una carpeta o script, y dónde quedan sus llamadas a orca."""
    home, binarios, anotadas = caja / "home", caja / "bin", caja / "orca.log"
    home.mkdir(parents=True)
    binarios.mkdir()
    anotadas.touch()
    falso = shlex.join([sys.executable, "-I", "-c", ORCA_FALSO, str(anotadas)])
    for name in ("orca", "orca-ide"):
        (binarios / name).write_text(f'#!/bin/sh\nexec {falso} "$0" "$@"\n')
        (binarios / name).chmod(0o755)
    env = {k: v for k, v in os.environ.items()
           if k not in ("GITHUB_ACTIONS", "GITHUB_STEP_SUMMARY")
           and not DE_LA_PC.fullmatch(k)}
    # useConfigOnly: sin configuración, git arma un autor con el usuario y el dominio de la PC.
    env.update(HOME=str(home), GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_SYSTEM=os.devnull,
               GIT_CONFIG_COUNT="1", GIT_CONFIG_KEY_0="user.useConfigOnly",
               GIT_CONFIG_VALUE_0="true",
               PATH=f"{binarios}{os.pathsep}{os.environ.get('PATH', os.defpath)}")
    return env, anotadas


def lanzar(comando, raiz, log, tope, env):
    """Devuelve el código de salida, o None si venció el tope."""
    with log.open("wb") as out, subprocess.Popen(
            comando, cwd=raiz, env=env, stdin=subprocess.DEVNULL,
            stdout=out, stderr=out, start_new_session=True) as process:
        try:
            return process.wait(timeout=tope)
        except subprocess.TimeoutExpired:
            return None
        finally:
            # También si terminó bien: lo que dejó en segundo plano llamaría a orca cuando
            # ya no estén ni el falso ni quien lee sus llamadas.
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass  # no quedaba nadie en el grupo


def mostrar_log(titulo, log):
    lines = log.read_text(errors="replace").splitlines()
    print(f"=== {titulo}", *lines[-COLA:], sep="\n", file=sys.stderr, flush=True)


def correr(raiz, partes, tope):
    archivos, carpetas, ajenas = descubrir(raiz)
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
    # Una ruta excluida, o una suite nombrada en una carpeta de arriba, las cubre.
    errores += [[str(path), "", "no la corre este corredor"] for path in ajenas
                if pedido(path) and nombradas.isdisjoint((path, *path.parents))]
    por_archivo = {}
    for (ruta, ident), motivo in exclusiones.items():
        path = Path(ruta)
        if not pedido(path):
            continue
        if path in archivos and es_python(path):
            por_archivo.setdefault(ruta, {})[ident] = motivo
        elif ((path in archivos or path in ajenas) and ident == "*") or (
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
            env, anotadas = preparar(temp / f"{numero}.py")
            entrada.write_text(json.dumps({
                "carpeta": carpeta, "archivos": files, "salida": str(salida),
                "anotadas": str(anotadas),
                "excluidas": {f: list(por_archivo.get(f, ())) for f in files}}))
            status = lanzar([sys.executable, str(Path(__file__).resolve()),
                             "--hijo", str(entrada)], raiz, log, tope, env)
            if status != 0 or not salida.exists():
                causa = "tiempo agotado" if status is None else "terminó sin resultado"
                errores.append([carpeta, "", causa])
                errores += [[carpeta, "", f"llamó a orca: {args}"]
                            for args in llamadas(anotadas)]
                mostrar_log(carpeta, log)
                continue
            hijo = json.loads(salida.read_text())
            corridas += hijo["corridas"]
            salteadas += hijo["salteadas"]
            errores += hijo["errores"]
            # Lo anotado después del último test: tearDownClass, tearDownModule o atexit.
            errores += [[carpeta, "", f"llamó a orca después del último test: {args}"]
                        for args in llamadas(anotadas, hijo["leidas"])]
            if hijo["errores"]:
                mostrar_log(carpeta, log)
            for archivo in files:
                for ident, motivo in por_archivo.get(archivo, {}).items():
                    if archivo in hijo["sin_cargar"]:
                        existe = definido(raiz / archivo, ident)
                        falta = ("exclusión sin comprobar: el módulo se saltea al "
                                 "importar y no se puede saber si el id existe")
                    elif archivo in hijo["ids"]:
                        existe = ident in hijo["ids"][archivo]
                        falta = "exclusión que ya no existe"
                    else:
                        continue  # no cargó, y eso ya es un rojo
                    if existe:
                        excluidas.append([archivo, ident, motivo])
                    else:
                        errores.append([archivo, ident, falta])

        for numero, path in enumerate(filter(es_shell, elegidos)):
            ruta = str(path)
            if (ruta, "*") in exclusiones:
                continue
            print(f"corriendo {ruta}", file=sys.stderr, flush=True)
            log = temp / f"{numero}.sh.log"
            with (raiz / path).open(errors="replace") as file:
                shebang = file.readline()
            env, anotadas = preparar(temp / f"{numero}.sh")
            status = lanzar([*comando_shell(shebang), ruta], raiz, log, tope, env)
            errores += [[ruta, "", f"llamó a orca: {args}"] for args in llamadas(anotadas)]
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
