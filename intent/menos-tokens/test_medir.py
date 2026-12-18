import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class TestMedir(unittest.TestCase):
    def test_cuenta_llamadas_sin_repetir_mensajes(self):
        with tempfile.TemporaryDirectory() as home:
            for perfil, sesion, eventos in (
                (".claude", "abc123", [
                    self.evento("m1", 100, 200, 300),
                    self.evento("m1", 100, 200, 300),
                    self.evento("m2", 900, 0, 0, isSidechain=True),
                    self.evento("m3", 900, 0, 0, type="user"),
                ]),
                (".claude-personal", "def456", [
                    self.evento("m4", 50, 100, 150),
                    self.evento("m5", 0, 0, 0),
                    self.evento("m6", 0, 0, 0, modelo="<synthetic>"),
                ]),
            ):
                ruta = Path(home) / perfil / "projects" / "proyecto"
                ruta.mkdir(parents=True)
                (ruta / f"{sesion}.jsonl").write_text(
                    "\n".join(map(json.dumps, eventos)), encoding="utf-8"
                )
            resultado = subprocess.run(
                [sys.executable, str(Path(__file__).with_name("medir.py")),
                 "abc", "def456", "abc123"],
                env={**os.environ, "HOME": home},
                capture_output=True, text=True,
            )
            self.assertEqual(resultado.returncode, 0, resultado.stderr)
            self.assertIn("Llamadas: 3", resultado.stdout)
            self.assertIn("Promedio: 300 tokens", resultado.stdout)

    def test_avisa_de_las_lineas_rotas_sin_su_contenido(self):
        with tempfile.TemporaryDirectory() as home:
            ruta = Path(home) / ".claude" / "projects" / "proyecto"
            ruta.mkdir(parents=True)
            (ruta / "abc.jsonl").write_text(
                "\n".join([json.dumps(self.evento("m1", 1, 2, 3)), "CENTINELA{roto", '{"a":', ""]),
                encoding="utf-8",
            )
            resultado = subprocess.run(
                [sys.executable, str(Path(__file__).with_name("medir.py")), "abc"],
                env={**os.environ, "HOME": home}, capture_output=True, text=True,
            )
            self.assertEqual(resultado.returncode, 0, resultado.stderr)
            self.assertIn("Llamadas: 1", resultado.stdout)
            self.assertIn("2", resultado.stderr)
            self.assertNotIn("CENTINELA", resultado.stdout + resultado.stderr)

    @staticmethod
    def evento(id_mensaje, entrada, lectura, creacion, modelo="claude", **campos):
        return {
            "type": "assistant",
            "isSidechain": False,
            "message": {
                "id": id_mensaje,
                "model": modelo,
                "usage": {
                    "input_tokens": entrada,
                    "cache_read_input_tokens": lectura,
                    "cache_creation_input_tokens": creacion,
                },
            },
            **campos,
        }


if __name__ == "__main__":
    unittest.main()
