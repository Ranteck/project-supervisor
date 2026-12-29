"""Tests de medir.py con datos inventados. Uso: python3 -m unittest intent/preguntas-por-canal/test_medir.py"""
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


def item(numero, msg, *respuestas, campo="description", eventos_de_mas=False):
    """La salida de `orca bot item show`; `respuestas` son (segundos desde AHORA, texto elegido)."""
    texto = f"Mensaje original: {msg}\nProyecto: demo\nPregunta: secreto" if msg else "secreto"
    eventos = [{"id": f"e{numero}-{i}", "kind": "commented", "actor": {"kind": "owner"},
                "at": int((AHORA.timestamp() + s) * 1000), "data": {"text": t, "answers": "e0"}}
               for i, (s, t) in enumerate(respuestas)]
    ultimo = "e-otro" if eventos_de_mas else (eventos[-1]["id"] if eventos else None)
    datos = {"number": numero, "description": "", "doneMeans": "", "lastEventId": ultimo}
    datos[campo] = texto
    return {"ok": True, "result": {"item": datos, "events": eventos}}


def pregunta(msg):
    return {"id": msg, "thread_id": None, "subject": "pregunta: secreto", "body": "secreto",
            "created_at": "2026-12-20T14:00:00Z"}


def hora(segundos):
    return (AHORA + dt.timedelta(seconds=segundos)).strftime("%Y-%m-%dT%H:%M:%SZ")


def reply(msg, texto, segundos=10):
    return {"id": msg + "_r", "thread_id": msg, "subject": "Re: pregunta: secreto", "body": texto,
            "created_at": hora(segundos)}


def reemplazo(nueva, vieja, segundos):
    return {"id": nueva, "thread_id": None, "subject": f"pregunta: secreto (Reemplaza a {vieja})",
            "body": "secreto", "created_at": hora(segundos)}


def anulacion(msg, segundos):
    return {"id": msg + "_d", "thread_id": None, "subject": f"decisión: {msg}", "body": " Anulada: secreto",
            "created_at": hora(segundos)}


