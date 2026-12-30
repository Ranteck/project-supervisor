"""Adversarial tests for medir.py covering real defects and surviving mutations."""

import importlib.util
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

ESTADO = control._cargar_estado()


def _cargar_medir():
    spec = importlib.util.spec_from_file_location("medir_adv", SCRIPT)
    modulo = importlib.util.module_from_spec(spec)
    sys.modules["medir_adv"] = modulo
    spec.loader.exec_module(modulo)
    return modulo


MEDIR = _cargar_medir()


def _decl(pid: str, pref: str = "a", ts: str = "2027-01-10T10:00:00Z") -> dict:
    return {
        "evento": "declarada",
        "id": pid,
        "ts": ts,
        "pregunta": "¿Cuál?",
        "opciones": ["a) Uno — x", "b) Dos — y"],
        "preferida": pref,
        "motivo": "motivo de ejemplo",
        "contexto": "nota.md",
        "tanda": None,
    }


def _env(pid: str, msg_id: str, ts: str = "2027-01-10T10:00:01Z", reemplaza: str | None = None) -> dict:
    return {"evento": "enviada", "id": pid, "ts": ts, "msg_id": msg_id, "reemplaza": reemplaza}


def _msg(msg_id: str, subject: str, body: str, created_at: str, *, thread_id: str | None = None) -> dict:
    row = {
        "id": msg_id,
        "created_at": created_at,
        "subject": subject,
        "body": body,
        "from_handle": "term_orq",
        "to_handle": "run:run_sup",
        "sequence": 1,
    }
    if thread_id is not None:
        row["thread_id"] = thread_id
    return row


class AdversarioMedirTest(unittest.TestCase):
    def test_reemplaza_otro_id_en_orden(self):
        # Covers the surviving mutation disabling the reemplaza_otro_id check.
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "producto.jsonl"
            rows = [
                _decl("p_000000000001", "a", "2027-01-10T10:00:00Z"),
                _env("p_000000000001", "msg_1", "2027-01-10T10:00:01Z"),
                _decl("p_000000000002", "b", "2027-01-10T10:00:02Z"),
                _env("p_000000000002", "msg_2", "2027-01-10T10:00:03Z", reemplaza="msg_1"),
            ]
            path.write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")
            _, enviadas, salteadas = MEDIR._leer_producto(path)
            self.assertNotIn("p_000000000002", enviadas)
            self.assertIn((4, "reemplaza_otro_id"), salteadas)

    def test_reemplaza_otro_id_desordenado(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "producto.jsonl"
            rows = [
                _decl("p_000000000001", "a", "2027-01-10T10:00:00Z"),
                _decl("p_000000000002", "b", "2027-01-10T10:00:02Z"),
                _env("p_000000000002", "msg_2", "2027-01-10T10:00:03Z", reemplaza="msg_1"),
                _env("p_000000000001", "msg_1", "2027-01-10T10:00:01Z"),
            ]
            path.write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")
            _, enviadas, salteadas = MEDIR._leer_producto(path)
            self.assertNotIn("p_000000000002", enviadas)
            self.assertTrue(any(code == "reemplaza_otro_id" for _, code in salteadas))

    def test_fecha_limite_sin_enviadas_y_buzon_vacio_es_error(self):
        # Covers the surviving mutation disabling the empty_inbox guard.
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            repo = root / "repo"
            repo.mkdir()
            subprocess.run(["git", "init", "-q", str(repo)], check=True)
            sup = repo / ".git/supervisar"
            sup.mkdir()
            (sup / "run").write_text("run_sup\n", encoding="utf-8")
            bin_dir = root / "bin"
            bin_dir.mkdir()
            shutil.copy(REPO / "supervisar/tests/orca/orca", bin_dir / "orca")
            env = dict(
                os.environ,
                PATH=f"{bin_dir}:{os.defpath}",
                FIXTURE_LOG=str(root / "orca.calls"),
                FIXTURE_REPO=str(repo),
                HOME=str(root),
            )
            res = subprocess.run(
                [sys.executable, "-B", str(SCRIPT), "--avisar", "--proyecto", str(repo), "--ahora", "2027-02-15T12:00:00Z"],
                text=True,
                capture_output=True,
                env=env,
                timeout=10,
            )
            self.assertNotEqual(res.returncode, 0)
            self.assertIn("empty_inbox", res.stderr)

    def test_faltantes_parciales_no_emiten_veredicto_con_muestra_corrida(self):
        # If the first 5 of 25 sent questions disappear from the inbox, measuring the
        # remaining 20 silently computes the verdict on the wrong sample.
        declaradas = {}
        enviadas = {}
        mail = []
        canales = {}
        for i in range(25):
            pid = f"p_{i:012x}"
            msg_id = f"msg_{i}"
            declaradas[pid] = MEDIR.Declarada(
                id=pid,
                ts_dt=MEDIR._parse_ts(f"2027-01-10T10:{i:02d}:00Z", campo="ts", operation="test"),
                preferida="a",
                opciones=["a) Uno — x", "b) Dos — y"],
            )
            enviadas[pid] = [
                MEDIR.Enviada(
                    id=pid,
                    ts_dt=MEDIR._parse_ts(f"2027-01-10T10:{i:02d}:01Z", campo="ts", operation="test"),
                    msg_id=msg_id,
                    reemplaza=None,
                )
            ]
            if i >= 5:
                mail.append(_msg(msg_id, f"pregunta: q{i}", "opciones: a) Uno — x · b) Dos — y · contexto: nota.md",
                                 f"2027-01-10T10:{i:02d}:01Z"))
                rid = f"msg_r{i}"
                mail.append(_msg(rid, f"Re: pregunta: q{i}", "a) Uno — x",
                                 f"2027-01-10T11:{i:02d}:00Z", thread_id=msg_id))
                canales[rid] = "panel"
        with self.assertRaises(MEDIR.MedirError):
            MEDIR._evaluar_preguntas(ESTADO, declaradas, enviadas, mail, canales)
