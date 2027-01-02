#!/usr/bin/env python3
"""Mide los resultados de reparto-por-margen en un período UTC (solo lectura, stdlib)."""

import argparse
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
import json
import logging
from pathlib import Path
import re
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True

RAIZ = Path(__file__).resolve().parents[3]
SCRIPTS_REPARTO = RAIZ / "supervisar" / "skills" / "repartir" / "scripts"
sys.path.insert(0, str(SCRIPTS_REPARTO))

import despachos  # noqa: E402

# Misma fuente y filtro de lecturas buenas que simular.py, usando estado.control_base().
VENTANA_5H = "5h"
BOLSA_CODEX = "codex"
UMBRAL_CODEX_5H = 35
# Mismo criterio de vigencia que reparto.json (edad_maxima_minutos = 15):
# cualquier intervalo mayor se considera hueco (PC apagada o sin lecturas) y no cuenta.
MAX_HUECO_S = 15 * 60
PRIMEROS_N = 100
TIPOS_CALIDAD = frozenset({"implementar", "arreglo"})
EVENTOS_NO_DESPACHO = frozenset({"reserva", "terminada", "anulada"})
FIXES_RE = re.compile(r"^Fixes:\s+\S+", re.MULTILINE | re.IGNORECASE)

UMBRALES = {
    "despachos_codex": 0.14,
    "codex_5h_bajo_35": 0.32,
    "esperas_sin_arq": 0.03,
    "entregas_con_arreglo": 0.43,
    "esperas_primeros_100": 3,
}


class MedirError(Exception):
    """Error controlado con mensaje claro para el usuario."""


def _parsear_utc(texto, nombre):
    if not isinstance(texto, str) or not texto.strip():
        raise MedirError(f"Falta --{nombre}.")
    limpio = texto.strip()
    # Exigir zona explícita (Z o ±HH:MM) para evitar interpretaciones ambiguas.
    if not (limpio.endswith("Z") or re.search(r"[+-]\d{2}:\d{2}$", limpio)):
        raise MedirError(f"--{nombre} debe incluir zona horaria UTC (por ejemplo 2026-12-24T21:31:00Z).")
    dt = despachos._fecha(limpio)
    if dt is None:
        raise MedirError(f"No se pudo interpretar --{nombre}: {limpio}")
    return dt


def _fmt_pct(valor):
    return f"{valor * 100:.1f}".replace(".", ",") + " %"


def _fmt_horas(segundos):
    return f"{segundos / 3600:.1f}".replace(".", ",") + " h"


def _fmt_utc(dt):
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


@contextmanager
def _silenciar_logs():
    """Evita que warnings internos con IDs de run salgan en la salida pública."""
    raiz_log = logging.getLogger()
    nivel_previo = raiz_log.level
    raiz_log.setLevel(logging.CRITICAL + 1)
    try:
        yield
    finally:
        raiz_log.setLevel(nivel_previo)


def _leer_registro_filtrado(registro_path):
    """Lee despachos.jsonl con despachos._lineas, conservando tipo y excluyendo líneas de integridad."""
    if not registro_path.exists():
        raise MedirError("Falta el registro despachos.jsonl.")
    try:
        filas, invalidas = despachos._lineas(registro_path)
    except OSError as error:
        raise MedirError(f"No se pudo leer despachos.jsonl ({type(error).__name__}).") from error

    despachos_lista = []
    esperas_lista = []
    for fila in filas:
        evento = fila.get("evento")
        if evento in EVENTOS_NO_DESPACHO or fila.get("clase") == "integridad":
            continue
        hora = despachos._fecha(fila.get("hora"))
        if evento == "despacho":
            did = fila.get("despacho")
            tipo = fila.get("tipo")
            if not hora or not isinstance(did, str) or not did or not isinstance(tipo, str) or not tipo:
                invalidas += 1
                continue
            bolsa = fila.get("bolsa") if isinstance(fila.get("bolsa"), str) else None
            run = fila.get("run") if isinstance(fila.get("run"), str) else None
            despachos_lista.append({
                "despacho": did,
                "tipo": tipo,
                "bolsa": bolsa,
                "run": run,
                "hora": hora,
            })
        elif evento == "espera":
            bolsa = fila.get("bolsa")
            if not hora or not isinstance(bolsa, str) or not bolsa:
                invalidas += 1
                continue
            run = fila.get("run") if isinstance(fila.get("run"), str) else None
            tipo = fila.get("tipo") if isinstance(fila.get("tipo"), str) else None
            esperas_lista.append({
                "bolsa": bolsa,
                "run": run,
                "tipo": tipo,
                "hora": hora,
            })
    return despachos_lista, esperas_lista, invalidas


