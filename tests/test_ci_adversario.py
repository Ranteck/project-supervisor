"""Ataques al corredor de chequeos y a su workflow.

`DefectosTest` cubre fallas ya arregladas; `HuecosTest` cubre lo que una mutación de una línea
rompía sin que test_ci.py lo notara.
"""
import unittest

import test_ci as base


class DefectosTest(unittest.TestCase):
    setUp = base.CorredorTest.setUp
    write = base.CorredorTest.write
    exclude = base.CorredorTest.exclude
    run_ci = base.CorredorTest.run_ci
    assert_green = base.CorredorTest.assert_green
    assert_red = base.CorredorTest.assert_red

    def test_opciones_del_shebang_no_se_pierden(self):
        # Corrido a mano (./x.sh) falla: el corredor tiene que respetar las opciones.
        for shebang in ("#!/bin/sh -e", "#!/bin/bash -eu", "#!/usr/bin/env -S bash -e"):
            with self.subTest(shebang):
                self.write("uno/tests/x.sh", f"{shebang}\nfalse\necho fin\n")
                self.assert_red(self.run_ci(), "uno/tests/x.sh")

    def test_archivo_de_prueba_de_otro_lenguaje_sale_nombrado(self):
        # Al lado de un test_*.py también tiene que salir nombrado.
        self.write("uno/tests/panel.test.ts", "throw new Error()\n")
        self.assertIn("panel.test.ts", self.run_ci().stdout)

    def test_exclusion_con_ruta_no_normalizada_no_miente(self):
        # Lo que sale como excluida no puede correr igual.
        self.write("uno/tests/malo.sh", "exit 1\n")
        self.exclude("./uno/tests/malo.sh | * | necesita red")
        result = self.run_ci()
        listed = "excluidas: 1" in result.stdout
        ran = "uno/tests/malo.sh: falló" in result.stdout
        self.assertFalse(listed and ran, result.stdout)

    def test_exclusion_vencida_en_un_modulo_salteado_da_rojo(self):
        self.write("uno/tests/test_salto.py",
                   "import unittest\nraise unittest.SkipTest('sin entorno')\n")
        self.exclude("uno/tests/test_salto.py | Caso.test_borrada | motivo")
        self.assert_red(self.run_ci(), "exclusión")


class HuecosTest(unittest.TestCase):
    setUp = base.CorredorTest.setUp
    write = base.CorredorTest.write
    run_ci = base.CorredorTest.run_ci
    assert_red = base.CorredorTest.assert_red

    def test_excepcion_en_un_test_o_en_su_setup_da_rojo(self):
        self.write("uno/tests/test_error.py", """
            import sys, unittest

            class Caso(unittest.TestCase):
                def test_error(self):
                    raise RuntimeError("roto")

                def test_exit(self):
                    sys.exit(0)

            class Otro(unittest.TestCase):
                @classmethod
                def setUpClass(cls):
                    raise RuntimeError("sin preparar")

                def test_nunca(self):
                    pass
        """)
        self.assert_red(self.run_ci(), "Caso.test_error", "Caso.test_exit",
                        "setUpClass")

    def test_salida_cero_al_importar_da_rojo(self):
        self.write("uno/tests/test_sale.py", "import sys\nsys.exit(0)\n")
        self.assert_red(self.run_ci(), "test_sale.py", "error de importación")

    def test_exito_inesperado_y_subtest_dan_rojo(self):
        self.write("uno/tests/test_raro.py", """
            import unittest

            class Caso(unittest.TestCase):
                @unittest.expectedFailure
                def test_pasa(self):
                    pass

                def test_sub(self):
                    with self.subTest(n=1):
                        self.fail("roto")
        """)
        self.assert_red(self.run_ci(), "Caso.test_pasa",
                        "test_raro.py Caso.test_sub")

    def test_proceso_que_muere_o_cuelga_despues_de_escribir_da_rojo(self):
        finales = {
            "terminó sin resultado": "atexit.register(os._exit, 3)",
            "tiempo agotado": "threading.Thread(target=time.sleep, args=(60,)).start()",
        }
        for causa, final in finales.items():
            with self.subTest(causa):
                self.write("uno/tests/test_fin.py", f"""
                    import atexit, os, threading, time, unittest

                    class Caso(unittest.TestCase):
                        def test_fin(self):
                            {final}
                """)
                self.assert_red(self.run_ci("--tope", "5"), causa)

    def test_script_con_guion_test_fuera_de_tests_entra(self):
        self.write("evals/perfil-test.sh", "exit 2\n")
        self.assert_red(self.run_ci(), "evals/perfil-test.sh", "exit 2")


class WorkflowHuecosTest(unittest.TestCase):
    setUp = base.WorkflowTest.setUp

    def test_un_rojo_del_corredor_no_se_tapa(self):
        for forbidden in ("continue-on-error", "|| true", "\n    if:", "\n        if:"):
            self.assertNotIn(forbidden, self.text)
        self.assertRegex(
            self.text,
            r"(?m)^      - name: Pruebas\n        run: python3 tests/ci\.py$")


if __name__ == "__main__":
    unittest.main()
