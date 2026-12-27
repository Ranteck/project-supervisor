"""Corre comparar-corte sobre copias alteradas de la skill. Vive al lado del script y se archiva con él."""

from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


AQUI = Path(__file__).resolve().parent
SKILL = "supervisar/skills/supervisar"


class CompararCorteTest(unittest.TestCase):
    def comparar(self, archivo=None, viejo=None, nuevo=None):
        with tempfile.TemporaryDirectory() as raiz:
            shutil.copytree(AQUI.parents[1] / SKILL, Path(raiz) / SKILL)
            if archivo:
                ruta = Path(raiz) / SKILL / archivo
                texto = ruta.read_text(encoding="utf-8")
                self.assertEqual(texto.count(viejo), 1, viejo)
                ruta.write_text(texto.replace(viejo, nuevo), encoding="utf-8")
            out = subprocess.run(
                [sys.executable, str(AQUI / "comparar-corte"), "63185a82", "--raiz", raiz],
                capture_output=True, text=True, timeout=60,
            )
        return out.returncode, out.stdout + out.stderr

    def test_the_real_split_passes(self):
        code, out = self.comparar()
        self.assertEqual(code, 0, out)

    def test_wrapping_inside_a_paragraph_or_item_does_not_count(self):
        for viejo, nuevo in (
            ("(runs, archivos,\npestañas)", "(runs,\narchivos, pestañas)"),
            ("- mostrar el `cierre:` de", "- mostrar el\n     `cierre:` de"),
        ):
            with self.subTest(nuevo=nuevo):
                code, out = self.comparar("SKILL.md", viejo, nuevo)
                self.assertEqual(code, 0, out)

    def test_structure_changes_are_reported(self):
        for name, viejo, nuevo in (
            ("frontmatter", "---\nname: supervisar\n", "--- name: supervisar\n"),
            ("título pegado", "sin crear un supervisor.\n\n## Con", "sin crear un supervisor. ## Con"),
            ("título sin aire", "sin crear un supervisor.\n\n## Con", "sin crear un supervisor.\n## Con"),
            ("ítems pegados", "\n- mostrar el", " - mostrar el"),
            ("ítem anidado", "\n- trabajar en una rama", "\n  - trabajar en una rama"),
            ("ítem vuelto texto", "\n- trabajar en una rama", "\ntrabajar en una rama"),
            ("tabla cortada", "| --- | --- | --- |\n", "| --- | --- | --- |\n\n"),
            ("párrafos pegados", "\n\nTras un resumen automático ya no", "\nTras un resumen automático ya no"),
            ("párrafo cortado", "(runs, archivos,\npestañas)", "(runs, archivos,\n\npestañas)"),
        ):
            with self.subTest(name):
                code, out = self.comparar("SKILL.md", viejo, nuevo)
                self.assertEqual(code, 1, out)


if __name__ == "__main__":
    unittest.main()