def _leer_codex_5h(cuotas_dir, desde, hasta):
    """Lee las lecturas buenas de la ventana 5h de Codex en [desde, hasta] (mismo criterio que simular.py)."""
    if not cuotas_dir.exists() or not cuotas_dir.is_dir():
        raise MedirError("Falta la carpeta del historial de cuotas.")
    archivos = sorted(cuotas_dir.glob("*.jsonl"))
    if not archivos:
        raise MedirError("No hay archivos *.jsonl en el historial de cuotas.")

    por_hora = {}
    invalidas = 0
    for path in archivos:
        try:
            filas, malas = despachos._lineas(path)
        except OSError as error:
            raise MedirError(f"No se pudo leer un archivo del historial de cuotas ({type(error).__name__}).") from error
        invalidas += malas
        for fila in filas:
            if fila.get("codigo") != "ok" or fila.get("bolsa") != BOLSA_CODEX:
                continue
            hora = despachos._fecha(fila.get("hora"))
            ventanas = fila.get("ventanas")
            if not hora or not isinstance(ventanas, dict):
                invalidas += 1
                continue
            if not (desde <= hora <= hasta):
                continue
            v5 = ventanas.get(VENTANA_5H)
            if not isinstance(v5, dict):
                continue
            libre = v5.get("libre")
            if isinstance(libre, bool) or not isinstance(libre, (int, float)):
                invalidas += 1
                continue
            por_hora[hora] = float(libre)

    lecturas = sorted(por_hora.items(), key=lambda par: par[0])
    if not lecturas:
        raise MedirError("No hay lecturas de la ventana de 5 h de Codex en el período.")
    return lecturas, invalidas


def _calcular_tiempo_bajo(lecturas, umbral=UMBRAL_CODEX_5H, max_hueco_s=MAX_HUECO_S):
    """Suma el tiempo entre lecturas consecutivas sin contar huecos (> max_hueco_s)."""
    bajo_s = 0.0
    total_s = 0.0
    huecos = 0
    for (t1, libre1), (t2, _libre2) in zip(lecturas, lecturas[1:]):
        dt = (t2 - t1).total_seconds()
        if dt <= 0:
            continue
        if dt > max_hueco_s:
            huecos += 1
            continue
        total_s += dt
        if libre1 < umbral:
            bajo_s += dt
    if total_s <= 0:
        raise MedirError("No hay intervalos continuos (sin huecos) de la ventana de 5 h de Codex en el período.")
    return bajo_s, total_s, huecos


def _contar_esperas(esperas, desde, hasta):
    """Cuenta cada espera, como la base de intent.md, y aparta las de arquitectura."""
    en_rango = [e for e in esperas if desde <= e["hora"] <= hasta]
    arquitectura = sum(1 for e in en_rango if e["tipo"] == "arquitectura")
    return {"cantidad": len(en_rango) - arquitectura, "arquitectura": arquitectura}


def _medir_entregas(despachos_rango, desde, hasta):
    """Reusa despachos.seccion para contar entregas de implementar y arreglo que necesitaron arreglo."""
    runs_en_rango = sorted({d["run"] for d in despachos_rango if d["run"]})
    if not runs_en_rango:
        raise MedirError("Ningún despacho del período tiene run asociado para consultar entregas.")
    ids_en_rango = {d["despacho"] for d in despachos_rango}
    try:
        mensajes = despachos.estado.inbox()
        with _silenciar_logs():
            _md, datos = despachos.seccion(runs_en_rango, desde, hasta, mensajes)
    except Exception as error:
        raise MedirError(f"No se pudieron leer las entregas desde Orca ({type(error).__name__}).") from error

    if datos.get("cobertura") is None:
        raise MedirError("Orca no devolvió datos de ningún run del período.")

    con_arreglo = 0
    total = 0
    por_tipo = {t: {"con_arreglo": 0, "total": 0} for t in sorted(TIPOS_CALIDAD)}
    for fila in datos.get("despachos", []):
        if fila.get("despacho") not in ids_en_rango:
            continue
        tipo = fila.get("tipo")
        resultado = fila.get("resultado")
        if tipo not in TIPOS_CALIDAD or resultado not in ("aceptado", "con_arreglo"):
            continue
        total += 1
        por_tipo[tipo]["total"] += 1
        if resultado == "con_arreglo":
            con_arreglo += 1
            por_tipo[tipo]["con_arreglo"] += 1

    esperadas = {d["despacho"] for d in despachos_rango if d["tipo"] in TIPOS_CALIDAD}
    devueltas = {fila.get("despacho") for fila in datos.get("despachos", [])}
    if total == 0:
        raise MedirError("No hay entregas clasificadas de implementar o arreglo en el período.")
    return {
        "con_arreglo": con_arreglo,
        "total": total,
        "por_tipo": por_tipo,
        "fuera_de_la_cuenta": len(esperadas - devueltas),
        "runs_consultados": len(runs_en_rango),
        "runs_sin_leer": len(datos.get("runs_sin_leer") or []),
    }


