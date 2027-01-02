"""Tests de medir.py con transcripts inventados. Uso: python3 -m unittest intent/preguntas-al-panel/test_medir.py"""
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parent / "medir.py"


def codificar(ruta) -> str:
    return re.sub(r"[^A-Za-z0-9]", "-", str(ruta))


def pedido(pid, hora="2026-12-20T15:00:00Z"):
    return {"type": "user", "promptId": pid, "timestamp": hora, "message": {"content": "dale"}}


def respuesta(texto, hora="2026-12-20T15:00:05Z", stop="end_turn", **extra):
    return {"type": "assistant", "timestamp": hora, "message": {
        "stop_reason": stop, "content": [{"type": "text", "text": texto}]}, **extra}


class Medir(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.repo = self.home / "Proyectos" / "demo"
        self.repo.mkdir(parents=True)
        self.perfil = self.home / ".claude-personal"
        self.inbox = self.home / "inbox.json"
        self.altas = []

    def sesion(self, sid, eventos, titulo="", carpeta=None):
        carpeta = self.perfil / "projects" / codificar(carpeta or self.repo)
        carpeta.mkdir(parents=True, exist_ok=True)
        if titulo:
            eventos = [{"type": "custom-title", "customTitle": titulo}, *eventos]
        lineas = [json.dumps(e) for e in eventos] + ['{"cortada']
        (carpeta / f"{sid}.jsonl").write_text("\n".join(lineas) + "\n", encoding="utf-8")

    def registro(self, *filas):
        ruta = self.home / ".local" / "state" / "supervisar" / "sin-mandar.log"
        ruta.parent.mkdir(parents=True)
        lineas = [json.dumps(dict(zip(("session_id", "prompt_id", "outcome", "frases"), fila))) for fila in filas]
        ruta.write_text("\n".join(lineas + ["basura"]) + "\n", encoding="utf-8")

    def correr(self, desde="2026-12-18"):
        self.inbox.write_text(json.dumps({"result": {"messages": [
            {"subject": "alta: intent/x/intent.md", "body": f"run: r · sesión: {sid} · perfil: claude"}
            for sid in self.altas]}}), encoding="utf-8")
        proc = subprocess.run(
            [sys.executable, str(SCRIPT), "--desde", desde, "--inbox", str(self.inbox), "--repo", str(self.repo)],
            capture_output=True, text=True, env={"HOME": str(self.home), "TZ": "UTC"}, timeout=30,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return proc.stdout

    def a_leer(self, salida):
        return sorted(linea.split()[0] for linea in salida.splitlines() if re.match(r"s\d+-", linea))

    def test_cuenta_turnos_de_supervisor_y_orquestadores_desde_la_fecha(self):
        alta = "00000000-0000-0000-0000-000000000001"
        self.altas = [alta]
        self.sesion("s1-sup", [pedido("p0", "2026-12-10T10:00:00Z"), respuesta("Listo.", "2026-12-10T10:00:05Z"),
                               pedido("p1"), respuesta("Listo."), pedido("p2"), respuesta("Hecho.")], "sup-demo")
        self.sesion("s2-orq", [pedido("p1"), respuesta("Listo.")], "orq-algo")
        self.sesion(alta, [pedido("p1"), respuesta("Listo.")])
        self.sesion("s3-suelta", [pedido("p1"), respuesta("¿Sigo?")], "otra")
        salida = self.correr()
        self.assertIn("supervisor: turnos=2 ", salida)
        self.assertIn("orquestador: turnos=2 ", salida)
        self.assertEqual(self.a_leer(salida), [])

    def test_cruza_el_registro_por_sesion_y_prompt_id(self):
        self.sesion("s1-sup", [pedido(p) if i == 0 else respuesta("¿Sigo?")
                               for p in ("p1", "p2", "p3", "p4") for i in (0, 1)], "sup-demo")
        self.registro(("s1-sup", "p1", "frenado"), ("s1-sup", "p1", "aviso"), ("s1-sup", "p2", "sin_comprobar"),
                      ("s1-sup", "p3", "en_panel"), ("otra", "p4", "frenado"))
        salida = self.correr()
        self.assertIn("supervisor: turnos=4 frenado=1 callado=0 aviso=1 sin_comprobar=1", salida)
        # p2 tiene sin_comprobar con frases y p4 tiene frases sin registro propio.
        self.assertEqual(len(self.a_leer(salida)), 2)
        self.assertIn("supervisor sin_comprobar", salida)
        self.assertIn("supervisor frases", salida)

    def test_lista_un_turno_frenado_que_termino_sin_mandar_ni_repetir(self):
        def freno(pid):
            return {"type": "user", "promptId": pid, "message": {"content": "Stop hook feedback:\nEsto le pregunta algo"}}

        def manda(asunto):
            return {"type": "assistant", "message": {"stop_reason": "tool_use", "content": [{
                "type": "tool_use", "input": {"command": f'orca orchestration send --to run:r --subject "{asunto}"'}}]}}

        en_texto = {"type": "assistant", "message": {"stop_reason": "tool_use", "content": "pregunta: citada"}}
        self.sesion("s1-orq", [pedido("p1"), respuesta("¿Sigo?"), freno("p1"), en_texto, respuesta("Entendido.")], "orq-x")
        self.sesion("s2-orq", [pedido("p1"), respuesta("¿Sigo?"), freno("p1"), manda("pregunta: ¿Sigo?"),
                               respuesta("La mandé.")], "orq-x")
        # La de antes del freno era otra.
        self.sesion("s3-orq", [pedido("p1"), manda("pregunta: ¿Otra?"), respuesta("¿Sigo?"), freno("p1"),
                               respuesta("Entendido.")], "orq-x")
        self.sesion("s4-orq", [pedido("p1"), respuesta("¿Sigo?"), freno("p1"), respuesta("¿Sigo?")], "orq-x")
        self.registro(*((f"s{i}-orq", "p1", "frenado") for i in range(1, 5)), ("s4-orq", "p1", "aviso"))
        salida = self.correr()
        self.assertEqual(self.a_leer(salida), ["s1-orq", "s3-orq"])
        self.assertIn("orquestador callado", salida)
        self.assertIn("frenado=4 callado=2 aviso=1", salida)

    def test_lista_frases_sin_registro_y_pedidos_fuera_de_la_lista_sin_texto(self):
        palabras = ["fijate", "probá", "mirá", "revisá", "elegí", "contame", "mandame", "pasame", "escribí", "copiá"]
        for i, palabra in enumerate(palabras):
            self.sesion(f"s{i}-orq", [pedido("p1"), respuesta(f"Secreto, {palabra.capitalize()} esto.")], "orq-x")
        self.sesion("s20-orq", [pedido("p1"), respuesta("¿Secreto?")], "orq-x")
        self.sesion("s21-orq", [pedido("p1"), respuesta("El secreto se mira y se prueba.")], "orq-x")
        self.registro(("s0-orq", "p1", "en_panel"))
        salida = self.correr()
        self.assertEqual(self.a_leer(salida), sorted([f"s{i}-orq" for i in range(10)] + ["s20-orq"]))
        self.assertIn("s20-orq 2026-12-20 15:00:05 orquestador frases", salida)
        self.assertNotRegex(salida.lower(), "secreto|esto")

    def test_solo_mira_el_texto_final_del_turno(self):
        self.sesion("s1-orq", [
            pedido("p1"), respuesta("¿Reviso?", stop="tool_use"), respuesta("Listo."),
            pedido("p2"), respuesta("¿Cortado?", stop="tool_use"),
            pedido("p3"), respuesta("¿De un subagente?", isSidechain=True), respuesta("Hecho."),
        ], "orq-x")
        salida = self.correr()
        self.assertIn("orquestador: turnos=2 ", salida)
        self.assertEqual(self.a_leer(salida), [])

    def test_cuenta_un_turno_con_content_de_texto_plano(self):
        plano = respuesta("")
        plano["message"]["content"] = "¿Sigo?"
        self.sesion("s1-orq", [pedido("p1"), plano], "orq-x")
        salida = self.correr()
        self.assertIn("orquestador: turnos=1 ", salida)
        self.assertEqual(self.a_leer(salida), ["s1-orq"])

    def test_solo_abre_sesiones_de_este_repo(self):
        worktree = self.home / "orca" / "workspaces" / "demo" / "rama"
        self.sesion("s1-orq", [pedido("p1"), respuesta("Listo.")], "orq-x", carpeta=worktree)
        for i, ajena in enumerate((self.home / "Proyectos" / "otro",
                                   self.home / "Proyectos" / "demo-privado",
                                   self.home / "orca" / "workspaces" / "demo-privado" / "rama")):
            ajena.mkdir(parents=True)
            self.sesion(f"s{i + 2}-orq", [pedido("p1"), respuesta("¿Sigo?")], "orq-x", carpeta=ajena)
        salida = self.correr()
        self.assertIn("orquestador: turnos=1 ", salida)
        self.assertEqual(self.a_leer(salida), [])

    def test_sin_registro_avisa_que_los_conteos_no_aplican(self):
        self.sesion("s1-sup", [pedido("p1"), respuesta("¿Sigo?")], "sup-demo")
        salida = self.correr()
        self.assertIn("Sin sin-mandar.log", salida)
        self.assertEqual(self.a_leer(salida), ["s1-sup"])

    def test_sin_comprobar_con_frases_sale_en_para_leer_con_motivo_propio(self):
        self.sesion("s1-sup", [pedido("p1"), respuesta("¿Sigo?")], "sup-demo")
        self.sesion("s2-sup", [pedido("p1"), respuesta("Listo.")], "sup-demo")
        self.registro(("s1-sup", "p1", "sin_comprobar"), ("s2-sup", "p1", "sin_comprobar"))
        salida = self.correr()
        self.assertEqual(self.a_leer(salida), ["s1-sup"])
        self.assertIn("s1-sup 2026-12-20 15:00:05 supervisor sin_comprobar", salida)

    def test_lista_un_turno_con_varias_frases_frenadas_que_termino_sin_aviso(self):
        manda = {"type": "assistant", "timestamp": "2026-12-20T15:00:02Z", "message": {
            "stop_reason": "tool_use", "content": [{"type": "tool_use", "input": {"command": "send 'pregunta: ¿Sigo?'"}}]}}
        for sid in ("s1-sup", "s2-sup", "s3-sup"):
            self.sesion(sid, [pedido("p1"), manda, respuesta("Listo.")], "sup-demo")
        self.registro(("s1-sup", "p1", "frenado", 2), ("s1-sup", "p1", "en_panel", 0),
                      ("s2-sup", "p1", "frenado", 1), ("s2-sup", "p1", "en_panel", 0),
                      ("s3-sup", "p1", "frenado", 2), ("s3-sup", "p1", "aviso", 2))
        salida = self.correr()
        self.assertIn("s1-sup 2026-12-20 15:00:05 supervisor varias", salida)
        self.assertNotIn("s2-sup 2026-12-20 15:00:05 supervisor varias", salida)
        self.assertNotIn("s3-sup", salida)


if __name__ == "__main__":
    unittest.main()
