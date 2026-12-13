# Avance: responder desde el panel

## 2026-12-11 · prueba final · run run_cf67684de371 · task_e849a61f9dda

prueba final: falla · commit 70d93b61dc2aafd3e1cb78fb8add7c94cf3beea1
git rev-parse HEAD → exit 0 (70d93b61dc2aafd3e1cb78fb8add7c94cf3beea1)
git status --porcelain → exit 0 (vacío)
python3 -m unittest supervisar.tests.test_estado → exit 0 (30 tests OK)
cd supervisar-orca && orca plugin test . → exit 0 (46/46 tests pass)
cd supervisar-orca && orca plugin check . --json → exit 0 (valid: true, errors: [])
orca plugin validate supervisar/orca-catalog.json → exit 0 (ok)
escenario: estado --json (inbox real) → pasa
escenario: estado texto con todas las opciones → pasa
escenario: cobertura de tests REQ MUST en worker.test.ts y panel.test.tsx → pasa
python3 -m unittest discover -s supervisar/tests → exit 0 (39 tests OK)
cd supervisar-orca && orca plugin test . → exit 0 (46/46 tests pass)
bash handoff-clear/tests/test_contexto.sh → exit 0
bash orquestar/tests/check.sh → exit 0
bash tests/espejos.sh → exit 0
bash tests/plugin.sh → exit 0
bash tests/readme.sh → exit 0
bash jam-noctura/skills/apagado-seguro/scripts/quien-trabaja.test.sh → exit 0
bash jam-noctura/skills/despertador-limite/scripts/cron-despertar.test.sh → exit 0
claude plugin validate . → exit 0
Resultado esperado · "1. La lista muestra solo preguntas que alguien espera: deja fuera las de orquestadores con cierre: o reemplazados por un alta más nueva del mismo intent, y las de remitentes sin alta cuya pestaña ya no existe, en el panel y en el resumen del supervisor." → cumple · supervisar/skills/supervisar/scripts/estado:190-221,340-342,380-385 y supervisar-orca/src/fuentes.ts:44,48-52,204-215; comprobado con estado --json sobre el inbox real (2 preguntas de runs vivos).
Resultado esperado · "2. Cada pregunta se responde desde el panel eligiendo una opción y enviando, o con texto libre, viendo la pregunta completa, sus opciones, el archivo de contexto y el orquestador. La respuesta le llega al orquestador igual que la del supervisor (reply al msg_id)." → no verificable · implementado en supervisar-orca/src/panel.tsx:69-117 y supervisar-orca/src/fuentes.ts:362-365 (orca orchestration reply); el panel en pantalla y el envío real desde el plugin instalado en Orca no se probaron.
Resultado esperado · "3. Antes de enviar, el panel verifica que siga abierta y sin otra respuesta; si la hay, muestra ambas y no envía." → no cumple · supervisar-orca/src/worker.ts:204-211 relee estado y rechaza el envío si ya no está abierta o hay conflicto, y supervisar-orca/src/panel.tsx:55-57,114 conserva el texto y muestra el error, pero ante una respuesta previa (already_closed o question_conflict) no recupera ni muestra la otra respuesta junto a la del usuario (panel.tsx:153-160 solo muestra supervisor_answers y tab_answers en la fila de conflicto tras refrescar pendientes).
Resultado esperado · "4. Ir a la pestaña del orquestador, para responder ahí con todo el contexto." → no verificable · implementado en supervisar-orca/src/panel.tsx:76-84,103-106, supervisar-orca/src/worker.ts:255-288 (terminal.focus) y supervisar-orca/orca-plugin.json:12; el foco real en Orca requiere el plugin instalado.
Resultado esperado · "5. Ya resuelta saca una pregunta que ya se resolvió por otro lado, sin escribirle al orquestador." → no verificable · implementado en supervisar-orca/src/panel.tsx:107-110, supervisar-orca/src/fuentes.ts:365 (orca orchestration send al run del supervisor) y supervisar/skills/supervisar/scripts/estado:159-166,219; el uso real desde el panel en Orca y el envío real no se probaron.
Resultado esperado · "6. Al abrir, el panel es compacto: cuántas preguntas esperan, proyectos plegables con su contador y una línea por pregunta; un solo estado vacío si no hay ninguna." → no verificable · implementado en supervisar-orca/src/panel.tsx:60-67,93-95,126-168; el renderizado real en pantalla requiere instalar el plugin en Orca.
Restricciones · "El supervisor sigue respondiendo como hoy; una respuesta del panel nunca pisa otra." → cumple · supervisar/skills/supervisar/SKILL.md:39-50 y estado:158-173,214-220 mantienen el protocolo y conservan todas las respuestas en conflicts sin pisar; supervisar-orca/src/worker.ts:194-211 relee antes de enviar y evita reenvíos locales.
Restricciones · "Permisos nuevos del plugin en Orca, push, merge, publicar y borrar piden OK de Denis." → cumple · supervisar-orca/orca-plugin.json:12 y supervisar/orca-catalog.json:37 agregan workspace:write sin instalar ni publicar el plugin (msg_c42177b933b0 pide OK a Denis); sin push, merge ni borrados.
Restricciones · "Denis aprueba intent, spec y plan; después it's all free to go until the entire project is end, en paralelo donde se pueda." → cumple · intent/responder-desde-panel/intent.md:2, spec.md:2 y plan.md:2 en Estado: aceptado; pasos 1-3 integrados desde ramas paralelas (6387291, 79d2c4a, a4ea094).
Fuera de alcance · "Activity Center/celular, cambio de protocolo de mensajes, retomar caídos desde el panel ni imponer decisión: en pestaña" → cumple · ausentes en supervisar-orca/src/ y supervisar/skills/supervisar/.
Preguntas abiertas · "Ninguna, si Denis acepta la propuesta." → cumple · intent/responder-desde-panel/intent.md:2,48-49 aceptado sin preguntas abiertas.
Cambios · "2026-12-11: lista compacta (6), opción más Enviar (2), Ya resuelta (5) y limpieza de orq-? sin pestaña (1)." → cumple · panel.tsx:60-168, fuentes.ts:365 y estado:159-166,202.
Flujo y finalización · "flujo de punta a punta y estado final" → no verificable · estado y estado --json ejecutados contra el inbox real con exit 0; intent/spec/plan en Estado: aceptado; git status --porcelain vacío en 70d93b61dc2aafd3e1cb78fb8add7c94cf3beea1; flujo real en el panel instalado en Orca no verificable sin instalar ni enviar mensajes reales.

