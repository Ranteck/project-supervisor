import re
import unittest
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[1] / "skills" / "turno-noche"
SKILL = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
INFORME = (SKILL_DIR / "assets" / "informe.md").read_text(encoding="utf-8")
TITULOS = re.findall(r"^## (.+)$", INFORME, re.M)


class InformeTest(unittest.TestCase):
    def test_problemas_del_entorno_va_entre_para_el_usuario_y_gasto(self):
        i = TITULOS.index("Para el usuario")
        self.assertEqual(TITULOS[i + 1:i + 3], ["Problemas del entorno", "Gasto"])
        apartado = INFORME.split("## Problemas del entorno\n", 1)[1].split("## Gasto", 1)[0]
        self.assertIn("Si no hubo, dejá solo «No hubo.»", apartado)
        self.assertIn("- **<qué falló>:** frenó <qué trabajo>. Sigue: <sí | no, cómo se resolvió>", apartado)

    def test_fase_3_lista_las_secciones_del_informe_en_orden(self):
        lista = SKILL.split("con las secciones de `assets/informe.md`: ", 1)[1].split("\n", 1)[0]
        lista = re.sub(r" \([^()]*\)", "", lista)
        # Se compara armada: "Ver y probar" lleva " y ", así que no se puede partir la lista.
        self.assertEqual(lista, ", ".join(TITULOS[:-1]) + f" y {TITULOS[-1]}.")


if __name__ == "__main__":
    unittest.main()
