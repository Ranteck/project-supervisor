#!/usr/bin/env python3
"""Mide la prueba de 20 preguntas de producto y avisa al llegar a 20 o al 2027-02-15 (REQ-6, REQ-10).

Uso: python3 intent/preguntas-de-producto/medir.py [--avisar] [--proyecto <carpeta>] [--ahora <ISO>]

Lee `<git-common-dir>/supervisar/producto.jsonl`, `respuestas.jsonl`, `run` y el buzón de Orca.
Agrupa por `id`, toma la primera respuesta de Denis (reply con canal en `respuestas.jsonl` o
`decisión:` de la pestaña), corta en las primeras 20 por hora de respuesta y muestra las tres
medidas con la tabla de decisión del spec.

Los resultados salen por stdout en castellano llano. Los eventos JSON estructurados salen por
stderr y nunca incluyen preferida, motivo, opciones ni texto de las preguntas.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
import fcntl
import json
import logging
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import NamedTemporaryFile
import uuid

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPTS_DIR = REPO_ROOT / "supervisar" / "skills" / "supervisar" / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import control  # noqa: E402

CONTRACT_VERSION = 1
LIMITE_MUESTRA = 20
TOPE_PREFERIDA = 12
TOPE_PRIMERA = 14
TOPE_VUELTAS = 5
FECHA_CORTE = date(2027, 2, 15)
INTENT_PATH = "intent/preguntas-de-producto/intent.md"
# Mismo remitente que `scripts/guardia` para que `estado` y `responder` mantengan abierto el `a) Visto`.
REMITENTE_SIN_PESTANIA = "term_00000000-0000-0000-0000-000000000000"
SEND_TIMEOUT_S = 15
MAX_BYTES_PRODUCTO = 16 * 1024 * 1024
MAX_BYTES_AVISO = 256 * 1024
MAX_BYTES_FALLO = 64 * 1024
MAX_BYTES_RUN = 256
FALLO_AVISO_DELAY = timedelta(hours=24)

_PID_RE = re.compile(r"p_[0-9a-f]{12}")
_MSG_RE = re.compile(r"msg_[\w-]+")
_RUN_RE = re.compile(r"run_[\w-]+")
_ORCA_CODE_RE = re.compile(r"[a-zA-Z0-9_-]{1,64}")
_DEFINITIVA_RE = re.compile(r"definitiva:\s*(.*)", re.IGNORECASE | re.DOTALL)
_ANULADA_RE = re.compile(r"anulada:", re.IGNORECASE)
_LABEL_PREFIX_RE = re.compile(r"^([a-z0-9]+)\)", re.IGNORECASE)

LOGGER = logging.getLogger("supervisar.preguntas_producto")


class MedirError(Exception):
    """Error controlado con operación y código para el evento JSON estructurado."""

    def __init__(self, operation: str, code: str, message: str, **extra):
        super().__init__(message)
        self.operation = operation
        self.code = code
        self.extra = extra


class _MedirParser(argparse.ArgumentParser):
    def error(self, message: str):
        raise MedirError("validar argumentos", "invalid_args", message)


@dataclass(frozen=True)
class Declarada:
    preferida: str
    opciones: list[str]


@dataclass(frozen=True)
class Enviada:
    ts_dt: datetime
    msg_id: str


@dataclass(frozen=True)
class Respuesta:
    order_key: tuple
    ts_dt: datetime
    label: str | None


@dataclass(frozen=True)
class Evaluada:
    id: str
    first_order: tuple
    first_ts: datetime
    preferida: bool
    primera: bool
    vuelta: bool


def _log(level: int, unit_id: str, operation: str, outcome: str, code: str, **extra) -> None:
    payload = {
        "event": "preguntas_de_producto_medir",
        "pid": os.getpid(),
        "level": logging.getLevelName(level),
        "unit_id": unit_id,
        "operation": operation,
        "outcome": outcome,
        "code": code,
        **extra,
    }
    LOGGER.log(level, json.dumps(payload, ensure_ascii=False, separators=(",", ":")))


def _parse_ts(raw: object, *, campo: str, operation: str) -> datetime:
    if not isinstance(raw, str) or not raw.strip():
        raise MedirError(operation, "invalid_timestamp", "marca de tiempo inválida", campo=campo)
    texto = raw.strip()
    iso = texto[:-1] + "+00:00" if texto.endswith("Z") else texto
    try:
        dt = datetime.fromisoformat(iso)
    except ValueError as error:
        raise MedirError(operation, "invalid_timestamp", "marca de tiempo inválida", campo=campo) from error
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def _ahora_dt(raw_ahora: str | None = None) -> datetime:
    if not raw_ahora:
        return datetime.now(timezone.utc)
    texto = raw_ahora.strip()
    try:
        return datetime.fromtimestamp(float(texto), tz=timezone.utc)
    except ValueError:
        return _parse_ts(texto, campo="ahora", operation="validar reloj")


def _iso_utc(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _escribir_atomico(objetivo: Path, data: dict) -> None:
    try:
        objetivo.parent.mkdir(parents=True, exist_ok=True)
        contenido = (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
        tmp = NamedTemporaryFile(mode="wb", dir=objetivo.parent, prefix=f".{objetivo.name}.", delete=False)
        ruta_tmp = Path(tmp.name)
        try:
            with tmp:
                tmp.write(contenido)
                tmp.flush()
                os.fsync(tmp.fileno())
            os.replace(ruta_tmp, objetivo)
        finally:
            ruta_tmp.unlink(missing_ok=True)
    except OSError as error:
        raise MedirError(f"escribir {objetivo.name}", type(error).__name__,
                         f"no se pudo escribir {objetivo.name}") from error


def _con_lock(sup_dir: Path, accion):
    try:
        sup_dir.mkdir(parents=True, exist_ok=True)
        fd = os.open(sup_dir / "producto-aviso.lock", os.O_CREAT | os.O_RDWR, 0o600)
    except OSError as error:
        raise MedirError("abrir producto-aviso.lock", type(error).__name__,
                         "no se pudo abrir el lock del aviso") from error
    with os.fdopen(fd, "r+b") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        return accion()


def _leer_producto(path: Path) -> tuple[dict[str, Declarada], dict[str, list[Enviada]], list[tuple[int, str]]]:
    """Lee y valida `producto.jsonl`, salteando líneas inválidas.

    Devuelve `(declaradas, enviadas_por_id, salteadas)` donde `salteadas` es la lista de `(linea, code)`.
    """
    crudo, err = control._leer_archivo_regular(path, MAX_BYTES_PRODUCTO)
    if err == "missing":
        return {}, {}, []
    if err is not None:
        raise MedirError("leer producto.jsonl", err, "no se pudo leer producto.jsonl")
    try:
        texto = crudo.decode("utf-8")
    except UnicodeDecodeError as error:
        raise MedirError("leer producto.jsonl", "invalid_utf8", "producto.jsonl no es UTF-8 válido") from error

    declaradas: dict[str, Declarada] = {}
    enviadas_por_id: dict[str, list[Enviada]] = {}
    msg_a_id: dict[str, str] = {}
    salteadas: list[tuple[int, str]] = []

    for n, linea in enumerate(texto.splitlines(), 1):
        if not linea.strip():
            continue
        try:
            dato = json.loads(linea)
        except ValueError:
            salteadas.append((n, "invalid_json"))
            continue
        if not isinstance(dato, dict):
            salteadas.append((n, "invalid_record"))
            continue
        evento = dato.get("evento")
        pid = dato.get("id")
        if not isinstance(pid, str) or not _PID_RE.fullmatch(pid):
            salteadas.append((n, "invalid_id"))
            continue
        try:
            ts_dt = _parse_ts(dato.get("ts"), campo="ts", operation="validar producto.jsonl")
        except MedirError as error:
            salteadas.append((n, error.code))
            continue

        if evento == "declarada":
            if pid in declaradas:
                salteadas.append((n, "duplicate_declarada"))
                continue
            opciones = dato.get("opciones")
            if not isinstance(opciones, list) or len(opciones) < 2 or not all(
                isinstance(op, str) and op.strip() for op in opciones
            ):
                salteadas.append((n, "invalid_options"))
                continue
            etiquetas = []
            etiqueta_ok = True
            for op in opciones:
                m = _LABEL_PREFIX_RE.match(op.strip())
                if not m:
                    etiqueta_ok = False
                    break
                etiquetas.append(m.group(1).casefold())
            if not etiqueta_ok:
                salteadas.append((n, "invalid_options"))
                continue
            preferida_raw = dato.get("preferida")
            if not isinstance(preferida_raw, str) or preferida_raw.strip().casefold() not in etiquetas:
                salteadas.append((n, "invalid_preferida"))
                continue
            declaradas[pid] = Declarada(
                preferida=preferida_raw.strip().casefold(),
                opciones=opciones,
            )
        elif evento == "enviada":
            if pid not in declaradas:
                salteadas.append((n, "enviada_sin_declarada"))
                continue
            msg_id = dato.get("msg_id")
            if not isinstance(msg_id, str) or not _MSG_RE.fullmatch(msg_id):
                salteadas.append((n, "invalid_msg_id"))
                continue
            if msg_id in msg_a_id:
                salteadas.append((n, "duplicate_msg_id"))
                continue
            reemplaza = dato.get("reemplaza")
            if reemplaza is not None:
                if not isinstance(reemplaza, str) or not _MSG_RE.fullmatch(reemplaza):
                    salteadas.append((n, "invalid_reemplaza"))
                    continue
                if msg_a_id.get(reemplaza) not in (None, pid):
                    salteadas.append((n, "reemplaza_otro_id"))
                    continue
            msg_a_id[msg_id] = pid
            enviadas_por_id.setdefault(pid, []).append(
                Enviada(ts_dt=ts_dt, msg_id=msg_id)
            )
        else:
            salteadas.append((n, "invalid_event"))

    for lista in enviadas_por_id.values():
        lista.sort(key=lambda env: (env.ts_dt, env.msg_id))
    return declaradas, enviadas_por_id, salteadas


def _avisar_lineas_salteadas(unit_id: str, salteadas: list[tuple[int, str]]) -> None:
    for linea, code in salteadas:
        _log(logging.WARNING, unit_id, "leer producto.jsonl", "warning", code, linea=linea)


def _leer_supervisor_run(sup_dir: Path) -> str:
    crudo, err = control._leer_archivo_regular(sup_dir / "run", MAX_BYTES_RUN)
    if err is not None:
        raise MedirError("leer supervisar/run", err, "no se pudo leer supervisar/run")
    try:
        run_id = crudo.decode("utf-8").strip()
    except UnicodeDecodeError as error:
        raise MedirError("leer supervisar/run", "invalid_run", "supervisar/run no es UTF-8 válido") from error
    if not _RUN_RE.fullmatch(run_id):
        raise MedirError("leer supervisar/run", "invalid_run", "supervisar/run no tiene un id válido")
    return run_id


def _leer_aviso_state(aviso_path: Path) -> dict | None:
    crudo, err = control._leer_archivo_regular(aviso_path, MAX_BYTES_AVISO)
    if err == "missing":
        return None
    if err is not None:
        raise MedirError("leer producto-aviso.json", err, "no se pudo leer producto-aviso.json")
    try:
        dato = json.loads(crudo.decode("utf-8"))
    except (UnicodeDecodeError, ValueError) as error:
        raise MedirError("leer producto-aviso.json", "invalid_aviso_state",
                         "producto-aviso.json contiene JSON inválido") from error
    if (
        not isinstance(dato, dict)
        or dato.get("version") != CONTRACT_VERSION
        or dato.get("motivo") not in ("20_contestadas", "fecha_limite")
        or not isinstance(dato.get("envios"), dict)
        or not all(isinstance(dato.get(k), int) and not isinstance(dato.get(k), bool)
                   for k in ("contestadas", "enviadas", "preferidas", "primeras", "vueltas"))
        or (
            "lineas_omitidas" in dato
            and (not isinstance(dato["lineas_omitidas"], int) or isinstance(dato["lineas_omitidas"], bool)
                 or dato["lineas_omitidas"] < 0)
        )
        or (
            "faltantes" in dato
            and (not isinstance(dato["faltantes"], int) or isinstance(dato["faltantes"], bool)
                 or dato["faltantes"] < 0)
        )
    ):
        raise MedirError("leer producto-aviso.json", "invalid_aviso_state",
                         "formato o versión inválida en producto-aviso.json")
    return dato


def _aviso_completo(estado_aviso: dict | None) -> bool:
    if not estado_aviso:
        return False
    envios = estado_aviso["envios"]
    return all(
        isinstance(envios.get(destino), dict) and envios[destino].get("status") == "accepted"
        for destino in ("supervisor", "orquestador")
    )


def _leer_buzon(estado_mod) -> list[dict]:
    try:
        mail = estado_mod.inbox()
    except estado_mod.ReadError as error:
        raise MedirError("leer buzón de Orca", error.code,
                         "no se pudo leer el buzón de Orca", request_id=error.request_id) from error
    except (OSError, subprocess.SubprocessError, ValueError, KeyError, TypeError) as error:
        raise MedirError("leer buzón de Orca", type(error).__name__,
                         "no se pudo leer el buzón de Orca") from error
    if not mail:
        raise MedirError("leer buzón de Orca", "empty_inbox",
                         "el buzón de Orca está vacío; no se puede medir")
    return mail


def _buscar_orquestador_run(estado_mod, sup_messages: list[dict], common_dir: Path) -> str | None:
    registrations, _, _, _, _, _, _, latest_intent = estado_mod.identify(sup_messages)
    alta = latest_intent.get(INTENT_PATH)
    if alta is None:
        return None
    run_id = estado_mod.fields(alta["body"]).get("run", "")
    if not _RUN_RE.fullmatch(run_id):
        return None
    reg = registrations.get(run_id)
    if reg is not None:
        reg_path = reg[1]
        if reg_path.is_dir():
            try:
                if control._git_common_dir(reg_path).resolve() != common_dir.resolve():
                    return None
            except control.ControlError:
                return None
    return run_id


def _extraer_texto_respuesta(body: str) -> str:
    texto = body.strip()
    if not texto:
        return ""
    match = _DEFINITIVA_RE.match(texto)
    if match:
        return match.group(1).strip()
    return texto


def _evaluar_preguntas(
    estado_mod,
    declaradas: dict[str, Declarada],
    enviadas_por_id: dict[str, list[Enviada]],
    mail: list[dict],
    reg_canales: dict[str, str | None],
) -> tuple[list[Evaluada], int]:
    """Devuelve `(evaluadas ordenadas por primera respuesta, enviadas ausentes en buzón)`."""
    if not enviadas_por_id:
        return [], 0

    preguntas_por_id = {
        m["id"]: m for m in mail if m["subject"].startswith("pregunta: ")
    }
    decisiones_by_target: dict[str, list[dict]] = {}
    for m in mail:
        if m["subject"].startswith("decisión: "):
            target = m["subject"].removeprefix("decisión: ")
            body = m["body"].strip()
            if not body or body == "ya resuelta (panel)" or _ANULADA_RE.match(body):
                continue
            decisiones_by_target.setdefault(target, []).append(m)

    replies_by_thread: dict[str, list[dict]] = {}
    for m in mail:
        thread = m.get("thread_id")
        if isinstance(thread, str) and m["subject"].startswith("Re:"):
            if reg_canales.get(m["id"]) in control.CANALES_DENIS:
                replies_by_thread.setdefault(thread, []).append(m)

    encontradas = 0
    faltantes = 0
    evaluadas: list[Evaluada] = []

    for pid, enviadas in enviadas_por_id.items():
        decl = declaradas[pid]
        options = decl.opciones
        first_option_label = options[0].partition(")")[0].strip().casefold()
        respuestas: list[Respuesta] = []

        for env in enviadas:
            msg_pregunta = preguntas_por_id.get(env.msg_id)
            if msg_pregunta is not None:
                encontradas += 1
                _, _, _, _, resumen = estado_mod.question_fields(msg_pregunta["body"])
                if isinstance(resumen, str) and resumen.startswith(f"Prefiero {decl.preferida}) porque "):
                    respuestas.append(Respuesta(
                        order_key=estado_mod.order(msg_pregunta),
                        ts_dt=_parse_ts(msg_pregunta["created_at"], campo="created_at", operation="leer buzón de Orca"),
                        label=None,
                    ))
            else:
                faltantes += 1

            for msg in decisiones_by_target.get(env.msg_id, ()):
                texto = _extraer_texto_respuesta(msg["body"])
                if not texto:
                    continue
                label = estado_mod.answer_label(texto, options)
                respuestas.append(Respuesta(
                    order_key=estado_mod.order(msg),
                    ts_dt=_parse_ts(msg["created_at"], campo="created_at", operation="leer buzón de Orca"),
                    label=label.casefold() if isinstance(label, str) else None,
                ))

            for msg in replies_by_thread.get(env.msg_id, ()):
                texto = _extraer_texto_respuesta(msg["body"])
                if not texto:
                    continue
                label = estado_mod.answer_label(texto, options)
                respuestas.append(Respuesta(
                    order_key=estado_mod.order(msg),
                    ts_dt=_parse_ts(msg["created_at"], campo="created_at", operation="leer buzón de Orca"),
                    label=label.casefold() if isinstance(label, str) else None,
                ))

        if not respuestas:
            continue

        respuestas.sort(key=lambda r: (r.ts_dt, r.order_key))
        primera_resp = respuestas[0]
        eligio_pref = primera_resp.label is not None and primera_resp.label == decl.preferida
        eligio_prim = primera_resp.label is not None and primera_resp.label == first_option_label
        con_texto = any(r.label is None for r in respuestas)
        cambio = len({r.label for r in respuestas if r.label is not None}) > 1
        repregunto = any(env.ts_dt > primera_resp.ts_dt for env in enviadas)
        vuelta = con_texto or cambio or repregunto

        evaluadas.append(Evaluada(
            id=pid,
            first_order=primera_resp.order_key,
            first_ts=primera_resp.ts_dt,
            preferida=eligio_pref,
            primera=eligio_prim,
            vuelta=vuelta,
        ))

    if enviadas_por_id and encontradas == 0:
        raise MedirError(
            "cruzar producto.jsonl con buzón",
            "questions_missing_from_inbox",
            "ninguna de las preguntas enviadas aparece en el buzón de Orca",
        )

    evaluadas.sort(key=lambda ev: (ev.first_ts, ev.first_order, ev.id))
    return evaluadas, faltantes


def _nota_lineas_omitidas(cantidad: int) -> str:
    if cantidad <= 0:
        return ""
    if cantidad == 1:
        return "No se pudo leer 1 línea de producto.jsonl."
    return f"No se pudieron leer {cantidad} líneas de producto.jsonl."


def _nota_faltantes(cantidad: int) -> str:
    if cantidad <= 0:
        return ""
    if cantidad == 1:
        return "No aparece 1 pregunta enviada en el buzón de Orca."
    return f"No aparecen {cantidad} preguntas enviadas en el buzón de Orca."


def _resumen_medidas(
    evaluadas: list[Evaluada],
    total_enviadas: int,
    *,
    fecha_limite: bool,
    lineas_omitidas: int = 0,
    faltantes: int = 0,
) -> dict:
    muestra = evaluadas[:LIMITE_MUESTRA]
    n = len(muestra)
    pref = sum(1 for e in muestra if e.preferida)
    prim = sum(1 for e in muestra if e.primera)
    vueltas = sum(1 for e in muestra if e.vuelta)
    razones: list[str] = []
    if n >= LIMITE_MUESTRA:
        if pref > TOPE_PREFERIDA:
            razones.append("no bajó lo suficiente")
        if prim > TOPE_PRIMERA:
            razones.append("elige por el lugar: la preferida bajó solo por el sorteo")
        if vueltas > TOPE_VUELTAS:
            razones.append("le lleva más vueltas")
        decision = "se saca" if razones else "se queda"
        motivo = "20_contestadas"
    else:
        decision = "sin_tabla"
        motivo = "fecha_limite" if fecha_limite else "en_curso"
    resumen = {
        "motivo": motivo,
        "contestadas": n,
        "enviadas": total_enviadas,
        "preferidas": pref,
        "primeras": prim,
        "vueltas": vueltas,
        "decision": decision,
        "razones": razones,
    }
    if lineas_omitidas > 0:
        resumen["lineas_omitidas"] = lineas_omitidas
    if faltantes > 0:
        resumen["faltantes"] = faltantes
    return resumen


def _texto_resultado(resumen: dict) -> str:
    n = resumen["contestadas"]
    pref = resumen["preferidas"]
    prim = resumen["primeras"]
    vueltas = resumen["vueltas"]
    decision = resumen["decision"]
    razones = resumen["razones"]
    nota_omitidas = _nota_lineas_omitidas(resumen.get("lineas_omitidas", 0))
    nota_faltantes = _nota_faltantes(resumen.get("faltantes", 0))

    if decision in ("se queda", "se saca"):
        lineas = [
            f"Resultado de la prueba de preguntas de producto ({n} contestadas):",
            f"- Eligió la preferida: {pref} de {n} (para quedarse: {TOPE_PREFERIDA} o menos"
            + (" — no bajó lo suficiente)" if pref > TOPE_PREFERIDA else ")"),
            f"- Eligió la primera: {prim} de {n} (para quedarse: {TOPE_PRIMERA} o menos"
            + (" — elige por el lugar: la preferida bajó solo por el sorteo)" if prim > TOPE_PRIMERA else ")"),
            f"- Contestó con texto, repreguntó o cambió la respuesta: {vueltas} de {n} (para quedarse: {TOPE_VUELTAS} o menos"
            + (" — le lleva más vueltas)" if vueltas > TOPE_VUELTAS else ")"),
        ]
        if decision == "se queda":
            lineas.append("Decisión: se queda (se cumplieron las tres).")
        else:
            lineas.append(f"Decisión: se saca ({'; '.join(razones)}).")
    elif resumen["motivo"] == "fecha_limite":
        lineas = [
            f"Resultado de la prueba de preguntas de producto ({n} contestadas de {LIMITE_MUESTRA} al {FECHA_CORTE.isoformat()}):",
            f"- Eligió la preferida: {pref} de {n}",
            f"- Eligió la primera: {prim} de {n}",
            f"- Contestó con texto, repreguntó o cambió la respuesta: {vueltas} de {n}",
            f"Decisión: no se aplica la tabla porque no llegó a {LIMITE_MUESTRA} al {FECHA_CORTE.isoformat()}; decidís vos con lo que haya.",
        ]
    else:
        lineas = [
            f"Prueba de preguntas de producto en curso ({n} contestadas de {LIMITE_MUESTRA}, {resumen['enviadas']} enviadas):",
            f"- Eligió la preferida: {pref} de {n}",
            f"- Eligió la primera: {prim} de {n}",
            f"- Contestó con texto, repreguntó o cambió la respuesta: {vueltas} de {n}",
        ]
    if nota_omitidas:
        lineas.append(nota_omitidas)
    if nota_faltantes:
        lineas.append(nota_faltantes)
    return "\n".join(lineas)


def _mensajes_aviso(resumen: dict) -> tuple[str, str, str, str]:
    """Devuelve `(sup_subject, sup_body, orq_subject, orq_body)` en una línea sin ` · ` adentro."""
    n = resumen["contestadas"]
    pref = resumen["preferidas"]
    prim = resumen["primeras"]
    vueltas = resumen["vueltas"]
    decision = resumen["decision"]
    razones = resumen["razones"]
    nota_omitidas = _nota_lineas_omitidas(resumen.get("lineas_omitidas", 0))
    nota_faltantes = _nota_faltantes(resumen.get("faltantes", 0))

    if decision == "se queda":
        etiqueta = "se queda"
        detalle_sup = "se queda (se cumplieron las tres)"
        detalle_orq = detalle_sup
        accion = "aplicar el resultado: se queda la regla y anotarlo en avance.md"
    elif decision == "se saca":
        etiqueta = "se saca"
        detalle_sup = f"se saca ({'; '.join(razones)})"
        detalle_orq = detalle_sup
        accion = "aplicar el resultado: sacar la regla y el programa según el spec y anotarlo en avance.md"
    else:
        etiqueta = f"sin llegar a {LIMITE_MUESTRA} al {FECHA_CORTE.isoformat()}"
        detalle_sup = f"no se aplica la tabla porque no llegó a {LIMITE_MUESTRA} al {FECHA_CORTE.isoformat()}; decidís vos con lo que haya"
        detalle_orq = f"no se aplica la tabla porque no llegó a {LIMITE_MUESTRA} al {FECHA_CORTE.isoformat()}; decide Denis con lo que haya"
        accion = "consultarle a Denis con lo que haya, sin aplicar la tabla, y anotarlo en avance.md"

    medidas_txt = (
        f"preferida {pref} de {n}, primera {prim} de {n}, "
        f"texto o repregunta o cambio {vueltas} de {n}"
    )
    notas_sup = " ".join(nota for nota in (nota_omitidas, nota_faltantes) if nota)
    extra_sup = f" {notas_sup}" if notas_sup else ""
    sup_subject = f"pregunta: resultado de preguntas de producto ({etiqueta})"
    sup_body = (
        f"opciones: a) Visto · "
        f"contexto: Prueba de preguntas de producto ({medidas_txt}). Decisión: {detalle_sup}.{extra_sup} · "
        f"resumen: {medidas_txt}. Resultado: {detalle_sup}.{extra_sup} Elegir a) Visto lo cierra."
    )
    avisos_orq: list[str] = []
    if nota_omitidas:
        avisos_orq.append(nota_omitidas)
    if nota_faltantes:
        avisos_orq.append(
            f"{nota_faltantes} Revisarlas antes de aplicar la tabla porque la muestra puede estar corrida."
        )
    orq_subject = f"aviso: resultado de preguntas de producto ({etiqueta})"
    orq_body = (
        f"resultado: {detalle_orq}; medidas: {medidas_txt}; siguiente paso: {accion}."
        + (f" aviso: {' '.join(avisos_orq)}" if avisos_orq else "")
    )
    return sup_subject, sup_body, orq_subject, orq_body


def _enviar_orca(run_id: str, asunto: str, cuerpo: str) -> str | None:
    """Devuelve `None` si Orca aceptó el mensaje; si no, el código de error."""
    cmd = [
        "orca", "orchestration", "send",
        "--to", f"run:{run_id}",
        "--from", REMITENTE_SIN_PESTANIA,
        "--subject", asunto,
        "--body", cuerpo,
        "--json",
    ]
    try:
        proc = subprocess.run(cmd, stdin=subprocess.DEVNULL, capture_output=True, timeout=SEND_TIMEOUT_S)
    except (OSError, subprocess.SubprocessError) as error:
        return type(error).__name__
    try:
        payload = json.loads(proc.stdout.decode("utf-8"))
    except ValueError:
        return "invalid_json"
    if not isinstance(payload, dict):
        return "invalid_json"
    if proc.returncode == 0 and payload.get("ok") is True:
        return None
    err = payload.get("error")
    code = err.get("code") if isinstance(err, dict) else None
    return code if isinstance(code, str) and _ORCA_CODE_RE.fullmatch(code) else "orca_failed"


def _enviar_notify_send(title: str, body: str) -> bool:
    try:
        proc = subprocess.run(
            ["notify-send", "-u", "critical", title, body],
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            timeout=10,
        )
        return proc.returncode == 0
    except (OSError, subprocess.SubprocessError):
        return False


def _una_linea(texto: str) -> str:
    return " ".join(texto.replace(" · ", ", ").split())


def _leer_fallo_state(fallo_path: Path) -> dict | None:
    """Ausente o ilegible da `None`: el plazo de 24 horas arranca de nuevo y el aviso igual sale."""
    crudo, err = control._leer_archivo_regular(fallo_path, MAX_BYTES_FALLO)
    if err is not None:
        return None
    try:
        dato = json.loads(crudo.decode("utf-8"))
    except (UnicodeDecodeError, ValueError):
        return None
    if not isinstance(dato, dict) or dato.get("version") != CONTRACT_VERSION:
        return None
    try:
        _parse_ts(dato.get("desde"), campo="desde", operation="leer producto-fallo.json")
    except MedirError:
        return None
    return dato


def _limpiar_fallo_avisar(sup_dir: Path) -> dict:
    """Devuelve los campos para el evento: no poder borrarlo no anula una corrida buena."""
    fallo_path = sup_dir / "producto-fallo.json"
    if not fallo_path.exists():
        return {}
    try:
        _con_lock(sup_dir, lambda: fallo_path.unlink(missing_ok=True))
    except (MedirError, OSError) as error:
        return {"fallo_borrar_error": getattr(error, "code", type(error).__name__)}
    return {}


def _registrar_fallo_avisar(
    sup_dir: Path,
    now_dt: datetime,
    operation: str,
    code: str,
    message: str,
) -> dict:
    fallo_path = sup_dir / "producto-fallo.json"
    now_iso = _iso_utc(now_dt)

    def _actualizar() -> dict:
        previo = _leer_fallo_state(fallo_path)
        if previo is None:
            desde_dt = now_dt
            intentos = 1
            avisado = False
            avisado_at = None
            canal = None
        else:
            desde_dt = _parse_ts(previo["desde"], campo="desde", operation="leer producto-fallo.json")
            intentos_prev = previo.get("intentos")
            intentos = (intentos_prev if isinstance(intentos_prev, int) and not isinstance(intentos_prev, bool) else 0) + 1
            avisado = bool(previo.get("avisado"))
            avisado_at = previo.get("avisado_at")
            canal = previo.get("canal")

        op_limpio = _una_linea(operation)
        code_limpio = _una_linea(code)
        msg_limpio = _una_linea(message)
        estado = {
            "version": CONTRACT_VERSION,
            "desde": _iso_utc(desde_dt),
            "ultimo": now_iso,
            "intentos": intentos,
            "operation": op_limpio,
            "code": code_limpio,
            "mensaje": msg_limpio,
            "avisado": avisado,
            "avisado_at": avisado_at,
            "canal": canal,
        }
        extra: dict = {}
        if not avisado and (now_dt - desde_dt) >= FALLO_AVISO_DELAY:
            horas = int((now_dt - desde_dt).total_seconds() // 3600)
            detalle = (
                f"La medición de preguntas de producto lleva {horas} h fallando "
                f"en {op_limpio}: {msg_limpio} (código: {code_limpio})."
            )
            subject = f"pregunta: falló la medición de preguntas de producto ({code_limpio})"
            body = (
                f"opciones: a) Visto · "
                f"contexto: {detalle} · "
                f"resumen: {detalle} Elegir a) Visto lo cierra."
            )
            enviado_por: str | None = None
            try:
                sup_run = _leer_supervisor_run(sup_dir)
            except MedirError:
                sup_run = None
            if sup_run is not None and _enviar_orca(sup_run, subject, body) is None:
                enviado_por = "orca"
            elif _enviar_notify_send("Medición de preguntas de producto fallando", detalle):
                enviado_por = "notify-send"

            if enviado_por is not None:
                estado["avisado"] = True
                estado["avisado_at"] = now_iso
                estado["canal"] = enviado_por
                extra["fallo_aviso"] = enviado_por
            else:
                extra["fallo_aviso"] = "failed"

        _escribir_atomico(fallo_path, estado)
        return extra

    try:
        return _con_lock(sup_dir, _actualizar)
    except MedirError as error:
        return {"fallo_aviso_error": error.code}


def _detalle_fallo_envio(sup_status: str, orq_status: str) -> str:
    sup_ok = sup_status == "accepted"
    orq_ok = orq_status == "accepted"
    if sup_ok and not orq_ok:
        return (
            f"falló el envío al orquestador ({orq_status}); "
            "el resultado ya te llegó y falta que alguien lo aplique"
        )
    if not sup_ok and orq_ok:
        return f"falló el envío al supervisor ({sup_status}); el orquestador ya lo recibió"
    return f"falló el envío al supervisor ({sup_status}) y al orquestador ({orq_status})"


def _ejecutar_avisar(
    sup_dir: Path,
    common_dir: Path,
    estado_mod,
    now_dt: datetime,
    unit_id: str,
) -> int:
    aviso_path = sup_dir / "producto-aviso.json"
    now_date = now_dt.astimezone().date()
    fecha_limite = now_date >= FECHA_CORTE

    def _pasada() -> tuple[int, str, str, dict]:
        estado_aviso = _leer_aviso_state(aviso_path)
        if _aviso_completo(estado_aviso):
            return 0, "info", "already_sent", {
                "msg": "El resultado de preguntas de producto ya fue enviado.",
                "extra": {"contestadas": estado_aviso["contestadas"], "decision": estado_aviso["decision"]},
            }

        sup_run: str | None = None
        orq_run: str | None = None

        if estado_aviso is None:
            declaradas, enviadas_por_id, salteadas = _leer_producto(sup_dir / "producto.jsonl")
            _avisar_lineas_salteadas(unit_id, salteadas)
            total_enviadas = len(enviadas_por_id)
            if total_enviadas < LIMITE_MUESTRA and not fecha_limite:
                return 0, "info", "waiting_sent", {
                    "msg": (
                        f"Todavía no corresponde avisar: {total_enviadas} enviadas de {LIMITE_MUESTRA} "
                        f"(límite {FECHA_CORTE.isoformat()})."
                    ),
                    "extra": {"enviadas": total_enviadas},
                }

            sup_run = _leer_supervisor_run(sup_dir)
            reg_canales, reg_ok = control._leer_registro_canales(sup_dir / "respuestas.jsonl")
            if not reg_ok:
                raise MedirError("leer respuestas.jsonl", "respuestas_read_failed",
                                 "no se pudo leer respuestas.jsonl")
            mail = _leer_buzon(estado_mod)
            evaluadas, faltantes = _evaluar_preguntas(estado_mod, declaradas, enviadas_por_id, mail, reg_canales)
            if faltantes > 0:
                _log(logging.WARNING, unit_id, "cruzar producto.jsonl con buzón", "warning",
                     "questions_partially_missing", faltantes=faltantes)
            if len(evaluadas) < LIMITE_MUESTRA and not fecha_limite:
                return 0, "info", "waiting_answers", {
                    "msg": (
                        f"Todavía no corresponde avisar: {len(evaluadas)} contestadas de {LIMITE_MUESTRA} "
                        f"({total_enviadas} enviadas)."
                    ),
                    "extra": {"enviadas": total_enviadas, "contestadas": len(evaluadas)},
                }

            sup_messages = [m for m in mail if m["to_handle"] == f"run:{sup_run}"]
            orq_run = _buscar_orquestador_run(estado_mod, sup_messages, common_dir)
            resumen = _resumen_medidas(
                evaluadas,
                total_enviadas,
                fecha_limite=fecha_limite,
                lineas_omitidas=len(salteadas),
                faltantes=faltantes,
            )
            estado_aviso = {
                "version": CONTRACT_VERSION,
                "fecha": _iso_utc(now_dt),
                **resumen,
                "envios": {
                    "supervisor": {"run": sup_run, "status": "pending", "at": None},
                    "orquestador": {"run": orq_run, "status": "pending", "at": None},
                },
            }
            _escribir_atomico(aviso_path, estado_aviso)
        else:
            envios = estado_aviso["envios"]
            sup_entry = envios.get("supervisor") or {}
            orq_entry = envios.get("orquestador") or {}
            sup_accepted = sup_entry.get("status") == "accepted"
            orq_accepted = orq_entry.get("status") == "accepted"

            if not sup_accepted:
                sup_run = _leer_supervisor_run(sup_dir)
            else:
                sup_run = sup_entry.get("run")

            if not orq_accepted:
                mail = _leer_buzon(estado_mod)
                sup_run_para_alta = sup_run
                if sup_accepted:
                    try:
                        sup_run_para_alta = _leer_supervisor_run(sup_dir)
                    except MedirError:
                        sup_run_para_alta = sup_entry.get("run")
                sup_messages = [m for m in mail if m["to_handle"] == f"run:{sup_run_para_alta}"]
                orq_run = _buscar_orquestador_run(estado_mod, sup_messages, common_dir)
            else:
                orq_run = orq_entry.get("run")

        sup_subject, sup_body, orq_subject, orq_body = _mensajes_aviso(estado_aviso)
        envios = estado_aviso["envios"]
        now_iso = _iso_utc(now_dt)

        if envios.get("supervisor", {}).get("status") != "accepted":
            error = _enviar_orca(sup_run, sup_subject, sup_body)
            envios["supervisor"] = {
                "run": sup_run,
                "status": "accepted" if error is None else error,
                "at": now_iso,
            }
            _escribir_atomico(aviso_path, estado_aviso)

        if envios.get("orquestador", {}).get("status") != "accepted":
            if not orq_run:
                envios["orquestador"] = {
                    "run": None,
                    "status": "missing_orq_run",
                    "at": now_iso,
                }
            else:
                error = _enviar_orca(orq_run, orq_subject, orq_body)
                envios["orquestador"] = {
                    "run": orq_run,
                    "status": "accepted" if error is None else error,
                    "at": now_iso,
                }
            _escribir_atomico(aviso_path, estado_aviso)

        ok = _aviso_completo(estado_aviso)
        extra = {
            "contestadas": estado_aviso["contestadas"],
            "enviadas": estado_aviso["enviadas"],
            "decision": estado_aviso["decision"],
            "supervisor_status": envios["supervisor"]["status"],
            "orquestador_status": envios["orquestador"]["status"],
        }
        if ok:
            return 0, "info", "sent", {"msg": _texto_resultado(estado_aviso), "extra": extra}
        return 1, "error", "send_failed", {
            "msg": _texto_resultado(estado_aviso),
            "extra": extra,
        }

    rc, level_name, code, info = _con_lock(sup_dir, _pasada)
    if rc == 0:
        info["extra"].update(_limpiar_fallo_avisar(sup_dir))
    else:
        fallo_extra = _registrar_fallo_avisar(
            sup_dir, now_dt, "avisar", code,
            _detalle_fallo_envio(info["extra"]["supervisor_status"], info["extra"]["orquestador_status"]),
        )
        info["extra"].update(fallo_extra)
    level = logging.ERROR if level_name == "error" else logging.INFO
    outcome = "error" if rc != 0 else "success"
    _log(level, unit_id, "avisar", outcome, code, **info["extra"])
    print(info["msg"])
    return rc


def _parser() -> _MedirParser:
    parser = _MedirParser(description="Mide la prueba de 20 preguntas de producto (REQ-6, REQ-10).")
    parser.add_argument("--avisar", action="store_true",
                        help="avisa al supervisor y al orquestador al llegar a 20 contestadas o al 2027-02-15")
    parser.add_argument("--proyecto", default=".",
                        help="carpeta del repositorio git (por defecto, la actual)")
    parser.add_argument("--ahora", default=None,
                        help="reloj fijo ISO-8601 o epoch para pruebas")
    return parser


def main(argv: list[str] | None = None) -> int:
    logging.basicConfig(format="%(message)s", level=logging.INFO)
    unit_id = uuid.uuid4().hex
    sup_dir: Path | None = None
    now_dt: datetime | None = None
    avisar = False
    try:
        args = _parser().parse_args(argv)
        avisar = args.avisar
        now_dt = _ahora_dt(args.ahora)
        try:
            sup_dir = control.carpeta(args.proyecto)
        except control.ControlError as error:
            raise MedirError(error.operation, error.code, str(error)) from error
        common_dir = sup_dir.parent.resolve()
        estado_mod = control._cargar_estado()

        if args.avisar:
            return _ejecutar_avisar(sup_dir, common_dir, estado_mod, now_dt, unit_id)

        declaradas, enviadas_por_id, salteadas = _leer_producto(sup_dir / "producto.jsonl")
        _avisar_lineas_salteadas(unit_id, salteadas)
        if not enviadas_por_id:
            fecha_limite = now_dt.astimezone().date() >= FECHA_CORTE
            resumen = _resumen_medidas([], 0, fecha_limite=fecha_limite, lineas_omitidas=len(salteadas))
            print(_texto_resultado(resumen))
            _log(logging.INFO, unit_id, "medir", "success", "ok", enviadas=0, contestadas=0)
            return 0

        reg_canales, reg_ok = control._leer_registro_canales(sup_dir / "respuestas.jsonl")
        if not reg_ok:
            raise MedirError("leer respuestas.jsonl", "respuestas_read_failed",
                             "no se pudo leer respuestas.jsonl")
        mail = _leer_buzon(estado_mod)
        evaluadas, faltantes = _evaluar_preguntas(estado_mod, declaradas, enviadas_por_id, mail, reg_canales)
        if faltantes > 0:
            _log(logging.WARNING, unit_id, "cruzar producto.jsonl con buzón", "warning",
                 "questions_partially_missing", faltantes=faltantes)
        fecha_limite = now_dt.astimezone().date() >= FECHA_CORTE
        resumen = _resumen_medidas(
            evaluadas,
            len(enviadas_por_id),
            fecha_limite=fecha_limite,
            lineas_omitidas=len(salteadas),
            faltantes=faltantes,
        )
        print(_texto_resultado(resumen))
        _log(
            logging.INFO, unit_id, "medir", "success", "ok",
            enviadas=resumen["enviadas"],
            contestadas=resumen["contestadas"],
            decision=resumen["decision"],
        )
        return 0
    except MedirError as error:
        extra = dict(error.extra)
        if avisar and sup_dir is not None and now_dt is not None:
            fallo_extra = _registrar_fallo_avisar(sup_dir, now_dt, error.operation, error.code, str(error))
            extra.update(fallo_extra)
        _log(logging.ERROR, unit_id, error.operation, "error", error.code, detail=str(error), **extra)
        return 1


if __name__ == "__main__":
    sys.exit(main())
