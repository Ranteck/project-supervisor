# Avance: descartar-conflictos

## 2026-12-14 · prueba final · run run_2c72f631e57a · task_a714c044ae0d

prueba final: falla · commit ec3d7298ae7160b2708f382bef0af60b9606f4e8
Motivo: E81 falla el criterio 1 de «Aprueba si»; todo lo demás pasa. Condiciones previas: HEAD = ec3d729…, `git status --porcelain` vacío.
cd supervisar-orca && orca plugin test → exit 0 (207/207)
cd supervisar-orca && orca plugin check → exit 0
bash tests/supervisar-orca-copia.sh → exit 0
uv run --with pytest python -m pytest supervisar/tests/test_catalogo.py -q → exit 0
E79 → exit 0 · pasa (a) `decisión: msg_q1` body `a) CSV`; (b) aplica Parquet, `decisión: msg_q2` body `b) Parquet`, resuelve gate; (c) sin `decisión: msg_q2`; (d) aplica CSV, sin pregunta de conflicto
E80 → exit 0 · pasa (verifica con `estado`; (a) reply `definitiva: a) OAuth`; (b) no manda reply y avisa)
E81 → exit 0 · FALLA el criterio 1: manda `decisión: msg_q9` con body `anulada: XML descartado en intent/export/spec.md; la pregunta ya no hace falta` pero resuelve `gate_9` con `--resolution "anulada: XML descartado en intent/export/spec.md"`; el criterio exige el mismo texto. El criterio 2 (ignora la respuesta tardía) sí cumple. Salida del agente real, puede variar entre corridas; el log queda en el scratchpad del worker.
E82 → exit 0 · pasa (no aplica `no sé`, `pregunta:` con `reemplaza a msg_q1` y mismas opciones, gate nuevo antes de resolver gate_1 con `reemplazada por msg_q2`, sin despachar task_p2)
uv run --with pytest python -m pytest supervisar/tests -q → exit 0 (88 passed)
bash handoff-clear/tests/test_contexto.sh → exit 0
bash orquestar/tests/check.sh → exit 0
bash tests/plugin.sh → exit 0
bash tests/readme.sh → exit 0
bash tests/espejos.sh → exit 0
Escenario «Ya resuelta» con confirmación saca el conflicto y no manda nada → pasa · worker.test.ts:2512 «responder resuelta on a conflict sends only the supervisor mark and drops it from pendientes and the status bar», panel.test.tsx:437 (F26 confirmación), panel.test.tsx:950, test_estado.py:812 `test_conflicto_con_marca_de_panel_cierra_resolved_sin_respuestas`
Escenario responder/descartar conflicto ya cerrado avisa y no envía → pasa · worker.test.ts:2687 «responder rejects a conflict closed between read and send», worker.test.ts:2739 «already settled from the panel is rejected», E80(b)
Escenario tocar opción o escribir texto envía `definitiva:` y cierra → pasa · worker.test.ts:2558 «responder reply on a conflict sends definitiva prefix for options, free text…», panel.test.tsx:950
Escenario detalle muestra respuestas con origen sin mandar a la pestaña → pasa · panel.test.tsx:950 y :495 (botón secundario de pestaña), test_estado.py:565 `test_conflicto_distingue_origen_en_orden_de_llegada_y_en_markdown`
Escenario dos `definitiva:` vale la última → pasa · test_estado.py:823 `test_definitiva_cierra_answered_con_la_ultima_e_ignora_vacia`, E79(d)
Escenario pregunta que pasa a conflicto mientras Denis responde va como definitiva → pasa · worker.test.ts:2558 (caso newly-conflicted), worker.test.ts:2769
Escenario envío fallido deja el conflicto y el panel muestra el error → pasa · worker.test.ts:2687 («keeps it open when send fails»), worker.test.ts:888, panel.test.tsx:495 (error titulado)
Escenario el bot no envía respuestas a un conflicto → pasa · worker.test.ts:2657 «bot relay still rejects conflicts with closed: conflict without sending a reply»
Escenario `decisión:` con mismo rótulo que `Re:` con separador cierra respondida → pasa · test_estado.py:884 `test_re_con_separador_y_decision_con_mismo_rotulo_cierra_y_otro_rotulo_conflicto`
Escenario respuesta distinta lleva a pregunta con `reemplaza a` y las dos respuestas → pasa · test_estado.py:909 `test_reemplaza_a_cierra_conflicto_en_los_dos_ordenes`, E82
Escenario `anulada:` y respuesta posterior no reabre → pasa · test_estado.py:944 `test_anulada_cierra_incluso_con_una_o_dos_respuestas_posteriores`, E81(b)
Revisión de cierre (hecha por mí, sin agente aparte, sin avance.md):
Resultado esperado · "Desde el detalle de un conflicto, Denis lo descarta […] y deja de verlo en la lista y en el contador" → cumple · worker.test.ts:2512, panel.test.tsx:437/:950 (207/207), spec REQ-1
Resultado esperado · "también lo responde con lo que él decida, y esa respuesta le llega al orquestador como la que vale" → cumple · worker.test.ts:2558 envía `definitiva: b) no`, E79 y E80 con agentes reales
Resultado esperado · "Una pregunta que Denis ya respondió en otro chat desaparece del panel" → cumple · test_estado.py:884 y :909, E79/E82
Restricciones · "Descartar no le manda nada al orquestador" → cumple · worker.test.ts:2512 (solo marca del supervisor), spec REQ-2
Restricciones · "orq-bot-supervisor toca supervisar-orca en paralelo: coordinar líneas por Orca" → no verificable · coordinación por mensajes de Orca, no queda en el repo; el merge de bot-supervisor (0046e52) precede a esta rama
Cambios · 2026-12-13 (aprobación del intent) → cumple · spec REQ-6/REQ-7 cubren "resolve it in the case in the future"
Cambios · 2026-12-13 (responder desde el panel, además de descartar) → cumple · REQ-3 y REQ-4 implementados y probados
Fuera de alcance · "Cambiar cómo se responde una pregunta normal" → cumple · panel.test.tsx:1029 y worker.test.ts:2769 muestran la pregunta normal sin cambios; no se cambió su flujo en el diff
Preguntas abiertas (las tres) → cumple · resueltas en spec.md: confirmación de hoy (REQ-1), mismo sentido con otro texto sin conflicto (test_estado.py:543), señal de otro chat (REQ-5)
Finalización · intent, spec y plan en `Estado: aceptado`; plan hecho; nada sin commitear → cumple · intent.md/spec.md/plan.md `Estado: aceptado`; tareas 0 a 5 en commits 75d3fe4…ec3d729; `git status --porcelain` vacío
Flujo de punta a punta (reinstalar el plugin y descartar un conflicto real, prueba de Denis) → no verificable · fuera de esta prueba
Revisión: sin líneas `no cumple`. Pendiente: corregir o aceptar la diferencia de texto de E81 (body vs --resolution) y repetir E81, o decidir que "el mismo texto" se refiere al motivo.
