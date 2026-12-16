
## 2026-12-16 · prueba final · run run_0bd14b1acb1b · task_0140192f0b4d

prueba final: aprueba · commit 6b6cfb8c7d3d19bafb96fc3ff5e1747a35f55cc7
git rev-parse HEAD && git status --porcelain → exit 0 (HEAD 6b6cfb8c7d3d19bafb96fc3ff5e1747a35f55cc7, limpio)
cd supervisar-orca && orca plugin test . --json → exit 0 (315 tests, 315 pass, 0 fail)
cd supervisar-orca && orca plugin check . --json → exit 0 (valid: true, 0 errors, incluye un-proyecto-plegado)
escenario tests 315+ y plegado → pasa (315 pass, 0 fail; incluye test/adversario-plegado.test.tsx y tests de plegado en test/panel.test.tsx)
escenario plugin check y un-proyecto-plegado → pasa (valid: true, errors: [], summary incluye "Heading \"Te necesitan 3\"", "List \"alpha\": 3 item(s)")
escenario diff público sin nombres reales ni secretos → pasa (git diff c9b4ba0 HEAD -- supervisar-orca/ sin nombres reales, rutas personales ni secretos)
escenario plegado solo en panel.tsx → pasa (git diff --stat c9b4ba0 HEAD -- supervisar-orca/src/worker.ts supervisar-orca/src/bot-worker.ts supervisar-orca/src/fuentes.ts supervisar-orca/src/protocol.ts vacío)
python3 -m unittest discover -s supervisar/tests → exit 0 (167 tests, OK, expected failures=8)
sh orquestar/tests/check.sh → exit 0
bash handoff-clear/tests/test_contexto.sh → exit 0
bash tests/plugin.sh → exit 0
bash tests/readme.sh → exit 0
bash tests/espejos.sh → exit 0
bash tests/supervisar-orca-copia.sh → exit 0
Revisión de cierre:
Resultado esperado · "en el panel, las preguntas se agrupan por proyecto y se pliegan los grupos que no interesan; siguen visibles, con su cantidad" → cumple · supervisar-orca/src/panel.tsx:746-752 agrupa cada proyecto en Collapsible con "${project.name} · ${entries.length}", ocultando List al plegar; verificado en test/panel.test.tsx, test/adversario-plegado.test.tsx y escenario un-proyecto-plegado.
Restricciones · "Vale solo en el «Panel de Orca», elegido por Denis; el bot de Orca y Telegram no cambian." → cumple · git diff --stat c9b4ba0 HEAD -- supervisar-orca/src/worker.ts supervisar-orca/src/bot-worker.ts supervisar-orca/src/fuentes.ts supervisar-orca/src/protocol.ts vacío; solo cambian panel.tsx, panel.check.ts, tests y README.
Restricciones · "Siguen valiendo los REQ de responder-desde-panel, bot-supervisor, descartar-conflictos y panel-claridad, y las 8 reglas de diseño de panel-claridad (tarea-critica.md)." → cumple · 315/315 tests verdes en orca plugin test y valid: true en los 11 escenarios de orca plugin check; panel.tsx:706-765 conserva BotSettings abajo, QuestionRow, Notice, Switch y tonos sin controles entre título y cola.
Restricciones · "Solo componentes del kit de Orca. Repo público: tests con nombres inventados." → cumple · panel.tsx:1-3,748 usa Collapsible de 'orca'; git diff c9b4ba0 HEAD -- supervisar-orca/ sin nombres reales de proyectos, rutas personales ni secretos.
Restricciones · "Ningún test se afloja; los que cambian dicen por qué pedido." → cumple · git diff c9b4ba0 HEAD -- supervisar-orca/test/panel.test.tsx agrega tests nuevos y en 4 existentes solo acota el selector al Collapsible correspondiente manteniendo todas las aserciones.
Fuera de alcance · "El bot de Orca, Telegram y estado." → cumple · worker.ts, bot-worker.ts, fuentes.ts, protocol.ts y scripts estado/avisos sin cambios (tests/supervisar-orca-copia.sh OK).
Fuera de alcance · "Ocultar un proyecto del todo o dejar de recibir sus preguntas: un grupo plegado sigue a la vista con su cantidad." → cumple · panel.tsx:744-752 renderiza todo grupo con entries.length > 0 aunque esté plegado y no muestra EmptyState mientras haya grupos plegados.
Preguntas abiertas y Cambios · "4 preguntas abiertas resueltas en spec.md (msg_ef3a4a3a175c, a)" → cumple · intent/panel-proyectos/spec.md:13-24 define REQ-4 a REQ-7, implementados en panel.tsx:25,213-221,647-661,693-713,744-752.
Flujo de punta a punta · "plegar, persistir, recibir pregunta, contar solo desplegadas y responder saltando plegadas" → cumple · cubierto y verde en orca plugin test (test/panel.test.tsx y test/adversario-plegado.test.tsx) y orca plugin check.
Usuarios y sistemas afectados · "Denis, en el «Panel de Orca» (~390 px)" → no verificable · el renderizado visual e interacción en el Orca real de Denis a 390 px no es observable desde este entorno.
Finalización · "intent, spec y plan en Estado: aceptado, plan hecho y nada sin commitear" → cumple · intent/panel-proyectos/{intent,spec,plan}.md en Estado: aceptado, plan.md actualizado con los archivos tocados y git status --porcelain vacío en 6b6cfb8c7d3d19bafb96fc3ff5e1747a35f55cc7.

## 2026-12-16 · prueba manual de Denis

Pregunta `msg_2281e6cf7287`, respuesta `msg_8c72bd241319`: "a) Bien: el grupo plegado sigue plegado al reabrir, muestra su cantidad y no suma al título; archivá". Resuelve el `no verificable` de la prueba final (el panel en el Orca real), con el plugin instalado en contentHash `824f04b…`.

## 2026-12-16 · entrega

Merge a `main`: previo `bbdf1e025d733a8a5825534cb2f645315a31a512`, nuevo `35202de80db620c5daa767909751d96ef086f53a` (fast-forward, prueba final en `6b6cfb8`). El plan es anterior a «Entrega y vuelta atrás»: solo merge. Plugin instalado actualizado (contentHash `824f04b…`, igual al catálogo). Registro de la prueba manual y archivo entraron en `bcfb395`.