## 2026-12-11 · prueba final · run run_cf67684de371 · task_d423fb9988ce

prueba final: aprueba · commit e4572fe29f719b707cbd8fb34de6a2b8a7343e6c
git rev-parse HEAD → exit 0 · SHA esperado
git status --porcelain → exit 0 · vacío
python3 -m unittest supervisar.tests.test_estado → exit 0
cd supervisar-orca && orca plugin test . → exit 0 · comando requerido y suite del paquete
cd supervisar-orca && orca plugin check . --json → exit 0 · valid: true, errors: []
orca plugin validate supervisar/orca-catalog.json → exit 0
python3 supervisar/skills/supervisar/scripts/estado --json → exit 0
python3 supervisar/skills/supervisar/scripts/estado → exit 0
python3 -m unittest discover -s supervisar/tests → exit 0
bash handoff-clear/tests/test_contexto.sh → exit 0
bash orquestar/tests/check.sh → exit 0
bash tests/espejos.sh → exit 0
bash tests/plugin.sh → exit 0
bash tests/readme.sh → exit 0
bash jam-noctura/skills/apagado-seguro/scripts/quien-trabaja.test.sh → exit 0
bash jam-noctura/skills/despertador-limite/scripts/cron-despertar.test.sh → exit 0
claude plugin validate . → exit 0
Estado JSON del inbox real → pasa · 4/4 filas con tipos correctos y pestaña viva; sus tres runs figuran como vivos y ninguno aparece en los grupos de intents duplicados del texto. stderr registró un alta inválida y la salida fue 0.
Opciones en texto del inbox real → pasa · las cuatro preguntas coinciden con los originales de orca orchestration inbox, con 1, 3, 2 y 3 opciones y separador « · ».
Cobertura MUST del plan → pasa · test_estado.py:47,140,173 cubre filtrado, opciones y decisión compartida; worker.test.ts:281,341,372,406,426,477,559 cubre relectura, persistencia, envío, resolución, log y barra; panel.test.tsx:30,54,69,112,140 cubre contador, vacío, filas, expansión y controles; vigia-worker.test.ts:30 cubre la barra por fixtures. Todas las suites pertinentes salieron 0.
Resultado esperado · «solo preguntas que alguien espera» → cumple · estado:190-217,352-354 y comprobación del inbox real; fuentes.ts:48-53 consume la misma lista.
Resultado esperado · «eligiendo una opción y enviando, o con texto libre» → cumple · panel.tsx:87-113 construye ambos controles y muestra pregunta, contexto y remitente; fuentes.ts:364-372 usa reply al msg_id.
Resultado esperado · «la respuesta le llega al orquestador» → no verificable · el arnés comprueba el comando, sin entrega real desde el panel en esta prueba.
Resultado esperado · «verifica que siga abierta y sin otra respuesta; si la hay, muestra ambas y no envía» → cumple · worker.ts:203-226 relee y devuelve las respuestas existentes; panel.tsx:43-56,71-75,99-114 conserva la selección o borrador y muestra el aviso. La carrera posterior a la relectura está registrada como riesgo aceptado en 5c4477e y se muestra como conflicto.
Resultado esperado · «Ir a la pestaña» → no verificable · worker.ts:288-291 llama a terminal.focus y el arnés valida el destino; no hubo foco real desde el panel.
Resultado esperado · «Ya resuelta» → cumple · fuentes.ts:372 envía la decisión exclusivamente al supervisor y estado:157-166,210-217 excluye la pregunta. La acción en Orca instalado queda sin verificación directa.
Resultado esperado · «al abrir, el panel es compacto» → no verificable · panel.tsx:94-98,126-152 y el arnés exhiben contador, pliegues, filas y vacío único; no se comprobó el panel en pantalla.
Restricciones · «el supervisor sigue respondiendo como hoy; una respuesta del panel nunca pisa otra» → cumple · supervisar/SKILL de flujo conserva reply al msg_id (supervisar/skills/supervisar/SKILL.md:40); estado:168-172,202-230 conserva respuestas distintas como conflicto en vez de sustituirlas.
Restricciones · «permisos nuevos del plugin en Orca, push, merge, publicar y borrar piden OK» → cumple · README.md:21 dentro de supervisar-orca documenta aprobación de permisos y plugin check devuelve needsApproval: true. La prueba no instaló ni publicó.
Restricciones · «Denis aprueba intent, spec y plan» → cumple · los tres constan aceptados en línea 2 y los pasos independientes se integraron en 6387291,79d2c4a,a4ea094.
Fuera de alcance · «Activity Center o responder desde el celular; cambiar el protocolo; retomar orquestadores caídos o prevenir decisiones ausentes» → cumple · el panel usa controles locales, fuentes.ts:364-372 mantiene reply y decisión existentes, y panel.tsx:161-165 solo muestra los caídos.
Preguntas abiertas · «Ninguna, si Denis acepta la propuesta» → cumple · intent aceptado y sin pregunta pendiente en el documento.
Cambios · «lista compacta, opción más Enviar, Ya resuelta y limpieza de orq-? sin pestaña» → cumple · componentes y lógica observados en panel.tsx:94-113,126-152, fuentes.ts:372 y estado:208-209; interacción visual en Orca sin verificación directa.
Flujo de punta a punta · «panel → orquestador y resumen del supervisor» → no verificable · lectura del inbox real y pruebas con host simulado ejecutadas, sin mensajes de prueba reales.
Finalización · «artefactos aceptados, plan ejecutado y nada sin commitear» → cumple · intent, spec y plan aceptados; 4/4 en estado para el run de la feature; HEAD solicitado y git status --porcelain vacío al cierre.

