"""El corredor de chequeos, sobre árboles temporales, y el workflow que lo llama."""
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import textwrap
import time
import unittest

ROOT = Path(__file__).resolve().parents[1]
CI = ROOT / "tests/ci.py"
WORKFLOW = ROOT / ".github/workflows/chequeos.yml"

PASA = """
import unittest

class Caso(unittest.TestCase):
    def test_bien(self):
        pass
"""
FALLA = PASA + """
    def test_mal(self):
        self.fail("roto a propósito")
"""
SALTEA = PASA + """
    @unittest.skip("falta la herramienta")
    def test_salteada(self):
        pass
"""
# Commitea sin definir autor: solo pasa si la corrida le deja una identidad de git.
COMMITEA = """
import subprocess, tempfile, unittest

class Caso(unittest.TestCase):
    def test_commit(self):
        with tempfile.TemporaryDirectory() as repo:
            subprocess.run(["git", "init", "-q", repo], check=True)
            subprocess.run(["git", "-C", repo, "commit", "-q", "--allow-empty", "-m", "x"],
                           check=True)
"""
AJENAS = ("ORCA_TERMINAL_HANDLE", "ORCA_CLI_COMMAND", "CLAUDECODE", "CLAUDE_CONFIG_DIR",
          "ANTHROPIC_API_KEY", "XDG_CONFIG_HOME", "XDG_DATA_HOME", "XDG_STATE_HOME",
          "XDG_CACHE_HOME", "CODEX_HOME", "ZDOTDIR", "SUPERVISAR_CONTROL_DIR", "EMAIL",
          "GIT_AUTHOR_NAME", "GH_CONFIG_DIR", "APAGADO_ESTADO_DIR", "BASH_ENV", "ENV",
          "OTEL_EXPORTER_OTLP_ENDPOINT", "GH_TOKEN", "GITHUB_TOKEN", "SSH_AUTH_SOCK")
# Con espacio, comilla y salto de línea: la anotación no puede quedar muda ni partirse.
ARGS = ["prueba-ci", "con espacio", 'com"illa', "dos\nlíneas"]
ANOTADA = json.dumps(["orca", *ARGS])
LLAMA = f"""
import os, subprocess, unittest

def llamar(*args):
    # Con entorno propio, como hacen varios tests del repo.
    subprocess.run(["orca", *(args or {ARGS!r})], env={{"PATH": os.environ["PATH"]}})

class Caso(unittest.TestCase):
    def test_llama(self):
        llamar()

    def test_no_llama(self):
        pass
"""


class CorredorTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.write("uno/tests/test_uno.py", PASA)

    def write(self, path, text):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(textwrap.dedent(text))

    def exclude(self, *lines):
        self.write("tests/ci-exclusiones.txt", "".join(line + "\n" for line in lines))

    def run_ci(self, *args, env=None, python=sys.executable):
        clean = {k: v for k, v in os.environ.items() if not k.startswith("GITHUB_")}
        return subprocess.run(
            [python, str(CI), "--raiz", str(self.root), *args],
            env={**clean, **(env or {})}, capture_output=True, text=True, timeout=120)

    def testigo(self):
        """Un `orca` más atrás en el PATH, en el lugar del real: deja una marca si lo llaman."""
        marca = self.root / "marca"
        self.write("testigo/orca", f"#!/bin/sh\ntouch '{marca}'\n")
        (self.root / "testigo/orca").chmod(0o755)
        return marca, {"PATH": f"{self.root / 'testigo'}{os.pathsep}{os.environ['PATH']}"}

    def assert_green(self, result):
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("resultado: VERDE", result.stdout)

    def assert_red(self, result, *texts):
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("resultado: ROJO", result.stdout)
        for text in texts:
            self.assertIn(text, result.stdout)

    def test_prueba_y_carpeta_nuevas_entran_solas(self):
        self.assertIn("corridas: 1 ", self.run_ci().stdout)
        self.write("nueva/a/test_otra.py", PASA)
        self.write("dos/tests/test_uno.py", PASA)  # mismo nombre en otra carpeta
        self.write("nueva/b/cosa.test.sh", "exit 0\n")
        self.write("tres/tests/check.sh", "exit 0\n")
        result = self.run_ci()
        self.assert_green(result)
        self.assertIn("corridas: 5 ", result.stdout)

    def test_fallo_python_y_shell_dan_rojo(self):
        self.write("uno/tests/test_mal.py", FALLA)
        self.write("uno/tests/malo.sh", "echo detalle-del-fallo; exit 3\n")
        result = self.run_ci()
        self.assert_red(result, "uno/tests/test_mal.py Caso.test_mal",
                        "uno/tests/malo.sh")
        self.assertIn("roto a propósito", result.stderr)
        self.assertIn("detalle-del-fallo", result.stderr)

    def test_error_de_importacion_da_rojo_y_no_se_excluye(self):
        self.write("uno/tests/test_roto.py", "import no_existe_este_modulo\n")
        self.assert_red(self.run_ci(), "uno/tests/test_roto.py", "error de importación")
        self.exclude("uno/tests/test_roto.py | Caso.test_bien | motivo")
        self.assert_red(self.run_ci(), "error de importación")

    def test_excluida_no_corre_y_sale_con_motivo(self):
        self.write("uno/tests/test_mal.py", FALLA)
        self.write("uno/tests/malo.sh", "exit 1\n")
        self.exclude("# comentario",
                     "uno/tests/test_mal.py | Caso.test_mal | motivo medido",
                     "uno/tests/malo.sh | * | necesita red")
        result = self.run_ci()
        self.assert_green(result)
        self.assertIn("uno/tests/test_mal.py Caso.test_mal: motivo medido", result.stdout)
        self.assertIn("uno/tests/malo.sh *: necesita red", result.stdout)
        self.assertIn("corridas: 2 ", result.stdout)

    def test_salteadas_salen_con_motivo(self):
        self.write("uno/tests/test_salto.py", SALTEA)
        self.write("uno/tests/test_modulo.py",
                   "import unittest\nraise unittest.SkipTest('sin entorno')\n")
        self.write("uno/tests/salto.sh", "echo 'SKIP caso tres (falta script)'\n")
        result = self.run_ci()
        self.assert_green(result)
        for text in ("test_salto.py Caso.test_salteada: falta la herramienta",
                     "test_modulo.py: sin entorno",
                     "salto.sh: caso tres (falta script)"):
            self.assertIn(text, result.stdout)

    def test_exclusion_inexistente_o_sin_motivo_da_rojo(self):
        for line in ("uno/tests/test_uno.py | Caso.test_no_esta | motivo",
                     "uno/tests/test_borrado.py | Caso.test_bien | motivo",
                     "no/esta | suite | motivo",
                     "uno/tests/test_uno.py | Caso.test_bien |",
                     "uno/tests/test_uno.py | Caso.test_bien",
                     "uno/tests | suite que ya se descubre | motivo"):
            with self.subTest(line):
                self.exclude(line)
                self.assert_red(self.run_ci(), "exclusión")

    def test_carpeta_de_pruebas_sin_pruebas_da_rojo_salvo_suite_nombrada(self):
        self.write("web/test/panel.test.ts", "")
        self.assert_red(self.run_ci(), "web/test", "no descubrió ninguna prueba")
        self.exclude("web/test | orca plugin test | necesita la app")
        result = self.run_ci()
        self.assert_green(result)
        self.assertIn("web/test orca plugin test: necesita la app", result.stdout)

    def test_opciones_del_shebang_con_env_y_sin_shebang(self):
        script = "uno/tests/x.sh"
        for shebang in ("#!/usr/bin/env -S bash -euo pipefail", "#!/usr/bin/env -S LANG=C sh -e"):
            with self.subTest(shebang):
                self.write(script, f"{shebang}\nfalse\necho fin\n")
                self.assert_red(self.run_ci(), script)
        for first in ("", "#!/usr/bin/env bash", "#!/bin/sh"):
            with self.subTest(first):
                self.write(script, f"{first}\nfalse\necho fin\n")
                self.assert_green(self.run_ci())

    def test_prueba_que_no_se_corre_da_rojo_salvo_excluida(self):
        ajenas = ("uno/tests/panel.spec.tsx", "uno/pkg_test.go", "uno/tests/medidas_test.py",
                  "uno/test_suelto.sh")
        for ajena in ajenas:
            self.write(ajena, "")
        self.assert_red(self.run_ci(), *(f"{a}: no la corre este corredor" for a in ajenas))
        self.exclude(*(f"{a} | * | motivo" for a in ajenas))
        result = self.run_ci()
        self.assert_green(result)
        self.assertIn("excluidas: 4", result.stdout)

    def test_una_suite_nombrada_cubre_sus_archivos(self):
        self.write("web/test/a/panel.test.ts", "")
        self.exclude("web/test | orca plugin test | necesita la app")
        self.assert_green(self.run_ci())
        self.write("web/src/nueva.test.ts", "")
        self.assert_red(self.run_ci(), "web/src/nueva.test.ts")

    def test_nombres_que_no_son_de_prueba(self):
        for path in ("intent/spec.md", "a/concilio-spec.md", "a/firmar-spec.py",
                     "uno/tests/inbox.test.json", "uno/tests/contest.ts", "a/latest.js"):
            self.write(path, "")
        self.assert_green(self.run_ci())

    def test_exclusion_con_ruta_sin_normalizar_da_rojo(self):
        self.write("uno/tests/malo.sh", "exit 0\n")
        for ruta in ("./uno/tests/malo.sh", "uno//tests/malo.sh",
                     "uno/../uno/tests/malo.sh", "uno/tests/malo.sh/",
                     str(self.root / "uno/tests/malo.sh"), "../fuera"):
            with self.subTest(ruta):
                self.exclude(f"{ruta} | * | motivo")
                self.assert_red(self.run_ci(), "ruta sin normalizar")

    def test_exclusion_en_un_modulo_salteado(self):
        self.write("uno/tests/test_salto.py", """
            import unittest
            raise unittest.SkipTest("sin entorno")

            class Caso(unittest.TestCase):
                def test_esta(self):
                    pass
        """)
        self.exclude("uno/tests/test_salto.py | Caso.test_esta | motivo medido")
        result = self.run_ci()
        self.assert_green(result)
        self.assertIn("test_salto.py Caso.test_esta: motivo medido", result.stdout)
        self.exclude("uno/tests/test_salto.py | Caso.test_borrada | motivo")
        self.assert_red(self.run_ci(), "no se puede saber si el id existe")

    def test_archivo_sin_pruebas_da_rojo(self):
        self.write("uno/tests/test_vacio.py", "def test_suelta():\n    assert False\n")
        self.assert_red(self.run_ci(), "test_vacio.py", "no descubrió ninguna prueba")

    def test_funcion_test_suelta_junto_a_un_testcase_da_rojo(self):
        self.write("uno/tests/ayuda.py", "def test_importada():\n    pass\n")
        self.write("uno/tests/test_suelta.py",
                   PASA + "\nfrom ayuda import test_importada\n")
        self.assert_green(self.run_ci())
        suelta = PASA + "\ndef test_suelta():\n    assert False\n"
        self.write("uno/tests/test_suelta.py", suelta)
        self.assert_red(self.run_ci(), "test_suelta.py test_suelta")
        self.write("uno/tests/test_suelta.py", suelta
                   + "\ndef load_tests(loader, tests, pattern):\n    return tests\n")
        self.assert_green(self.run_ci())

    def test_async_fuera_de_isolated_asyncio_da_rojo(self):
        self.write("uno/tests/test_corrutina.py", """
            import asyncio, functools, unittest

            def corre(funcion):
                @functools.wraps(funcion)
                def envuelta(self):
                    asyncio.run(funcion(self))
                return envuelta

            class Caso(unittest.TestCase):
                @corre
                async def test_envuelta(self):
                    pass

            class Propia(unittest.IsolatedAsyncioTestCase):
                async def test_nativa(self):
                    pass

            @unittest.skip("sin entorno")
            class Salteada(unittest.TestCase):
                async def test_salteada(self):
                    pass
        """)
        self.assert_green(self.run_ci())
        self.write("uno/tests/test_corrutina.py", """
            import unittest

            class Caso(unittest.TestCase):
                async def test_muda(self):
                    self.fail("no corre")

                async def test_generador(self):
                    yield
        """)
        self.assert_red(self.run_ci(), "test_corrutina.py Caso.test_muda",
                        "test_corrutina.py Caso.test_generador")

    def test_salida_temprana_del_proceso_da_rojo(self):
        self.write("uno/tests/test_salida.py", """
            import os, unittest

            class Caso(unittest.TestCase):
                def test_corta(self):
                    os._exit(0)
        """)
        self.assert_red(self.run_ci(), "uno/tests", "terminó sin resultado")

    def test_tiempo_agotado_da_rojo(self):
        self.write("uno/tests/lento.sh", "sleep 60\n")
        self.assert_red(self.run_ci("--tope", "2"), "uno/tests/lento.sh", "tiempo agotado")

    def test_una_parte(self):
        self.write("dos/tests/test_mal.py", FALLA)
        self.exclude("dos/tests/test_mal.py | Caso.no_esta | fuera de la parte")
        self.assert_green(self.run_ci("uno"))
        self.assert_red(self.run_ci("dos/tests"), "Caso.test_mal")
        self.assert_red(self.run_ci("no-esta"), "no-esta")

    def test_en_github_resume_y_anota(self):
        self.write("uno/tests/test_mal.py", FALLA)
        summary = self.root / "resumen.md"
        result = self.run_ci(env={"GITHUB_ACTIONS": "true",
                                  "GITHUB_STEP_SUMMARY": str(summary)})
        self.assertIn("Caso.test_mal", summary.read_text())
        self.assertRegex(result.stdout, r"(?m)^::error .*Caso\.test_mal")

    def test_sin_identidad_de_git_aunque_quien_corre_la_tenga(self):
        self.write("uno/tests/test_commit.py", COMMITEA)
        casa = self.root / "casa"
        self.write("casa/.gitconfig", "[user]\n\tname = Ana\n\temail = a@example.test\n")
        variables = {f"GIT_{rol}_{campo}": "a@example.test"
                     for rol in ("AUTHOR", "COMMITTER") for campo in ("NAME", "EMAIL")}
        for env in (variables, {"HOME": str(casa)}, {"GIT_CONFIG_GLOBAL": str(casa / ".gitconfig")}):
            with self.subTest(list(env)):
                self.assert_red(self.run_ci(env=env), "test_commit.py Caso.test_commit")

    def test_carpeta_personal_vacia_y_sin_variables_de_la_pc(self):
        mira = f"""
            import os, pathlib, subprocess, unittest

            class Caso(unittest.TestCase):
                def test_entorno(self):
                    home = pathlib.Path(os.environ["HOME"])
                    self.assertEqual(list(home.iterdir()), [])
                    (home / "rastro").touch()
                    self.assertNotIn({str(self.root)!r}, str(home.resolve()))
                    self.assertEqual([v for v in {AJENAS!r} if v in os.environ], [])
                    self.assertEqual(os.environ["GIT_CONFIG_GLOBAL"], "/dev/null")
                    self.assertEqual(os.environ["GIT_CONFIG_SYSTEM"], "/dev/null")
                    self.assertEqual(os.environ["SE_CONSERVA"], "si")
                    git = subprocess.run(["git", "config", "user.useConfigOnly"],
                                         capture_output=True, text=True)
                    self.assertEqual(git.stdout, "true\\n")
        """
        self.write("uno/tests/test_mira.py", mira)
        self.write("dos/tests/test_mira.py", mira)
        script = 'test -z "$(ls -A "$HOME")" && test -z "${CLAUDECODE-}" && touch "$HOME/rastro"\n'
        self.write("uno/tests/a.sh", script)
        self.write("uno/tests/b.sh", script)
        self.assert_green(self.run_ci(env={**dict.fromkeys(AJENAS, "x"), "SE_CONSERVA": "si"}))

    def test_llamada_a_orca_da_rojo_aunque_el_test_pase(self):
        self.write("uno/tests/test_llama.py", LLAMA)
        result = self.run_ci(env={"GITHUB_ACTIONS": "true"})
        self.assert_red(result, "fallas: 1\n",
                        f"- uno/tests/test_llama.py Caso.test_llama: llamó a orca: {ANOTADA}\n")
        self.assertRegex(result.stdout, r"(?m)^::error .*Caso\.test_llama: llamó a orca.*l\\u00edneas\"\]$")

    def test_llamada_a_orca_ide_tambien_se_anota(self):
        self.write("uno/tests/a.sh", "orca-ide prueba-ci\nexit 0\n")
        self.assert_red(self.run_ci(), '- uno/tests/a.sh: llamó a orca: ["orca-ide", "prueba-ci"]')

    def test_llamada_a_orca_en_shell_da_rojo(self):
        self.write("uno/tests/a.sh", "env -i \"$(command -v orca)\" prueba-ci 'a b' || true\n")
        self.write("uno/tests/b.sh", "exit 0\n")
        self.assert_red(self.run_ci(), "fallas: 1\n",
                        '- uno/tests/a.sh: llamó a orca: ["orca", "prueba-ci", "a b"]')

    def test_llamada_a_orca_fuera_de_un_test_da_rojo(self):
        self.write("uno/tests/test_fuera.py", LLAMA.replace("llamar()\n", "pass\n") + """
    @classmethod
    def setUpClass(cls):
        llamar("prueba-ci", "clase")

    @classmethod
    def tearDownClass(cls):
        llamar("prueba-ci", "cierre")

llamar("prueba-ci", "importar")
""")
        self.assert_red(
            self.run_ci(), "fallas: 3\n",
            '- uno/tests/test_fuera.py: llamó a orca al importar: ["orca", "prueba-ci", "importar"]',
            '- uno/tests: llamó a orca fuera de un test, antes de uno/tests/test_fuera.py '
            'Caso.test_llama: ["orca", "prueba-ci", "clase"]',
            '- uno/tests: llamó a orca fuera de un test, entre uno/tests/test_fuera.py '
            'Caso.test_no_llama y uno/tests/test_uno.py Caso.test_bien: ["orca", "prueba-ci", "cierre"]')

    def test_llamada_a_orca_al_cerrar_la_carpeta_da_rojo(self):
        self.write("uno/tests/test_uno.py", PASA + """
    @classmethod
    def tearDownClass(cls):
        import subprocess
        subprocess.run(["orca", "prueba-ci"])
""")
        self.assert_red(self.run_ci(), '- uno/tests: llamó a orca después del último test: '
                                       '["orca", "prueba-ci"]')

    def test_llamadas_a_orca_no_se_pierden_sin_resultado(self):
        self.write("uno/tests/test_llama.py", LLAMA.replace("llamar()\n", "llamar(); os._exit(0)\n"))
        self.write("dos/a.test.sh", "orca prueba-ci\nsleep 60\n")
        self.assert_red(self.run_ci("--tope", "5"), f"- uno/tests: llamó a orca: {ANOTADA}",
                        "terminó sin resultado", "tiempo agotado",
                        '- dos/a.test.sh: llamó a orca: ["orca", "prueba-ci"]')

    def test_lo_que_queda_en_segundo_plano_no_llega_a_otro_orca(self):
        fondo = "(sleep 1; orca prueba-ci) &"
        casos = {"uno/tests/fondo.sh": fondo + "\n",
                 "uno/tests/test_uno.py": PASA + f"""
    def test_fondo(self):
        import subprocess
        subprocess.run(["sh", "-c", {fondo!r}])
"""}
        marca, env = self.testigo()
        for path, text in casos.items():
            with self.subTest(path):
                marca.unlink(missing_ok=True)
                self.write("uno/tests/test_uno.py", PASA)
                (self.root / "uno/tests/fondo.sh").unlink(missing_ok=True)
                self.write(path, text)
                self.run_ci(env=env)
                time.sleep(2)
                self.assertFalse(marca.exists())

    def test_python_en_una_ruta_con_espacios(self):
        python = self.root / "con espacio" / "python3"
        python.parent.mkdir()
        python.symlink_to(sys.executable)
        self.write("uno/tests/a.sh", "orca-ide prueba-ci\nexit 0\n")
        self.write("uno/tests/b.sh", "orca prueba-ci\nexit 0\n")
        marca, env = self.testigo()
        self.assert_red(self.run_ci(env=env, python=str(python)),
                        '- uno/tests/a.sh: llamó a orca: ["orca-ide", "prueba-ci"]',
                        '- uno/tests/b.sh: llamó a orca: ["orca", "prueba-ci"]')
        self.assertFalse(marca.exists())

    def test_orca_propio_no_se_marca(self):
        self.write("uno/tests/test_propio.py", """
            import os, pathlib, subprocess, tempfile, unittest

            class Caso(unittest.TestCase):
                def test_con_su_orca(self):
                    with tempfile.TemporaryDirectory() as temp:
                        orca = pathlib.Path(temp, "orca")
                        orca.write_text("#!/bin/sh\\nexit 0\\n")
                        orca.chmod(0o755)
                        path = f"{temp}:{os.environ['PATH']}"
                        subprocess.run(["orca"], env={"PATH": path}, check=True)
        """)
        self.assert_green(self.run_ci())


