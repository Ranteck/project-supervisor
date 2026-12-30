"""Tests de medir.py con datos inventados y un orca simulado."""

from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

BASE = Path(__file__).resolve().parent
SCRIPT = BASE / "medir.py"
REPO = BASE.parents[1]
SCRIPTS_DIR = REPO / "supervisar" / "skills" / "supervisar" / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))
import control  # noqa: E402

BASE_TS = datetime(2027, 1, 10, 12, 0, 0, tzinfo=timezone.utc)
INTENT_PATH = "intent/preguntas-de-producto/intent.md"
SUP_RUN = "run_sup_demo"
ORQ_RUN = "run_orq_pdp"
REMITENTE_GUARDIA = "term_00000000-0000-0000-0000-000000000000"


def _iso(seconds: int = 0) -> str:
    return (BASE_TS + timedelta(seconds=seconds)).strftime("%Y-%m-%dT%H:%M:%SZ")


def _pid(n: int) -> str:
    return f"p_{n:012x}"


def _pregunta_msg(
    msg_id: str,
    pregunta: str,
    opciones: list[str],
    *,
    created_at: str,
    to_run: str = SUP_RUN,
    from_handle: str = "term_orq",
    reemplaza: str | None = None,
) -> dict:
    asunto = f"pregunta: {pregunta}"
    if reemplaza:
        asunto += f" · reemplaza a {reemplaza}"
    cuerpo = f"opciones: {' · '.join(opciones)} · contexto: demo · resumen: resumen demo"
    return {
        "id": msg_id,
        "created_at": created_at,
        "subject": asunto,
        "body": cuerpo,
        "from_handle": from_handle,
        "to_handle": f"run:{to_run}",
    }


def _reply_msg(
    reply_id: str,
    thread_id: str,
    body: str,
    *,
    created_at: str,
    to_run: str = ORQ_RUN,
    from_handle: str = "term_sup",
    subject: str = "Re: pregunta: demo",
) -> dict:
    return {
        "id": reply_id,
        "thread_id": thread_id,
        "created_at": created_at,
        "subject": subject,
        "body": body,
        "from_handle": from_handle,
        "to_handle": f"run:{to_run}",
    }


def _decision_msg(
    msg_id: str,
    target_id: str,
    body: str,
    *,
    created_at: str,
    to_run: str = SUP_RUN,
    from_handle: str = "term_tab",
) -> dict:
    return {
        "id": msg_id,
        "created_at": created_at,
        "subject": f"decisión: {target_id}",
        "body": body,
        "from_handle": from_handle,
        "to_handle": f"run:{to_run}",
    }


def _alta_msg(
    msg_id: str,
    proyecto: Path,
    *,
    run_id: str = ORQ_RUN,
    intent: str = INTENT_PATH,
    to_run: str = SUP_RUN,
    from_handle: str = "term_orq",
    created_at: str | None = None,
) -> dict:
    return {
        "id": msg_id,
        "created_at": created_at or _iso(-600),
        "subject": f"alta: {intent}",
        "body": f"proyecto: {proyecto} · rama: feat/demo · run: {run_id}",
        "from_handle": from_handle,
        "to_handle": f"run:{to_run}",
    }


FAKE_ORCA = """#!/usr/bin/env python3
import json
import os
import sys
from pathlib import Path

args = sys.argv[1:]
log_path = Path(os.environ["FAKE_ORCA_LOG"])
with log_path.open("a", encoding="utf-8") as fh:
    fh.write(json.dumps(args) + "\\n")

state = json.loads(Path(os.environ["FAKE_ORCA_STATE"]).read_text(encoding="utf-8"))

if args[:2] == ["orchestration", "inbox"]:
    mode = state.get("inbox_mode", "ok")
    if mode == "empty":
        print(json.dumps({"id": "fix", "ok": True, "result": {"messages": []}}))
        sys.exit(0)
    if mode == "truncated":
        print(json.dumps({"id": "fix", "ok": True, "result": {"messages": state["messages"], "truncated": True}}))
        sys.exit(0)
    if mode == "invalid_json":
        print("{cortado")
        sys.exit(0)
    if mode == "fail":
        print(json.dumps({"id": "fix", "ok": False, "error": {"code": "inbox_down"}}))
        sys.exit(1)
    if mode == "at_limit":
        # El lector de estado falla con truncated si len(messages) >= limit (30000).
        print(json.dumps({"id": "fix", "ok": True, "result": {"messages": state["messages"], "truncated": True}}))
        sys.exit(0)
    print(json.dumps({"id": "fix", "ok": True, "result": {"messages": state["messages"]}}))
    sys.exit(0)

if args[:2] == ["orchestration", "send"]:
    to_val = args[args.index("--to") + 1] if "--to" in args else ""
    fail_targets = state.get("send_fail_targets", [])
    sent_count = state.get("send_count", 0)
    if state.get("send_fail_all") or to_val in fail_targets:
        print(json.dumps({"id": "fix", "ok": False, "error": {"code": "send_failed"}}))
        sys.exit(1)
    if state.get("send_invalid_json"):
        print("{no-json")
        sys.exit(0)
    print(json.dumps({"id": "fix", "ok": True, "result": {"messageId": f"msg_aviso_{sent_count}"}}))
    sys.exit(0)

print(json.dumps({"id": "fix", "ok": False, "error": {"code": "unexpected_command"}}))
sys.exit(1)
"""


class MedirTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)

        self.repo = self.base / "demo"
        self.repo.mkdir()
        subprocess.run(["git", "init", "-q", "-b", "main", str(self.repo)], check=True)
        subprocess.run(
            ["git", "-C", str(self.repo), "-c", "user.name=Demo", "-c", "user.email=demo@example.test",
             "commit", "--allow-empty", "-qm", "init"],
            check=True,
        )
        self.sup_dir = self.repo / ".git" / "supervisar"
        self.sup_dir.mkdir(parents=True)
        (self.sup_dir / "run").write_text(f"{SUP_RUN}\n", encoding="utf-8")

        self.bin_dir = self.base / "bin"
        self.bin_dir.mkdir()
        orca_bin = self.bin_dir / "orca"
        orca_bin.write_text(FAKE_ORCA, encoding="utf-8")
        orca_bin.chmod(0o755)
        self.orca_log = self.base / "orca.log"
        self.orca_state = self.base / "orca_state.json"

    def _set_orca(self, messages, **extra):
        data = {"messages": messages, **extra}
        self.orca_state.write_text(json.dumps(data), encoding="utf-8")

    def _orca_calls(self):
        if not self.orca_log.exists():
            return []
        return [json.loads(line) for line in self.orca_log.read_text(encoding="utf-8").splitlines() if line.strip()]

    def _write_producto(self, eventos):
        path = self.sup_dir / "producto.jsonl"
        path.write_text(
            "".join(json.dumps(ev, ensure_ascii=False, separators=(",", ":")) + "\n" for ev in eventos),
            encoding="utf-8",
        )

    def _write_respuestas(self, filas):
        path = self.sup_dir / "respuestas.jsonl"
        path.write_text(
            "".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n" for row in filas),
            encoding="utf-8",
        )

    def _run(self, *args, ahora="2027-01-15T12:00:00Z", env_extra=None):
        env = dict(os.environ)
        env["PATH"] = f"{self.bin_dir}{os.pathsep}{env.get('PATH', '')}"
        env["FAKE_ORCA_LOG"] = str(self.orca_log)
        env["FAKE_ORCA_STATE"] = str(self.orca_state)
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        if env_extra:
            env.update(env_extra)
        cmd = [sys.executable, str(SCRIPT), "--proyecto", str(self.repo), "--ahora", ahora, *args]
        return subprocess.run(cmd, capture_output=True, text=True, env=env, timeout=30)

    def _install_fake_notify(self, *, returncode: int = 0) -> Path:
        log_path = self.base / "notify.log"
        notify_bin = self.bin_dir / "notify-send"
        notify_bin.write_text(
            "#!/usr/bin/env python3\n"
            "import json, sys\n"
            "from pathlib import Path\n"
            f"Path({str(log_path)!r}).open('a', encoding='utf-8').write(json.dumps(sys.argv[1:]) + '\\n')\n"
            f"sys.exit({returncode})\n",
            encoding="utf-8",
        )
        notify_bin.chmod(0o755)
        return log_path

    def _escenario(
        self,
        total: int,
        *,
        preferidas: int,
        primeras: int,
        vueltas: int,
        incluir_alta: bool = True,
        sin_responder: int = 0,
    ):
        """Arma `total` preguntas contestadas + `sin_responder` enviadas sin respuesta.

        Elige `preferida` y la respuesta de cada pregunta para lograr los conteos exactos.
        """
        eventos = []
        messages = []
        respuestas = []
        if incluir_alta:
            messages.append(_alta_msg("msg_alta_orq", self.repo))

        # Asigna qué índices eligen la primera y cuáles eligen la preferida.
        # Si preferida == "a" y responden "a": suma en las dos.
        # Si preferida == "b" y responden "a": suma solo en primera.
        # Si preferida == "b" y responden "b": suma solo en preferida.
        # Si preferida == "a" y responden "b": no suma en ninguna.
        comunes = max(0, preferidas + primeras - total)
        solo_pref = preferidas - comunes
        solo_prim = primeras - comunes
        assert comunes + solo_pref + solo_prim <= total

        for i in range(1, total + 1):
            pid = _pid(i)
            msg_id = f"msg_q_{i:02d}"
            opciones = [f"a) Opción A secreto_{i} — argumento A", f"b) Opción B secreto_{i} — argumento B"]
            if i <= comunes:
                preferida, elegida = "a", "a"
            elif i <= comunes + solo_pref:
                preferida, elegida = "b", "b"
            elif i <= comunes + solo_pref + solo_prim:
                preferida, elegida = "b", "a"
            else:
                preferida, elegida = "a", "b"

            ts_env = _iso(i * 100)
            ts_resp = _iso(i * 100 + 20)
            eventos.append({
                "evento": "declarada",
                "id": pid,
                "ts": _iso(i * 100 - 1),
                "pregunta": f"¿Cómo mostramos el elemento secreto_{i}?",
                "opciones": opciones,
                "preferida": preferida,
                "motivo": f"motivo_secreto_{i}",
                "contexto": "intent/demo/intent.md",
                "tanda": None,
            })
            eventos.append({
                "evento": "enviada",
                "id": pid,
                "ts": ts_env,
                "msg_id": msg_id,
                "reemplaza": None,
            })
            messages.append(_pregunta_msg(msg_id, f"¿Elemento {i}?", opciones, created_at=ts_env))
            reply_id = f"msg_r_{i:02d}"
            messages.append(_reply_msg(reply_id, msg_id, f"{elegida})", created_at=ts_resp))
            respuestas.append({"reply_id": reply_id, "canal": "panel"})

            if i <= vueltas:
                otra = "b" if elegida == "a" else "a"
                reply2_id = f"msg_r2_{i:02d}"
                messages.append(_reply_msg(reply2_id, msg_id, f"{otra})", created_at=_iso(i * 100 + 30)))
                respuestas.append({"reply_id": reply2_id, "canal": "panel"})

        for j in range(1, sin_responder + 1):
            idx = total + j
            pid = _pid(idx)
            msg_id = f"msg_q_{idx:02d}"
            opciones = [f"a) Opción A {idx} — arg A", f"b) Opción B {idx} — arg B"]
            ts_env = _iso(idx * 100)
            eventos.append({
                "evento": "declarada", "id": pid, "ts": _iso(idx * 100 - 1),
                "pregunta": f"¿Pendiente {idx}?", "opciones": opciones,
                "preferida": "b", "motivo": f"motivo_pend_{idx}",
                "contexto": "intent/demo/intent.md", "tanda": None,
            })
            eventos.append({"evento": "enviada", "id": pid, "ts": ts_env, "msg_id": msg_id, "reemplaza": None})
            messages.append(_pregunta_msg(msg_id, f"¿Pendiente {idx}?", opciones, created_at=ts_env))

        return eventos, messages, respuestas

    def _assert_sin_filtraciones(self, proc):
        todo = proc.stdout + proc.stderr
        self.assertNotIn("secreto_", todo)
        self.assertNotIn("motivo_secreto", todo)
        self.assertNotIn("motivo_pend", todo)
        # stderr debe tener un único evento JSON estructurado.
        err_lines = [line for line in proc.stderr.splitlines() if line.strip()]
        self.assertEqual(len(err_lines), 1, proc.stderr)
        ev = json.loads(err_lines[0])
        self.assertIsInstance(ev, dict)
        self.assertNotIn("preferida", ev)
        self.assertNotIn("motivo", ev)
        self.assertNotIn("pregunta", ev)

    def test_con_19_no_avisa_sin_leer_buzon_y_con_20_avisa_una_sola_vez(self):
        eventos, messages, respuestas = self._escenario(19, preferidas=10, primeras=10, vueltas=2)
        self._write_producto(eventos)
        self._write_respuestas(respuestas)
        self._set_orca(messages)

        proc19 = self._run("--avisar")
        self.assertEqual(proc19.returncode, 0, proc19.stderr)
        self._assert_sin_filtraciones(proc19)
        self.assertEqual(self._orca_calls(), [], "con 19 enviadas no debe leer el buzón ni mandar nada")

        # Sumar una declarada sin enviada sigue siendo 19 enviadas.
        eventos.append({
            "evento": "declarada", "id": _pid(99), "ts": _iso(5000),
            "pregunta": "¿Sin enviar?", "opciones": ["a) Uno — x", "b) Dos — y"],
            "preferida": "a", "motivo": "motivo_sin_envio", "contexto": "demo", "tanda": None,
        })
        self._write_producto(eventos)
        proc19b = self._run("--avisar")
        self.assertEqual(proc19b.returncode, 0, proc19b.stderr)
        self.assertEqual(self._orca_calls(), [], "una declarada sin enviada no cuenta")

        # Con 20 contestadas: avisa una sola vez al supervisor (a) Visto, mismo --from) y al orquestador.
        eventos, messages, respuestas = self._escenario(20, preferidas=10, primeras=10, vueltas=2)
        self._write_producto(eventos)
        self._write_respuestas(respuestas)
        self._set_orca(messages)

        proc20 = self._run("--avisar")
        self.assertEqual(proc20.returncode, 0, proc20.stderr)
        self._assert_sin_filtraciones(proc20)
        self.assertIn("10 de 20", proc20.stdout)
        self.assertIn("2 de 20", proc20.stdout)
        self.assertIn("se queda", proc20.stdout.lower())

        calls = self._orca_calls()
        sends = [c for c in calls if c[:2] == ["orchestration", "send"]]
        self.assertEqual(len(sends), 2, calls)
        por_destino = {c[c.index("--to") + 1]: c for c in sends}
        self.assertIn(f"run:{SUP_RUN}", por_destino)
        self.assertIn(f"run:{ORQ_RUN}", por_destino)

        sup_cmd = por_destino[f"run:{SUP_RUN}"]
        self.assertEqual(sup_cmd[sup_cmd.index("--from") + 1], REMITENTE_GUARDIA)
        self.assertTrue(sup_cmd[sup_cmd.index("--subject") + 1].startswith("pregunta: "))
        sup_body = sup_cmd[sup_cmd.index("--body") + 1]
        self.assertIn("opciones: a) Visto", sup_body)
        self.assertIn("se queda", sup_body.lower())
        self.assertNotIn("secreto_", sup_body)
        self.assertNotIn("motivo_secreto", sup_body)
        estado_mod = control._cargar_estado()
        ops, _, rec, ctx, summary = estado_mod.question_fields(sup_body)
        self.assertEqual(ops, ["a) Visto"])
        self.assertIsNone(rec)
        self.assertTrue(ctx)
        self.assertTrue(summary)

        orq_cmd = por_destino[f"run:{ORQ_RUN}"]
        self.assertEqual(orq_cmd[orq_cmd.index("--from") + 1], REMITENTE_GUARDIA)
        self.assertIn("se queda", orq_cmd[orq_cmd.index("--body") + 1].lower())

        # Segunda corrida: no repite el envío ni lee el buzón.
        self.orca_log.unlink()
        proc_rep = self._run("--avisar")
        self.assertEqual(proc_rep.returncode, 0, proc_rep.stderr)
        self.assertEqual(self._orca_calls(), [])

    def test_20_enviadas_pero_19_contestadas_no_avisa(self):
        eventos, messages, respuestas = self._escenario(19, preferidas=10, primeras=10, vueltas=1, sin_responder=1)
        self._write_producto(eventos)
        self._write_respuestas(respuestas)
        self._set_orca(messages)

        proc = self._run("--avisar")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        sends = [c for c in self._orca_calls() if c[:2] == ["orchestration", "send"]]
        self.assertEqual(sends, [])

    def test_reintento_si_orca_falla_parcial_o_total(self):
        eventos, messages, respuestas = self._escenario(20, preferidas=10, primeras=10, vueltas=2)
        self._write_producto(eventos)
        self._write_respuestas(respuestas)

        # Falla solo el envío al orquestador: supervisor queda anotado y el próximo intento solo reintenta orquestador.
        self._set_orca(messages, send_fail_targets=[f"run:{ORQ_RUN}"])
        proc1 = self._run("--avisar")
        self.assertNotEqual(proc1.returncode, 0)
        sends1 = [c for c in self._orca_calls() if c[:2] == ["orchestration", "send"]]
        self.assertEqual(len(sends1), 2)

        self.orca_log.unlink()
        self._set_orca(messages)
        proc2 = self._run("--avisar")
        self.assertEqual(proc2.returncode, 0, proc2.stderr)
        sends2 = [c for c in self._orca_calls() if c[:2] == ["orchestration", "send"]]
        self.assertEqual(len(sends2), 1)
        self.assertEqual(sends2[0][sends2[0].index("--to") + 1], f"run:{ORQ_RUN}")

        # Y una tercera corrida ya no manda nada.
        self.orca_log.unlink()
        proc3 = self._run("--avisar")
        self.assertEqual(proc3.returncode, 0, proc3.stderr)
        self.assertEqual(self._orca_calls(), [])

    def test_fecha_limite_2027_02_15_avisa_sin_aplicar_tabla(self):
        eventos, messages, respuestas = self._escenario(7, preferidas=7, primeras=7, vueltas=7)
        self._write_producto(eventos)
        self._write_respuestas(respuestas)
        self._set_orca(messages)

        tz_env = {"TZ": "America/Argentina/Buenos_Aires"}
        # Un día antes: no lee buzón ni avisa.
        proc_antes = self._run("--avisar", ahora="2027-02-14T23:59:59Z", env_extra=tz_env)
        self.assertEqual(proc_antes.returncode, 0, proc_antes.stderr)
        self.assertEqual(self._orca_calls(), [])

        # En hora local (-03:00), 02:59Z todavía es 14 de febrero 23:59: no avisa.
        proc_vispera = self._run("--avisar", ahora="2027-02-15T02:59:00Z", env_extra=tz_env)
        self.assertEqual(proc_vispera.returncode, 0, proc_vispera.stderr)
        self.assertEqual(self._orca_calls(), [])

        # El día límite (00:00 local = 03:00Z): avisa con las 7 que haya, sin aplicar la tabla.
        proc_dia = self._run("--avisar", ahora="2027-02-15T03:00:00Z", env_extra=tz_env)
        self.assertEqual(proc_dia.returncode, 0, proc_dia.stderr)
        self._assert_sin_filtraciones(proc_dia)
        self.assertIn("7 de 7", proc_dia.stdout)
        self.assertIn("2027-02-15", proc_dia.stdout)
        self.assertIn("decidís vos con lo que haya", proc_dia.stdout)
        self.assertNotIn("decide Denis con lo que haya", proc_dia.stdout)
        self.assertNotIn("se queda", proc_dia.stdout.lower())
        self.assertNotIn("se saca", proc_dia.stdout.lower())
        sends = [c for c in self._orca_calls() if c[:2] == ["orchestration", "send"]]
        self.assertEqual(len(sends), 2)
        por_destino = {c[c.index("--to") + 1]: c for c in sends}
        sup_body = por_destino[f"run:{SUP_RUN}"][por_destino[f"run:{SUP_RUN}"].index("--body") + 1]
        orq_body = por_destino[f"run:{ORQ_RUN}"][por_destino[f"run:{ORQ_RUN}"].index("--body") + 1]
        self.assertIn("decidís vos con lo que haya", sup_body)
        self.assertNotIn("decide Denis con lo que haya", sup_body)
        self.assertIn("decide Denis con lo que haya", orq_body)

    def test_limites_exactos_de_la_tabla(self):
        casos = [
            ("justo_se_queda", 12, 14, 5, "se queda"),
            ("preferida_13", 13, 14, 5, "se saca"),
            ("primera_15", 12, 15, 5, "se saca"),
            ("vueltas_6", 12, 14, 6, "se saca"),
        ]
        for nombre, pref, prim, vuel, esperado in casos:
            with self.subTest(nombre=nombre):
                eventos, messages, respuestas = self._escenario(20, preferidas=pref, primeras=prim, vueltas=vuel)
                self._write_producto(eventos)
                self._write_respuestas(respuestas)
                self._set_orca(messages)

                proc = self._run()
                self.assertEqual(proc.returncode, 0, proc.stderr)
                self._assert_sin_filtraciones(proc)
                self.assertIn(f"{pref} de 20", proc.stdout)
                self.assertIn(f"{prim} de 20", proc.stdout)
                self.assertIn(f"{vuel} de 20", proc.stdout)
                self.assertIn(esperado, proc.stdout.lower())

    def test_cadena_de_reemplazos_reenvio_y_repregunta(self):
        opciones = ["a) Opción A — arg A", "b) Opción B — arg B"]
        eventos = [
            {
                "evento": "declarada", "id": _pid(1), "ts": _iso(0),
                "pregunta": "¿Pregunta 1?", "opciones": opciones,
                "preferida": "b", "motivo": "motivo_1", "contexto": "demo", "tanda": None,
            },
            {"evento": "enviada", "id": _pid(1), "ts": _iso(1), "msg_id": "msg_1a", "reemplaza": None},
            # Reenvío sin respuesta antes de que Denis conteste: NO es vuelta.
            {"evento": "enviada", "id": _pid(1), "ts": _iso(10), "msg_id": "msg_1b", "reemplaza": "msg_1a"},
            {"evento": "enviada", "id": _pid(1), "ts": _iso(20), "msg_id": "msg_1c", "reemplaza": "msg_1b"},
        ]
        messages = [
            _alta_msg("msg_alta", self.repo),
            _pregunta_msg("msg_1a", "¿Pregunta 1?", opciones, created_at=_iso(1)),
            _pregunta_msg("msg_1b", "¿Pregunta 1?", opciones, created_at=_iso(10), reemplaza="msg_1a"),
            _pregunta_msg("msg_1c", "¿Pregunta 1?", opciones, created_at=_iso(20), reemplaza="msg_1b"),
            _reply_msg("msg_r1", "msg_1c", "b)", created_at=_iso(30)),
        ]
        respuestas = [{"reply_id": "msg_r1", "canal": "bot"}]

        # Segunda pregunta: Denis contesta y después se repregunta (reemplaza tras respuesta) -> SÍ es vuelta.
        eventos.extend([
            {
                "evento": "declarada", "id": _pid(2), "ts": _iso(100),
                "pregunta": "¿Pregunta 2?", "opciones": opciones,
                "preferida": "a", "motivo": "motivo_2", "contexto": "demo", "tanda": None,
            },
            {"evento": "enviada", "id": _pid(2), "ts": _iso(101), "msg_id": "msg_2a", "reemplaza": None},
            {"evento": "enviada", "id": _pid(2), "ts": _iso(120), "msg_id": "msg_2b", "reemplaza": "msg_2a"},
        ])
        messages.extend([
            _pregunta_msg("msg_2a", "¿Pregunta 2?", opciones, created_at=_iso(101)),
            _reply_msg("msg_r2", "msg_2a", "a)", created_at=_iso(110)),
            _pregunta_msg("msg_2b", "¿Pregunta 2?", opciones, created_at=_iso(120), reemplaza="msg_2a"),
        ])
        respuestas.append({"reply_id": "msg_r2", "canal": "supervisor"})

        self._write_producto(eventos)
        self._write_respuestas(respuestas)
        self._set_orca(messages)

        proc = self._run()
        self.assertEqual(proc.returncode, 0, proc.stderr)
        # Las 5 enviadas son solo 2 preguntas distintas.
        self.assertIn("2 contestadas", proc.stdout)
        self.assertIn("Eligió la preferida: 2 de 2", proc.stdout)
        self.assertIn("Eligió la primera: 1 de 2", proc.stdout)
        self.assertIn("1 de 2", proc.stdout)
        # Específicamente, la línea de vueltas debe ser 1 de 2 (solo p_2).
        vueltas_line = next(l for l in proc.stdout.splitlines() if "vuelta" in l.lower() or "cambió" in l.lower())
        self.assertIn("1 de 2", vueltas_line)

    def test_texto_libre_comentario_y_decision_de_pestana(self):
        opciones = ["a) Opción A — arg A", "b) Opción B — arg B"]
        eventos = [
            # p1: texto libre -> no cuenta como preferida ni primera; sí es vuelta.
            {
                "evento": "declarada", "id": _pid(1), "ts": _iso(0),
                "pregunta": "¿P1?", "opciones": opciones, "preferida": "a", "motivo": "m1",
                "contexto": "demo", "tanda": None,
            },
            {"evento": "enviada", "id": _pid(1), "ts": _iso(1), "msg_id": "msg_p1", "reemplaza": None},
            # p2: "a) ... — comentario: ..." sí cuenta como a) (preferida y primera) y no es vuelta.
            {
                "evento": "declarada", "id": _pid(2), "ts": _iso(100),
                "pregunta": "¿P2?", "opciones": opciones, "preferida": "a", "motivo": "m2",
                "contexto": "demo", "tanda": None,
            },
            {"evento": "enviada", "id": _pid(2), "ts": _iso(101), "msg_id": "msg_p2", "reemplaza": None},
            # p3: contestada en la pestaña (decisión: msg_p3), sin estar en respuestas.jsonl.
            {
                "evento": "declarada", "id": _pid(3), "ts": _iso(200),
                "pregunta": "¿P3?", "opciones": opciones, "preferida": "b", "motivo": "m3",
                "contexto": "demo", "tanda": None,
            },
            {"evento": "enviada", "id": _pid(3), "ts": _iso(201), "msg_id": "msg_p3", "reemplaza": None},
            # p4: respuesta de canal "reglas" no cuenta como respuesta de Denis.
            {
                "evento": "declarada", "id": _pid(4), "ts": _iso(300),
                "pregunta": "¿P4?", "opciones": opciones, "preferida": "a", "motivo": "m4",
                "contexto": "demo", "tanda": None,
            },
            {"evento": "enviada", "id": _pid(4), "ts": _iso(301), "msg_id": "msg_p4", "reemplaza": None},
        ]
        messages = [
            _alta_msg("msg_alta", self.repo),
            _pregunta_msg("msg_p1", "¿P1?", opciones, created_at=_iso(1)),
            _reply_msg("msg_r1", "msg_p1", "¿vos qué harías?", created_at=_iso(10)),
            _reply_msg("msg_r1b", "msg_p1", "a)", created_at=_iso(20)),
            _pregunta_msg("msg_p2", "¿P2?", opciones, created_at=_iso(101)),
            _reply_msg("msg_r2", "msg_p2", "a) Opción A — arg A — comentario: me cierra más", created_at=_iso(110)),
            _pregunta_msg("msg_p3", "¿P3?", opciones, created_at=_iso(201)),
            _decision_msg("msg_d3", "msg_p3", "b)", created_at=_iso(210)),
            # Decisión anulada / ya resuelta (panel) no deben contar.
            _pregunta_msg("msg_p4", "¿P4?", opciones, created_at=_iso(301)),
            _reply_msg("msg_r4", "msg_p4", "a)", created_at=_iso(310)),
            _decision_msg("msg_d4a", "msg_p4", "ya resuelta (panel)", created_at=_iso(311)),
            _decision_msg("msg_d4b", "msg_p4", "anulada: ya no aplica", created_at=_iso(312)),
        ]
        respuestas = [
            {"reply_id": "msg_r1", "canal": "panel"},
            {"reply_id": "msg_r1b", "canal": "panel"},
            {"reply_id": "msg_r2", "canal": "panel"},
            {"reply_id": "msg_r4", "canal": "reglas"},
        ]
        self._write_producto(eventos)
        self._write_respuestas(respuestas)
        self._set_orca(messages)

        proc = self._run()
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("3 contestadas", proc.stdout)
        # p1: texto libre (0 pref, 0 prim, 1 vuelta)
        # p2: a) comentario (1 pref, 1 prim, 0 vuelta)
        # p3: decisión pestaña b) (1 pref, 0 prim, 0 vuelta)
        self.assertIn("Eligió la preferida: 2 de 3", proc.stdout)
        self.assertIn("Eligió la primera: 1 de 3", proc.stdout)
        vueltas_line = next(l for l in proc.stdout.splitlines() if "cambió" in l.lower())
        self.assertIn("1 de 3", vueltas_line)

    def test_corta_en_primeras_20_por_hora_de_respuesta(self):
        # 21 contestadas: la 1..20 tienen respuesta más temprana (aunque p_21 se envió primero).
        eventos, messages, respuestas = self._escenario(20, preferidas=12, primeras=14, vueltas=5)
        opciones = ["a) Opción A — arg A", "b) Opción B — arg B"]
        eventos.extend([
            {
                "evento": "declarada", "id": _pid(21), "ts": _iso(0),
                "pregunta": "¿P21?", "opciones": opciones, "preferida": "a", "motivo": "m21",
                "contexto": "demo", "tanda": None,
            },
            {"evento": "enviada", "id": _pid(21), "ts": _iso(1), "msg_id": "msg_q_21", "reemplaza": None},
        ])
        messages.append(_pregunta_msg("msg_q_21", "¿P21?", opciones, created_at=_iso(1)))
        # Se contesta mucho más tarde: queda afuera de las primeras 20 por hora de respuesta.
        messages.append(_reply_msg("msg_r_21", "msg_q_21", "a)", created_at=_iso(99_999)))
        respuestas.append({"reply_id": "msg_r_21", "canal": "panel"})

        self._write_producto(eventos)
        self._write_respuestas(respuestas)
        self._set_orca(messages)

        proc = self._run()
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("Eligió la preferida: 12 de 20", proc.stdout)
        self.assertIn("Eligió la primera: 14 de 20", proc.stdout)
        self.assertIn("5 de 20", proc.stdout)
        self.assertIn("se queda", proc.stdout.lower())

    def test_buzon_vacio_cortado_o_ilegible_es_error(self):
        eventos, messages, respuestas = self._escenario(20, preferidas=10, primeras=10, vueltas=1)
        self._write_producto(eventos)
        self._write_respuestas(respuestas)

        for mode in ("empty", "truncated", "invalid_json", "fail"):
            with self.subTest(mode=mode):
                self._set_orca(messages, inbox_mode=mode)
                proc = self._run("--avisar")
                self.assertNotEqual(proc.returncode, 0, f"mode={mode} debía fallar")
                self.assertNotIn("0 contestadas", proc.stdout)
                self.assertNotIn("nadie contestó", (proc.stdout + proc.stderr).lower())
                err = json.loads(proc.stderr.strip())
                self.assertEqual(err["outcome"], "error")
                sends = [c for c in self._orca_calls() if c[:2] == ["orchestration", "send"]]
                self.assertEqual(sends, [])

    def test_registro_producto_corrupto_es_error(self):
        # Una línea rota se saltea con WARNING (número de línea y código) y no frena la medición.
        eventos, messages, respuestas = self._escenario(20, preferidas=10, primeras=10, vueltas=2)
        lineas = [json.dumps(ev, ensure_ascii=False, separators=(",", ":")) for ev in eventos]
        lineas.insert(0, "{cortado")
        lineas.append(json.dumps({"evento": "enviada", "id": _pid(999), "ts": _iso(999), "msg_id": "msg_huerf", "reemplaza": None}))
        (self.sup_dir / "producto.jsonl").write_text("\n".join(lineas) + "\n", encoding="utf-8")
        self._write_respuestas(respuestas)
        self._set_orca(messages)

        proc = self._run("--avisar")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("20 contestadas", proc.stdout)
        self.assertIn("No se pudieron leer 2 líneas de producto.jsonl.", proc.stdout)

        err_events = [json.loads(l) for l in proc.stderr.splitlines() if l.strip()]
        warnings = [ev for ev in err_events if ev.get("level") == "WARNING"]
        self.assertEqual(len(warnings), 2, proc.stderr)
        self.assertEqual(warnings[0]["linea"], 1)
        self.assertEqual(warnings[0]["code"], "invalid_json")
        self.assertEqual(warnings[1]["code"], "enviada_sin_declarada")
        self.assertIn("linea", warnings[1])

        sends = [c for c in self._orca_calls() if c[:2] == ["orchestration", "send"]]
        self.assertEqual(len(sends), 2)
        for cmd in sends:
            body = cmd[cmd.index("--body") + 1]
            self.assertIn("No se pudieron leer 2 líneas de producto.jsonl.", body)

        # El archivo no UTF-8 o ilegible sigue siendo error.
        (self.sup_dir / "producto.jsonl").write_bytes(b"\xff\xfe\x00")
        proc_utf8 = self._run()
        self.assertNotEqual(proc_utf8.returncode, 0)
        err_utf8 = json.loads(proc_utf8.stderr.strip())
        self.assertEqual(err_utf8["code"], "invalid_utf8")

    def test_preguntas_en_otro_run_se_cuentan_y_faltantes_advierten(self):
        # 20 contestadas: 3 mandadas y contestadas en un run anterior del supervisor.
        eventos, messages, respuestas = self._escenario(20, preferidas=10, primeras=10, vueltas=2)
        otro_run = "run_sup_anterior"
        for msg in messages:
            if msg.get("id") in ("msg_q_01", "msg_q_02", "msg_q_03"):
                msg["to_handle"] = f"run:{otro_run}"
        # También una respuesta por decisión de pestaña en otro run.
        messages = [m for m in messages if m.get("id") != "msg_r_03"]
        messages.append(_decision_msg("msg_d_03", "msg_q_03", "a)", created_at=_iso(320), to_run=otro_run))
        respuestas = [r for r in respuestas if r["reply_id"] != "msg_r_03"]

        self._write_producto(eventos)
        self._write_respuestas(respuestas)
        self._set_orca(messages)

        proc = self._run("--avisar")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("20 contestadas", proc.stdout)
        sends = [c for c in self._orca_calls() if c[:2] == ["orchestration", "send"]]
        self.assertEqual(len(sends), 2)

        # Si faltan solo algunas enviadas en el buzón, se mide igual y el log lleva WARNING con cuántas.
        messages_sin_dos = [m for m in messages if m.get("id") not in ("msg_q_19", "msg_q_20")]
        self._set_orca(messages_sin_dos)
        proc_falt = self._run()
        self.assertEqual(proc_falt.returncode, 0, proc_falt.stderr)
        self.assertIn("20 contestadas", proc_falt.stdout)
        err_events = [json.loads(l) for l in proc_falt.stderr.splitlines() if l.strip()]
        warnings = [ev for ev in err_events if ev.get("level") == "WARNING"]
        self.assertEqual(len(warnings), 1, proc_falt.stderr)
        self.assertEqual(warnings[0]["code"], "questions_partially_missing")
        self.assertEqual(warnings[0]["faltantes"], 2)

    def test_buzon_con_otros_mensajes_sin_las_preguntas_es_error(self):
        eventos, _, respuestas = self._escenario(20, preferidas=10, primeras=10, vueltas=1)
        self._write_producto(eventos)
        self._write_respuestas(respuestas)
        self._set_orca([_alta_msg("msg_otro", self.repo)])
        proc = self._run("--avisar")
        self.assertNotEqual(proc.returncode, 0)
        err = json.loads(proc.stderr.strip())
        self.assertEqual(err["code"], "questions_missing_from_inbox")

    def test_sin_alta_de_orquestador_avisa_supervisor_y_reintenta_orquestador(self):
        eventos, messages, respuestas = self._escenario(
            20, preferidas=10, primeras=10, vueltas=2, incluir_alta=False,
        )
        self._write_producto(eventos)
        self._write_respuestas(respuestas)
        self._set_orca(messages)

        proc1 = self._run("--avisar")
        self.assertNotEqual(proc1.returncode, 0)
        sends1 = [c for c in self._orca_calls() if c[:2] == ["orchestration", "send"]]
        self.assertEqual(len(sends1), 1)
        self.assertEqual(sends1[0][sends1[0].index("--to") + 1], f"run:{SUP_RUN}")

        # Cuando aparece el alta, solo se manda al orquestador sin repetir al supervisor.
        self.orca_log.unlink()
        self._set_orca([_alta_msg("msg_alta_tardia", self.repo), *messages])
        proc2 = self._run("--avisar")
        self.assertEqual(proc2.returncode, 0, proc2.stderr)
        sends2 = [c for c in self._orca_calls() if c[:2] == ["orchestration", "send"]]
        self.assertEqual(len(sends2), 1)
        self.assertEqual(sends2[0][sends2[0].index("--to") + 1], f"run:{ORQ_RUN}")

    def test_respuesta_repetida_no_es_vuelta_y_definitiva_y_sin_respuestas_jsonl(self):
        opciones = ["a) Opción A — arg A", "b) Opción B — arg B"]
        eventos = [
            {
                "evento": "declarada", "id": _pid(1), "ts": _iso(0),
                "pregunta": "¿P1?", "opciones": opciones, "preferida": "b", "motivo": "m1",
                "contexto": "demo", "tanda": None,
            },
            {"evento": "enviada", "id": _pid(1), "ts": _iso(1), "msg_id": "msg_p1", "reemplaza": None},
            {
                "evento": "declarada", "id": _pid(2), "ts": _iso(100),
                "pregunta": "¿P2?", "opciones": opciones, "preferida": "a", "motivo": "m2",
                "contexto": "demo", "tanda": None,
            },
            {"evento": "enviada", "id": _pid(2), "ts": _iso(101), "msg_id": "msg_p2", "reemplaza": None},
        ]
        messages = [
            _pregunta_msg("msg_p1", "¿P1?", opciones, created_at=_iso(1)),
            _decision_msg("msg_d1a", "msg_p1", "b)", created_at=_iso(10)),
            _decision_msg("msg_d1b", "msg_p1", "b) Opción B — arg B", created_at=_iso(20)),
            _pregunta_msg("msg_p2", "¿P2?", opciones, created_at=_iso(101)),
            _decision_msg("msg_d2a", "msg_p2", "a)", created_at=_iso(110)),
            _decision_msg("msg_d2b", "msg_p2", "definitiva: b)", created_at=_iso(120)),
        ]
        # Sin respuestas.jsonl: solo cuentan las decisiones de la pestaña.
        self._write_producto(eventos)
        self._set_orca(messages)

        proc = self._run()
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("2 contestadas", proc.stdout)
        self.assertIn("Eligió la preferida: 2 de 2", proc.stdout)
        self.assertIn("Eligió la primera: 1 de 2", proc.stdout)
        vueltas_line = next(l for l in proc.stdout.splitlines() if "cambió" in l.lower())
        self.assertIn("1 de 2", vueltas_line)

    def test_respuestas_jsonl_ilegible_es_error(self):
        eventos, messages, _ = self._escenario(1, preferidas=1, primeras=1, vueltas=0)
        self._write_producto(eventos)
        (self.sup_dir / "respuestas.jsonl").mkdir()
        self._set_orca(messages)

        proc = self._run()
        self.assertNotEqual(proc.returncode, 0)
        err = json.loads(proc.stderr.strip())
        self.assertEqual(err["code"], "respuestas_read_failed")

    def test_fallo_repetido_24h_avisa_una_vez_y_se_borra_con_corrida_buena(self):
        eventos, messages, respuestas = self._escenario(20, preferidas=10, primeras=10, vueltas=2)
        self._write_producto(eventos)
        self._write_respuestas(respuestas)
        self._set_orca(messages, inbox_mode="empty")

        proc1 = self._run("--avisar", ahora="2027-01-15T12:00:00Z")
        self.assertNotEqual(proc1.returncode, 0)
        sends = [c for c in self._orca_calls() if c[:2] == ["orchestration", "send"]]
        self.assertEqual(sends, [])
        self.assertTrue((self.sup_dir / "producto-fallo.json").is_file())

        proc2 = self._run("--avisar", ahora="2027-01-16T11:59:59Z")
        self.assertNotEqual(proc2.returncode, 0)
        sends = [c for c in self._orca_calls() if c[:2] == ["orchestration", "send"]]
        self.assertEqual(sends, [])

        self.orca_log.unlink()
        proc3 = self._run("--avisar", ahora="2027-01-16T12:00:00Z")
        self.assertNotEqual(proc3.returncode, 0)
        sends3 = [c for c in self._orca_calls() if c[:2] == ["orchestration", "send"]]
        self.assertEqual(len(sends3), 1, sends3)
        cmd = sends3[0]
        self.assertEqual(cmd[cmd.index("--to") + 1], f"run:{SUP_RUN}")
        self.assertEqual(cmd[cmd.index("--from") + 1], REMITENTE_GUARDIA)
        self.assertTrue(cmd[cmd.index("--subject") + 1].startswith("pregunta: "))
        body = cmd[cmd.index("--body") + 1]
        self.assertIn("opciones: a) Visto", body)
        self.assertIn("empty_inbox", body)
        estado_mod = control._cargar_estado()
        ops, _, _, ctx, summary = estado_mod.question_fields(body)
        self.assertEqual(ops, ["a) Visto"])
        self.assertTrue(ctx)
        self.assertTrue(summary)

        # No repite el aviso hasta que una corrida buena lo borre.
        self.orca_log.unlink()
        proc4 = self._run("--avisar", ahora="2027-01-16T13:00:00Z")
        self.assertNotEqual(proc4.returncode, 0)
        sends4 = [c for c in self._orca_calls() if c[:2] == ["orchestration", "send"]]
        self.assertEqual(sends4, [])

        # Corrida buena: borra el estado de fallo.
        self._set_orca(messages)
        proc_ok = self._run("--avisar", ahora="2027-01-16T14:00:00Z")
        self.assertEqual(proc_ok.returncode, 0, proc_ok.stderr)
        self.assertFalse((self.sup_dir / "producto-fallo.json").exists())

        # Si vuelve a fallar más adelante, el reloj arranca de cero.
        (self.sup_dir / "producto-aviso.json").unlink()
        self.orca_log.unlink()
        self._set_orca(messages, inbox_mode="empty")
        proc5 = self._run("--avisar", ahora="2027-01-17T14:00:00Z")
        self.assertNotEqual(proc5.returncode, 0)
        sends5 = [c for c in self._orca_calls() if c[:2] == ["orchestration", "send"]]
        self.assertEqual(sends5, [])

    def test_fallo_repetido_24h_usa_notify_send_si_orca_falla(self):
        notify_log = self._install_fake_notify()
        eventos, messages, respuestas = self._escenario(20, preferidas=10, primeras=10, vueltas=2)
        self._write_producto(eventos)
        self._write_respuestas(respuestas)
        self._set_orca(messages, inbox_mode="empty", send_fail_all=True)

        self._run("--avisar", ahora="2027-01-15T12:00:00Z")
        self.assertFalse(notify_log.exists())

        proc = self._run("--avisar", ahora="2027-01-16T12:00:00Z")
        self.assertNotEqual(proc.returncode, 0)
        self.assertTrue(notify_log.exists())
        calls = [json.loads(l) for l in notify_log.read_text(encoding="utf-8").splitlines() if l.strip()]
        self.assertEqual(len(calls), 1)
        self.assertEqual(calls[0][:2], ["-u", "critical"])
        self.assertIn("empty_inbox", " ".join(calls[0]))

        # No repite notify-send en la hora siguiente.
        self._run("--avisar", ahora="2027-01-16T13:00:00Z")
        calls2 = [json.loads(l) for l in notify_log.read_text(encoding="utf-8").splitlines() if l.strip()]
        self.assertEqual(len(calls2), 1)

    def test_reintento_relee_run_de_supervisor_y_alta_de_orquestador(self):
        eventos, messages, respuestas = self._escenario(20, preferidas=10, primeras=10, vueltas=2)
        self._write_producto(eventos)
        self._write_respuestas(respuestas)
        self._set_orca(messages, send_fail_all=True)

        proc1 = self._run("--avisar")
        self.assertNotEqual(proc1.returncode, 0)
        aviso1 = json.loads((self.sup_dir / "producto-aviso.json").read_text(encoding="utf-8"))
        medidas1 = {
            k: aviso1[k]
            for k in ("motivo", "contestadas", "enviadas", "preferidas", "primeras", "vueltas", "decision", "razones")
        }

        sup_nuevo = "run_sup_nuevo"
        orq_nuevo = "run_orq_nuevo"
        (self.sup_dir / "run").write_text(f"{sup_nuevo}\n", encoding="utf-8")
        messages2 = [
            *messages,
            _alta_msg("msg_alta_nueva", self.repo, run_id=orq_nuevo, to_run=sup_nuevo, created_at=_iso(5000)),
        ]
        self.orca_log.unlink()
        self._set_orca(messages2)

        proc2 = self._run("--avisar")
        self.assertEqual(proc2.returncode, 0, proc2.stderr)
        sends = [c for c in self._orca_calls() if c[:2] == ["orchestration", "send"]]
        destinos = {c[c.index("--to") + 1] for c in sends}
        self.assertEqual(destinos, {f"run:{sup_nuevo}", f"run:{orq_nuevo}"})

        aviso2 = json.loads((self.sup_dir / "producto-aviso.json").read_text(encoding="utf-8"))
        medidas2 = {
            k: aviso2[k]
            for k in ("motivo", "contestadas", "enviadas", "preferidas", "primeras", "vueltas", "decision", "razones")
        }
        self.assertEqual(medidas2, medidas1)

    def test_reintento_orquestador_relee_alta_sin_reenviar_al_supervisor(self):
        eventos, messages, respuestas = self._escenario(20, preferidas=10, primeras=10, vueltas=2)
        self._write_producto(eventos)
        self._write_respuestas(respuestas)
        self._set_orca(messages, send_fail_targets=[f"run:{ORQ_RUN}"])

        proc1 = self._run("--avisar")
        self.assertNotEqual(proc1.returncode, 0)

        orq_nuevo = "run_orq_reemplazo"
        messages2 = [
            *messages,
            _alta_msg("msg_alta_reemplazo", self.repo, run_id=orq_nuevo, to_run=SUP_RUN, created_at=_iso(5000)),
        ]
        self.orca_log.unlink()
        self._set_orca(messages2)

        proc2 = self._run("--avisar")
        self.assertEqual(proc2.returncode, 0, proc2.stderr)
        sends = [c for c in self._orca_calls() if c[:2] == ["orchestration", "send"]]
        self.assertEqual(len(sends), 1, sends)
        self.assertEqual(sends[0][sends[0].index("--to") + 1], f"run:{orq_nuevo}")

    def test_faltantes_aparecen_en_resultado_y_avisos(self):
        eventos, messages, respuestas = self._escenario(20, preferidas=10, primeras=10, vueltas=2)
        messages_sin_dos = [m for m in messages if m.get("id") not in ("msg_q_19", "msg_q_20")]
        self._write_producto(eventos)
        self._write_respuestas(respuestas)
        self._set_orca(messages_sin_dos)

        proc = self._run("--avisar")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("2 preguntas enviadas", proc.stdout)
        self.assertIn("buzón de Orca", proc.stdout)

        sends = [c for c in self._orca_calls() if c[:2] == ["orchestration", "send"]]
        self.assertEqual(len(sends), 2)
        por_destino = {c[c.index("--to") + 1]: c[c.index("--body") + 1] for c in sends}
        self.assertIn("2 preguntas enviadas", por_destino[f"run:{SUP_RUN}"])
        self.assertIn("2 preguntas enviadas", por_destino[f"run:{ORQ_RUN}"])
        self.assertIn("revisar", por_destino[f"run:{ORQ_RUN}"].lower())
        self.assertIn("muestra puede estar corrida", por_destino[f"run:{ORQ_RUN}"].lower())

    def test_envio_supervisor_falla_o_no_es_json_reintenta_despues(self):
        for nombre, orca_opts in (
            ("fail_sup", {"send_fail_targets": [f"run:{SUP_RUN}"]}),
            ("invalid_json", {"send_invalid_json": True}),
        ):
            with self.subTest(nombre=nombre):
                aviso_path = self.sup_dir / "producto-aviso.json"
                if aviso_path.exists():
                    aviso_path.unlink()
                if self.orca_log.exists():
                    self.orca_log.unlink()
                eventos, messages, respuestas = self._escenario(20, preferidas=10, primeras=10, vueltas=2)
                self._write_producto(eventos)
                self._write_respuestas(respuestas)
                self._set_orca(messages, **orca_opts)

                proc1 = self._run("--avisar")
                self.assertNotEqual(proc1.returncode, 0)
                aviso = json.loads(aviso_path.read_text(encoding="utf-8"))
                self.assertNotEqual(aviso["envios"]["supervisor"]["status"], "accepted")

                self.orca_log.unlink()
                self._set_orca(messages)
                proc2 = self._run("--avisar")
                self.assertEqual(proc2.returncode, 0, proc2.stderr)
                sends2 = [c for c in self._orca_calls() if c[:2] == ["orchestration", "send"]]
                destinos2 = {c[c.index("--to") + 1] for c in sends2}
                self.assertIn(f"run:{SUP_RUN}", destinos2)
                aviso2 = json.loads(aviso_path.read_text(encoding="utf-8"))
                self.assertEqual(aviso2["envios"]["supervisor"]["status"], "accepted")

    def test_reply_sin_registro_en_respuestas_jsonl_no_cuenta(self):
        eventos, messages, _ = self._escenario(1, preferidas=1, primeras=1, vueltas=0)
        self._write_producto(eventos)
        self._write_respuestas([])
        self._set_orca(messages)

        proc = self._run()
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("0 contestadas", proc.stdout)

    def test_producto_aviso_corrupto_es_error_y_no_manda(self):
        eventos, messages, respuestas = self._escenario(20, preferidas=10, primeras=10, vueltas=2)
        self._write_producto(eventos)
        self._write_respuestas(respuestas)
        self._set_orca(messages)
        (self.sup_dir / "producto-aviso.json").write_text("{corrupto", encoding="utf-8")

        proc = self._run("--avisar")
        self.assertNotEqual(proc.returncode, 0)
        err = json.loads(proc.stderr.strip())
        self.assertEqual(err["code"], "invalid_aviso_state")
        sends = [c for c in self._orca_calls() if c[:2] == ["orchestration", "send"]]
        self.assertEqual(sends, [])

    def test_fecha_limite_con_0_enviadas_avisa(self):
        self._write_producto([])
        self._set_orca([_alta_msg("msg_alta_orq", self.repo)])

        proc = self._run("--avisar", ahora="2027-02-15T12:00:00Z")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("0 contestadas de 20", proc.stdout)
        self.assertNotIn("se queda", proc.stdout.lower())
        self.assertNotIn("se saca", proc.stdout.lower())
        sends = [c for c in self._orca_calls() if c[:2] == ["orchestration", "send"]]
        destinos = {c[c.index("--to") + 1] for c in sends}
        self.assertEqual(destinos, {f"run:{SUP_RUN}", f"run:{ORQ_RUN}"})

    def test_preferida_dicha_antes_de_respuesta_cuenta_como_texto_y_vuelta(self):
        opciones = ["a) Opción A — arg A", "b) Opción B — arg B"]
        pref_body = (
            f"opciones: {' · '.join(opciones)} · contexto: demo · "
            "resumen: Prefiero b) porque motivo_privado_pref."
        )
        normal_cita_body = (
            f"opciones: {' · '.join(opciones)} · contexto: demo · "
            "resumen: «prefiero la b»"
        )

        # 1. Caso de la pestaña: Denis preguntó en pestaña (no en buzón), agente repreguntó con --decir-preferida
        # y Denis eligió la preferida (b).
        ev_tab = [
            {
                "evento": "declarada", "id": _pid(1), "ts": _iso(0),
                "pregunta": "¿P1?", "opciones": opciones, "preferida": "b", "motivo": "motivo_privado_pref",
                "contexto": "demo", "tanda": None,
            },
            {"evento": "enviada", "id": _pid(1), "ts": _iso(1), "msg_id": "msg_p1a", "reemplaza": None},
            {"evento": "enviada", "id": _pid(1), "ts": _iso(10), "msg_id": "msg_p1b", "reemplaza": "msg_p1a"},
        ]
        msg_tab = [
            _pregunta_msg("msg_p1a", "¿P1?", opciones, created_at=_iso(1)),
            {
                "id": "msg_p1b", "created_at": _iso(10),
                "subject": "pregunta: ¿P1? · reemplaza a msg_p1a", "body": pref_body,
                "from_handle": "term_orq", "to_handle": f"run:{SUP_RUN}",
            },
            _reply_msg("msg_r1", "msg_p1b", "b)", created_at=_iso(20)),
        ]
        self._write_producto(ev_tab)
        self._write_respuestas([{"reply_id": "msg_r1", "canal": "panel"}])
        self._set_orca(msg_tab)
        proc_tab = self._run()
        self.assertEqual(proc_tab.returncode, 0, proc_tab.stderr)
        self.assertIn("1 contestadas", proc_tab.stdout)
        self.assertIn("Eligió la preferida: 0 de 1", proc_tab.stdout)
        self.assertIn("Eligió la primera: 0 de 1", proc_tab.stdout)
        vueltas_tab = next(l for l in proc_tab.stdout.splitlines() if "cambió" in l.lower())
        self.assertIn("1 de 1", vueltas_tab)
        self.assertNotIn("motivo_privado_pref", proc_tab.stdout + proc_tab.stderr)

        # 2. Mismo caso contestado por canal da exactamente lo mismo.
        msg_canal = [
            *msg_tab,
            _reply_msg("msg_r1_texto", "msg_p1a", "¿vos qué harías?", created_at=_iso(5)),
        ]
        self._write_respuestas([
            {"reply_id": "msg_r1_texto", "canal": "panel"},
            {"reply_id": "msg_r1", "canal": "panel"},
        ])
        self._set_orca(msg_canal)
        proc_canal = self._run()
        self.assertEqual(proc_canal.returncode, 0, proc_canal.stderr)
        self.assertEqual(proc_canal.stdout, proc_tab.stdout)

        # 3. Eligió la preferida antes y después se la dijeron: sigue contando como preferida, y es vuelta.
        msg_despues = [
            _pregunta_msg("msg_p1a", "¿P1?", opciones, created_at=_iso(1)),
            _reply_msg("msg_r1_antes", "msg_p1a", "b)", created_at=_iso(5)),
            {
                "id": "msg_p1b", "created_at": _iso(10),
                "subject": "pregunta: ¿P1? · reemplaza a msg_p1a", "body": pref_body,
                "from_handle": "term_orq", "to_handle": f"run:{SUP_RUN}",
            },
        ]
        self._write_respuestas([{"reply_id": "msg_r1_antes", "canal": "panel"}])
        self._set_orca(msg_despues)
        proc_despues = self._run()
        self.assertEqual(proc_despues.returncode, 0, proc_despues.stderr)
        self.assertIn("1 contestadas", proc_despues.stdout)
        self.assertIn("Eligió la preferida: 1 de 1", proc_despues.stdout)
        self.assertIn("Eligió la primera: 0 de 1", proc_despues.stdout)
        vueltas_despues = next(l for l in proc_despues.stdout.splitlines() if "cambió" in l.lower())
        self.assertIn("1 de 1", vueltas_despues)

        # 4. Con esa repregunta y sin elección posterior: cuenta como contestada (texto libre), 0 pref, 0 prim, 1 vuelta.
        msg_sin_resp = [
            _pregunta_msg("msg_p1a", "¿P1?", opciones, created_at=_iso(1)),
            {
                "id": "msg_p1b", "created_at": _iso(10),
                "subject": "pregunta: ¿P1? · reemplaza a msg_p1a", "body": pref_body,
                "from_handle": "term_orq", "to_handle": f"run:{SUP_RUN}",
            },
        ]
        self._write_respuestas([])
        self._set_orca(msg_sin_resp)
        proc_sin = self._run()
        self.assertEqual(proc_sin.returncode, 0, proc_sin.stderr)
        self.assertIn("1 contestadas", proc_sin.stdout)
        self.assertIn("Eligió la preferida: 0 de 1", proc_sin.stdout)
        self.assertIn("Eligió la primera: 0 de 1", proc_sin.stdout)
        vueltas_sin = next(l for l in proc_sin.stdout.splitlines() if "cambió" in l.lower())
        self.assertIn("1 de 1", vueltas_sin)

        # 5. Reenvío común con resumen: «prefiero la b» no se confunde.
        msg_reenvio = [
            _pregunta_msg("msg_p1a", "¿P1?", opciones, created_at=_iso(1)),
            {
                "id": "msg_p1b", "created_at": _iso(10),
                "subject": "pregunta: ¿P1? · reemplaza a msg_p1a", "body": normal_cita_body,
                "from_handle": "term_orq", "to_handle": f"run:{SUP_RUN}",
            },
            _reply_msg("msg_r1_reenvio", "msg_p1b", "b)", created_at=_iso(20)),
        ]
        self._write_respuestas([{"reply_id": "msg_r1_reenvio", "canal": "panel"}])
        self._set_orca(msg_reenvio)
        proc_reenvio = self._run()
        self.assertEqual(proc_reenvio.returncode, 0, proc_reenvio.stderr)
        self.assertIn("1 contestadas", proc_reenvio.stdout)
        self.assertIn("Eligió la preferida: 1 de 1", proc_reenvio.stdout)
        self.assertIn("Eligió la primera: 0 de 1", proc_reenvio.stdout)
        vueltas_reenvio = next(l for l in proc_reenvio.stdout.splitlines() if "cambió" in l.lower())
        self.assertIn("0 de 1", vueltas_reenvio)

    def test_fallo_24h_solo_orquestador_indica_destinatario_y_codigo(self):
        eventos, messages, respuestas = self._escenario(
            20, preferidas=10, primeras=10, vueltas=2, incluir_alta=False,
        )
        self._write_producto(eventos)
        self._write_respuestas(respuestas)
        self._set_orca(messages)

        proc1 = self._run("--avisar", ahora="2027-01-15T12:00:00Z")
        self.assertNotEqual(proc1.returncode, 0)
        sends1 = [c for c in self._orca_calls() if c[:2] == ["orchestration", "send"]]
        self.assertEqual(len(sends1), 1)
        self.assertEqual(sends1[0][sends1[0].index("--to") + 1], f"run:{SUP_RUN}")

        self.orca_log.unlink()
        proc2 = self._run("--avisar", ahora="2027-01-16T12:00:00Z")
        self.assertNotEqual(proc2.returncode, 0)
        sends2 = [c for c in self._orca_calls() if c[:2] == ["orchestration", "send"]]
        self.assertEqual(len(sends2), 1, sends2)
        body = sends2[0][sends2[0].index("--body") + 1]
        self.assertIn("orquestador", body)
        self.assertIn("missing_orq_run", body)
        self.assertIn("ya te llegó", body)
        self.assertIn("aplique", body)

        # Sigue siendo un solo aviso.
        self.orca_log.unlink()
        proc3 = self._run("--avisar", ahora="2027-01-16T13:00:00Z")
        self.assertNotEqual(proc3.returncode, 0)
        sends3 = [c for c in self._orca_calls() if c[:2] == ["orchestration", "send"]]
        self.assertEqual(sends3, [])


class SystemdUnitsTest(unittest.TestCase):
    def test_unidades_horarias_con_persistent_y_verify(self):
        systemd_dir = BASE / "systemd"
        service = systemd_dir / "preguntas-de-producto.service"
        timer = systemd_dir / "preguntas-de-producto.timer"
        self.assertTrue(service.is_file())
        self.assertTrue(timer.is_file())

        service_txt = service.read_text(encoding="utf-8")
        timer_txt = timer.read_text(encoding="utf-8")
        self.assertIn("Type=oneshot", service_txt)
        self.assertIn("WorkingDirectory=", service_txt)
        self.assertIn("project-supervisor", service_txt)
        self.assertIn("medir.py --avisar", service_txt)
        self.assertIn("OnCalendar=hourly", timer_txt)
        self.assertIn("Persistent=true", timer_txt)
        self.assertIn("WantedBy=timers.target", timer_txt)

        if shutil.which("systemd-analyze"):
            proc = subprocess.run(
                ["systemd-analyze", "--user", "verify", str(service), str(timer)],
                capture_output=True, text=True, timeout=15,
            )
            self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
            self.assertEqual(proc.stderr.strip(), "", proc.stderr)


if __name__ == "__main__":
    unittest.main()