## Prueba final (2026-12-12, d53a4a6)

**No aprobada.** REQ-8 pierde de vista el borrador cuando una actualización convierte la pregunta en conflicto durante el envío. REQ-12 omite `code` en el evento de éxito. La prueba real se limitó a lectura y captura.

### Comandos y resultados

- `python3 -m unittest discover -s supervisar/tests` → exit 0, 49 tests, `OK`.
- `bash tests/espejos.sh` → exit 0, seis casos OK: espejos iguales, avance rápido, token ausente, rechazo aislado, configuración inválida y destino duplicado.
- `bash tests/plugin.sh` → exit 0, validadores Claude y suites de `quien-trabaja`, `cron-despertar`, `orquestar`, `handoff-clear` y `supervisar` en verde.
- `bash tests/readme.sh` → exit 0, `OK: root README and 7 folder READMEs verified`.
- `bash tests/supervisar-orca-copia.sh` → exit 0, `ok estado idéntico`, `ok avisos idéntico`.
- `cd supervisar-orca && orca plugin test .` → exit 0, 57/57 tests, 4 archivos.
- `cd supervisar-orca && orca plugin check . --json` → exit 0, `ok: true`, `valid: true`, `errors: []`; sin incidencias ni advertencias del árbol. El host de comprobación mostró el estado de error de listado.
- `claude plugin validate .` → exit 0, `Validation passed with warnings` (versión ausente en marketplace y plugin, icono ausente; hosts de hooks y skills sin declarar).
- `python3 <worktree>/supervisar-orca/scripts/estado --json` → exit 0 en los tres repos. Preguntas/conflictos/caídos: `project-supervisor` (`main`, `3657d04`) 3/1/0; `trading-engine_v3` (`develop`) 0/0/1; `website-personal` (`main`) 0/0/0. stderr registró altas inválidas en los primeros dos repos y éxito en el tercero.
- `orca plugin logs local.supervisar-orca` → último `panel.refresh` a las 20:55:08.449 UTC, `outcome: success`, `projects: 4`, `caidos: 1`, `failures: []`, un `project_directory_missing` en `skipped`.
- `orca plugin shot local.supervisar-orca --panel pendientes --width 420 --out /tmp/claude-1000/s/844899890458/scratchpad/shots/final-lista.png --json` → exit 0, 420 × 925, oscuro, `settled: true`, `errors: []`, `pendingRequests: 0`. Imagen inspeccionada: «Te necesitan 4» = 3 preguntas + 1 conflicto; cuatro filas compactas, distintivo de conflicto, antigüedad de 1d en aviso y «Sin nadie esperando · 1» plegado.
- `cd supervisar-orca && orca plugin shot . --scenario lista --out /tmp/rdp2-final-results/lista.png --json` → exit 1, `invalid_argument`: `src/panel.tsx has no scenarios: add src/panel.check.ts beside it.` El worktree carece de escenarios declarados. Los casos del spec se contrastaron con la captura instalada y los tests indicados abajo.
- Reproducción aislada en `/tmp/rdp2-conflict.SzbqTJ`: en una copia del test «keeps the pending and rejected reply visible when a refresh removes the question», reemplazar el snapshot vacío por un conflicto con el mismo `msg_id` y ambas respuestas. `orca plugin test .` sale 1: al llegar el conflicto desaparece `Input/Respuesta` en vez de quedar deshabilitado durante el envío. Una segunda ejecución, comprobando directamente el estado tras el rechazo, devuelve `null` para el compositor cuando debería mostrar `CSV por ahora`. La copia y su salida quedan en `/tmp`; los tests del repo quedan intactos.