def jobs(text):
    """Bloques de `jobs:` por nombre; alcanza para el YAML plano de este workflow."""
    body = text.split("\njobs:\n", 1)[1]
    parts = re.split(r"(?m)^  ([\w-]+):\n", body)
    return dict(zip(parts[1::2], parts[2::2]))


class WorkflowTest(unittest.TestCase):
    def setUp(self):
        lines = WORKFLOW.read_text().splitlines()
        self.text = "\n".join(l for l in lines if not l.lstrip().startswith("#")) + "\n"
        self.jobs = jobs(self.text)

    def test_eventos_sin_secretos_ni_cache(self):
        self.assertRegex(self.text, r"(?m)^on:\n  push:\n  pull_request:\n(?=\S|\n)")
        for forbidden in ("pull_request_target", "secrets.", "github.token",
                          "actions/cache", "cache:"):
            self.assertNotIn(forbidden, self.text)
        self.assertRegex(self.text, r"(?m)^permissions: \{\}$")

    def test_acciones_fijadas_por_sha(self):
        uses = re.findall(r"uses: (.*)", WORKFLOW.read_text())
        self.assertTrue(uses)
        for use in uses:
            self.assertRegex(use, r"^[\w-]+/[\w-]+@[0-9a-f]{40} # v\d+\.\d+\.\d+$")

    def test_el_trabajo_con_token_no_ejecuta_codigo_del_repo(self):
        job = self.jobs["copiar"]
        self.assertRegex(job, r"permissions:\n      contents: read\n(?!      )")
        self.assertIn("persist-credentials: false", job)
        self.assertIn("fetch-depth: 0", job)
        self.assertIn("retention-days: 1", job)
        self.assertNotRegex(job, r"submodules|lfs:")
        self.assertEqual(re.findall(r"uses: ([\w/-]+)@", job),
                         ["actions/checkout", "actions/upload-artifact"])
        self.assertEqual(re.findall(r"run: (.*)", job),
                         ['tar -C "$GITHUB_WORKSPACE" -cf "$RUNNER_TEMP/repo.tar" .'])

    def test_el_trabajo_que_corre_no_tiene_permisos(self):
        self.assertEqual(sorted(self.jobs), ["copiar", "probar"])
        job = self.jobs["probar"]
        self.assertRegex(job, r"(?m)^    permissions: \{\}$")
        self.assertNotIn("actions/checkout", job)
        self.assertIn("python3 tests/ci.py", job)


if __name__ == "__main__":
    unittest.main()
