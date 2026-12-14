# Concilio del spec `descartar-conflictos` (2026-12-13, sobre b786885)

Revisores: Codex `gpt-6.2-sol` medium (`msg_10c51f64e683`) y Antigravity `gemini-4-hydrogen-high`
(`msg_0b83fd030812`), solo lectura. Ambos: **aprobado con cambios**.

## Veredicto del concilio: aprobado con cambios (aplicados en el spec)

Piden cambio y se aplicaron:
- Codex 1: conflicto con `Re:` válido aplicado y otra respuesta en la pestaña. REQ-6 ahora dice
  que la pregunta nueva lleva las respuestas en desacuerdo; escenario "`a` aplicada, `b` en la
  pestaña".
- Codex 2 / Antigravity 2: cierre de la pregunta repreguntada al llegar `definitiva:`. REQ-3: el
  orquestador la cierra con `decisión:` sin el prefijo y con el rótulo de esa pregunta; escenario.
- Codex 3 (en parte): texto propio en un conflicto con opciones (REQ-3 y escenario). La colisión
  de un texto normal que empieza con `definitiva: ` queda como riesgo aceptado: cierra igual con
  esa respuesta, sin efecto de más. La validación estricta de 4b es del bot, no del panel; el
  largo admitido es detalle del plan.
- Codex 4: varias definitivas → vale la última (REQ-3, escenario); el supervisor responde solo si
  el conflicto sigue abierto (REQ-3).
- Codex 5 / Antigravity 1: `a — …`. REQ-5 fija `<rótulo>) ` en la `decisión:` y los separadores;
  `orq-bot-supervisor` lo arregla en su paso 1 (`msg_ba4635f96e7d`). Escenario con `a — aprobado`.
- Codex 6: origen real de cada respuesta en el detalle (REQ-4, escenario con dos `Re:`).
- Antigravity 3: carrera "pasa a conflicto mientras la mira" pasa a escenario; "responde o
  descarta" en el escenario de cierre por otro canal.

Menores aplicados: rechazo desde el bot y envío fallido (Codex 7, Antigravity 6b); `escenarios.md`
en el Concern de dependencia (Antigravity 5); REQ-3 reescrito como comportamiento (Antigravity 6a).

Riesgos aceptados, sin fix:
- Codex 8: una respuesta en la pestaña sin `decisión:` sigue hasta "Ya resuelta" o el `orca
  search` del supervisor. REQ-5 dice "al refrescar tras su señal".
- Antigravity 4: un orquestador con reglas viejas ignora `definitiva:`; se responde o descarta.

Descartados: ninguno. Para el plan: Codex 3 (largo del cuerpo con prefijo), Antigravity 6c
(`fuentes.ts:483` exige `answers: []` con `resolved`; `8e4ea52` pisa `replaced` con `answered`).

## Agregado después del concilio
REQ-7, caso real que trajo el supervisor (`msg_a80644d5d14c`): `msg_ecf35103f48e`, el orquestador
anuló la pregunta con `decisión:` "anulada: …" y después el supervisor respondió `a`; salió como
conflicto. Diseño a Fable en la revisión final.

## Ronda corta sobre REQ-7 (2026-12-13, sobre fa502bb, nivel Bajo)
Solo Codex `gpt-6.2-sol` low (`msg_87eb5740f3e5`): aprobado con cambios. Antigravity no arrancó
(sin sesión iniciada); Denis eligió seguir solo con Codex (`msg_870437a05ca1`, b).

Veredicto: **aprobado**, sin cambios al spec.
- Codex 1 (una sola respuesta tras `anulada:` queda `answered` con `a`, no `resolved`):
  descartado. Fable lo decidió (`fable-respuesta-spec-2.md` §1); lo observable que pide REQ-7
  (cerrada, fuera de `conflicts`, fuera del panel) se cumple igual. El test de `estado` del plan
  comprueba eso con una y dos respuestas posteriores.
- Codex 2 (la anulación resuelve el gate de esa pregunta): va al plan (`SKILL.md` paso 9), como
  pide Fable; es regla interna del orquestador, no comportamiento del panel.

Después, por un reporte de Denis (`msg_36de44d2769a`), Fable reescribió REQ-4
(`fable-respuesta-spec-3.md`): redacción y disposición, sin contrato nuevo; no vuelve al concilio.