### Resultados esperados del intent

1. Lista solo preguntas vigentes y separa caídos → **cumple** · `test_estado.py:147,487,497,517,542` y captura instalada con caído fuera del contador.
2. Responder con opción o texto y entregar al orquestador → **no verificable** · `panel.test.tsx:51,159,209` y `worker.test.ts:472` comprueban detalle, payload y comando; falta observar el `Re:` real desde Orca instalado.
3. Releer y mostrar ambas respuestas ante rechazo → **no cumple** · la relectura y el rechazo pasan en `worker.test.ts:373,441`; si llega un conflicto con el mismo ID, `panel.tsx:145,182-187` da prioridad al detalle del conflicto y oculta el compositor con el borrador (reproducción aislada).
4. Ir a la pestaña → **no verificable** · `panel.test.tsx:51,197` y `worker.test.ts:613` ejercitan el destino y el caso sin pestaña; falta observar el foco real en Orca.
5. Ya resuelta sin escribir al orquestador → **no verificable** · `panel.test.tsx:51`, `worker.test.ts:526` y `test_estado.py:108` cubren acción, destinatario y exclusión; falta ejecutar la resolución real y releer ambos lados.
6. Lista compacta, detalle navegable y vacío único → **cumple** · captura instalada a 420 px y `panel.test.tsx:31,51,159,209`.
7. El plugin funciona con su copia instalada → **cumple** · copias idénticas, `worker.test.ts:35` ignora el `skillPath` viejo y la captura coincide con el conteo de la feature mientras el checkout principal está en `main`.

### Requisitos del spec

- REQ-1 · **cumple** · `test_estado.py:147,366,437,487,497,542` y captura del filtro en el panel instalado; `supervisar/SKILL.md:41-43` usa el resumen de `estado`.
- REQ-2 · **cumple** · `test_estado.py:54,93,127,239,566,586` y `panel.test.tsx:159` cubren opciones y contexto.
- REQ-3 · **cumple** · captura con N=4, `panel.test.tsx:31` para vacío único y `worker.test.ts:659` para ocultar la barra en cero.
- REQ-4 · **cumple** · filas compactas, proyecto y aviso de antigüedad observados a 420 px; `panel.test.tsx:159` abre la fila y valida truncado y tono.
- REQ-5 · **cumple** · `panel.test.tsx:159` verifica detalle, contexto y ★; `test_estado.py:566` verifica marca y ausencia de marca; controles en `panel.tsx:109-159`.
- REQ-6 · **no verificable** · `panel.test.tsx:51,209` y `worker.test.ts:472,544` cubren compositor, ambos disparadores, validación y comando; falta confirmar la entrega real al `msg_id`.
- REQ-7 · **no verificable** · `panel.test.tsx:51`, `worker.test.ts:526` y `test_estado.py:108` cubren los componentes; falta una resolución real y comprobar la desaparición en ambos lados sin mensaje al orquestador.
- REQ-8 · **no cumple** · `worker.test.ts:373,441,472,506` y `panel.test.tsx:81,117` pasan; la reproducción aislada pierde el compositor y el borrador visibles si el refresh trae un conflicto del mismo ID antes del rechazo.
- REQ-9 · **no verificable** · `panel.test.tsx:51,197` y `worker.test.ts:613`; falta comprobar el foco de la pestaña con una acción en Orca instalado.
- REQ-10 · **cumple** · captura con distintivo y `panel.test.tsx:159` abre el detalle y comprueba las dos respuestas.
- REQ-11 · **no verificable** · `test_estado.py:180,405,598` y `worker.test.ts:441,472` cubren mail y exclusión en arnés; faltan un reply real desde cada lado y la relectura cruzada.
- REQ-12 · **no cumple** · `worker.test.ts:577-606` confirma un evento por intento y ausencia del texto, pero su propio esperado exige `code: undefined` en éxito. `worker.ts:253-269` omite el campo, obligatorio según el spec.
- REQ-13 · **cumple** · `test_estado.py:497,517`, `panel.test.tsx:159` y captura validan filtros, preguntas dentro del grupo, pliegue inicial y exclusión del contador.
- REQ-14 · **cumple** · `tests/supervisar-orca-copia.sh`, `worker.test.ts:35`, resolución de la ruta en `worker.ts:101` y captura instalada con checkout principal en `main`.
- REQ-15 · **cumple** · `panel.test.tsx:51,159,209` verifica contador, anterior/siguiente y avance o vuelta luego de resolver.
- REQ-16 · **cumple** · `test_estado.py:586` y `panel.test.tsx:159,209` muestran opciones sin serie como texto y permiten escribir.
- REQ-17 · **no verificable** · `supervisar/skills/supervisar/SKILL.md:43-48` instruye búsqueda y decisión al propio run; `test_estado.py:598` verifica el efecto de la decisión recibida. Falta observar la búsqueda y el envío reales del supervisor sobre una respuesta dada en la pestaña.