def _contar_fixes_git(repo_dir, desde, hasta, rama="main"):
    """Cuenta commits no-merge en la rama principal del período con alguna línea Fixes:, sea o no un trailer."""
    try:
        check = subprocess.run(
            ["git", "-C", str(repo_dir), "rev-parse", "--verify", rama],
            capture_output=True, text=True, timeout=30,
        )
    except (OSError, subprocess.SubprocessError) as error:
        raise MedirError(f"No se pudo consultar git ({type(error).__name__}).") from error
    if check.returncode != 0:
        raise MedirError(f"No se encontró la rama principal '{rama}' en el repositorio.")
    try:
        proc = subprocess.run(
            [
                "git", "-C", str(repo_dir), "log", rama, "--no-merges",
                f"--since={_fmt_utc(desde)}", f"--until={_fmt_utc(hasta)}",
                "--format=%B%x1e",
            ],
            capture_output=True, text=True, timeout=30,
        )
    except (OSError, subprocess.SubprocessError) as error:
        raise MedirError(f"No se pudo leer el historial de git ({type(error).__name__}).") from error
    if proc.returncode != 0:
        raise MedirError(f"git log falló sobre la rama '{rama}'.")
    commits = [bloque for bloque in proc.stdout.split("\x1e") if bloque.strip()]
    con_fixes = sum(1 for body in commits if FIXES_RE.search(body))
    return {"con_fixes": con_fixes, "commits_no_merge": len(commits), "rama": rama}


