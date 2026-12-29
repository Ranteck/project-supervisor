"""Adversarial tests for intent/preguntas-por-canal/medir.py.

Tests that fail reveal confirmed bugs in the current code; passing tests cover
gaps not exercised by test_medir.py.
"""

import datetime as dt
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parent / "medir.py"
AHORA = dt.datetime(2026, 12, 20, 15, 0, tzinfo=dt.timezone.utc)


def hora(segundos):
    return (AHORA + dt.timedelta(seconds=segundos)).strftime("%Y-%m-%dT%H:%M:%SZ")


def item(numero, msg, *respuestas, campo="description", description=None, done_means=None):
    texto = f"Mensaje original: {msg}\nProyecto: demo\nPregunta: secreto" if msg else "secreto"
    eventos = [{"id": f"e{numero}-{i}", "kind": "commented", "actor": {"kind": "owner"},
                "at": int((AHORA.timestamp() + s) * 1000), "data": {"text": t, "answers": "e0"}}
               for i, (s, t) in enumerate(respuestas)]
    ultimo = eventos[-1]["id"] if eventos else None
    datos = {"number": numero, "description": "", "doneMeans": "", "lastEventId": ultimo}
    datos[campo] = texto
    if description is not None:
        datos["description"] = description
    if done_means is not None:
        datos["doneMeans"] = done_means
    return {"ok": True, "result": {"item": datos, "events": eventos}}


def pregunta(msg):
    return {"id": msg, "thread_id": None, "subject": "pregunta: secreto", "body": "secreto",
            "created_at": "2026-12-20T14:00:00Z"}


def reply(msg, texto, segundos=10):
    return {"id": msg + f"_r_{segundos}", "thread_id": msg, "subject": "Re: pregunta: secreto",
            "body": texto, "created_at": hora(segundos)}


class MedirAdversarioPpcTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)

    def correr(self, items, mensajes, *, truncated=False, desde="2026-12-18"):
        inbox = {"result": {"messages": mensajes}}
        if truncated:
            inbox["result"]["truncated"] = True
        for nombre, dato in (("items.json", items), ("inbox.json", inbox)):
            (self.home / nombre).write_text(json.dumps(dato), encoding="utf-8")
        proc = subprocess.run(
            [sys.executable, str(SCRIPT), "--desde", desde, "--inbox", str(self.home / "inbox.json"),
             "--items", str(self.home / "items.json"), "--repo", str(self.home / "demo")],
            capture_output=True, text=True, env={"HOME": str(self.home), "TZ": "UTC"}, timeout=60,
        )
        self.assertNotIn("secreto", proc.stdout + proc.stderr)
        self.assertNotIn("Traceback", proc.stderr)
        return proc

    def test_mismo_texto_con_puntos_suspensivos_cortos_no_debe_contar_como_llegada(self):
        """A choice of '…' or 'a) …' matches unrelated replies via startswith('') / startswith('a) ')."""
        items = [
            item(1, "msg_1", (0, "…")),
            item(2, "msg_2", (0, "a) …")),
            item(3, "msg_3", (0, "a) Opción A…")),
        ]
        mensajes = [
            pregunta("msg_1"), reply("msg_1", "b) No"),
            pregunta("msg_2"), reply("msg_2", "a) Otra cosa totalmente distinta"),
            pregunta("msg_3"), reply("msg_3", "a) Opción A distinta"),
        ]
        proc = self.correr(items, mensajes)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("no_llegaron=3", proc.stdout, f"contó como llegada una respuesta distinta:\n{proc.stdout}")

    def test_dos_respuestas_del_owner_y_una_perdida_no_debe_contar_como_llegada(self):
        """When the owner made two choices and only one reached the inbox, measuring must flag the loss."""
        items = [item(1, "msg_1", (0, "a) primero"), (30, "b) segundo"))]
        mensajes = [pregunta("msg_1"), reply("msg_1", "a) primero", 5)]
        proc = self.correr(items, mensajes)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("no_llegaron=1", proc.stdout, f"ocultó la respuesta perdida:\n{proc.stdout}")

    def test_respuesta_previa_por_otra_via_con_mismo_texto_no_es_llegada_del_bot(self):
        """If the same choice arrived before the bot click, it was answered earlier by another path, not delivered by the bot."""
        items = [item(1, "msg_1", (60, "a) secreto"))]
        mensajes = [pregunta("msg_1"), reply("msg_1", "a) secreto", 0)]
        proc = self.correr(items, mensajes)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("antes_por_otra_via=1", proc.stdout, f"confundió respuesta previa con llegada:\n{proc.stdout}")

    def test_inbox_truncado_no_debe_informar_resultado_como_completo(self):
        """A truncated inbox can hide replies (false no_llego) or questions; medir must refuse to report."""
        items = [item(1, "msg_1", (0, "a) secreto"))]
        mensajes = [pregunta("msg_1")]
        proc = self.correr(items, mensajes, truncated=True)
        self.assertEqual(proc.returncode, 1, f"aceptó un inbox truncado:\n{proc.stdout}")

    def test_items_duplicados_no_se_cuentan_dos_veces(self):
        """Overlapping pagination can repeat an item number; medir should not double-count it."""
        it = item(1, "msg_1", (0, "a) secreto"))
        proc = self.correr([it, it], [pregunta("msg_1"), reply("msg_1", "a) secreto")])
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("revisadas=1 ", proc.stdout, f"contó dos veces el mismo ítem:\n{proc.stdout}")

    def test_description_sin_marca_y_done_means_con_marca(self):
        """If a malformed item has short description text and the msg_ id in doneMeans, medir still misses it."""
        items = [item(1, "msg_1", (0, "a) secreto"),
                      description="Resumen corto sin id",
                      done_means="Mensaje original: msg_1\nProyecto: demo\nPregunta: secreto")]
        proc = self.correr(items, [pregunta("msg_1"), reply("msg_1", "a) secreto")])
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("revisadas=1 ", proc.stdout, f"no leyó doneMeans cuando description no traía marca:\n{proc.stdout}")


if __name__ == "__main__":
    unittest.main()