### Resto de la revisión de cierre

- Restricciones · «el supervisor sigue respondiendo como hoy; una respuesta del panel nunca pisa otra» → **cumple** en el contrato probado · `SKILL.md:39-52` conserva reply, `worker.test.ts:373,441` verifica rechazo y `test_estado.py:598` verifica la decisión al propio run.
- Restricciones · «permisos nuevos, push, merge, publicar y borrar piden OK» → **cumple** en esta prueba · solo comandos locales, lecturas y captura instalada; el test de espejos usa repos temporales de archivo.
- Restricciones · «Denis aprueba intent, spec y plan» → **cumple** · los tres están aceptados y el intent cita las aprobaciones de las enmiendas.
- Cambios · «2026-12-11, lista compacta, opción más Enviar, Ya resuelta, limpieza de orq-?» → **cumple** en arnés y captura · resultados 1 y 6, `panel.test.tsx:51`.
- Cambios · «2026-12-12, lista mínima, detalle, filtros, estado propio y decisión del supervisor» → **no verificable** para la decisión real del supervisor · resto cubierto por la captura y los resultados 1, 6 y 7; falta el flujo de REQ-17.
- Fuera de alcance · «Activity Center/celular, cambios de protocolo, retomar caídos o detección automática de respuestas en pestaña» → **cumple** · `panel.tsx:109-163,208-216`, `worker.ts:232-237` y `SKILL.md:43-54`.
- Preguntas abiertas · «Ninguna» → **cumple** · intent aceptado sin decisión abierta en el documento.
- Flujo de punta a punta → **no verificable** · faltan el `Re:` real de una pregunta nueva, comprobar que la fila no vuelve, retirar las dos preguntas de prueba y la comprobación manual de Denis según el plan.
- Finalización → **no cumple** · intent, spec y plan aceptados y base inicial limpia en `d53a4a6`; quedan los incumplimientos y la parte real de la sección «Prueba».

## Prueba final (2026-12-12, ff2b486)
Resultado: aprobada, con lo no verificable abajo.

Corridas (todas verdes): `python3 -m unittest discover -s supervisar/tests` 49 OK; `tests/espejos.sh`,
`plugin.sh`, `readme.sh`, `supervisar-orca-copia.sh` OK; `orca plugin test .` 59/59 (4 archivos);
`orca plugin check . --json` valid, sin errores, `needsApproval: true`; `claude plugin validate .` pasa
con advertencias.

En real (solo lectura): `estado --json` con la copia del plugin da project-supervisor 3 preguntas + 1
conflicto, trading-engine_v3 0 y 1 caído, website-personal 0. Último `panel.refresh`: success, 4
proyectos, 1 caído, `failures: []`. Captura `shots/final-lista.png`: "Te necesitan 4" (3 filas + 1 con
"Conflicto") y "Sin nadie esperando · 1": coincide con 3+1 y con el caído. Sin `panel.check.ts` no hay
escenarios con `--scenario`; los cubren `test/panel.test.tsx` y `test/worker.test.ts`.

Fallas de la prueba anterior (d53a4a6):
- REQ-8, conflicto durante el envío: corregido. `panel.tsx` usa `submittedEntry` para mantener el detalle y
  el compositor mientras envía o hay error, aunque la fila pase a conflicto; test
  `keeps the reply draft and both answers when a conflict arrives during the send / after rejection`.
- REQ-12, evento de éxito sin `code`: corregido. `worker.ts` emite `code: 'sent'` en `panel.responder`;
  el test de log lo afirma (`outcome: success, code: sent`) y que no aparece el texto.

Revisión de cierre
- Resultado 1 (solo lo que alguien espera): cumple. Tests de estado (archivados, reemplazados, caídos, `orq-?`) y N real = 4.
- Resultado 2 (elegir opción y enviar o texto libre, con contexto y orquestador): cumple. Tests de panel y `reply` al `msg_id` en worker. Entrega real: ver no verificable.
- Resultado 3 (releer y mostrar ambas): cumple. Tests de worker y de panel con conflicto.
- Resultado 4 (Ir a la pestaña): cumple en el arnés (`ir-a-pestana`); foco real, no verificable.
- Resultado 5 (Ya resuelta sin escribir al orquestador): cumple. Test `resuelta sends decisión to supervisor run and nothing to orchestrator`.
- Resultado 6 (modelo del Activity Center): cumple en la captura de lista; detalle y estado vacío solo por tests.
- Resultado 7 (sin depender de otra rama): cumple. `tests/supervisar-orca-copia.sh` y test de worker con copia propia.
- REQ-1, 2, 3, 4, 5, 6, 10, 11, 12, 13, 14, 15, 16: cumplen (tests de `test_estado.py`, `worker.test.ts`, `panel.test.tsx`; REQ-3/4/13 además en la captura).
- REQ-7: cumple por test. REQ-8: cumple (arriba). REQ-9: cumple en el arnés.
- REQ-17: cumple por texto de `SKILL.md` (líneas 45-46, 109) y test de decisión; no hay test que ejecute al supervisor.