def medir(
    desde,
    hasta,
    *,
    registro_path=None,
    cuotas_dir=None,
    repo_dir=RAIZ,
    entregas_fn=None,
):
    if desde >= hasta:
        raise MedirError("--desde debe ser anterior a --hasta.")
    reg = registro_path if registro_path is not None else Path.home() / ".local/state/supervisar/despachos.jsonl"
    cdir = cuotas_dir if cuotas_dir is not None else despachos.estado.control_base() / "cuotas"

    despachos_todos, esperas_todas, inv_reg = _leer_registro_filtrado(reg)
    despachos_rango = sorted(
        (d for d in despachos_todos if desde <= d["hora"] <= hasta),
        key=lambda d: d["hora"],
    )
    if not despachos_rango:
        raise MedirError("No hay despachos en el período indicado.")

    total_despachos = len(despachos_rango)
    codex_despachos = sum(1 for d in despachos_rango if d["bolsa"] == BOLSA_CODEX)
    pct_codex = codex_despachos / total_despachos

    lecturas_codex, inv_cuotas = _leer_codex_5h(cdir, desde, hasta)
    bajo_s, total_s, huecos = _calcular_tiempo_bajo(lecturas_codex)
    pct_bajo = bajo_s / total_s

    esperas = _contar_esperas(esperas_todas, desde, hasta)
    pct_esperas = esperas["cantidad"] / total_despachos

    primeros = despachos_rango[:PRIMEROS_N]
    corte_primeros = primeros[-1]["hora"]
    esperas_100 = _contar_esperas(esperas_todas, desde, corte_primeros)

    entregas = (entregas_fn or _medir_entregas)(despachos_rango, desde, hasta)
    pct_arreglo = entregas["con_arreglo"] / entregas["total"]

    fixes = _contar_fixes_git(repo_dir, desde, hasta)

    return {
        "desde": _fmt_utc(desde),
        "hasta": _fmt_utc(hasta),
        "despachos_codex": {
            "numerador": codex_despachos,
            "denominador": total_despachos,
            "proporcion": pct_codex,
            "umbral": UMBRALES["despachos_codex"],
            "cumple": pct_codex <= UMBRALES["despachos_codex"],
        },
        "codex_5h_bajo_35": {
            "bajo_s": round(bajo_s),
            "total_s": round(total_s),
            "proporcion": pct_bajo,
            "lecturas": len(lecturas_codex),
            "huecos_descartados": huecos,
            "max_hueco_s": MAX_HUECO_S,
            "umbral": UMBRALES["codex_5h_bajo_35"],
            "cumple": pct_bajo <= UMBRALES["codex_5h_bajo_35"],
        },
        "esperas_sin_arq": {
            "numerador": esperas["cantidad"],
            "denominador": total_despachos,
            "proporcion": pct_esperas,
            "arquitectura_excluidas": esperas["arquitectura"],
            "umbral": UMBRALES["esperas_sin_arq"],
            "cumple": pct_esperas <= UMBRALES["esperas_sin_arq"],
        },
        "entregas_con_arreglo": {
            "numerador": entregas["con_arreglo"],
            "denominador": entregas["total"],
            "proporcion": pct_arreglo,
            "por_tipo": entregas["por_tipo"],
            "fuera_de_la_cuenta": entregas["fuera_de_la_cuenta"],
            "runs_consultados": entregas["runs_consultados"],
            "runs_sin_leer": entregas["runs_sin_leer"],
            "umbral": UMBRALES["entregas_con_arreglo"],
            "cumple": pct_arreglo <= UMBRALES["entregas_con_arreglo"],
        },
        "commits_fixes": {
            "cantidad": fixes["con_fixes"],
            "commits_no_merge": fixes["commits_no_merge"],
            "rama": fixes["rama"],
            "umbral": None,
        },
        "esperas_primeros_100": {
            "cantidad": esperas_100["cantidad"],
            "arquitectura_excluidas": esperas_100["arquitectura"],
            "despachos_evaluados": len(primeros),
            "hasta": _fmt_utc(corte_primeros),
            "umbral_maximo": UMBRALES["esperas_primeros_100"],
            "cumple": esperas_100["cantidad"] <= UMBRALES["esperas_primeros_100"],
        },
        "lineas_invalidas": {
            "registro": inv_reg,
            "cuotas": inv_cuotas,
        },
    }


def _marca(cumple):
    return "sí" if cumple else "no"


def formatear_texto(r):
    dc = r["despachos_codex"]
    c5 = r["codex_5h_bajo_35"]
    es = r["esperas_sin_arq"]
    en = r["entregas_con_arreglo"]
    fx = r["commits_fixes"]
    p100 = r["esperas_primeros_100"]

    lineas = [
        f"Período (UTC): {r['desde']} a {r['hasta']}",
        "",
        "| Medida | Valor | Umbral | Cumple |",
        "| --- | --- | --- | --- |",
        f"| Despachos a Codex / todos | {dc['numerador']} de {dc['denominador']} ({_fmt_pct(dc['proporcion'])}) | <= {_fmt_pct(dc['umbral'])} | {_marca(dc['cumple'])} |",
        f"| Tiempo con 5 h de Codex bajo 35 % | {_fmt_horas(c5['bajo_s'])} de {_fmt_horas(c5['total_s'])} ({_fmt_pct(c5['proporcion'])}) | <= {_fmt_pct(c5['umbral'])} | {_marca(c5['cumple'])} |",
        f"| Esperas sin arquitectura / despachos | {es['numerador']} de {es['denominador']} ({_fmt_pct(es['proporcion'])}) | <= {_fmt_pct(es['umbral'])} | {_marca(es['cumple'])} |",
        f"| Entregas de implementar y arreglo con arreglo | {en['numerador']} de {en['denominador']} ({_fmt_pct(en['proporcion'])}) | <= {_fmt_pct(en['umbral'])} | {_marca(en['cumple'])} |",
        f"| Commits con Fixes: en {fx['rama']} | {fx['cantidad']} (de {fx['commits_no_merge']} sin merge) | sin umbral | - |",
        "",
        (
            f"Primeros {p100['despachos_evaluados']} despachos (hasta {p100['hasta']}): "
            f"{p100['cantidad']} esperas sin arquitectura "
            f"(señal de vuelta atrás: > {p100['umbral_maximo']}; cumple: {_marca(p100['cumple'])})"
        ),
    ]
    notas = [
        f"Esperas de arquitectura, sin contar: {es['arquitectura_excluidas']}.",
        f"Codex 5 h: {c5['lecturas']} lecturas, {c5['huecos_descartados']} huecos (> {c5['max_hueco_s'] // 60} min) descontados.",
    ]
    if p100["despachos_evaluados"] < PRIMEROS_N:
        notas.append(f"El período tiene menos de {PRIMEROS_N} despachos.")
    if en["fuera_de_la_cuenta"]:
        notas.append(f"Entregas fuera de la tasa (sin run o que Orca no devolvió): {en['fuera_de_la_cuenta']}.")
    if en["runs_sin_leer"]:
        notas.append(f"Runs no legibles en Orca: {en['runs_sin_leer']} de {en['runs_consultados']}.")
    inv = r["lineas_invalidas"]
    if inv["registro"] or inv["cuotas"]:
        notas.append(f"Líneas inválidas: registro {inv['registro']}, cuotas {inv['cuotas']}.")
    lineas.extend(f"- {n}" for n in notas)
    return "\n".join(lineas)