class Medir(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)

    def correr(self, items, mensajes, desde="2026-12-18"):
        for nombre, dato in (("items.json", items), ("inbox.json", {"result": {"messages": mensajes}})):
            (self.home / nombre).write_text(dato if isinstance(dato, str) else json.dumps(dato), encoding="utf-8")
        proc = subprocess.run(
            [sys.executable, str(SCRIPT), "--desde", desde, "--inbox", str(self.home / "inbox.json"),
             "--items", str(self.home / "items.json"), "--repo", str(self.home / "demo")],
            capture_output=True, text=True, env={"HOME": str(self.home), "TZ": "UTC"}, timeout=60,
        )
        self.assertNotIn("secreto", proc.stdout + proc.stderr)
        self.assertNotIn("Traceback", proc.stderr)
        return proc

    def bien(self, *args, **kwargs):
        proc = self.correr(*args, **kwargs)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return proc.stdout

    def test_encuentra_las_perdidas_entre_los_items_con_el_texto_en_done_means(self):
        items = [
            item(1, "msg_1", campo="doneMeans"),  # todavía sin contestar
            item(2, "msg_2", (0, "a) secreto uno"), campo="doneMeans"),  # llegó otra cosa, después
            item(3, "msg_3", (0, "a) secreto dos"), campo="doneMeans"),  # alguien pasó solo la letra
            item(4, "msg_4", (0, "a) secreto tres")),
            item(5, "msg_5", (0, "secreto libre")),  # nunca hubo respuesta
        ]
        salida = self.bien(items, [pregunta(f"msg_{n}") for n in range(1, 6)] + [
            reply("msg_2", "b) secreto", 600), reply("msg_3", "a"), reply("msg_4", "a) secreto tres")])
        self.assertIn("Respuestas del bot: revisadas=4 no_llegaron=3 antes_por_otra_via=0 retiradas=0 sin_revisar=0 (ítems: 5)",
                      salida)
        self.assertEqual(re.findall(r"no llegó: ítem (\d+) (msg_\d)", salida),
                         [("2", "msg_2"), ("3", "msg_3"), ("5", "msg_5")])

    def test_una_description_de_solo_espacios_no_tapa_done_means(self):
        dato = item(1, "msg_1", (0, "a) secreto"), campo="doneMeans")
        dato["result"]["item"]["description"] = "  \n "
        salida = self.bien([dato], [pregunta("msg_1"), reply("msg_1", "a) secreto")])
        self.assertIn("revisadas=1 no_llegaron=0 ", salida)

    def test_el_boton_recortado_o_con_barra_reemplazada_cuenta_como_entregado(self):
        larga = "a) secreto " + "muy " * 60 + "larga | con barra"
        salida = self.bien(
            [item(1, "msg_1", (0, larga[:100] + "…")), item(2, "msg_2", (0, "a) secreto ¦ x"))],
            [pregunta("msg_1"), pregunta("msg_2"), reply("msg_1", larga), reply("msg_2", "a) secreto | x")])
        self.assertIn("revisadas=2 no_llegaron=0 ", salida)

    def test_lo_contestado_antes_por_otra_via_no_es_una_perdida(self):
        salida = self.bien([item(1, "msg_1", (0, "a) secreto"))], [pregunta("msg_1"), reply("msg_1", "b", -40)])
        self.assertIn("no_llegaron=0 antes_por_otra_via=1 ", salida)
        self.assertIn("antes por otra vía: ítem 1 msg_1", salida)

    def test_la_pregunta_ya_reemplazada_o_anulada_no_es_una_perdida(self):
        items = [item(n, f"msg_{n}", (0, "a) secreto")) for n in range(1, 5)]
        salida = self.bien(items, [pregunta(f"msg_{n}") for n in range(1, 5)] + [
            reemplazo("msg_1b", "msg_1", -30), anulacion("msg_2", -30),
            reemplazo("msg_3b", "msg_3", 30), anulacion("msg_4", 30)])
        self.assertIn("Respuestas del bot: revisadas=4 no_llegaron=2 antes_por_otra_via=0 retiradas=2 ", salida)
        self.assertEqual(re.findall(r"retirada antes: ítem (\d+) (msg_\d)", salida), [("1", "msg_1"), ("2", "msg_2")])
        self.assertEqual(re.findall(r"no llegó: ítem (\d+) (msg_\d)", salida), [("3", "msg_3"), ("4", "msg_4")])

    def test_dice_que_quedo_sin_revisar_y_por_que(self):
        salida = self.bien(
            [item(1, "msg_1", (0, "a) secreto")), item(2, None, (0, "a")), item(3, "msg_3", (0, "a")),
             item(4, "msg_4", eventos_de_mas=True)],
            [pregunta("msg_1"), pregunta("msg_4"), reply("msg_1", "a) secreto")])
        self.assertIn("revisadas=1 no_llegaron=0 antes_por_otra_via=0 retiradas=0 sin_revisar=3 (ítems: 4)", salida)
        self.assertEqual(re.findall(r"sin revisar: ítem (\d+) (\w+)", salida),
                         [("2", "sin_mensaje"), ("3", "pregunta_fuera_del_inbox"), ("4", "eventos_incompletos")])

    def test_distingue_que_no_hubo_ninguna(self):
        salida = self.bien([item(1, "msg_1", (0, "a")), item(2, "msg_2")], [pregunta("msg_1")], desde="2026-12-21")
        self.assertIn("Respuestas del bot: no hubo ninguna desde 2026-12-21 (ítems: 2)", salida)
        self.assertNotIn("no_llegaron", salida)

    def test_sin_datos_no_informa_cero(self):
        listado = {"ok": True, "result": {"items": [{"number": 1}]}}
        for items, mensajes in (([], [pregunta("msg_1")]), ([item(1, "msg_1", (0, "a"))], []),
                                ("", [pregunta("msg_1")]), ("{cortado", [pregunta("msg_1")]),
                                ([listado], [pregunta("msg_1")]), ([item(1, None, (0, "a"))], [pregunta("msg_1")])):
            with self.subTest(items=items, mensajes=mensajes):
                proc = self.correr(items, mensajes)
                self.assertEqual(proc.returncode, 1, proc.stdout)
                self.assertIn("no pude revisar", proc.stdout + proc.stderr)
                self.assertNotRegex(proc.stdout, r"no_llegaron=|no hubo ninguna")

    def test_suma_las_preguntas_solo_en_un_chat_y_sin_turnos_no_informa_cero(self):
        args = [item(1, "msg_1", (0, "a"))], [pregunta("msg_1"), reply("msg_1", "a")]
        salida = self.bien(*args)
        self.assertIn("supervisor: no pude revisar", salida)
        self.assertNotIn("turnos=0", salida)

        carpeta = self.home / ".claude" / "projects" / re.sub(r"[^A-Za-z0-9]", "-", str(self.home / "demo"))
        carpeta.mkdir(parents=True)
        eventos = [{"type": "custom-title", "customTitle": "sup-demo"}, {"type": "user", "promptId": "p"},
                   {"type": "assistant", "timestamp": "2026-12-20T15:00:00Z", "message": {
                       "stop_reason": "end_turn", "content": [{"type": "text", "text": "¿secreto?"}]}}]
        (carpeta / "s1.jsonl").write_text("\n".join(map(json.dumps, eventos)), encoding="utf-8")
        salida = self.bien(*args)
        self.assertIn("supervisor: turnos=1 ", salida)
        self.assertIn("orquestador: no pude revisar", salida)
        self.assertIn("s1 2026-12-20 15:00:00 supervisor frases", salida)

    def test_si_falla_la_medida_de_los_chats_no_sale_bien(self):
        roto = {"id": "msg_x", "thread_id": None}  # sin `subject`: la medida del panel no lo puede leer
        proc = self.correr([item(1, "msg_1", (0, "a"))], [pregunta("msg_1"), reply("msg_1", "a"), roto])
        self.assertEqual(proc.returncode, 1)
        self.assertIn("revisadas=1 no_llegaron=0 ", proc.stdout)
        self.assertIn("no pude revisar las preguntas solo en un chat", proc.stderr)


if __name__ == "__main__":
    unittest.main()