No cumple: ninguno.
No verificable: (a) envío real desde el panel (`orca plugin shot --act` sobre una pregunta nueva: llega el `Re:` y la fila no vuelve); (b) foco real de pestaña; (c) detalle, estado vacío y compositor en pantalla con Orca abierto (falta `panel.check.ts` o una persona); (d) REQ-17 con `orca search` real; (e) la prueba manual de Denis. Pendiente del plan: retirar con `decisión:` las dos preguntas de prueba viejas ("prueba del panel 1/2", aún en la lista).

## Prueba manual de Denis (2026-12-13, dc473bf)
Resultado: aprobada. Denis respondió desde el panel instalado en dc473bf; cada envío dejó
`panel.responder` outcome=success code=sent en `orca plugin logs` y `estado` dio la pregunta por respondida:
- [prueba del panel 1] (msg_9f13c11aacd7): «b) opción dos, con coma; y punto y coma», tocando la opción y Enviar.
- [prueba del panel 2] (msg_5682d6f8b026): «a) ok»; antes, «Ir a la pestaña» dio `panel.focus` focused=true.
- Pregunta de merge (msg_96e017710269): «a) todo bien, mergeá y pusheá», con su captura del detalle
  (barra «← Pendientes 1/1 ˄ ˅», título, contexto como ruta en código, opciones).
Retiradas las dos preguntas de prueba: quedaron respondidas desde el panel, sin `decisión:`.
Sin prueba manual: «Ya resuelta» (Denis respondió la prueba 2 en vez de marcarla); la cubren los tests.

## Revisión de cierre (2026-12-13, d5c730e)