def _probar():
    """Autoprueba con datos sintéticos para los bordes principales."""
    def escribir_jsonl(path, filas):
        path.write_text("\n".join(json.dumps(f) for f in filas) + "\n", encoding="utf-8")

    def debe_fallar(fn, texto):
        try:
            fn()
        except MedirError as error:
            assert texto in str(error), f"Mensaje inesperado: {error!r}"
        else:
            raise AssertionError(f"Se esperaba MedirError con {texto!r}")

    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)
        reg = base / "despachos.jsonl"
        cdir = base / "cuotas"
        cdir.mkdir()
        repo = base / "repo"
        repo.mkdir()

        # Repo git mínimo con rama main y commits con y sin Fixes:.
        env_git = {
            "GIT_AUTHOR_NAME": "Test", "GIT_AUTHOR_EMAIL": "test@example.com",
            "GIT_COMMITTER_NAME": "Test", "GIT_COMMITTER_EMAIL": "test@example.com",
        }
        subprocess.run(["git", "init", "-b", "main", str(repo)], check=True, capture_output=True)
        for idx, (fecha, msg) in enumerate([
            ("2026-12-25T10:00:00Z", "feat: inicio"),
            ("2026-12-25T11:00:00Z", "fix: arreglo\n\nFixes: abcdef1\n"),
            ("2026-12-25T12:00:00Z", "fix: otro\n\nfixes: 1234567\n\nnota final"),
        ]):
            (repo / "a.txt").write_text(str(idx), encoding="utf-8")
            subprocess.run(["git", "-C", str(repo), "add", "a.txt"], check=True, capture_output=True)
            subprocess.run(
                ["git", "-C", str(repo), "commit", "-m", msg, "--date", fecha],
                check=True, capture_output=True, env={**env_git, "GIT_COMMITTER_DATE": fecha},
            )

        desde = _parsear_utc("2026-12-25T09:00:00Z", "desde")
        hasta = _parsear_utc("2026-12-25T18:00:00Z", "hasta")
        fake_entregas = lambda _d, _a, _b: {
            "con_arreglo": 1, "total": 2,
            "por_tipo": {"arreglo": {"con_arreglo": 0, "total": 1}, "implementar": {"con_arreglo": 1, "total": 1}},
            "runs_consultados": 1, "runs_sin_leer": 0, "fuera_de_la_cuenta": 0,
        }

        # 1. Archivos faltantes.
        debe_fallar(
            lambda: medir(desde, hasta, registro_path=base / "falta.jsonl", cuotas_dir=cdir, repo_dir=repo, entregas_fn=fake_entregas),
            "despachos.jsonl",
        )
        escribir_jsonl(reg, [{"evento": "despacho", "despacho": "d1", "tipo": "implementar", "bolsa": "codex", "hora": "2026-12-25T10:00:00Z"}])
        debe_fallar(
            lambda: medir(desde, hasta, registro_path=reg, cuotas_dir=base / "sin_cuotas", repo_dir=repo, entregas_fn=fake_entregas),
            "historial de cuotas",
        )

        # 2. Período vacío.
        escribir_jsonl(cdir / "2026-12-25.jsonl", [
            {"codigo": "ok", "bolsa": "codex", "hora": "2026-12-25T10:00:00Z", "ventanas": {"5h": {"libre": 20}}},
            {"codigo": "ok", "bolsa": "codex", "hora": "2026-12-25T10:05:00Z", "ventanas": {"5h": {"libre": 20}}},
        ])
        debe_fallar(
            lambda: medir(
                _parsear_utc("2026-12-20T00:00:00Z", "desde"),
                _parsear_utc("2026-12-20T01:00:00Z", "hasta"),
                registro_path=reg, cuotas_dir=cdir, repo_dir=repo, entregas_fn=fake_entregas,
            ),
            "No hay despachos",
        )

        # 3. Rango inválido.
        debe_fallar(
            lambda: medir(hasta, desde, registro_path=reg, cuotas_dir=cdir, repo_dir=repo, entregas_fn=fake_entregas),
            "anterior",
        )

        # 4. Hueco en cuotas, espera de arquitectura y líneas de integridad.
        escribir_jsonl(reg, [
            {"evento": "reserva", "id": "r1", "bolsa": "codex", "clase": "integridad", "hora": "2026-12-25T09:50:00Z"},
            {"evento": "terminada", "id": "r1", "clase": "integridad", "hora": "2026-12-25T09:55:00Z"},
            {"evento": "espera", "bolsa": "codex", "tipo": "arquitectura", "run": "run_secreto", "proyecto": "/ruta/privada/mi-proyecto", "hora": "2026-12-25T09:58:00Z"},
            {"evento": "espera", "bolsa": "claude-personal", "tipo": "implementar", "run": "run_secreto", "proyecto": "/ruta/privada/mi-proyecto", "hora": "2026-12-25T10:01:00Z"},
            {"evento": "espera", "bolsa": "claude-personal", "tipo": "implementar", "run": "run_secreto", "proyecto": "/ruta/privada/mi-proyecto", "hora": "2026-12-25T10:03:00Z"},
            {"evento": "espera", "bolsa": "codex", "clase": "integridad", "tipo": "integridad", "run": "run_secreto", "hora": "2026-12-25T10:04:00Z"},
            {"evento": "despacho", "despacho": "d1", "tipo": "implementar", "bolsa": "codex", "run": "run_secreto", "titulo": "TITULO_PRIVADO", "proyecto": "/ruta/privada/mi-proyecto", "hora": "2026-12-25T10:05:00Z"},
            {"evento": "despacho", "despacho": "d2", "tipo": "arreglo", "bolsa": "gemini", "run": "run_secreto", "titulo": "OTRO_TITULO", "proyecto": "/ruta/privada/mi-proyecto", "hora": "2026-12-25T10:10:00Z"},
        ])
        # Dos tramos de 5 min separados por un hueco de 3 h:
        # 10:00 (20% < 35%) -> 10:05 (300 s bajo)
        # 10:05 -> 13:05 (10800 s hueco, NO cuenta)
        # 13:05 (80% >= 35%) -> 13:10 (300 s no bajo)
        # Resultado esperado: 300 / 600 = 50 % y 1 hueco descartado.
        escribir_jsonl(cdir / "2026-12-25.jsonl", [
            {"codigo": "ok", "bolsa": "codex", "hora": "2026-12-25T10:00:00Z", "ventanas": {"5h": {"libre": 20}}},
            {"codigo": "ok", "bolsa": "codex", "hora": "2026-12-25T10:05:00Z", "ventanas": {"5h": {"libre": 20}}},
            {"codigo": "ok", "bolsa": "codex", "hora": "2026-12-25T13:05:00Z", "ventanas": {"5h": {"libre": 80}}},
            {"codigo": "ok", "bolsa": "codex", "hora": "2026-12-25T13:10:00Z", "ventanas": {"5h": {"libre": 80}}},
        ])
        res = medir(desde, hasta, registro_path=reg, cuotas_dir=cdir, repo_dir=repo, entregas_fn=fake_entregas)
        assert res["despachos_codex"]["numerador"] == 1
        assert res["despachos_codex"]["denominador"] == 2
        assert res["codex_5h_bajo_35"]["bajo_s"] == 300
        assert res["codex_5h_bajo_35"]["total_s"] == 600
        assert res["codex_5h_bajo_35"]["huecos_descartados"] == 1
        assert res["esperas_sin_arq"]["numerador"] == 2
        assert res["esperas_sin_arq"]["arquitectura_excluidas"] == 1
        assert res["esperas_primeros_100"]["cantidad"] == 2
        assert res["esperas_primeros_100"]["despachos_evaluados"] == 2
        assert res["commits_fixes"]["cantidad"] == 2
        assert res["commits_fixes"]["commits_no_merge"] == 3

        cdir_ok = base / "cuotas_ok"
        cdir_ok.mkdir()
        (cdir_ok / "2026-12-25.jsonl").write_bytes((cdir / "2026-12-25.jsonl").read_bytes())

        # 5. Solo huecos en el historial -> error, no 0 %.
        escribir_jsonl(cdir / "2026-12-25.jsonl", [
            {"codigo": "ok", "bolsa": "codex", "hora": "2026-12-25T10:00:00Z", "ventanas": {"5h": {"libre": 20}}},
            {"codigo": "ok", "bolsa": "codex", "hora": "2026-12-25T13:00:00Z", "ventanas": {"5h": {"libre": 80}}},
        ])
        debe_fallar(
            lambda: medir(desde, hasta, registro_path=reg, cuotas_dir=cdir, repo_dir=repo, entregas_fn=fake_entregas),
            "intervalos continuos",
        )

        # 6. Salida sin títulos, rutas, proyectos ni IDs de run.
        salida_txt = formatear_texto(res)
        salida_json = json.dumps(res, ensure_ascii=False)
        for prohibido in ("TITULO_PRIVADO", "OTRO_TITULO", "/ruta/privada", "mi-proyecto", "run_secreto"):
            assert prohibido not in salida_txt, f"Se filtró {prohibido!r} en texto"
            assert prohibido not in salida_json, f"Se filtró {prohibido!r} en JSON"

        # 7. Entregas fuera de la tasa: sin run, o que Orca no devolvió.
        rango = [
            {"despacho": "d1", "tipo": "implementar", "run": "run_secreto"},
            {"despacho": "d2", "tipo": "arreglo", "run": "run_secreto"},
            {"despacho": "d3", "tipo": "implementar", "run": None},
            {"despacho": "d4", "tipo": "docs", "run": None},
        ]
        originales = despachos.estado.inbox, despachos.seccion
        despachos.estado.inbox = lambda: []
        despachos.seccion = lambda *_a: ("", {"cobertura": 1, "despachos": [
            {"despacho": "d1", "tipo": "implementar", "resultado": "aceptado"}]})
        try:
            entregas = _medir_entregas(rango, desde, hasta)
        finally:
            despachos.estado.inbox, despachos.seccion = originales
        assert (entregas["total"], entregas["fuera_de_la_cuenta"]) == (1, 2), entregas
        res = medir(desde, hasta, registro_path=reg, cuotas_dir=cdir_ok, repo_dir=repo,
                    entregas_fn=lambda *_a: entregas)
        assert res["entregas_con_arreglo"]["fuera_de_la_cuenta"] == 2
        assert "Entregas fuera de la tasa (sin run o que Orca no devolvió): 2." in formatear_texto(res)

    print("ok: 7 comprobaciones con datos inventados pasaron.")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--desde", help="Inicio UTC (ej. 2026-12-24T21:31:00Z)")
    parser.add_argument("--hasta", help="Fin UTC (ej. 2026-12-30T16:43:53Z)")
    parser.add_argument("--json", action="store_true", help="Emitir resultado en JSON")
    parser.add_argument("--probar", action="store_true", help="Correr comprobaciones con datos inventados")
    args = parser.parse_args(argv)

    if args.probar:
        _probar()
        return 0

    try:
        desde = _parsear_utc(args.desde, "desde")
        hasta = _parsear_utc(args.hasta, "hasta")
        resultado = medir(desde, hasta)
    except MedirError as error:
        if args.json:
            print(json.dumps({"ok": False, "error": str(error)}, ensure_ascii=False), file=sys.stderr)
        else:
            print(f"error: {error}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(resultado, ensure_ascii=False, indent=2))
    else:
        print(formatear_texto(resultado))
    return 0


if __name__ == "__main__":
    sys.exit(main())