Suites: unittest 50 OK; tests/*.sh todos ok (espejos, plugin, readme, supervisar-orca-copia); `orca plugin test .` 84/84 (4 archivos); `orca plugin check . --json` ok:true, valid:true, errors:[]. `git status --short` vacío (rama feat/responder-desde-panel en d5c730e, no main).

- Resultado 1 · "solo preguntas que alguien espera: deja fuera … cierre:, reemplazados, archivados, sin alta cuya pestaña ya no existe … caídos van aparte" → cumple · scripts/estado:139,197-230 (replaced, cierre), 330-342 (is_archived), 230 (sin run ni terminal), 253 (fallen); panel.tsx:345 pliega «Sin nadie esperando · 1» sin sumar; captura en vivo: «Nadie te necesita» + 1 caído; `estado --json` questions:0. Los casos de filtrado salen de unittest, no de datos vivos.
- Resultado 1 (resumen del supervisor) · "en el panel y en el resumen del supervisor" → cumple · SKILL.md:54,66-68 usa `estado` (mismo filtro).
- Resultado 2 · "elegir opción y enviar, o texto libre, ver pregunta completa, opciones, contexto, orquestador; reply al msg_id" → cumple · panel.tsx:140-270 (Markdown de la pregunta, contexto, opciones, Input+Enviar, orquestador), worker.ts:240 `orca orchestration reply`; tests de worker/panel pasan.
- Resultado 3 · "verifica que siga abierta y sin otra respuesta; si la hay, muestra ambas y no envía" → cumple · worker.ts:196-224 relee estado, rechaza con «Ya tiene respuesta(s): …. La tuya no se envió.»; panel.tsx:225-238 muestra Supervisor/Pestaña en conflicto y bloquea Enviar.
- Resultado 4 · "Ir a la pestaña del orquestador" → cumple · panel.tsx:150-183, worker `ir-a-pestana`; avance.md:180 `panel.focus focused=true`.
- Resultado 5 · "Ya resuelta saca la pregunta sin escribirle al orquestador" → cumple · panel.tsx:255-268 + worker.ts action 'resuelta' envía `decisión:` solo al run del supervisor; test "responder resuelta sends decisión to supervisor run and nothing to orchestrator". Sin prueba manual (avance.md:184).
- Resultado 6 · "al abrir, cuántas te necesitan y una línea por pregunta (orquestador, inicio, antigüedad), agrupadas por proyecto; detalle con contexto, recomendada marcada, caja, anterior/siguiente; un solo estado vacío" → cumple · panel.tsx:317 «Te necesitan N», QuestionRow 120-140, grupos por proyecto 340-344, Detail con ícono star «Recomendada» (:221-229), caja :240, IconButtons Anterior/Siguiente :191-193, EmptyState único :338 (visto en captura).
- Resultado 6 ("opciones numeradas") → no verificable · el panel no numera: muestra el texto de cada opción tal cual (panel.tsx:221); la numeración depende de que la pregunta traiga «a)/b)» (avance.md:179 lo muestra así). No vi una lista con preguntas reales en pantalla: las capturas en vivo (cierre-lista.png/cierre-lista2.png) solo muestran estado vacío, por no haber preguntas abiertas.
- Resultado 7 · "funciona con lo que trae instalado, sin depender de otra copia" → cumple · `diff supervisar-orca/scripts/estado supervisar/.../estado` idéntico; tests/supervisar-orca-copia.sh ok; el panel vivo lee 4 proyectos y refresca con outcome=success (orca plugin logs, panel.refresh).
- Restricción 1 · "el supervisor sigue respondiendo como hoy; una respuesta del panel nunca pisa otra" → cumple · worker.ts:196-224 (answered/sending/relectura previa al envío; conflicto no envía); SKILL.md sin cambio de protocolo de respuesta. Carrera entre relectura y envío no probada en vivo.
- Restricción 2 · "permisos nuevos, push, merge, publicar y borrar piden OK" → no verificable · el manifiesto es válido y trae capacidades (workspace:write, etc.), pero no hay forma de comprobar desde el repo qué OK dio Denis; avance.md:181 menciona un merge aprobado por él.
- Restricción 3 · "Denis aprueba intent, spec y plan" → cumple · los tres en `Estado: aceptado` (head de cada archivo).
- Cambios 2026-12-11 · "lista compacta (6), opción más Enviar (2), Ya resuelta en vez de descartar (5), limpieza de orq-? sin pestaña (1)" → cumple · estado:230 (sin run ni terminal → fuera), panel.tsx según puntos 2, 5, 6.
- Cambios 2026-12-12 · "lista mínima y detalle (6), fuera archivados y caídos (1), plugin trae su copia de estado (7), supervisor deja decisión: al ver respuesta en pestaña" → cumple · estado:330-342 y 253; copia idéntica; SKILL.md:56-57 y :129 (`decisión:`).
- Cambios 2026-12-12 · "Also check it when the questions are old or already responded" → cumple · panel.tsx:116 isOld (tono warning >1 día); responder rechaza «ya respondida» (worker.ts:197, 217).
- Fuera de alcance · "Activity Center/celular; cambiar protocolo; retomar caídos; detectar respuesta en pestaña" → cumple · no hay API de Activity Center en panel.tsx/worker.ts, los caídos solo se listan (panel.tsx:345-355, sin acción), el protocolo (alta/pregunta/decisión/cierre) no se tocó, nada detecta solo respuestas en pestaña.
- Preguntas abiertas · "Ninguna" → cumple · sección dice «Ninguna»; avance.md:176 prueba aprobada sin pendientes.
- Finalización · intent, spec y plan `Estado: aceptado`, nada sin commitear → cumple · intent.md:2 aceptado; head spec.md y plan.md `Estado: aceptado`; `git status --short` vacío.
- Flujo de punta a punta · prueba manual de Denis (avance.md:176-184) contrastada con logs → no verificable · `orca plugin logs local.supervisar-orca` solo conserva panel.refresh/vigia.refresh recientes; 0 líneas `panel.responder` o `panel.focus`, así que no puedo cruzar los outcome=success code=sent que declara avance.md. Los tests de worker cubren esos eventos (84 pasan) y el panel vivo refresca bien.
- Observación (fuera del intent) · `estado --json` corrido aquí dio outcome "degraded" con 2 `invalid_registrations` (msg_02b1d7f54a96, msg_8cb0b3300f2c); no afecta preguntas (questions:0) pero conviene mirarlo.

No cumple: ninguno.
No verificable: Resultado 6 "opciones numeradas" (el panel no numera; no vi una lista con preguntas reales); Restricción 2 (OK de Denis a permisos/push/merge); flujo de punta a punta contra logs (no quedan panel.responder/panel.focus en `orca plugin logs`).

Completado por el orquestador (los tres "no verificable" de arriba):
- Resultado 6 ("opciones numeradas … con la recomendada marcada") → cumple · las opciones conservan la serie del orquestador como texto: la captura de Denis del detalle de msg_96e017710269 muestra «a) todo bien…» y «b) falló el punto…»; `orca plugin check . --json` dibuja el escenario `detalle` con «b) Últimos doce meses», ícono `star` y «Recomendada». La ★ no se vio con una pregunta real (la de merge escribió «recomendada si…», fuera del formato).
- Restricción 2 ("push, merge … piden OK") → cumple · merge y push con el «a) todo bien, mergeá y pusheá» de Denis (msg_55f70b01f64d, en el inbox de run_cf67684de371); la reinstalación desde `main` pidió aprobación por cambiar de carpeta, con los mismos permisos, y era parte de esa opción a); los worktrees borrados eran de workers, mergeados y limpios (directiva msg_2a37516020f2).
- Flujo de punta a punta → cumple · el inbox de run_cf67684de371 conserva los `Re:` enviados desde el panel: msg_41a23bb0028f «a) ok», msg_59a51562d9dc «b) opción dos, con coma; y punto y coma» y msg_55f70b01f64d; `estado` ya no lista esas preguntas. Los `panel.responder` code=sent los vi el 2026-12-13 antes de que el log rotara.
- Observación: msg_8cb0b3300f2c era un alta mía mal formada (sin `proyecto:`); la reemplaza msg_d244288892a6.

No cumple: ninguno. No verificable: ninguno.

## 2026-12-13 · prueba final · run run_8b9858896110 · task_9ccd5442c0b5

prueba final: aprueba · commit 227e23e9333158f6bb49181ac8e0c07808644b27
git rev-parse HEAD → exit 0 · SHA esperado al inicio y al cierre
git status --porcelain → exit 0 · vacío al inicio y al cierre
supervisar-orca: orca plugin test . --json → exit 0 · 88/88
supervisar-orca: orca plugin check . --json → exit 0 · ok=true, valid=true, errors=[]
orca plugin validate supervisar/orca-catalog.json → exit 0
git clone https://github.com/Ranteck/supervisar-orca.git /tmp/dragonfish-catalog.D7ddBe → exit 0
supervisar: SUPERVISAR_ORCA_REPO=/tmp/dragonfish-catalog.D7ddBe python3 -m unittest discover tests → exit 0 · 50/50
bash tests/espejos.sh → exit 0
bash tests/plugin.sh → exit 0
bash tests/readme.sh → exit 0
bash tests/supervisar-orca-copia.sh → exit 0
Un toque hace un solo responder exacto, avisa y abre la siguiente → pasa · supervisar-orca/test/panel.test.tsx:58-73,469-479
Con borrador, se envía la opción tocada → pasa · supervisar-orca/test/panel.test.tsx:88-99
Envío fallido muestra error y permite volver a tocar → pasa · supervisar-orca/test/panel.test.tsx:132-154
Opción de más de 500 caracteres o con tab llega intacta a responder y conserva borrador ante rechazo → pasa · supervisar-orca/test/panel.test.tsx:105-125
Etiqueta, ambos placeholders y README del flujo de un toque → pasa · verificación de solo lectura con aserciones, resultado renderizado de detalle en plugin check y rama sin opciones contrastada en supervisar-orca/src/panel.tsx:225,245 y supervisar-orca/README.md:7
Resultado 1 · «solo preguntas que alguien espera» → cumple · filtros y resumen sin diferencias respecto de d5c730e; avance.md:190-191, unittest y panel en verde.
Resultado 2 · «opción o texto libre con pregunta, contexto, orquestador y reply al msg_id» → cumple · panel.tsx:140-270, worker.test.ts:472 y prueba manual aportada msg_66413488c7e3.
Resultado 3 · «relee, muestra ambas respuestas y evita otro envío» → cumple · worker.ts:196-224 y tests de conflicto durante el envío y tras el rechazo.
Resultado 4 · «Ir a la pestaña» → cumple · panel.tsx:182, test de foco y evidencia manual previa en avance.md:180,194.
Resultado 5 · «Ya resuelta sin escribirle al orquestador» → cumple · panel.tsx:255-262 y worker.test.ts:526.
Resultado 6 · «lista compacta por proyecto, detalle, recomendada, navegación y vacío único» → cumple · árboles de plugin check, panel.tsx:188-193,225-245,316-345 y avance.md:196,215 para opciones numeradas vía texto.
Resultado 7 · «funciona con lo que trae instalado» → cumple · worker.test.ts:35 y tests/supervisar-orca-copia.sh.
Restricción 1 · «el supervisor sigue respondiendo como hoy y una respuesta del panel nunca pisa otra» → cumple · protocolo sin diferencia respecto de d5c730e y relectura en worker.ts:196-224.
Restricción 2 · «permisos nuevos, push, merge, publicar y borrar piden OK» → no verificable · avance.md:216 documenta la aprobación previa; manifiesto y permisos sin diferencias, no audité las autorizaciones operativas nuevas.
Restricción 3 · «Denis aprueba intent, spec y plan» → cumple · los tres artefactos constan como aceptados en línea 2.
Cambios 2026-12-11 · «lista compacta, Ya resuelta y limpieza de orq-? sin pestaña» → cumple · avance.md:190,195,202 y suites verdes; el mecanismo de envío quedó sustituido en la enmienda del 13.
Cambios 2026-12-12 · «lista mínima y detalle, archivados y caídos, estado incluido y decisión del supervisor» → cumple · avance.md:203-204, copia idéntica y pruebas vigentes.
Cambios 2026-12-13 · «un toque envía y el campo queda para otra respuesta» → cumple · panel.tsx:225-249, escenarios de envío y README.md:7.
Cambios 2026-12-13 · «riesgo aceptado: el toque equivocado se corrige en la pestaña» → cumple · intent.md:75-78, envío inmediato en panel.tsx:229 y acceso a la pestaña en panel.tsx:182.
Cambios 2026-12-13 · «descartados deshacer y responder desde la lista» → cumple · confirmación tras envío en panel.tsx:97-100 y fila de lista que solo navega al detalle en panel.tsx:135.
Fuera de alcance · «Activity Center, celular, protocolo, retomar caídos y detectar respuestas en pestaña» → cumple · avance.md:205 y diff de implementación respecto de d5c730e limitado a panel.tsx.
Preguntas abiertas · «Ninguna» → cumple · intent.md:55-56.
Flujo de punta a punta · «envío con un toque» → cumple · evidencia manual aportada de Denis, msg_66413488c7e3, «a) funciona con un toque» y captura «Enviado a orq-responder-desde-panel».
Finalización · «artefactos aceptados, plan ejecutado y árbol limpio» → cumple · plan.md:88-110, commits 52406b1, a754db3, 1415c8e y 227e23e, suites verdes, prueba manual aportada y git status --porcelain vacío. Revisión de solo lectura sin escribir avance.md.
