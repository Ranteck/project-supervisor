# Avance: panel-reabrir

## 2026-12-22 · traspaso · sesión eafa0afd-e574-40b6-9dbd-ae2a72411b3b

Run `run_65ac91c463f9`. Intent, spec y plan aceptados por Denis en el panel (`msg_35dac60d96d5`, `msg_d4c0a51ee8d2`, `msg_fdabecc17936`). No hay código escrito ni workers lanzados.

**Decisiones de Denis:**
- Botón después de responder: también cuando pasa sola a la siguiente (`msg_5770361bd89a`, a). Reemplaza «avisa solo si falla» del 16/12.
- Al reabrir, la sesión retoma sola y gasta cuota.
- Reabrir no tiene tope de tiempo (chat, 2026-12-22). Los 2 s son solo para responder: los 1,5 s que se le mostraron eran de la terminal que se abre al responder.
- Los tres audits van sobre el último commit que se instala, incluido `b6b8fef` (`msg_fdc2230abfb9`). El OK para cambiar esa línea de «Entrega» del `CLAUDE.md` está en `msg_5770361bd89a`.
- Orden de las preguntas sumado a esta entrega (`msg_df822dcbf8e0`, aprobado con el plan).

**Descartes:**
- Una sola terminal para verificar y enviar: medida, da más de 2 s.
- `agent.resume` de Orca: pide un permiso nuevo (`agent:launch`), elige la cuenta por su lado y no lleva effort. Se usa `terminal.create`.
- Limitarse a la lista de caídos para saber si una sesión vive: tarda hasta 60 s en actualizarse. Se busca la sesión con `agents.list`.

**Comprobado:**
- `claude --resume` funciona desde la carpeta principal con el worktree borrado (repo descartable, Haiku). Con `menu-canales`, no probado.
- El worker es un proceso Node sin restricciones; con su mismo entorno, `estado --pregunta` tarda 0,4 s y `orca` 0,03 s. Hay que sumar `$ORCA_USER_DATA_PATH/linux-orca-cli-shim` al `PATH`.
- Causa del desorden: `order()` de `estado` desempata por id. Los mensajes del inbox traen `sequence`.

**Hallazgo incluido en la tarea 2:** `responder` sale con 3 cuando no sabe si envió, y el panel lo muestra como «No se envió».

**Lo próximo:** lanzar las tareas 1, 2 y 5 en paralelo, cada una en su worktree; al integrarlas, la 3 y la 4.

## 2026-12-22 · ejecución · pasos 1 y 2

- Paso 1 aceptado (`872dc1d`). Con los cuatro mensajes reales de Denis, el orden queda 1/4 a 4/4.
- Paso 2 no aceptado (`924c7ab`): con el entorno del plugin, `orca orchestration reply` y `send` fallan con `no_active_sender_terminal`. El plan dio por bueno el envío sin terminal porque se había medido `orca` con lecturas, no con un envío.
- Cambio técnico respecto del plan, sin tocar requisitos: la verificación va sin terminal; para enviar se abre una terminal propia solo como remitente y el envío corre en un proceso, sin esperar la shell. Medido desde el CLI: crear 0,18 a 0,22 s, enviar 0,07 a 0,10 s, cerrar 0,4 s; `estado` completo, 0,66 s. Falta medirlo con el panel instalado (REQ-9).
- `plan.md` se actualiza con lo construido antes de la revisión de cierre.

## 2026-12-22 · traspaso · sesión aa0fdbeb-3b80-4258-96f1-83f29abbf9ea

Pasos 1, 2, 3 y 5 aceptados e integrados en `feat/panel-reabrir` (`f4d0073`), sin pushear. Motivo del traspaso: 30 % de contexto.

- **Paso 2:** el arreglo (`52d1a7a`) abre una terminal propia, sin comando, como remitente. El `orca` falso ahora rechaza envíos sin remitente.
- **Paso 3** (`258b183`): revisado contra los tipos de Orca. `agents.list` da el `sessionId` que sirve para retomar; `terminal.create` no tiene opción para que la pestaña sobreviva, y los tipos dicen que dura hasta que el plugin se deshabilita o se elimina.
- **Paso 4, en curso:** tarea `task_6cd4f0b42bf6`, `ctx_6dbc6e165dd2`, worktree `panel-reabrir-p4` (desde `e9984ac`). Agrega a `protocol.ts` las mismas líneas que el paso 3: si hay conflicto, valen las que ya están.
- **Paso 6:** `feat/segundo-plano` no está en `main`.

**Comprobado:** en `e9984ac`, 441 tests del plugin; en la rama del paso 3, 457, más los 77 de `estado`, `plugin check`, copias y README. Después de integrar el paso 3 no se volvió a correr la suite. Para correrla sin riesgo, `ORCA_USER_DATA_PATH` apunta a una carpeta con un `orca` falso que deja una marca si lo llaman.

**Hallazgos abiertos:**
- «Enviado a …» muestra la respuesta entera (hasta 500 caracteres) en la caja de abajo: mirar a 320 px si tapa las opciones.
- Con el aviso y el encabezado a la vista hay dos botones «Ir a la pestaña» con el mismo nombre accesible: decidirlo en los audits.

**Riesgos aceptados:**
- Si una señal mata al `orca` que lanza `responder`, sale 1 y el panel dice «No se envió». Es raro y viene de antes.
- Si no se puede leer la carpeta de conversaciones de un perfil (permisos), el proyecto entero muestra ese error, también al responder.

**Lo próximo:** revisar e integrar el paso 4. Después, lo de «Antes de la prueba final» del plan: suites completas, un agente nuevo que intente romper el cambio, `/code-review medium`, `review-pr`, la línea de «Entrega» del `CLAUDE.md`, `main` integrado, los tres audits sobre el último commit y el release fijado. Actualizar `plan.md` con lo construido en el paso 2. Al final, la prueba final.

## 2026-12-22 · revisión e integración · sesión f233888c-4c67-4016-928a-07b0aeec9e65

- **Paso 4** aceptado (`28202b1`, integrado en `8dbd458`). `main` integrado en `9ebb0c2`: solo documentos.
- **Revisiones sobre `a7f8c88..8dbd458`:** `/code-review medium` y `review-pr` (`r_3f039641b404`), y un adversario nuevo con Codex (`r_d17da9201f50`, aprobado con cambios). Lo importante: `effort` se perdía y todo se reabría en `high`; la pestaña recordada podía ser una shell sin Claude u otra sesión; una sesión viva en otro proyecto o en un workspace recién creado se abría dos veces; y una apertura sin confirmar permitía abrir otra.
- **Arreglos** integrados en `9939ca1` (`task_cbdec1b0e7a4`), con los tests del adversario. En esa rama: `orca plugin test`, `orca plugin check`, `readme.sh` y las copias, en verde.
- La pestaña recordada vale 60 s mientras Orca no informa un agente adentro. Falta comprobar con el panel instalado que la sesión reabierta aparece antes en `agents.list`.

**Riesgos aceptados:**
- Si se tocan varias filas seguidas, las aperturas van de a una y la última puede decir que tardó demasiado aunque después se abra.
- Un envío que tarda más de 23 s queda como «Puede que haya llegado».
- Si se cierra y se vuelve a abrir el panel mientras reabre, la fila no dice «Abriendo…». El worker igual no abre otra. Se descartó el test del adversario que lo pedía.

**Pendiente:** los tres audits (corren sobre `9939ca1`), fijar el release y la prueba final. Las capturas a 320 px van después del merge: `orca plugin shot --scenario` pide la ventana de Orca oculta.

**Audits sobre `9939ca1`** (`r_43bf44e011d7`): Unslop Anything, Unslop e Impeccable (17/20), los tres «aprobado con cambios». Las suites completas dieron 0 salvo `test_catalogo` en `plugin.sh`, que falla hasta fijar el release. Los cambios que piden van en el worktree `panel-reabrir-audits`. Al integrarlos: suites, los tres audits de nuevo solo sobre ese diff y el release.
- Resuelto: «Enviado a …» se recorta a 90 caracteres y su botón dice «Ir a la pestaña de <orquestador>».
- Riesgo aceptado: la fila entera de «Pestaña cerrada» es un botón, así que un clic al leerla la reabre; los errores no se anuncian a un lector de pantalla porque Orca no da esa opción.

## 2026-12-22 · traspaso · sesión f233888c-4c67-4016-928a-07b0aeec9e65

Pasos 1 a 5 aceptados, con los arreglos de las revisiones y de los audits integrados en `a1de1f8`, sin pushear. No queda ningún worker trabajando ni preguntas abiertas. Motivo del traspaso: 30 % de contexto.

**Comprobado en `a1de1f8`:** `orca plugin test`, `orca plugin check`, `tests/readme.sh` y las copias, en verde. Las suites completas (Python, `plugin.sh`, `espejos.sh`) no se repitieron ahí: `espejos.sh` corrió en `8dbd458`; el resto, en `9939ca1`.

**Decisiones:**
- Una pestaña recordada con otra sesión adentro se olvida y se abre la original. Sin agente a la vista, cuenta como viva 60 s.
- El botón del aviso dice «Ir a la pestaña de <orquestador>», no «contestada»: conserva las palabras de REQ-8.
- Descartes de los audits: precisar los 7 días y acortar el título de las opciones. Son textos anteriores a este cambio y no fallan.

**Lo próximo:**
1. Los tres audits, solo sobre `git diff 9939ca1..a1de1f8 -- supervisar-orca`: la regla de Denis los pide sobre el último commit que se instala. Solo lectura, en agentes nuevos.
2. Paso 6: si `feat/segundo-plano` sigue fuera de `main`, REQ-6 va a `intent/deuda.md`, como dice el plan. Su paso en Orca (`task_518125144698`) queda sin hacer: cerrarlo diciendo por qué.
3. Poner `plan.md` al día con lo construido en los pasos 3 a 5, si algo cambió.
4. Fijar el release en `supervisar/orca-catalog.json` y correr las suites completas, en paralelo.
5. Prueba final, merge, y lo de «Después del merge» y «Comprobación» del plan.

**Para la comprobación con el panel instalado:** capturas a 320 px con `orca plugin shot` sobre el plugin instalado (con `--scenario` pide la ventana oculta); mediana de `duration_ms`; reabrir `menu-canales`; que la sesión reabierta salga en `agents.list` antes de 60 s; y si Orca deja la terminal abierta cuando Claude se cierra.

**Limpieza del final:** los workers terminados de este run figuran sin `released`; pararlos con `worker-stop`. Sus worktrees ya no existen.

## 2026-12-22 · cierre de los audits y release · sesión 535e38c8-cdde-4282-98f2-61896ad32f7a

- **Audits sobre `9939ca1..a1de1f8`** (`r_a6000b36f453`): Unslop, aprobado; Unslop Anything e Impeccable (18/20), aprobados con el mismo cambio: el botón del aviso no entraba a 320 px con nombres largos. Ahora dice «Ir a su pestaña» (`584b5d3`). `orca plugin test` (487) y `check`, en verde.
- **Repaso de ese arreglo:** Unslop Anything e Impeccable (20/20), aprobado; Unslop pidió otro rótulo, porque «su» se podía leer como la pestaña de la pregunta siguiente. Quedó «Ir a la pestaña contestada» (`d145327`), sin el nombre del orquestador, que ya está en el texto del aviso. Reemplaza la decisión anterior de no usar «contestada».
- **Paso 6:** `feat/segundo-plano` sigue fuera de `main`; REQ-6 pasó a `intent/deuda.md` y su paso en Orca quedó cancelado.
- Release fijado en `supervisar/orca-catalog.json` sobre `d145327`.
- **Los tres audits sobre el código que se instala (`d145327`):** aprobado, sin cambios (`r_388599eb34c4`). El botón mide unos 215 px de los 274 disponibles a 320 px; es una estimación, se mira con el panel instalado.

## 2026-12-22 · prueba final · run run_65ac91c463f9 · task_c80c15867fe4

prueba final: aprueba · commit 023c3ecfb3538cec5c28665bbbc338d7f36c4f01
git rev-parse HEAD y git status --porcelain → exit 0; SHA exacto y estado vacío antes y después.
python3 /home/denis/Proyectos/project-supervisor/supervisar/skills/supervisar/scripts/grafos → exit 0; ambos índices creados y consultados.
orca plugin test . (supervisar-orca/) → exit 0; 487/487.
orca plugin check . (supervisar-orca/) → exit 0; escenarios renderizados.
python3 supervisar/tests/test_estado.py → exit 0; 77 tests.
python3 supervisar/tests/test_adversario_reabrir.py → exit 0; 2 tests.
python3 -m unittest discover -s supervisar/tests -p test_catalogo.py → exit 0; 2 tests.
bash tests/readme.sh → exit 0.
bash tests/supervisar-orca-copia.sh → exit 0; cinco scripts idénticos.
REQ-1 y REQ-3 → pasa; panel.test.tsx:3319 y reabrir.test.ts:92-114, una sola terminal con perfil y sesión originales, foco y reutilización de sesión viva.
REQ-2 → pasa; reabrir.ts:132-134 y reabrir.test.ts:98, run-use, supervisar, mensajes sin leer, alta y continuación.
REQ-4 → pasa; reabrir.test.ts:129-135 y reabrir.ts:124-138, fallback a principal con aviso.
REQ-5 → pasa; reabrir.test.ts:136-146 y panel.test.tsx:3388, tres motivos, cero aperturas.
REQ-6 → pasa; intent/deuda.md:15; git merge-base --is-ancestor feat/segundo-plano main devolvió 1.
REQ-7 y REQ-8 → pasa; panel.test.tsx:3188-3308, foco durante envío único, confirmación Enviado a y botón Ir a la pestaña contestada dirige a term_one; sin pestaña no hay botón y sin éxito no hay aviso.
REQ-9 → pasa; instrumentación: worker.test.ts:863-883 y 1040-1052, duration_ms y transport; 956-969 verifica sin terminal ni reply si ya respondida, y 846-852 comprueba una única terminal remitente en envío confirmado. Mediana real ≤2000 ms: no verificable antes del merge.
REQ-10 → pasa; worker.test.ts:956-969, cero replies y aviso explícito.
REQ-11 → pasa; test_estado.py:55-70, cuatro IDs inversos con timestamp idéntico salen por sequence; panel.tsx:925,958 conserva el orden en empate.
bash tests/plugin.sh → exit 0; validaciones y suites de todos los paquetes incluidas, supervisar 441 tests (10 fallos esperados preexistentes).
bash tests/espejos.sh (timeout 25m) → exit 0; seis comprobaciones, espejos temporales.
python3 -m unittest discover -s ai-native-sdlc/tests → exit 0; 26 tests.
orca plugin test . (suite completa, segunda ejecución en supervisar-orca/) → exit 0; 487/487.
Aislamiento ORCA_USER_DATA_PATH → pasa; shim falso sin marca, sin reaperturas, respuestas, instalaciones ni actualizaciones reales.
Entrega y vuelta atrás → pasa; plan.md:137-142 contiene los cinco campos completos.
Antes de la prueba final → pasa; suites 0, adversario r_d17da9201f50 y revisiones r_3f039641b404 documentados en avance.md:59-60; audits r_43bf44e011d7, r_a6000b36f453, r_696ab2ad94fd y r_388599eb34c4 según evidencia suministrada y repaso final avance.md:98-102. CLAUDE.md:21 contiene la regla; main es ancestro de HEAD; b6b8fef es ancestro de d145327 y git diff d145327 HEAD -- supervisar-orca está vacío; catálogo fijado y test_catalogo verde.
Después del merge y Comprobación → no verificable; update, restart, hash instalado, menu-canales, permanencia de pestaña, mediana de cinco respuestas y capturas a 320 px pendientes del panel instalado.
Revisión de cierre (contexto nuevo, código leído y tests ejecutados, sin editar avance.md):
Resultado esperado · "Avisar de que está suspendido o que la pestaña está cerrada, y si hago clic que me lleve directamente a la pestaña o que me la reabra" → cumple · panel.tsx:650-719 y reabrir.ts:114-159, escenarios de reapertura y foco verdes; Suspendido diferido explícitamente a deuda.md:15 según condición de la rama.
Resultado esperado · "Una vez que lo mandé, me gustaría poder ir, si tengo ganas" → cumple · panel.tsx:308-322,397-419 y panel.test.tsx:3188,3233 verdes.
Resultado esperado · "Responder desde el panel tarda 2 s o menos" → no verificable · logs y transporte comprobados con CLI falso; medición del panel instalado posterior al merge.
Restricciones · "Reabrir gasta cuota: el clic es el OK" → cumple · panel.tsx:33,650-656,699-700.
Restricciones · "Dos clics no abren dos pestañas, y nunca se abre una sesión distinta" → cumple · reabrir.ts:40-47,114-159; pruebas de duplicados y sesión ya viva verdes.
Restricciones · "Si no se puede reabrir, la fila lo dice y no abre nada" → cumple · panel.tsx:694-712, reabrir.ts:58-59 y 119-120; tests de bloqueo verdes.
Restricciones · "Antes de enviar se sigue comprobando que la pregunta esté abierta, y nada se envía dos veces" → cumple · worker.ts:392-413, panel.tsx:253-256; tests con proceso real y CLI falso prueban cero envíos si ya respondida y un envío para pregunta abierta.
Restricciones · "auditoría de impeccable, unslop y unslop anything sobre el último commit que se instala, incluido b6b8fef" → cumple · evidencia de avance.md:98-102, CLAUDE.md:21, comprobación de ancestro y diff vacío del código desde d145327.
Fuera de alcance · "Reabrir trabajos o cambiar de pestaña sin un clic" → cumple · panel.tsx:650-656,699-700,416; handlers de acción explícita.
Fuera de alcance · "Crear una sesión nueva para un trabajo que no tiene sesión guardada" → cumple · reabrir.ts:58-61,119-135 y tests de bloqueo.
Fuera de alcance · "Pausar o reanudar trabajos desde el panel" → cumple · diff de feature revisado, reapertura mediante sesión guardada; pausa diferida.
Preguntas abiertas · "Cómo se muestra lo del punto 2" → cumple · decisión en avance.md:8,99 y prueba del aviso con botón.
Preguntas abiertas · "Suspendido necesita las pausas de segundo-plano" → cumple · rama fuera de main y deuda registrada.
Preguntas abiertas · "si una sesión cuya carpeta ya no existe se puede retomar desde la carpeta principal" → cumple · reabrir.ts:124-135, test de fallback verde; uso real de menu-canales no verificable.
Cambios · "orden de las preguntas" → cumple · estado:99-100 y test_estado.py:55-70 ejecutado.
Flujo · "abrir, enfocar, responder e ir a la pestaña" → cumple · escenarios de panel, worker, estado y procesos con CLI falso ejecutados en las suites; validación del host instalado no verificable.
Finalización · "intent, spec y plan aceptados, plan hecho y nada sin commitear" → cumple · encabezados aceptados, tareas 1-5 verificadas, tarea 6 diferida conforme al plan y checkout limpio; entrega posterior al merge no verificable.
deuda · código · impacto 3 · riesgo 1 · esfuerzo 2 · Suspendido (ya registrado en intent/deuda.md:15, no duplicar).
Pendiente exclusivamente la comprobación posterior al merge indicada por el plan. No se modificaron archivos versionados.

**Merge:** lo «no verificable» es solo lo que el plan aceptado pone en «Después del merge» y «Comprobación».

## 2026-12-22 · merge e instalación · sesión 535e38c8-cdde-4282-98f2-61896ad32f7a

- **Merge** a `main` con fast-forward y push: `<previo>` = `937eea0e8599fc604987a8e64aa4896c7340ab6d`, `<nuevo>` = `55c73d3406715ee32e2830e436fc5089bbea0ac0`.
- **Instalado:** `update` y `restart` hechos. `contentHash` igual al del catálogo (`5668a81d…`). El panel carga sin errores.
- **Preguntado a Denis** (`msg_13444233a319`, con gate): reabrir `menu-canales`.

**Falta para cerrar:**
1. La respuesta de Denis, y en `orca plugin logs local.supervisar-orca`, una sola apertura en `panel.reopen`.
2. Con esa pestaña abierta, otro `restart` y otro `update`: tiene que seguir abierta. También, que la sesión salga en `agents.list` antes de 60 s.
3. Mediana de `duration_ms` de cinco `panel.responder` con `transport: process`: 2000 o menos. Si cumple, sacar de `intent/deuda.md` el ítem de los 3,6 s, con OK de Denis.
4. Archivar la carpeta y mandar el `cierre`, con `023c3ecfb3538cec5c28665bbbc338d7f36c4f01` como commit probado.

**No verificable:** el panel a 320 px. `orca plugin shot --width` recorta la imagen, pero el panel se dibuja a su ancho real (371 px). A 371 y 420 px se ve bien.

**Visto, anterior a este cambio:** cada lectura registra `leer bandeja del vigía · invalid_frame`; ya pasaba antes del merge.

## 2026-12-22 · traspaso · sesión 535e38c8-cdde-4282-98f2-61896ad32f7a

Mergeado e instalado (`5668a81d…`), con dos defectos que encontró la comprobación. Falta arreglarlos antes de cerrar. Motivo del traspaso: 30 % de contexto. Ningún worker sigue trabajando.

**Comprobado con el panel instalado:**
- Denis reabrió `menu-canales` (`msg_13444233a319`, a): una sola apertura en `panel.reopen`; los toques siguientes fueron a esa pestaña. La sesión volvió a su run y mandó el alta a los 14 s.
- La pestaña y su proceso siguieron vivos después de `restart` y `update`. Ese `update` contestó «up-to-date», así que no copió nada: repetirlo al instalar el arreglo.
- `duration_ms` por proceso: 771 y 689. Faltan tres respuestas para la mediana.

**Defecto 1, importante** (`e_64f2f850178c`): después de responder, el próximo arranque del worker deja el plugin caído con «content hash mismatch».
- Causa: `readEstado` (`supervisar-orca/src/fuentes.ts`, el `SourceFileLoader` de `label_script`) carga la copia de `estado` del plugin y Python escribe `scripts/__pycache__/` ahí adentro. Por terminal no pasaba en esta PC porque la shell define `PYTHONPYCACHEPREFIX`; el envío por proceso no la hereda. En otra PC puede pasar también por terminal.
- Arreglo propuesto: `sys.dont_write_bytecode = True` en `readEstado` antes de cargar, que cubre los dos transportes. `scripts/canal` importa `canales` y tiene el mismo riesgo al cambiar canales desde el panel: correrlo con `python3 -B`.
- Test: sin `PYTHONPYCACHEPREFIX`, leer y responder no deja `__pycache__` junto a los scripts. Verlo fallar antes.
- Mientras tanto, si el panel se cae: borrar `~/.config/orca/plugins/local.supervisar-orca/5668a81d…/scripts/__pycache__` y `orca plugin restart local.supervisar-orca`. Ya se hizo una vez y volvió.

**Defecto 2, menor** (`e_f31e23f29523`; aviso de Denis, `msg_b2706185dc41`): la fila recién reabierta sigue en «Pestaña cerrada», con «Tocá para reabrirla», hasta la lectura siguiente (81 s esa vez). El spec dice que la fila sale de la lista.
- Arreglo propuesto: en el worker, cuando `reabrir` devuelve `focused: true`, sacar ese trabajo de los `caidos` de `recent.view` y avisar con `pendientes.changed`. La lectura siguiente lo vuelve a mostrar si de verdad sigue caído. Con test.

**Lo próximo:**
1. Los dos arreglos, con su test, en un worker hijo de `task_c80c15867fe4` (prueba final).
2. Los tres audits sobre ese diff, release, suites completas y una prueba final nueva que también compruebe que la copia de los scripts queda sin `__pycache__`.
3. Merge, `update`, `restart`; responder y reiniciar otra vez: el plugin tiene que seguir en `running`.
4. Lo que queda de «Falta para cerrar» en la sección anterior. El commit probado del `cierre` es el de la prueba final nueva.

**Decisión:** no se deshace el merge. No se cumple ninguna señal para volver atrás del plan, y el panel funciona.
causa: los tests no miran qué archivos quedan junto a los scripts, y se corrieron con la variable de la shell que ocultaba el problema · cambio: un test sin esa variable, y responder más `restart` como parte de la comprobación

## 2026-12-22 · arreglos tras instalar · sesión 660aacb6-3712-4422-b1a5-002a9582d7a5

- **Defecto 3** (Denis, `msg_4efda5a555ca`): en el aviso «Listo», «Ir a la pestaña contestada» ocupa una fila entera y se ve enorme. Pasa a ser un botón de ícono en la misma línea del texto, con ese nombre como etiqueta.
- Los tres defectos van en un solo worker, `task_8eb8517f8ab5`, hijo de la prueba final, en `panel-reabrir-fix2`.
- **Audits:** antes del merge sobre el código, y otra vez con `orca plugin shot` sobre el panel instalado, no con una medida estimada.
causa: los audits aprobaron el botón con un ancho estimado, sin verlo dibujado · cambio: mirar el aviso real en el panel instalado antes del cierre
- **Defectos 1 a 3, integrados** (`1e22521`, `59d6eed`, `a4dfea4`) junto con `main`, que ya trae `segundo-plano`. `orca plugin test`: 504. `/code-review medium` (`r_53674ccace77`): dos hallazgos importantes en el defecto 2, que van al arreglo siguiente; que `canal` corrido a mano sin `-B` deje caché queda como riesgo aceptado, porque nadie lo llama así.
- **Defecto 4** (Denis, `msg_9a3af33befc5`): tras reiniciar Orca, las pestañas de un workspace que no se abrió no salen en ninguna lista, así que el trabajo figura cerrado. Al crear otra y enfocarla, Orca puede despertar también la dormida: dos procesos con la misma sesión. Leído en el código de Orca 1.4.319; la duplicación es inferida, no probada.
- **Decisión:** `reabrir` abre primero el workspace, espera hasta 10 s a que la sesión despierte y solo crea una pestaña si no hay ninguna `orq-<slug>`. «Pestaña cerrada» no cambia, porque lo fija el spec y no se puede distinguir de antemano; cambia la ayuda de la fila.
- **Comprobación que se suma tras instalar:** reiniciar Orca, no abrir el workspace, tocar el trabajo y contar los procesos de esa sesión: uno.

## 2026-12-22 · traspaso · sesión 660aacb6-3712-4422-b1a5-002a9582d7a5

Motivo: 31 % de contexto. Ningún worker sigue trabajando. **Se entrega en dos partes:** ahora los defectos 1, 2 y 3; después el 4.

**Entrega 1, lista para su prueba final** (`feat/panel-reabrir`, con `main` hasta `d6c9318`; release fijado en `7c66405`, `fc232b18…`):
- Código: `1e22521`, `59d6eed`, `a4dfea4` y `bb15907`. El último corrige lo que encontró `r_53674ccace77`: la fila reabierta no vuelve por una lectura en curso, y se programa otra lectura que trae sus preguntas.
- Revisado sobre `aceddb3`, que además tenía el defecto 4: `/code-review`, las cuatro de `pr-review-toolkit`, los tres audits (`r_f1dc358807cd`) y el adversario (`r_a0320bffbe3b`). Nada pide cambio en esta parte. Al sacar el 4, `supervisar-orca/` quedó idéntico a `bb15907`, y la ayuda de la fila volvió al texto auditado en `d145327`.
- Suites sobre `7c66405`: `orca plugin test` (507), `check`, catálogo, readme, copia y `ai-native-sdlc`, en verde. El resultado de `tests/plugin.sh` va al final de esta sección. `tests/espejos.sh`, sin correr.
- No toca `supervisar-orca/scripts/`: los frenos de `segundo-plano` no piden OK por esa ruta. Confirmarlo con `freno comprobar`.

**Entrega 2, defecto 4** (`feat/panel-dormidas`, `5cc854b`, con un test que falla a propósito). Los hallazgos de `r_f1dc358807cd` y `r_a0320bffbe3b` figuran como aplicados, pero se arreglan en esta entrega:
- La búsqueda por título `orq-<slug>` puede enfocar la pestaña de otra sesión: descartar las que `agents.list` muestra con otro `sessionId`.
- Sin la carpeta original también hay que abrir y esperar en la principal.
- El pedido del panel se corta a los 30 s, y la espera de 10 s más la cola puede pasarlo.
- Si Claude ya terminó en esa pestaña, no informar éxito.
- Una sesión despertada no recibe la orden de retomar que pide REQ-2.
- `session_without_terminal` corta la espera mientras la sesión despierta; faltan los textos del panel y del README.
- **Antes de diseñar**, comprobar en Orca real si una pestaña dormida conserva el título, si `workspace.open` la despierta y si crear otra duplica el proceso. Pide reiniciar Orca: coordinarlo con Denis.
- La rama ya tiene como ancestros los commits que `feat/panel-reabrir` revirtió (`e333db8`, `24daf07`): para integrarla hay que revertir esos dos reverts.

**Lo próximo:**
1. Traer `main` si cambió (y volver a fijar el release), correr `tests/espejos.sh` y lanzar la prueba final nueva sobre el HEAD; también tiene que comprobar que los scripts quedan sin `__pycache__`.
2. Merge, push, `update` y `restart`. Comparar el `contentHash`; responder desde el panel y hacer otro `restart`: tiene que seguir en `running`.
3. Ver el aviso «Listo» dibujado con `orca plugin shot` sobre el panel instalado (los audits no pudieron: `--scenario` exige la ventana oculta). Completar la mediana de `duration_ms` (van 771 y 689).
4. Entrega 2. El intent no se cierra ni se archiva hasta terminarla o hasta que Denis acepte dejarla pendiente.

**Descartado:** entregar los cuatro juntos, porque el 4 demoraba el arreglo urgente. **Riesgo aceptado:** `canal` corrido a mano sin `-B` deja caché.

**Hallazgo ajeno, sin pasar a nadie:** en `supervisar/skills/supervisar/scripts/freno`, `enable()` no comprueba que el resumen que lee Denis coincida con el permiso que habilita. Es de `segundo-plano`. Se le preguntó a Denis en la pestaña si se le pasa a ese orquestador, y no contestó.
causa: el arreglo de las pestañas dormidas se diseñó sin probar en vivo cómo se comporta Orca · cambio: comprobarlo en Orca real antes de rediseñar
- **`tests/plugin.sh` sobre `7c66405`:** termina en `OK`, 763 tests de `supervisar` (10 fallos esperados, que ya estaban). Tardó unos 6 minutos; dejó `supervisar/skills/supervisar/scripts/__pycache__/` sin versionar, ya borrado.


## 2026-12-22 · prueba final · run run_65ac91c463f9 · task_624793eeb465

Entrega 1 (defectos 1, 2 y 3). La empezó Codex y la hizo Antigravity, por cuota. Registro: `r_f7d7703abd79`.

prueba final: aprueba · commit 8f23f1d271293803762fc65a52413e4e5a3b7c93
git rev-parse HEAD y git status --porcelain → exit 0 · SHA 8f23f1d271293803762fc65a52413e4e5a3b7c93 exacto y estado vacío antes y después (tras borrar supervisar/skills/supervisar/scripts/__pycache__/).
nivel → exit 0 · foco (missing_nivel, normal).
grafos → exit 0 · outcome ok, code al_dia (graphify al_dia, codegraph al_dia).
orca plugin test . (supervisar-orca/) → exit 0 · 507/507 tests en 15 archivos, ORCA_USER_DATA_PATH en carpeta temporal con shim falso.
orca plugin check . (supervisar-orca/) → exit 0 · orca-plugin.json ok, 14 escenarios renderizados.
python3 supervisar/tests/test_estado.py → exit 0 · 95 tests OK.
python3 supervisar/tests/test_adversario_reabrir.py → exit 0 · 2 tests OK.
python3 -m unittest discover -s supervisar/tests -p test_catalogo.py → exit 0 · 2 tests OK.
bash tests/readme.sh → exit 0 · root README y 6 folder READMEs verificados.
bash tests/supervisar-orca-copia.sh → exit 0 · cinco scripts idénticos.
Defecto 1 → pasa · sin PYTHONPYCACHEPREFIX ni PYTHONDONTWRITEBYTECODE, copia temporal de supervisar-orca/ tras readEstado (M1_0_END 0, M1_END 0), responder y canal -B dejó scripts/ sin __pycache__ ni .pyc; control revertido en copia (sin sys.dont_write_bytecode y sin -B) creó scripts/__pycache__/estadocpython-314.pyc y scripts/__pycache__/canales.cpython-314.pyc; supervisar-orca/src/fuentes.ts:34,997 y supervisar-orca/test/worker.test.ts:847-875 (process y terminal).
Defecto 2 → pasa · al reabrir con éxito sale de «Pestaña cerrada», no vuelve por una lectura ya en curso (snapshot o vigilar) y programa la lectura que trae sus preguntas; si falla o focused=false queda la fila; supervisar-orca/src/worker.ts:147,161-175,630-649 y supervisar-orca/test/reabrir.test.ts:127-159,406-455.
Defecto 3 → pasa · IconButton icon="terminal" variant="ghost" en la misma línea del texto con nombre accesible «Ir a la pestaña contestada», lleva a la pestaña contestada; supervisar-orca/src/panel.tsx:413-416 y supervisar-orca/test/panel.test.tsx:3291-3309.
Defecto 4 → no verificable · pestañas dormidas tras reiniciar Orca va en entrega 2 (otra rama); el intent no se cierra con esta entrega.
REQ-1 y REQ-3 → pasa · doble toque envía una sola apertura con <perfil> --resume <sesión>, y sesión viva se enfoca sin crear; supervisar-orca/src/reabrir.ts:43-179, supervisar-orca/src/panel.tsx:663-702, supervisar-orca/test/reabrir.test.ts:117-172,349-354,384-390 y supervisar-orca/test/panel.test.tsx:3350-3416.
REQ-2 → pasa · mensaje pide run-use, cargar supervisar, leer mensajes sin leer, mandar el alta y seguir; supervisar-orca/src/reabrir.ts:132-135 y supervisar-orca/test/reabrir.test.ts:117-125.
REQ-4 → pasa · sin la carpeta abre en la principal y avisa en el mensaje; supervisar-orca/src/reabrir.ts:125-136 y supervisar-orca/test/reabrir.test.ts:188-193.
REQ-5 → pasa · sin sesión, sin perfil o sin conversación muestra el motivo y no abre nada; supervisar-orca/src/fuentes.ts:520-544, supervisar-orca/src/reabrir.ts:9-15,57-60, supervisar-orca/src/panel.tsx:31-37,704-712, supervisar-orca/test/reabrir.test.ts:194-205 y supervisar-orca/test/panel.test.tsx:3418-3448.
REQ-6 → pasa · sigue registrado en intent/deuda.md:19; las pausas de segundo-plano llegaron a main en 6b62225 después de la primera entrega y se decide con la entrega 2.
REQ-7 y REQ-8 → pasa · durante el envío TabButton sigue activo sin repetir ni cortarlo (opciones, Enviar y Ya resuelta apagados), y al confirmarse muestra «Enviado a …» con IconButton «Ir a la pestaña contestada» hacia la pestaña contestada; supervisar-orca/src/panel.tsx:308-322,400-420,741,816 y supervisar-orca/test/panel.test.tsx:3200-3345.
REQ-9 → pasa · panel.responder registra duration_ms y transport (process/terminal) y verificar no abre terminal; supervisar-orca/src/worker.ts:468-473 y supervisar-orca/test/worker.test.ts:897-911,986-998,1069-1080. Mediana real <=2000 ms: no verificable (se mide con el panel instalado).
REQ-10 → pasa · pregunta ya respondida no envía reply ni abre terminal y avisa; supervisar-orca/src/worker.ts:402-418,487-500 y supervisar-orca/test/worker.test.ts:986-998.
REQ-11 → pasa · cuatro preguntas con el mismo timestamp salen por sequence y panel.tsx conserva orden estable en empate; supervisar-orca/scripts/estado:101-102, supervisar/tests/test_estado.py:60-93 y supervisar-orca/src/panel.tsx:947.
bash tests/plugin.sh < /dev/null → exit 0 · 763 tests de supervisar OK (10 fallos esperados), validaciones y shell tests OK (nota preexistente de main: sin < /dev/null en PTY se colgó en supervisar/tests/test_freno.py:246 test_concurrent_gh_spending_has_one_winner porque fake-gh hace sys.stdin.read() y run_command omite input="").
bash tests/espejos.sh (timeout 25m) → exit 0 · 6 comprobaciones OK en 4m31s.
python3 -m unittest discover -s ai-native-sdlc/tests → exit 0 · 26 tests OK.
Aislamiento ORCA_USER_DATA_PATH → pasa · shim-called.log inexistente antes y después de correr orca plugin test y check; sin acciones en el Orca real.
Entrega y vuelta atrás → pasa · intent/panel-reabrir/plan.md:137-142 tiene los cinco campos completos.
Antes de la prueba final → pasa · evidencia en avance.md:205,215-216 (r_53674ccace77, r_f1dc358807cd, r_a0320bffbe3b sobre aceddb3); git diff bb15907 HEAD -- supervisar-orca/ vacío; main (d6c9318) y b6b8fef son ancestros de HEAD; CLAUDE.md:21 contiene «sobre el último commit que se instala»; supervisar/orca-catalog.json fijado con commit 0b3430d754d8d9d1b9c978d5d02f07bf8ec2bcb1 == git subtree split --quiet --prefix=supervisar-orca HEAD y contentHash fc232b18bb241b5667b8b47aa4a3785e8d58328af7dfb35f0e2108008d218950 == orca plugin release-entry supervisar-orca --json.
Después del merge y Comprobación → no verificable · pendientes de merge, update, restart, hash instalado, captura del aviso y mediana real.
Revisión de cierre (sin escribir avance.md, contra intent/panel-reabrir/intent.md):
Resultado esperado · "Avisar de que está suspendido o que la pestaña está cerrada, y si hago clic que me lleve directamente a la pestaña o que me la reabra" → cumple · panel.tsx:663-712, reabrir.ts:43-179, worker.ts:147,161-175,630-649 y tests verdes; Suspendido en intent/deuda.md:19.
Resultado esperado · "Una vez que lo mandé, me gustaría poder ir, si tengo ganas, que no es que sea obligatorio, ir a la pestaña" → cumple · panel.tsx:308-322,400-420,816 y panel.test.tsx:3200-3345.
Resultado esperado · "Responder desde el panel tarda 2 s o menos" → no verificable · instrumentación y transporte verificados (worker.ts:468-473, worker.test.ts:897-911); mediana real en el panel instalado pendiente post-merge.
Restricciones · "Reabrir gasta cuota: el clic es el OK" → cumple · panel.tsx:38,663-708.
Restricciones · "Dos clics no abren dos pestañas, y nunca se abre una sesión distinta de la de esa fila" → cumple · reabrir.ts:43-179 y reabrir.test.ts:161-172,349-354.
Restricciones · "Si no se puede reabrir, la fila lo dice y no abre nada" → cumple · panel.tsx:31-37,704-712, reabrir.ts:9-15,57-60 y tests verdes.
Restricciones · "Antes de enviar se sigue comprobando que la pregunta esté abierta, y nada se envía dos veces" → cumple · worker.ts:402-418,487-500 y worker.test.ts:986-998.
Restricciones · "Después de hacer una modificación siempre tiene que quedar con la auditoría de impeccable, unslop y unslop anything" → cumple · evidencia r_f1dc358807cd en avance.md:216 sobre aceddb3 con supervisar-orca/ idéntico a bb15907, b6b8fef ancestro de HEAD y CLAUDE.md:21.
Fuera de alcance · "Reabrir trabajos o cambiar de pestaña sin un clic" → cumple · acciones solo en handlers onPress (panel.tsx:415,708,743).
Fuera de alcance · "Crear una sesión nueva para un trabajo que no tiene sesión guardada" → cumple · reabrir.ts:57-60 y bloqueo sin_sesion.
Fuera de alcance · "Pausar o reanudar trabajos desde el panel" → cumple · sin handlers ni UI de pausa/reanudación en supervisar-orca/src/.
Preguntas abiertas · "Cómo se muestra lo del punto 2" → cumple · botón ícono «Ir a la pestaña contestada» en la misma línea (panel.tsx:413-416, avance.md:8,198).
Preguntas abiertas · "«Suspendido» necesita las pausas de segundo-plano" → cumple · diferido en intent/deuda.md:19 y decidido en entrega 2 (avance.md:213-229).
Preguntas abiertas · "si una sesión cuya carpeta ya no existe (hoy, menu-canales) se puede retomar desde la carpeta principal" → cumple · fallback en reabrir.ts:125-136 y reabrir.test.ts:188-193 (comprobación real post-merge no verificable).
Cambios · "orden de las preguntas" → cumple · supervisar-orca/scripts/estado:101-102 y test_estado.py:60-93.
Flujo · "reabrir, enfocar, responder e ir a la pestaña sin dejar __pycache__" → cumple · comandos, suites y prueba viva de Defecto 1 con control en verde; defecto 4 y verificación instalada no verificable.
Finalización · "intent, spec y plan aceptados, plan hecho y nada sin commitear" → cumple · los tres artefactos en Estado: aceptado, tareas 1-5 verificadas, tarea 6 en deuda.md:19, checkout limpio en 8f23f1d271293803762fc65a52413e4e5a3b7c93.
deuda · código · impacto 3 · riesgo 1 · esfuerzo 2 · «Suspendido» en el panel (REQ-6, ya registrado en intent/deuda.md:19).
deuda · pruebas · impacto 2 · riesgo 1 · esfuerzo 1 · supervisar/tests/test_freno.py:246 (test_concurrent_gh_spending_has_one_winner) se cuelga si stdin es un PTY abierto porque fake-gh lee sys.stdin.read() y run_command no pasa input="" (preexistente en main).


**Orquestador, sobre `8f23f1d`:** `orca plugin test`, `test_catalogo`, `test_estado` y `tests/espejos.sh`, en verde.
**«Suspendido»:** las pausas ya están en `main`; se le propone a Denis con la entrega 2.
**Hallazgo de `freno`:** confirmado en `enable()`; preguntado a Denis en el panel (`msg_0032d9a43164`).

## 2026-12-22 · merge e instalación de la entrega 1 · sesión 5bc6f1be-d4fb-4fb8-8cd0-586863a9e264

- **Merge** a `main` con fast-forward y push: `<previo>` = `d6c9318fbd9d3542f7ad2d5779a39dc8eef87daf`, `<nuevo>` = `1c509381d57c3c8efd1bccddabc67e9b22b6972e`.
- **Instalado:** `update` y `restart` hechos; `contentHash` igual al del catálogo (`fc232b18…`), plugin en `running` y `scripts/` sin `__pycache__`.
- **Preguntado a Denis en el panel, sin gate** (la entrega 2 todavía no tiene tareas): hallazgo de `freno` (`msg_0032d9a43164`), reinicio de Orca para probar las pestañas dormidas (`msg_2bc6f5ff79c3`) y «Suspendido» en la entrega 2 (`msg_57282b159553`).

**Falta comprobar, con la primera respuesta de Denis desde el panel:**
1. `scripts/` sigue sin `__pycache__` y, tras otro `restart`, el plugin sigue en `running` con el mismo hash.
2. El aviso «Listo» dibujado: `orca plugin shot` mientras se ve, o que lo mire Denis.
3. La mediana de `duration_ms`: con estas tres respuestas se completan las cinco (771 y 689 ya medidas; `orca plugin logs` no conserva las viejas).

**Comprobado con el panel instalado (2026-12-22, 18:36):**
1. Defecto 1: tras tres respuestas de Denis desde el panel, `scripts/` sigue sin `__pycache__`; con otro `restart`, el plugin sigue en `running` con `fc232b18…`.
2. Defecto 3: aviso «Listo» visto con `orca plugin shot` a 371 px: ícono en la línea del texto, sin tapar las opciones.
3. REQ-9 cumple: `duration_ms` 689, 748, 754, 771 y 802, todas por proceso; mediana, 754. Falta el OK de Denis para sacar de `intent/deuda.md` el ítem de los 3,6 s: pedirlo al cierre.
4. Sin ver en uso real: la fila que sale de «Pestaña cerrada» al reabrir (defecto 2). No hay trabajos caídos; mirarlo con la prueba de las pestañas dormidas.

**Hallazgo de `freno`:** Denis contestó «a) Sí, pasáselo»; enviado a `run_173bb565bfbd` (`msg_7bb18f446ed6`).
**Esperan a Denis:** `msg_2bc6f5ff79c3` (reinicio de Orca) y `msg_57282b159553` («Suspendido»).

## 2026-12-22 · entrega 2: prueba previa con pestañas dormidas · sesión 5bc6f1be-d4fb-4fb8-8cd0-586863a9e264

Denis aprobó reiniciar Orca (`msg_2bc6f5ff79c3`, a) y sumar «Suspendido» a esta entrega (`msg_57282b159553`, a).

**Preparado:** dos workspaces descartables, `prueba-dormida-a` y `prueba-dormida-b` (rama del mismo nombre, sin commits propios), cada uno con una pestaña `orq-prueba-dormida-<x>` y Claude Haiku. Sesiones: a = `59ada361-fc70-462c-806c-3f3a2fc37710`, b = `8bdabeb8-dbac-4365-b827-797856fff09d`. No mandaron alta, así que no aparecen en el panel.

**Después del reinicio, sin que nadie abra esos dos workspaces:**
1. En los dos: `orca terminal list`, `orca agent list` (¿siguen el título y la sesión?) y `pgrep -af <sesión>`.
2. **a:** `orca worktree activate --worktree branch:prueba-dormida-a`; medir cuánto tarda en volver la sesión y si es un solo proceso.
3. **b:** sin abrirlo, crear otra pestaña con `claude-personal --resume <sesión b>`, enfocarla y contar los procesos de esa sesión.
4. Anotar el resultado acá y borrar los dos workspaces y sus ramas.

**Resultado del reinicio (18:41):** la app es otra (PID 298130), pero `orca-terminal-host` (PID 9336, desde las 13:16) sobrevive, y las dos sesiones de prueba siguieron vivas, con el mismo proceso, título y sesión. **Corrige el defecto 4:** reiniciar la app no duerme pestañas. El aviso de Denis vino después de reiniciar la PC a las 13:15, que sí mata ese proceso (causa inferida, sin reproducir).
**Cambio en la prueba:** Orca tiene «Sleep» en el menú de cada workspace (`worktree.sleep`, leído en 1.4.319): corta las terminales y conserva las pestañas. Se usa en las dos de prueba. Falta ver que se comporte igual que un reinicio de la PC.

**Resultado de la prueba (18:49 a 18:54, Orca 1.4.319).** Denis cerró Orca, maté los procesos de las dos sesiones de prueba y volvió a abrirlo. Las pestañas quedaron como el caso que reportó: título intacto, `ptyId` nulo, ninguna sesión en `agents.list`.
- **Leer la pestaña dormida la despierta** (b, sin abrir el workspace): `orca terminal read` sobre su id y Orca corrió solo `claude --effort medium --resume <sesión>`. En unos 2 s había un proceso y `agents.list` la mostraba con su sesión. **El id de la terminal cambió al despertar.** En el código, lo hace `startRestoredHandlePane`, que también usan `send` y `wait`.
- **Abrir el workspace** (a): las dos pestañas desaparecieron y no quedó nada. No representa un reinicio de la PC: `orca-terminal-host` seguía vivo e informó que esas terminales habían terminado. Tras un reinicio real, según el código, abrir el workspace retoma las sesiones guardadas (`resumeSleptWorkspaceAgents`).
- **Duplicado:** no reproducido, pero el mecanismo queda probado: Orca retoma la sesión de la dormida por su cuenta, así que si el panel ya creó otra con el mismo `--resume` hay dos.
- El plugin tiene `terminal.list` (`id` y `title`, sin decir si está dormida), `terminal.read`, `terminal.sendText` y `agents.list`, con los permisos que ya pide.

**Diseño para el defecto 4** (reemplaza «abrir el workspace y esperar 10 s»):
1. Sin sesión viva, `terminal.list` del workspace (original o principal) y candidatas con título `orq-<slug>`, sin las que `agents.list` muestra con otra sesión.
2. `terminal.read` a la candidata para despertarla; después, `agents.list` cada segundo hasta ver **esa** sesión, con un tope que entre en los 30 s del pedido del panel. Usar el `terminalId` nuevo que da `agents.list`.
3. Si aparece: `terminal.sendText` con el mensaje de retomar (REQ-2) una sola vez, y foco. Hay que ver que el mensaje no llegue antes de que Claude esté listo.
4. Si no aparece: no crear otra a ciegas. Si la candidata resulta ser una shell sin Claude, crear la pestaña como hoy; si no se sabe, avisar y no abrir nada.
5. Sin candidatas, crear como hoy.
Falta comprobar en Orca real si `terminal.read` del plugin despierta igual que el del CLI, y el caso tras reiniciar la PC.

**«Suspendido» (tarea 6 del plan):** aprobado para esta entrega; las pausas ya están en `estado` (`pausados`). La ayuda de la fila («Si lo pausaste, no hagas nada…») deja de ser cierta y cambia con esto.
**Limpieza:** los dos workspaces de prueba y sus ramas, borrados (sin cambios propios).

## 2026-12-22 · traspaso · sesión 5bc6f1be-d4fb-4fb8-8cd0-586863a9e264

Motivo: 29 % de contexto, antes de lanzar workers. Ninguno sigue trabajando y no hay preguntas abiertas de este run.

**Entrega 1:** cerrada. En `main` (`1c50938`), pusheada, instalada (`fc232b18…`) y comprobada con el panel en uso. Falta ver en uso real que la fila reabierta sale de «Pestaña cerrada».

**Entrega 2, sin empezar el código:** pestañas dormidas, con el diseño de la sección anterior, y «Suspendido» (tarea 6 del plan; Denis aprobó las dos).

**Decisiones del orquestador:**
- Partir de `feat/panel-reabrir`, no de `feat/panel-dormidas`: su diseño quedó reemplazado. De esa rama sirven los casos de `test/adversario-dormidas.test.ts` y los hallazgos listados en el traspaso anterior. No integrarla; borrarla pide el OK de Denis, porque no está mergeada.
- Dos workers con archivos en común (`reabrir.ts`, `worker.ts`, `panel.tsx`): van uno después del otro, o fijando la interfaz en las dos tareas.

**Lo próximo:**
1. Poner `plan.md` al día con el diseño del defecto 4 y mostrárselo a Denis (foco) antes de implementar; «Suspendido» ya está en el plan aceptado.
2. Crear los pasos y lanzar los workers. A las 18:00 a Codex le quedaba 4 % hasta las 19:48; a Gemini, 60 % de las 5 h y 22 % semanal. Mirar `agy usage` antes.
3. `/code-review`, `review-pr`, adversario, los tres audits, release, suites, prueba final, merge, `update` y `restart`.
4. Tras instalar: repetir la prueba de la pestaña dormida desde el panel y, la próxima vez que Denis reinicie la PC, mirar un caso real.
5. Al cierre: OK de Denis para sacar de `intent/deuda.md` el ítem de los 3,6 s y el de «Suspendido»; limpiar los worktrees y workers de este run (queda `panel-reabrir-final2`, prueba final de la entrega 1).

**Descartado:** `agent.resume` y abrir el workspace a ciegas: el primero pide un permiso nuevo y el segundo no despertó nada en la prueba.
**Sin pushear:** los commits de documentos de `feat/panel-reabrir` posteriores a `1c50938`.

## 2026-12-22 · plan de la entrega 2 aprobado

- Denis aprobó el plan con la excepción (`msg_ec5d4d32f0d6`, a): tarea 7 nueva y tarea 6 ajustada. La excepción está en `## Cambios` del intent.
- **Comprobado:** `plugin.request` acepta `timeoutMs` hasta 120000, así que el tope de 30 s no obliga a acortar la espera.
- **El id no sirve para reconocer una pestaña dormida tras reiniciar la PC:** las pestañas `sup-trading-engine_v3` y `sup-website-personal`, dormidas, tienen un id distinto del que registraron. La dormida `orq-panel-ya-respondida` sí lo conserva, pero `estado` ya la cuenta como viva.
- **Falta de Denis:** cerrar y abrir Orca una vez, para la prueba previa de la tarea 7.

## 2026-12-22 · traspaso · sesión 91f1c88e-f332-45ed-b721-afe3d4e51ea2

Motivo: plan recién aceptado; sigue la ejecución en medium. Ningún worker sigue trabajando y no hay preguntas abiertas de este run.

**Pasos creados:** `task_0e75f51bcf9f` (paso 7, pestañas dormidas) y `task_d8b0816bbb72` (paso 6, «Suspendido»), en ese orden. `task_518125144698` es el paso 6 viejo, cancelado; `task_65c09beeb2b7` es la comprobación con el panel instalado, de la entrega 1.

**Lo próximo:**
1. Prueba previa del paso 7: un plugin descartable con `terminal.read`, `terminal.sendText` y `agents.list`, cargado con `orca plugin dev load` desde el scratchpad, y un workspace `prueba-dormida` con Claude Haiku. El método para dormirla está en «Resultado de la prueba»: matar los procesos de la sesión de prueba con Orca cerrado. Preparar todo antes de pedirle a Denis, por el panel, que cierre y abra Orca, y fijarse que no corte a otros agentes.
2. Workers de los pasos 7 y 6, uno después del otro. Codex tenía 4 % hasta las 19:48; Gemini, 53 % de las 5 h y 21 % semanal; una pestaña de Claude en Sonnet también sirve.
3. Lo que sigue en el traspaso anterior, desde el punto 3.

**Descartado:** reconocer la pestaña por su id (cambia tras reiniciar la PC); crear otra pestaña si la dormida no vuelve (puede duplicar la sesión).
**Tipos de la API del plugin:** `orca plugin types <carpeta>` los escribe; usar una copia en el scratchpad.

## 2026-12-22 · ejecución de la entrega 2 · sesión c339ada6-a6c3-4272-893e-333857fcf5e4

- **Orden cambiado:** el paso 6 va primero, porque el 7 espera a Denis. El plan los ordenaba solo porque comparten archivos, y siguen yendo de a uno.
- **Paso 6:** `task_f1f7702b52c6`, en `panel-reabrir-p6`, con Claude Sonnet 5.6 en medium (Codex sin cuota hasta las 19:48). Contrato: `suspendidos` con la forma de `caidos` y `questions` vacío, porque sus preguntas siguen en la lista común.
- **Paso 7, prueba previa preparada:** tres workspaces `prueba-dormida-a|b|c`, con Claude Haiku y pestaña `orq-prueba-dormida-<x>`. Sesiones: a = `fcb0347e-e5d6-4a99-95c6-adc4e049393a`, b = `940d8a9d-2d74-4c4f-b408-dcb78f5f0e50`, c = `23bcaf58-9cd4-40fc-895e-2eb321bb7ece`. Un script espera a que Orca se cierre y corta solo esas tres. El plugin `local.sonda-dormidas` está cargado desde el scratchpad, sin aprobar.
- **Frenado por:** `msg_40eb5541ac3e` (aprobar ese plugin y cerrar y abrir Orca), con gate en el paso 7.
- **Después del reinicio:** aprobar el plugin; probar en a mandar el mensaje apenas aparece la sesión, en b mandarlo con espera y en c enfocar después de despertar; contar los procesos por sesión; sacar el plugin (`orca plugin dev unload`) y borrar los tres workspaces y sus ramas.

**Paso 6 aceptado:** `7bbd12b`, integrado en `67de0dc`. Diff revisado y checks corridos por el orquestador: `test_estado` (97), propiedades, adversario de reabrir, catálogo, copia, `orca plugin test` y `check`, todo en exit 0. Falta verlo a 320 px y en Orca real.

**Prueba previa del paso 7, primera vuelta (19:19 a 20:15, Orca 1.4.319).** Denis aprobó el plugin y reinició (`msg_40eb5541ac3e`, a).
- **No probó el despertar:** el script cortó a Claude y dejó viva la shell de cada pestaña, así que no quedaron dormidas.
  causa: el script buscaba solo el proceso de Claude, no la terminal entera · cambio: `dormir2.sh` corta todo proceso cuya carpeta sea la de prueba, como en la prueba anterior.
- **Shell sin Claude:** `terminal.read` no despierta nada y `agents.list` queda vacío. Es el caso «no vuelve»: no crear otra.
- **`terminal.sendText` falla si el workspace no es el activo** (`action_failed`, «terminal is outside the active worktree»), también 3 ms después de `terminal.focus`. Con foco y espera a `workspace.readContext` (unos 0,2 s) anduvo en dos sesiones: un mensaje recibido, una respuesta y un proceso en cada una. El mensaje salió unos 0,7 s después de aparecer la sesión en `agents.list` y no se perdió.
- **En el código de Orca:** el `terminal.read` del plugin llama al mismo `terminal.read` que el CLI, que usa `startRestoredHandlePane`. Falta verlo.
- **Segunda vuelta:** `msg_00e54c8d303f` pide otro reinicio, con gate en el paso 7. `dormir2.sh` corre suelto, con registro en `dormir2.log`, en `/tmp/claude-1000/s/342255304201/scratchpad/`; ahí está también la sonda. Después: `a` nunca se abrió, así que va primero y con el flujo completo (`wake`, `focusFirst`, `text`); contar procesos por sesión y repetir con `b`.

**Prueba previa del paso 7, segunda vuelta (21:11, Orca 1.4.319): aprobada.** Denis reinició otra vez (`msg_00e54c8d303f`, a) y las pestañas quedaron dormidas: `ptyId` nulo, sin proceso, `agents.list` vacío y con ids distintos de los de antes del reinicio. En dos (`a`, que nunca se había abierto, y `b`):
- `terminal.read` del plugin la despertó: la sesión apareció en `agents.list` a los 2,1 s, con un `terminalId` nuevo.
- Foco, `workspace.readContext` a los 0,2 a 0,4 s, `sendText` una vez: un mensaje recibido, una respuesta y un solo proceso por sesión.
- Orca la retoma con `claude --effort medium --resume <sesión>`, sin `--autocompact 500k`: la sesión despertada usa el tope por defecto. No se cambia acá.
- Plugin de prueba, workspaces y ramas: borrados.

## 2026-12-22 · traspaso · sesión c339ada6-a6c3-4272-893e-333857fcf5e4

Motivo: 29 % de contexto. No hay preguntas abiertas de este run.

**Hecho:** paso 6 («Suspendido») aceptado e integrado; prueba previa del paso 7, aprobada. Nada instalado.
**En marcha:** paso 7, `task_63c71b9ad37e` (`ctx_7db04ac780bd`), en `panel-reabrir-p7`, con Claude Sonnet 5.6 en medium. Es hija de `task_0e75f51bcf9f`.

**Decisiones del orquestador para el paso 7 (están en su tarea):**
- Orden: despertar, enfocar, esperar `workspace.readContext` y un solo `sendText`.
- La salida de `reabrir` suma `notified?: false`. Si el mensaje no se confirma, va un aviso arriba de la lista y no en la fila, como decía el plan: la fila desaparece cuando la sesión vuelve.
- Pestaña con shell y sin Claude: espera los 30 s y pide cerrarla. No se crea otra, porque Orca no permite distinguirla de una dormida que tarda.

**Lo próximo:**
1. Revisar la entrega del paso 7: diff completo y checks propios. Mirar que el mensaje no pueda salir dos veces, que no se escriba en una pestaña con otra sesión y que `worker.ts` no se lleve el aviso de `notified: false`. Integrar, `grafos`, y borrar su worktree y su rama.
2. Sobre la entrega 2 completa (`1c50938..feat/panel-reabrir`): adversario en contexto nuevo, `/code-review medium main...feat/panel-reabrir` y `/pr-review-toolkit:review-pr tests errors comments types`, con `hallazgo revision` por cada una.
3. Integrar `main` si avanzó (`orq-segundo-plano` también cambia `estado` y el catálogo). Audits `unslop-anything`, `unslop` e `impeccable` sobre el último commit que se instala, con capturas a 320 px de «Suspendido». Release en `supervisar/orca-catalog.json`.
4. Suites completas, en paralelo; prueba final; merge, `update` y `restart`; comprobación del plan.
5. Al cierre: OK de Denis para sacar de `intent/deuda.md` el ítem de los 3,6 s y el de «Suspendido», y para borrar `feat/panel-dormidas` (sin mergear); limpiar los worktrees y workers de este run que quedan (`panel-reabrir-final2` y los que liste `git worktree list`).

**Sin comprobar:** el caso tras un reinicio real de la PC. La prueba lo imita cortando las terminales con Orca cerrado.
**Aprendido:** el `alta:` lleva en `proyecto` la ruta del worktree. Con la carpeta principal, `estado` no encuentra la pestaña y el trabajo sale sin pestaña viva.
**Sin pushear:** todos los commits de `feat/panel-reabrir` posteriores a `1c50938`.

## 2026-12-22 · entrega 2: paso 7 y revisiones · sesión d2f383ff-7f18-42ed-95c8-04a2b717fb15

**Paso 7 aceptado:** `e12b044`, integrado en `66cdeb8`. Diff revisado y checks corridos por el orquestador (`orca plugin test` y `check`, copia, catálogo), todo en exit 0.
- **Duda del worker resuelta:** `agents.list` da el título `orq-<slug>` al despertar (salida de la prueba previa, sesiones `a` y `b`), así que «volvió con otra sesión» se detecta.
- **Test viejo cambiado:** «remembered shell expires after startup» exigía crear con la lista de pestañas truncada; el plan pide no crear nada.
- **Riesgo aceptado:** si Claude saliera entre aparecer en `agents.list` y `sendText`, el texto llegaría a la shell. Los backticks correrían solo `orca orchestration run-use` y `supervisar`; el id del run admite solo letras, números, `_` y `-`.

**Revisiones en marcha sobre `1c50938..66cdeb8`:** adversario `task_e9177e35f4b3` (`ctx_b0bc5594b652`, Codex, en `panel-reabrir-adv2`), `/code-review medium` y `review-pr` (tests, errores, comentarios, tipos; Sonnet).

**Revisiones terminadas (`1c50938..66cdeb8`):** adversario `r_43fd964348d5` (rechazado, seis fallas con test en `8b4e4fb`) y `/code-review` más `review-pr` `r_9950d2f3816d`. Las verificó el orquestador en el código; casi todas se aplican. El detalle y los títulos están en el registro de hallazgos.
- **Descartado:** decirle a la sesión que el intent sigue en pausa. El clic es el OK de Denis para retomar y la fila ya dice que la pausa sigue.
- **Riesgo aceptado:** con varias reaperturas lentas en cola, el pedido del panel puede vencer a los 90 s antes del aviso «Falta pedirle que retome».

**Arreglo en marcha:** `task_7a7f206618e3` (`ctx_84c6e70021d1`), Claude Sonnet 5.6 en medium, en `panel-reabrir-fix4`, que sale de `8b4e4fb` y ya trae los tests del adversario. Al aceptarlo se integran los dos; después se borran `panel-reabrir-fix4` y `panel-reabrir-adv2`, y siguen los tres audits.

**Arreglos aceptados:** `147cb12`, integrado en `60f142e` con los tests del adversario (`8b4e4fb`), que pasan sin editarse. Diff revisado y checks corridos por el orquestador: `orca plugin test` (550) y `check`, copia, readme, catálogo, `test_estado` (99), propiedades, guardia y los tres módulos adversarios de `estado` que tocan esto, todo en exit 0. Worktrees `panel-reabrir-p7`, `-fix4` y `-adv2` borrados con sus ramas.
- Se cambió una aserción de `adversario-reabrir.test.ts`: exigía la ruta con caracteres de shell en el mensaje, y ahora esa ruta se omite.

**Audits de la entrega 2** (`unslop-anything`, `unslop` e `impeccable`, sobre `1c50938..60f142e`, `r_f1ecd3900b34`): aprobados con dos retoques de texto, aplicados en `03c88ce` (550 tests y `check` en exit 0). Es el último commit que cambia `supervisar-orca/`: lo auditado más esos dos textos.
- **Riesgo aceptado:** con varios avisos a la vez, los botones «Cerrar aviso» comparten nombre, como los que ya había.
- **Sin comprobar:** el panel dibujado. `orca plugin shot --scenario` pide la ventana de Orca oculta, y Denis no puede minimizarla; se captura el panel instalado.

**Release fijado** en `a9615d0`: commit `2ffa2e2f`, `contentHash` `32df353f…`. El instalado sigue siendo `fc232b18…`.

## 2026-12-22 · traspaso · sesión d2f383ff-7f18-42ed-95c8-04a2b717fb15

Motivo: 30 % de contexto. Ningún worker sigue trabajando y no hay preguntas abiertas de este run. Los pasos 6 y 7 están aceptados.

**Lo próximo:**
1. Ver si `main` avanzó (`orq-segundo-plano` también cambia `estado` y el catálogo). Si avanzó, integrarla, repetir los checks y volver a fijar el release.
2. Prueba final con un worker nuevo. El borrador está en `/tmp/claude-1000/s/793602180789/scratchpad/pf-head.md`: reemplazar `@@SHA@@` por el HEAD completo. Si `/tmp` se borró, rehacerlo desde `assets/prueba-final.md` de `supervisar`.
3. Si aprueba: anotar el SHA de `main`, mergear, push, `update` y `restart` en la carpeta principal, y comparar el `contentHash` instalado con el del catálogo.
4. Comprobación de la entrega 2: capturas del panel instalado con «Suspendido»; tocar un trabajo con la pestaña dormida y contar un solo proceso de esa sesión. Necesita que Denis cierre y abra Orca; el caso real queda para el próximo reinicio de la PC.
5. Al cierre: OK de Denis para sacar de `intent/deuda.md` el ítem de los 3,6 s y el de «Suspendido», y para borrar `feat/panel-dormidas` (sin mergear). Limpiar `panel-reabrir-final2` y la prueba final nueva.

**Descartado:** avisarle a la sesión reabierta que el intent sigue en pausa (el clic es el OK de Denis para retomar).
**Fuera de este cambio, sin tocar:** un trabajo caído, no pausado, tampoco sale en «Pestaña cerrada» si su carpeta tiene otra terminal viva (`estado` lo trata como posible traspaso).
**Sin pushear:** todos los commits de `feat/panel-reabrir` posteriores a `1c50938`.

## 2026-12-22 · pestañas dormidas con «Sleep» · sesión 050c805d-b997-4bcf-ba84-12179ff1b228

`main` no avanzó desde `1c50938`. Prueba final de la entrega 2 en marcha sobre `bc09253`: `task_251011883306` (`ctx_9edaaf783d3d`, Antigravity), en `panel-reabrir-final3`.

**Defecto, avisado por el supervisor (`msg_b6e2fbe2909d`) y verificado:** una pestaña dormida por Orca queda con `ptyId` nulo, `connected: true` y `verdict: exited`. `is_live_terminal` (`supervisar-orca/scripts/estado:917`) la cuenta como viva, así que el trabajo no sale en «Pestaña cerrada» ni en «Suspendido» y la tarea 7 no llega a actuar.
- **Por qué no se invierte la regla:** la fijó `segundo-plano` (`6b93ea5`, con tests en `test_estado` y `test_guardia`) para que la guardia no dé por caído a un orquestador en reposo. Las dormidas tienen que ir aparte.
- **Sin comprobar:** el supervisor vio que `orca terminal read` no despertó en unos 15 s tres pestañas dormidas con «Sleep». Contradice las pruebas previas, que imitaban el reposo cortando procesos con Orca cerrado. Hay que probarlo antes de diseñar.
- **Las `sup-*`** no son orquestadores: mostrarlas sería otro alcance.

**Pregunta abierta:** `msg_dc6a02f1c37e` (instalar la entrega 2 y dejar las dormidas para la siguiente, o esperar), con gate en la tarea «merge e instalación de la entrega 2».

**Orden de merge (`msg_6bdfb72b9127`, del supervisor):** `segundo-plano` va primero y espera el OK de Denis a su freno, atado a `main` en `1c50938`. Hasta que entre, no se mergea ni se pushea a `main`.
- Comprobado: esa rama no toca `supervisar-orca/` ni `estado`, y se integra sin conflictos (`git merge-tree`).
- Después: traer `main`, volver a fijar el release, repetir los checks y lanzar otra prueba final sobre ese commit. La que está en marcha sirve para encontrar fallas antes, no para mergear.
- El merge de esta rama cambia rutas protegidas (`supervisar/skills/supervisar/scripts/estado` y `supervisar-orca/scripts/`), así que, según el supervisor, también pide `freno pedir`, con su asunto y cuerpo sin cambios. Confirmarlo con `freno comprobar`.

**Cómo duerme y despierta Orca (código de 1.4.319, sin prueba en vivo).** Lo leyó un subagente; lo marcado ✔ lo comprobó el orquestador en `orcad-server.js` o en el renderer.
- ✔ Hay hibernación automática (`experimentalAgentHibernation`), aparte del «Sleep» del menú. Según el subagente está prendida en la configuración de Denis y duerme a un agente que terminó su turno tras 30 minutos fuera de foco. Entonces es un caso de uso normal, no raro. Las tres de hoy coinciden con ella (inferido).
- ✔ `readTerminal` devuelve la pantalla guardada de una hibernada **antes** de llegar a `startRestoredHandlePane`: leerla no la despierta. Por eso anduvo en la prueba previa, que cortaba procesos con Orca cerrado, y no con las de hoy.
- ✔ `sendTerminal` con texto o Enter sí pasa por `startRestoredHandlePane`, que llama a `wakeSleptAgentHandle`. El `terminal.sendText` del plugin usa esa vía, solo en el workspace activo.
- `terminal.list` del plugin da solo `id` y `title`: no dice si duerme. Según el subagente, tampoco hay un campo que separe con seguridad dormida de muerta; la hibernada se ve como `ptyId` nulo, `connected: true` y `verdict: exited`, y la del menú, como una muerta (inferido).

**Idea para el diseño de las dormidas, sin aprobar:** `estado` las informa en una lista aparte, sin tocar `is_live_terminal`; al tocar la fila, activar su workspace y mandar el mensaje una sola vez, que es lo que la despierta. No usar `agent.resume`: podría duplicar la sesión (inferido).
**Falta probar en vivo:** que ese envío retome la misma sesión con un solo proceso, y qué muestra `agents.list` para una hibernada.

## 2026-12-22 · prueba final · run run_65ac91c463f9 · task_251011883306

Entrega 2, sobre `bc09253`, con Antigravity. Registro: `r_544326bdbc56`.

prueba final: falla · commit bc092534399d5052475204912b31d1b4462916ef
git rev-parse HEAD && git status --porcelain → exit 0 · HEAD exacto bc092534399d5052475204912b31d1b4462916ef y estado vacío antes y después (tras borrar __pycache__).
nivel → exit 0 · foco (missing_nivel, esperado).
grafos → exit 0 · graphify creado, codegraph creado.
orca plugin test supervisar-orca → exit 0 · 550/550 tests en 17 archivos (ORCA_USER_DATA_PATH en carpeta temporal).
orca plugin check supervisar-orca → exit 0 · orca-plugin.json ok, 16 escenarios (incluye caido-reabrir, caido-bloqueado, suspendido-reabrir, suspendido-bloqueado).
supervisar/tests → exit 0 · corridos dentro de bash tests/plugin.sh < /dev/null (768 tests, expected failures=10).
python3 -m unittest discover -s ai-native-sdlc/tests → exit 0 · 26 tests OK.
bash tests/plugin.sh < /dev/null → exit 0 · validaciones, jam-noctura, orquestar/tests/check.sh, handoff-clear/tests/test_contexto.sh y supervisar/tests (768 tests, 10 fallos esperados).
bash tests/readme.sh → exit 0 · root README y 6 folder READMEs verificados.
bash tests/supervisar-orca-copia.sh → exit 0 · cinco scripts idénticos.
bash tests/espejos.sh → exit 0 · 6 comprobaciones OK en 4m11s.
Aislamiento ORCA_USER_DATA_PATH → pasa · shim falso sin llamadas (shim-called.log inexistente).
Escenario ítems de tareas 6 y 7 de intent/panel-reabrir/plan.md con test y código → pasa · Tarea 7: prueba previa (avance.md:409-421); ninguna candidata (reabrir.ts:55, reabrir.test.ts:539-547); una candidata despierta con terminal.read, espera hasta 30 s, usa terminalId nuevo, manda una vez y enfoca (reabrir.ts:58-74,210-218,238-244, reabrir.test.ts:517-537); otra sesión no se toca y se crea la correcta (reabrir.ts:71-72, reabrir.test.ts:583-591); no vuelve tras 30 esperas de 1 s (reabrir.ts:65-74, reabrir.test.ts:565-573); varias candidatas (reabrir.ts:56, reabrir.test.ts:549-555); vuelve y falla mensaje sin repetir (reabrir.ts:79-105,238-244, reabrir.test.ts:609-631, panel.test.tsx:3707-3765, adversario-dormidas.test.tsx:12-40); lista truncada (reabrir.ts:50, reabrir.test.ts:557-563); dos toques (reabrir.ts:132-133,286-292, reabrir.test.ts:633-639, adversario-dormidas.test.ts:100-108); timeoutMs 90_000 (panel.tsx:682, panel.test.tsx:3728-3729); panel.reopen suma woke y notified (reabrir.ts:255-256,271-272, worker.ts:652, reabrir.test.ts:527-528,620-621). Notas: 03c88ce quitó "y tocá de nuevo" en reabrir.ts:56,59 y el aviso de mensaje no confirmado va arriba de la lista en panel.tsx:448-459,684-689 según avance.md:433. Tarea 6: pausado sin pestaña en suspendidos y no en caidos sin corte de 7 días (estado:1048-1075, test_estado.py:1336-1354, test_adversario_suspendidos.py:13-25); preguntas en lista común (estado:1066-1070, test_estado.py:1346,1362,1369); estado anterior sin suspendidos da [] (fuentes.ts:109,618,1289, worker.test.ts:519-520, test/fixtures/estado.json:25-34); vigía no lo da por caído (vigia.ts:95-100, vigia.test.ts:43-46, vigia-worker.test.ts:37,107,158); panel «Suspendido · N», bloqueos, texto actualizado y sin "Si lo pausaste, no hagas nada…" (panel.tsx:36-38,1083-1098, README.md:5, panel.test.tsx:3675-3705,3767-3791, panel.check.ts:126-127, reabrir.ts:36, reabrir.test.ts:482-503, adversario-segundo-plano.test.ts:87-91).
Escenario el mensaje de retomar no puede salir dos veces ni escribirse en otra sesión → pasa · reabrir.ts:71-72 (descarta otra sesión al despertar), 95-99 (reconfirma terminalId y sessionId antes de sendText único), 132-133 y 286-292 (deduplica por sesión y por proyecto/run), 210, 222 y 238-244 (consume unsent antes de resume); reabrir.test.ts:583-591,609-640,653-677; adversario-dormidas.test.ts:68-73,100-108.
Escenario con la sesión viva en cualquier workspace o más de una candidata no se crea otra → pasa · reabrir.ts:144-160,185,193,218 (busca en todos los workspaces locales antes y después de wake), 56 (several_tabs); reabrir.test.ts:549-555; adversario-dormidas.test.ts:75-84.
Escenario trabajo en pausa sin su pestaña sale solo en «Suspendido», mismos bloqueos y preguntas en lista común → pasa · estado:1048-1075, panel.tsx:36-38,1083-1098, test_estado.py:1336-1354, test_adversario_suspendidos.py:13-25, reabrir.test.ts:482-503, panel.test.tsx:3675-3705, adversario-segundo-plano.test.ts:87-91.
Escenario estado anterior sin suspendidos no rompe el panel → pasa · fuentes.ts:109,618,1289, test/fixtures/estado.json:25-34 (beta sin suspendidos), worker.test.ts:519-520.
Entrega y vuelta atrás → pasa · intent/panel-reabrir/plan.md:158-163 tiene los cinco campos completos.
Antes de la prueba final → falla · suites exit 0, adversario r_43fd964348d5 y /code-review más review-pr r_9950d2f3816d en avance.md:455, CLAUDE.md:21 contiene "sobre el último commit que se instala", origin/main (1c50938) y b6b8fef son ancestros (exit 0), catálogo commit 2ffa2e2f09d23ac985ce10a9173a5b394520af41 == git subtree split --quiet --prefix=supervisar-orca HEAD y contentHash 32df353f68f6ee36a2656c5feb54aae7e18d684cbcfaa03ecbe057a9266af8b6 == orca plugin release-entry supervisar-orca --json; falta re-correr los tres audits sobre 03c88ce (r_f1ecd3900b34 en avance.md:464 corrió sobre 1c50938..60f142e y aprobó con dos retoques de texto aplicados en 03c88ce sin corrida posterior).
Después del merge y Comprobación → no verificable · update, restart, hash instalado, capturas de «Suspendido», proceso único con pestaña dormida tras reiniciar Orca y caso real tras reiniciar la PC pendientes del merge.
Revisión de cierre (contexto nuevo, contra intent/panel-reabrir/intent.md en bc092534399d5052475204912b31d1b4462916ef, sin editar avance.md):
Resultado esperado · "Avisar de que está suspendido o que la pestaña está cerrada, y si hago clic que me lleve directamente a la pestaña o que me la reabra" → no cumple · supervisar-orca/scripts/estado:917-919 (idéntico en supervisar/skills/supervisar/scripts/estado:917-919): is_live_terminal devuelve row.get("verdict") != "exited" or row.get("connected") is True sin revisar ptyId; las pestañas que Orca duerme con «Sleep» (ptyId nulo, connected true, verdict exited) entran en live_handles (estado:977,985,1048-1050) y quedan fuera de caidos y suspendidos, sin aviso ni posibilidad de tocarlas en el panel. supervisar/tests/test_estado.py:1740-1759 fija ese caso como viva sin probar ptyId nulo.
Resultado esperado · "Una vez que lo mandé, me gustaría poder ir, si tengo ganas, que no es que sea obligatorio, ir a la pestaña" → cumple · mantenido desde entrega 1 (supervisar-orca/src/panel.tsx sin cambios en ese flujo en 1c50938..HEAD; orca plugin test 550/550).
Resultado esperado · "Responder desde el panel tarda 2 s o menos" → no verificable · medición de entrega 1 en avance.md:346 (mediana 754 ms en panel instalado con entrega 1); entrega 2 aún no instalada.
Restricciones · "Reabrir gasta cuota: el clic es el OK de Denis para retomar" → cumple · panel.tsx:36-38,1083-1098 (reapertura solo en onPress).
Restricciones · "Dos clics no abren dos pestañas, y nunca se abre una sesión distinta de la de esa fila" → cumple · con la excepción de pestañas dormidas en intent.md:46-49; reabrir.ts:71-72,95-99,132-133,144-160,218,286-292 y tests verdes.
Restricciones · "Si no se puede reabrir, la fila lo dice y no abre nada" → cumple · panel.tsx:33-35,733-746, reabrir.ts:36,50,56-59,129-130,190-191 y tests verdes.
Restricciones · "Antes de enviar se sigue comprobando que la pregunta esté abierta, y nada se envía dos veces" → cumple · suites de worker y panel en verde (550/550).
Restricciones · "Después de hacer una modificación siempre tiene que quedar con la auditoría de impeccable, unslop y unslop anything" → no cumple · avance.md:464 registra r_f1ecd3900b34 sobre 1c50938..60f142e aprobado con dos retoques de texto aplicados en 03c88ce (panel.tsx:686-687 y reabrir.ts:56,59), sin pasada posterior sobre 03c88ce (b6b8fef sí es ancestro de HEAD y supervisar-orca/ no cambia después de 03c88ce).
Fuera de alcance · "Reabrir trabajos o cambiar de pestaña sin un clic" → cumple · acciones solo desde onPress en panel.tsx.
Fuera de alcance · "Crear una sesión nueva para un trabajo que no tiene sesión guardada" → cumple · bloqueo sin_sesion en reabrir.ts:129-130 y tests verdes.
Fuera de alcance · "Pausar o reanudar trabajos desde el panel" → cumple · sin acciones de pausa/reanudación en supervisar-orca/src/.
Preguntas abiertas · "Cómo se muestra lo del punto 2" → cumple · resuelto en entrega 1 (avance.md:8,345).
Preguntas abiertas · "«Suspendido» necesita las pausas de segundo-plano" → cumple · implementado en entrega 2 (estado:1048-1075, panel.tsx:1092-1098).
Preguntas abiertas · "si una sesión cuya carpeta ya no existe (hoy, menu-canales) se puede retomar desde la carpeta principal" → cumple · comprobado con menu-canales en avance.md:292 y cubierto para pestañas dormidas en reabrir.test.ts:531-537.
Cambios · "orden de las preguntas" → cumple · sin regresiones en 1c50938..HEAD (supervisar/tests en verde).
Cambios · "excepción a 'nunca se abre una sesión distinta de la de esa fila'" → cumple · reabrir.ts:71-72,95-96 no enfoca ni escribe en otra sesión.
Flujo · "pestaña dormida con «Sleep», despertar, retomar y «Suspendido»" → no cumple · los tests con CLI/host falsos pasan, pero estado:917-919 impide que una pestaña dormida con «Sleep» (ptyId nulo, connected true, verdict exited) entre en caidos o suspendidos.
Finalización · "intent, spec y plan aceptados, plan hecho y nada sin commitear" → cumple · intent.md:2, spec.md:2 y plan.md:2 en Estado: aceptado; git status --porcelain vacío tras borrar __pycache__.
deuda · pruebas · impacto 2 · riesgo 1 · esfuerzo 1 · supervisar/tests/test_freno.py:246 (test_concurrent_gh_spending_has_one_winner) se cuelga si stdin es un PTY abierto porque fake-gh lee sys.stdin.read() y run_command no pasa input="" (preexistente en main).

causa: las pruebas previas imitaron el reposo cortando procesos con Orca cerrado y no con la hibernación de Orca; y los retoques que pidieron los audits se dieron por cubiertos sin repetirlos · cambio: probar las dormidas con una hibernación real antes de diseñar, y repetir los tres audits después de cualquier retoque, aunque sea de texto

**Orquestador:** las dos fallas son ciertas. Los audits se repiten sobre `03c88ce`. Las dormidas esperan `msg_dc6a02f1c37e`. La deuda de `test_freno` ya estaba en `intent/deuda.md` y la arregla `segundo-plano`.

**Audits repetidos sobre `03c88ce`** (`unslop-anything`, `unslop` e `impeccable`, `r_5e57ef2aeca1`): aprobados, sin nada que ver con los dos retoques. El panel dibujado sigue sin verse.
- **Se arregla:** el aviso de sesión sin retomar no se guardaba y podía perderse al remontarse el panel, que es cuando sale. También su título, que contradecía al cuerpo. En marcha, en `panel-reabrir-fix5` (Codex, low).
- **Descartado:** aclarar desde cuándo corren los 7 días (está en el README) y sumarle descripción a «Suspendido» (las filas ya lo explican).
- **Al aceptarlo:** repetir los tres audits sobre ese commit y volver a fijar el release, después de traer `main` con `segundo-plano`.

**Arreglo del aviso aceptado:** `d0dd13c` (`task_215e3c568ea1`), integrado en `8647dce`. Diff leído y checks corridos por el orquestador: `orca plugin test` (551), `check`, readme y copia, en exit 0. Es el último commit que cambia `supervisar-orca/`; los tres audits se repiten sobre él.
**Release fijado** otra vez: commit `7e4c9142`, `contentHash` `d8118c4b…`. `segundo-plano` no toca `supervisar-orca/`, así que tendría que seguir valiendo al traer `main`; comprobarlo ahí con `test_catalogo`.

**Audits sobre `d0dd13c`** (los tres, `r_6a42add37d47`): aprobados, sin cambios pedidos. Es el último commit que cambia `supervisar-orca/` y el que se instala. No repetir salvo que esa carpeta cambie.
- **Riesgo aceptado:** el aviso queda en el panel hasta que se lo cierra, aunque el trabajo ya se haya retomado.

**En espera:** el merge de `segundo-plano` y la respuesta a `msg_dc6a02f1c37e`. Después: traer `main`, `test_catalogo`, checks y otra prueba final.

## 2026-12-22 · integración con segundo-plano · sesión 050c805d-b997-4bcf-ba84-12179ff1b228

**Decisión de Denis (`msg_4c6993b8929c`, sobre `msg_dc6a02f1c37e`):** "a) Instalar ahora lo que está listo y arreglar las dormidas en la entrega siguiente". La entrega 2 se instala aunque una pestaña hibernada por Orca no salga en el panel; eso es la entrega 3, y el intent sigue abierto.

`segundo-plano` entró a `main` (`b3a8726`) y está integrado acá en `d3dd890`, sin conflictos. No cambió `supervisar-orca/`: el release fijado y los audits sobre `d0dd13c` siguen valiendo (`test_catalogo`, en verde).

**Prueba de hibernación real, para la entrega 3:** workspaces `prueba-hiberna-a` (sesión `edbe503d-a287-4f6b-9d07-fd679d35a8dd`) y `prueba-hiberna-b` (`eea7b34d-d3fe-4675-9221-542e3d0b81c7`), con Claude Haiku, quietas desde las 23:03. Al hibernar: ver `terminal list`, mandar un mensaje con `orca terminal send` y contar los procesos por sesión. Después se borran con sus ramas.

**Al terminar la entrega 2 (`msg_533684428979`, del supervisor):** cuando esté mergeada, instalada y comprobada, mandarle un aviso a `run:run_1da32e39e141`. Con eso pasa el proyecto a segundo plano, que según él Denis ya aprobó (`msg_270930066322`). La entrega 3 no queda delegada: el intent se aceptó en foco, y Denis sigue aprobando spec y plan.

## 2026-12-22 · prueba final · run run_65ac91c463f9 · task_157812007ed0

Entrega 2, sobre `d4f0b3e`, con Codex. Registro: `r_2c51e333bb6b`.

prueba final: aprueba · commit d4f0b3e5ab4aa196117dbf3cbebcefd2c41349ff
git rev-parse HEAD && git status --porcelain → exit 0 · HEAD exacto y estado vacío al inicio y al final; __pycache__ de las suites eliminado.
nivel → exit 0 · foco, missing_nivel esperado.
grafos → exit 0 · graphify y codegraph creados.
orca plugin test supervisar-orca → exit 0 · 551/551 tests en 17 archivos, ORCA_USER_DATA_PATH temporal.
orca plugin check supervisar-orca → exit 0 · 16 escenarios, ORCA_USER_DATA_PATH temporal.
python3 -m unittest discover -s supervisar/tests → exit 0 · dentro de tests/plugin.sh, 792 tests, 10 fallos esperados.
python3 -m unittest discover -s ai-native-sdlc/tests → exit 0 · 26 tests.
bash tests/plugin.sh < /dev/null → exit 0 · valida plugins, suites de jam-noctura, orquestar/tests/check.sh, handoff-clear/tests/test_contexto.sh y supervisar/tests.
bash tests/readme.sh → exit 0.
bash tests/supervisar-orca-copia.sh → exit 0.
bash tests/espejos.sh → exit 0 · seis comprobaciones, dentro de los 25 minutos.
git merge-base --is-ancestor origin/main HEAD → exit 0 · origin/main b3a8726cab8630d6720545894d7df4d2c71a6996.
git merge-base --is-ancestor b6b8fef HEAD → exit 0.
git subtree split --quiet --prefix=supervisar-orca HEAD → exit 0.
orca plugin release-entry supervisar-orca --json → exit 0.
Tarea 7, prueba previa → pasa · evidencia previa de Orca real en avance.md:417-421 (terminal.read despertó dos pestañas, ids nuevos, mensaje recibido una vez y un proceso por sesión).
Tarea 7, ninguna candidata → pasa · reabrir.ts:49-55,229-242; reabrir.test.ts:137,541.
Tarea 7, una candidata → pasa · reabrir.ts:59-76,80-101,217-224; reabrir.test.ts:517 (read, nuevo id, foco, mensaje, log).
Tarea 7, otra sesión al despertar → pasa · reabrir.ts:73-74,225-242; reabrir.test.ts:584.
Tarea 7, no vuelve → pasa · reabrir.ts:56-76; reabrir.test.ts:566,575 (30 esperas de un segundo, sin crear).
Tarea 7, varias candidatas → pasa · reabrir.ts:53-56; reabrir.test.ts:550.
Tarea 7, vuelve pero falla el mensaje → pasa · reabrir.ts:80-104,246-265; reabrir.test.ts:620,632,675; panel.tsx:685-692 y panel.test.tsx:3712.
Tarea 7, lista truncada → pasa · reabrir.ts:49-50; reabrir.test.ts:558.
Tarea 7, dos toques → pasa · reabrir.ts:136-138,267-272,285-292; reabrir.test.ts:642; adversario-dormidas.test.ts:102.
Tarea 7, timeout y log → pasa · panel.tsx:683, reabrir.ts:263-265,278-280, worker.ts:652; panel.test.tsx:3730 y reabrir.test.ts:517-531.
Tarea 6, clasificación, duración y preguntas → pasa · supervisar-orca/scripts/estado:1048-1075; supervisar/tests/test_estado.py:1336-1375, test_adversario_suspendidos.py:13.
Tarea 6, vigía, UI, bloqueos y texto → pasa · vigia.ts:100, vigia.test.ts:43, vigia-worker.test.ts:158; panel.tsx:30-38,731-737,1093-1097, panel.test.tsx:3675,3693,3797; reabrir.ts:30-36,129-131,193-196 y reabrir.test.ts:482,490,497; README.md:5, panel.check.ts:131-132.
Mensaje de retomar único y dirigido a la sesión correcta → pasa · reabrir.ts:95-101,136-138,246-251,285-292; reabrir.test.ts:632,642,662,675 y adversario-dormidas.test.ts:72,102. Se comprueba sesión antes del envío, se consume el mensaje antes de llamar al host; el riesgo de cambio exactamente entre la consulta y el envío ya consta en avance.md:451.
Sesión viva en cualquier workspace o varias candidatas → pasa · reabrir.ts:53-56,143-165,189,197-198,225-228; adversario-reabrir.test.ts:99,135 y adversario-dormidas.test.ts:79; reabrir.test.ts:550.
Trabajo en pausa sin pestaña solo en Suspendido, mismos bloqueos, preguntas comunes → pasa · estado:1048-1075; test_estado.py:1336-1354; panel.tsx:1093-1097 y panel.test.tsx:3675,3693.
Aviso Sin confirmar que retome sobreviene al remontaje y desaparece al cerrarlo → pasa · panel.tsx:55-60,449-455,685-692; panel.test.tsx:3736-3764, con segundo remontaje tras cerrar.
Estado anterior sin suspendidos → pasa · fuentes.ts:618,1289; worker.test.ts:519-520 y test/fixtures/estado.json:25-34.
Entrega y vuelta atrás → pasa · plan.md:158-163 contiene cinco campos.
Antes de la prueba final → pasa · adversario y revisiones de código y toolkit en avance.md:453-461; CLAUDE.md:21 exige último commit; b6b8fef ancestro; integración main en avance.md:577 y merge-base exit 0; los tres audits sobre d0dd13c en avance.md:565-568, último commit que toca supervisar-orca/ confirmado como d0dd13cedc6bbd7a76dd728d1bd8d28137abfea5; catálogo commit 7e4c91426f406cc67eeacd975ee926c3d17ecbec coincide con split y contentHash d8118c4b71a1f098a8ebfaf28e65cee53b3a4cfad6c16f5ba7579e7dfbd70627 coincide con release-entry.
Después del merge → no verificable · update y restart no ejecutados.
Comprobación → no verificable · hash instalado, captura de Suspendido y prueba de sesión única post-update/restart pendientes.
Revisión de cierre contra intent/panel-reabrir/intent.md, sin escribir avance.md (agente nuevo):
Resultado esperado · "Avisar de que está suspendido o que la pestaña está cerrada, y si hago clic que me lleve directamente a la pestaña o que me la reabra" → cumple · estado:1048-1075, panel.tsx:731-737,1084-1097, flujo simulado reabrir.test.ts:482,517; pendiente aceptado por Denis: hibernada por Orca con ptyId nulo, connected true, verdict exited queda fuera (estado:917-919, avance.md:489,575), entrega 3.
Resultado esperado · "Una vez que lo mandé, me gustaría poder ir ... a la pestaña" → cumple · panel.tsx:409-429,779, panel.test.tsx:319,469,3200; mantenido desde entrega 1.
Resultado esperado · "Responder desde el panel tarda 2 s o menos" → no verificable · avance.md:318 registra mediana de 754 ms en entrega 1; entrega 2 aún no instalada, no se midió en vivo.
Restricciones · "Reabrir gasta cuota: el clic es el OK de Denis para retomar" → cumple · panel.tsx:36-37,731-737.
Restricciones · "Dos clics no abren dos pestañas, y nunca se abre una sesión distinta de la de esa fila" → cumple · reabrir.ts:53-76,95-101,136-138,285-292; excepción aprobada en intent.md:46-49.
Restricciones · "Si no se puede reabrir, la fila lo dice y no abre nada" → cumple · panel.tsx:30-35,731-737, reabrir.ts:50-76,129-131,193-196; tests de bloqueo y candidatas.
Restricciones · "Antes de enviar se sigue comprobando que la pregunta esté abierta, y nada se envía dos veces" → cumple · worker.ts:377-441,501-509; suite de worker y panel verde.
Restricciones · "auditoría de impeccable, unslop y unslop anything" → cumple · avance.md:568, último commit de carpeta d0dd13c confirmado; b6b8fef ancestro.
Fuera de alcance · "Reabrir trabajos o cambiar de pestaña sin un clic" → cumple · panel.tsx:731-737,779 y acciones iniciadas desde onPress.
Fuera de alcance · "Crear una sesión nueva para un trabajo que no tiene sesión guardada" → cumple · fuentes.ts:535-538, reabrir.ts:129-131.
Fuera de alcance · "Pausar o reanudar trabajos desde el panel" → cumple · panel.tsx:37,1084-1097, reabrir.ts:209-235, solo reapertura.
Preguntas abiertas · "Cómo se muestra lo del punto 2" → cumple · panel.tsx:409-429, panel.test.tsx:469,3200.
Preguntas abiertas · "Suspendido necesita las pausas de segundo-plano" → cumple · estado:1048-1075, test_estado.py:1336; integración avance.md:577.
Preguntas abiertas · "si una sesión cuya carpeta ya no existe ... se puede retomar desde la carpeta principal" → cumple · reabrir.ts:200-214; reabrir.test.ts:208,533; evidencia previa real avance.md:177.
Cambios · "orden de las preguntas" → cumple · estado:101, test_estado.py:60,77.
Cambios · "excepción ... pestaña dormida ... sesión vieja ... el panel no le escribe ni va a ella" → cumple · reabrir.ts:73-74,95-101, reabrir.test.ts:584,662.
Flujo · "reabrir / retomar / Suspendido" → cumple · tests de estado, worker y panel con host falso (reabrir.test.ts:482,517, panel.test.tsx:3675,3736); pendiente aceptado por Denis para la hibernación real; comprobación instalada y reinicio no verificables.
Finalización · "intent, spec y plan aceptados, plan hecho y nada sin commitear" → no verificable · los tres Estado: aceptado (línea 2); entrega 2 probada, intent continúa explícitamente abierto para entrega 3 según avance.md:575.

## 2026-12-22 · merge e instalación de la entrega 2 · sesión 050c805d-b997-4bcf-ba84-12179ff1b228

Permiso de Denis: `msg_f57535bfc42e`, a. `<previo>` = `b3a8726`; `<nuevo>` = `d3f3f29`, integrado con `freno integrar` y publicado en `origin/main`.
- **Instalado:** `update` y `restart` hechos; el `contentHash` instalado es `d8118c4b…`, igual al del catálogo (antes, `fc232b18…`). El plugin queda en `running` y `panel.refresh` ya informa `suspendidos`.
- **Panel a 320 px:** dibuja sin errores el detalle de una pregunta y el aviso «Listo», con texto y botón en su lugar.
- **Falta comprobar:** «Suspendido» dibujado (hoy no hay ningún trabajo pausado) y un solo proceso al tocar un trabajo con la pestaña dormida tras un reinicio. Se hacen con la entrega 3.
- **Ya estaba antes de instalar:** `panel.refresh` sale `degraded` por `leer bandeja del vigía`, `invalid_frame`, en cada lectura desde al menos las 22:27. No es de esta entrega; sin investigar.

## 2026-12-22 · traspaso · sesión 050c805d-b997-4bcf-ba84-12179ff1b228

Motivo: 31 % de contexto. No hay workers trabajando ni preguntas abiertas de este run. La entrega 2 está en `main` e instalada, y el supervisor ya tiene el aviso (`msg_c0602c1ff6b9`).

**Lo próximo:**
1. **Arreglo del vigía, antes de la entrega 3.** Denis: "a) Sí: orq-panel-reabrir lo arregla como fix aparte apenas instale la entrega 2, y después sigue con la entrega 3" (`msg_3fa2e432d7f0`, sobre `msg_3fdd1f5f5b06`). El pedido completo del supervisor es `msg_f3a592fd39c1`.
   - Comprobado acá: `leer bandeja del vigía` da `invalid_frame` en cada `panel.refresh`, desde antes de instalar.
   - Causa probable según el supervisor, sin reproducir: `readVigiaMail` emite 44347 bytes y `terminal.read` recorta a los últimos 32768 caracteres, así que se pierde `_BEGIN` y falla `decodeFrame` (`supervisar-orca/src/fuentes.ts`); `pythonFrame` deja pasar 45000 bytes. Está probando el recorte en una terminal real y manda el resultado.
   - Su propuesta: `runProcess` con `cliDirectory` también en `snapshot`/`readProjects` y en `readMail`, con la terminal donde no haya CLI; mirar el límite de 23 s de `runProcess` para el lote. Primero, un test con un `terminal.read` que recorte a 32768 y falle por eso.
   - Presentarle a Denis un plan corto antes de tocar código. Después, igual que siempre: worker, revisión, los tres audits sobre el último commit, release, prueba final, permiso de `freno` y `update` y `restart`.
2. **Entrega 3, pestañas hibernadas.** El diagnóstico y la idea de diseño están en «pestañas dormidas con «Sleep»».
   - La prueba está en marcha: `orq-prueba-hiberna-a` y `-b`, quietas desde las 23:03. A las 23:31 seguían vivas; Orca pide unos 30 minutos fuera de foco. Que nadie las abra. La espera en segundo plano muere con esta sesión: volver a mirar con `orca terminal list --json` (hibernada = `ptyId` nulo y `connected: true`).
   - Al hibernar: en `a`, `orca terminal send` con un texto y contar los procesos de su sesión (`pgrep -af <sesión>`); en `b`, `orca terminal read` primero, para confirmar que no despierta, y después `send`. Borrar los dos workspaces y sus ramas.
   - Con el resultado, plan de la entrega 3 para que lo apruebe Denis: el intent se aceptó en foco y no se delega, aunque el proyecto pase a segundo plano.
   - Quedan para comprobar ahí: «Suspendido» dibujado y un solo proceso al tocar un trabajo con la pestaña dormida tras un reinicio.
3. **Nivel:** el supervisor va a pasar el proyecto a segundo plano. Consultar `nivel` antes de cada puerta: cambia cómo se lanza (`aislado`) y las ramas (`<slug>/orq`), no quién firma.
4. **Al cierre:** OK de Denis para sacar de `intent/deuda.md` los ítems de los 3,6 s y de «Suspendido», y para borrar `feat/panel-dormidas`. Limpiar `panel-reabrir-final2`, `-final3` y `-final4`, con sus ramas.

**Aprendido:**
- El permiso de `freno` incluye todos los archivos que cambian, también `avance.md`: después de pedirlo, ningún commit hasta integrar.
- `freno integrar` exige la carpeta principal sin cambios en archivos versionados. Si los hay y no son propios, pedírselo a su dueño.
- `orca plugin shot … --width 320` captura el panel instalado con la ventana a la vista; `--scenario` y `--act`, no.

**Descartado:** invertir `is_live_terminal` (rompe la guardia) y usar `agent.resume` (podría duplicar la sesión).

## 2026-12-22 · prueba en vivo de pestañas hibernadas · sesión e2e3d12d-8d2c-43e2-a87f-85ddba1096b5

Orca hibernó `orq-prueba-hiberna-a` y `-b` antes de las 23:35, tras unos 30 minutos quietas. Las dos quedaron con `ptyId` nulo, `connected: true`, `verdict: exited` y ningún proceso.
- **Leer no despierta:** `orca terminal read` en `b` devolvió la pantalla guardada y 20 s después seguía hibernada.
- **Enviar sí:** `orca terminal send --text … --enter` despertó las dos. Mismo handle, misma pestaña, misma sesión (`--resume`), un solo proceso y el mensaje recibido una vez; respondieron en menos de 15 s.
- **Ojo para el diseño:** Orca las retomó sin el `--model haiku --permission-mode auto` con que se abrieron. En sus procesos solo figura `--effort medium`.
- **Sin probar:** el `terminal.sendText` del plugin, que solo escribe en el workspace activo (acá se usó el CLI), y qué muestra `agents.list` para una hibernada.

Plan del arreglo del vigía: pedido a Denis en `msg_4b07b794e396`. Medido hoy: la bandeja ocupa 45.730 caracteres (33.714 bytes de datos) y sale completa en 0,4 s como proceso; el estado de los 13 proyectos, en 3,5 s.

**Para el plan de la entrega 3, hallazgo de Denis vía supervisor (`msg_b619b2b63b20`):** escribía un comentario en una pregunta cuando otra la reemplazó. El panel rechazó el envío, y está bien porque las opciones habían cambiado, pero lo dejó en la pregunta vieja y tuvo que buscar la nueva y copiar su texto. Propuesta: avisar apenas se reemplaza, con un botón para ir a la nueva que conserve el texto, sin enviarlo ni elegir opción. No está en el intent: pide una enmienda con su OK, como punto aparte. Fuera de la tarea 8.

## 2026-12-22 · tarea 8 bloqueada por `aislado` · sesión e2e3d12d-8d2c-43e2-a87f-85ddba1096b5

Denis aprobó el plan (`msg_db1f87806011`, a). El proyecto pasó a segundo plano y la rama ahora es `panel-reabrir/orq`. Paso `task_e4f67d8a7fc6`, sin worker: `aislado` se negó a abrir Codex con `versioned_secret`, «15 secreto(s) versionado(s)» (`unit_id` `eac749552db34d698a7cf2fd237adf57`).
- Causa sin conocer: no se leyó el inventario. Pedido al supervisor que lo diagnostique quien mantiene `aislado`. No se lanza por otra vía.
- Listo para retomar: worktree `panel-reabrir-p8` (`panel-reabrir-p8/vigia`, desde `72122b4`) y el brief en `~/.claude-personal/plans/panel-reabrir/brief-paso8.md`.

**Destrabado:** era una falsa alarma, verificada por el supervisor: archivos vacíos del inventario coinciden con el blob vacío del repo. Denis volvió el proyecto a foco (`msg_6bbf0aafa0ea`, a) y la tarea 8 va con el lanzamiento habitual. La rama sigue siendo `panel-reabrir/orq`. `orq-segundo-plano` corrige `aislado` a la vez: quien integre segundo trae `main`. Avisar al supervisor antes de integrar.

**Orden pedido por el supervisor (`msg_52c4df8e64df`):** hay otro fix del plugin esperando el OK de Denis (una respuesta de texto libre a una pregunta con opciones vuelve a aparecer abierta al reiniciar el plugin). No implementarlo hasta que avise. La tarea 8 sigue, con su revisión, pero el release, los audits y la prueba final esperan esa respuesta, para hacerlos una sola vez. Worker de la tarea 8: `ctx_a2d5d3fd77de`.

**Aprobado el segundo fix:** Denis, `msg_fd1ba35505e6`, a (sobre `msg_58b222b7c43e`, comprobado en el registro del panel). Es la tarea 9 del plan y va después de la 8. Un solo release, audits y prueba final para las dos. Toca `supervisar/skills/supervisar/scripts/estado`, ruta que ya pidió `freno` en la entrega 2. Avisar al supervisor y a `run_173bb565bfbd` antes de integrar.

**Tarea 8 aceptada:** `47ec76e`, integrada en `0215023`. Checks repetidos por el orquestador: 557/557 tests, `check` y copia en exit 0. El recorte por la vía del plugin se comprueba al instalar.
**En marcha:** tarea 9 (`ctx_069ce5eb684e`, Codex medio, `panel-reabrir-p9`) y adversario de la 8 (`ctx_d26ad48caf0d`, Antigravity, `panel-reabrir-adv8`), los dos desde `0215023`. Briefs en `~/.claude-personal/plans/panel-reabrir/`.
**Después:** revisar e integrar la 9, adversario de la 9, `/code-review medium main...panel-reabrir/orq`, los tres audits, fijar el release, prueba final, avisos, `freno`, merge, `update` y `restart`.

**Orden de merge:** `orq-segundo-plano` integra primero su arreglo de `aislado` (prueba final sobre `2f7ef59`, `msg_63304740603f`). No mover `main` hasta su aviso; después, traer `main` y recién ahí la prueba final.

**Adversario de la 8 (`r_ec5f4f1f2305`, `cbb0fe8`):** 22 tests pasan y 6 fallan, por 5 hallazgos. El archivo de tests queda sin integrar en `panel-reabrir-adv8`.
- **Se arregla** (`h_85ce5c038099`): por terminal, un error de la bandeja se registra como `leer estado`. En `readMail`, sacar `cliDirectory &&` de la condición y tomar de `adversario-vigia.test.ts` el test «terminal readMail exiting 126…». Va junto con lo que encuentren las revisiones.
- **Riesgo aceptado:** un comando colgado puede quedar vivo tras el corte de 23 s. Son lecturas; en el estado, los topes internos (3 + 18 s por proyecto) cortan antes, y solo puede pasar con la bandeja.
- **Riesgo aceptado:** al desactivar el plugin se espera la lectura en curso. Ya era así antes; lo normal son unos 4 s.
- **Riesgo aceptado:** el código `estado_exit` ante un corte de 9 s de Orca al leer la bandeja, que ya existía, y el margen con CRLF en la terminal de respaldo, que igual da error y no datos a medias.

**Tarea 9:** diff de `75ce84f` leído sin objeciones. Falta su `worker_done`, repetir los checks e integrarla. `test_catalogo` va a fallar hasta que se fije el release: es lo esperado.

## 2026-12-23 · traspaso · sesión e2e3d12d-8d2c-43e2-a87f-85ddba1096b5

Motivo: 30 % de contexto. No hay workers trabajando ni preguntas abiertas de este run. Las tareas 8 y 9 están aceptadas e integradas en `panel-reabrir/orq` (`91065b9`), sin pushear ni instalar. Rige foco.

**Tarea 9 aceptada:** `75ce84f`. Checks repetidos por el orquestador: 560/560 tests del plugin, `check` y copia en exit 0; 794 tests de Python con una sola falla, `test_catalogo`, porque el release sin fijar no coincide. Se corrige en el paso 3.

**Lo próximo:**
1. **Revisiones de las dos tareas juntas,** en paralelo: un adversario nuevo para la 9 (molde: `~/.claude-personal/plans/panel-reabrir/brief-adversario8.md`) y `/code-review medium` sobre `72122b4..HEAD` (tareas 8 y 9). Registrar los desenlaces con `hallazgo`.
2. **Un worker de arreglos** con `h_85ce5c038099` (detalle en «Adversario de la 8») y lo que pidan esas revisiones.
3. **Audits** `unslop-anything`, `unslop` e `impeccable` sobre el último commit de `supervisar-orca/`; después, fijar el release en `supervisar/orca-catalog.json`. La sección nueva de `estado`, «Contestadas con otro texto, a la espera del orquestador», entra en el de textos.
4. **Esperar el aviso de `orq-segundo-plano`** (`run_173bb565bfbd`): integra primero su arreglo de `aislado`, y hasta entonces no se mueve `main`. Después, traer `main`, volver a fijar el release y correr la prueba final sobre ese commit.
5. **Antes de integrar,** avisar al supervisor y a `run_173bb565bfbd`. `freno comprobar` va a pedir permiso: cambia `supervisar/skills/supervisar/scripts/estado`. Con el permiso pedido, ningún commit hasta integrar. Luego `freno integrar`, push, `update` y `restart`.
6. **Comprobar lo instalado:** hash igual al del catálogo; tres `panel.refresh` seguidos sin `leer bandeja del vigía` en `failures`; y una pregunta con respuesta de texto libre que siga oculta tras el `restart`.
7. **Entrega 3, pestañas hibernadas:** la prueba en vivo está hecha («prueba en vivo de pestañas hibernadas»). Plan para que lo firme Denis y, como punto aparte, la enmienda por la pregunta reemplazada mientras escribe (`msg_b619b2b63b20`). También proponerle mostrar en el panel cuando falla la lectura del vigía.

**Al cierre del intent:** además de lo ya anotado en el traspaso anterior, limpiar `panel-reabrir-adv8`. Su rama tiene un commit sin integrar a propósito (`cbb0fe8`, solo tests del adversario).

**Descartado:** integrar `adversario-vigia.test.ts` entero (758 líneas, 6 tests fallan por riesgos ya aceptados).

## 2026-12-23 · revisiones de las tareas 8 y 9, en turno noche · sesión 088977db-4880-4ede-bbfa-ada5fb049863

`main` con el arreglo de `aislado` (`7a2a008`) ya está en la rama (`601daae`): 560/560 tests del plugin, copia en exit 0 y 796 de Python con la única falla esperada, `test_catalogo`.

**Turno noche:** el supervisor avisó (`msg_20dd48e348b6`) que Denis lo arrancó. Sin push, merge, `update`, `restart`, `pregunta:` ni pedido de `freno`. Antes de la prueba final se integra `origin/main` como esté.

`/code-review medium` y el adversario de la 9 (`ctx_d57cf5aac0a2`, tests en `2727c4a`, sin integrar en `panel-reabrir-adv9`):
- **Se arregla:** las recomendadas de una tanda pisan un texto libre; una respuesta vacía oculta la pregunta; el texto libre da por confirmada una elección del bot tras un reinicio; un texto libre muy largo deja ilegible el proyecto por terminal; y `h_85ce5c038099`. Brief: `brief-arreglos-8-9.md`.
- **Riesgo aceptado:** si alguien elige en el bot después de un texto libre, el bot contesta «respondida» y no manda la elección. El orquestador repregunta igual, y el bot está en pausa.
- **Riesgo aceptado:** el sondeo del bot sigue prendido si fallan sus ajustes.
- **Descartado:** el evento de `estado` cuenta las filas de `questions`, que siguen ahí por diseño.

**Para que decida Denis, sin frenar el release:**
- Telegram sigue mostrando como abierta una pregunta con texto libre. Ya pasaba antes y la tarea 9 cubre solo el panel y el bot.
- (Detalle y opciones en `entrega-3.md`, decisión 4.) Si el orquestador no repregunta, la pregunta queda oculta en el panel y solo se ve en `estado`. Propuesta: que el vigía despierte solo al orquestador cuando una respuesta con texto libre lleva un rato sin atender, como ya hace con otros avisos. No depende de que Denis ni el supervisor miren. Es comportamiento nuevo: pide su OK.

**Arreglos aceptados:** `ef99fd4` (Codex bajo, `ctx_800feeed3949`), integrado en `9477769`; `origin/main` (`75aa093`) integrado en `854b986`. Diff leído. Checks repetidos por el orquestador: 563/563 tests del plugin, `check` y copia en exit 0.

**`/pr-review-toolkit:review-pr tests errors comments types`** sobre `d3f3f29..49d3ab6` (`r_8cb774072685`): sin críticos. Aplicado en `80fbcb6`, `a99e52c` y `c9d1988`: el README describía las lecturas por terminal y no explicaba el texto libre; faltaba un test de que el vigía y la barra lo ignoran (falla si se saca la condición); y faltaban unos comentarios con el porqué. Riesgo aceptado, todo en casos raros:
- una vista del panel de hasta un minuto puede contestar con una opción una pregunta que ya tenía texto libre;
- la pregunta de un trabajo caído no dice que ya tuvo texto libre;
- la tanda no informa qué pregunta salteó;
- falta un test del bot, que está en pausa.

**Audits sobre `c9d1988`** (`unslop-anything`, `unslop` e `impeccable`; `r_8932092345da` y su repetición): aprobados los tres. Es el último commit que cambia `supervisar-orca/` y el que se instala. Quedan cuatro menores como riesgo aceptado, todos de textos en casos raros: el aviso del bot sin título o con dos mensajes que no concuerdan, «Se cerró en otro lado» ante un texto libre que llega por chat y un error de lectura que todavía nombra la terminal. No repetir salvo que esa carpeta cambie.

**Release fijado:** `8c90acfeb99395cc9ac225d4c4fef10800d4fce3`, con `contentHash` `c3fe93358d246670398479ed9c504bcfc46e7df391239574aa4fdc3c403412b4`; `test_catalogo` en verde. Checks del orquestador sobre el mismo código: 564/564 tests del plugin, `check`, copia y readme en exit 0, y los 799 tests de Python.

## 2026-12-23 · prueba final · run run_65ac91c463f9 · task_92a181d9f37a

prueba final: aprueba · commit dafa1c3cfe3624333204fdc7034e7f193860206b

HEAD y árbol limpio antes y después → pasa
nivel → exit 0 (foco: sin firma verificar)
grafos → exit 0
orca plugin test supervisar-orca → exit 0 (564/564)
orca plugin check supervisar-orca → exit 0
bash tests/readme.sh → exit 0
bash tests/supervisar-orca-copia.sh → exit 0
bash tests/espejos.sh → exit 0
git merge-base --is-ancestor origin/main HEAD → exit 0 (origin/main 75aa093)
bash tests/plugin.sh < /dev/null → exit 0 (799 tests, OK con 10 expected failures; ninguna en test_estado.py ni test_responder.py)
python3 -m unittest discover -s ai-native-sdlc/tests → exit 0 (26 tests)
Vigía: bandeja >45.000 bytes y estado como proceso sin terminales; sin CLI, error "leer bandeja del vigía" sin datos a medias → pasa (vigia-worker.test.ts:803-883)
Bandeja ilegible no tira los proyectos → pasa (mismos casos, tamaño 0)
Texto libre sigue en questions con free_text, sin número, y sale en su sección → pasa (test_estado.py:834)
Worker recién iniciado: no sale en panel, barra ni bot, ni la persigue el vigía → pasa (worker.test.ts:1892; vigia-worker.test.ts:23)
Opción válida o definitiva: la cierran; respuesta vacía no la oculta → pasa (test_estado.py:879 y :82)
Texto libre no autoriza firma, freno, cierre ni tanda; --recomendadas no la contesta → pasa (test_estado.py:834 sobre el verificador común; test_responder.py:475)
Release = subtree split y contentHash → pasa (8c90acfe..., c3fe9335...)
Entrega, cinco campos y "Antes de la prueba final" → pasa (adversarios, code-review, review-pr y audits constan en avance.md; audits sobre c9d1988, último commit de supervisar-orca e incluye b6b8fef; línea de CLAUDE.md y release comprobados)
Después del merge y Comprobación → no verificable (no se instaló; no corrí update ni restart)

Revisión de cierre (hecha por mí, sin avance.md como escritura; evidencia = código y tests con host y CLI falsos, no el panel instalado)
Resultado 1 · "avisar que está suspendido o cerrada, y el clic lleva o reabre" → cumple en el alcance de las entregas 1 y 2 · panel.tsx:774-781 y 1084-1097, reabrir.test.ts verdes. Límite: una pestaña hibernada por Orca sigue contando como viva (scripts/estado:925-927) y no sale en esas listas; es la entrega 3, excluida de esta prueba y diferida por Denis (msg_4c6993b8929c)
Resultado 2 · "una vez que lo mandé, poder ir a la pestaña" → cumple · panel.tsx:402-427, panel.test.tsx:3200 y 3245
Resultado 3 · "responder tarda 2 s o menos" → no verificable en este commit · medición previa de la entrega 1 instalada: mediana 754 ms (avance.md)
Restricción · el clic es el OK para retomar → cumple · reabrir solo se pide al tocar la fila (panel.tsx:683)
Restricción · dos clics no abren dos pestañas, nunca otra sesión (con la excepción de dormidas) → cumple · reabrir.test.ts:642, reabrir.ts:232
Restricción · si no se puede reabrir, lo dice y no abre → cumple · panel.tsx:30-34, reabrir.ts:130-131
Restricción · comprobar abierta antes de enviar, sin doble envío → cumple · worker.test.ts:1019
Restricción · audits sobre el último commit que se instala → cumple · avance.md, c9d1988
Cambio · orden de las preguntas → cumple · panel.tsx:963-1005, panel.test.tsx:860
Cambio · excepción de la pestaña dormida → cumple · reabrir.ts:46-98; caso real no verificable
Fuera de alcance · sin reapertura sin clic, sin sesiones nuevas, sin pausar ni reanudar → cumple · reabrir.ts:232 usa siempre --resume
Pregunta · cómo mostrar el punto 2 → cumple · aviso con botón "Ir a la pestaña contestada"
Pregunta · "Suspendido" → cumple · implementado
Pregunta · carpeta que ya no existe → cumple · reabrir.test.ts:208
Flujo · responder, ir a la pestaña, reabrir → cumple con fakes; en Orca instalado no verificable
Finalización · intent, spec y plan aceptados, plan hecho, nada sin commitear → cumple para las tareas 1-9; el intent sigue abierto por la entrega 3
deuda · código · impacto 4 · riesgo 3 · esfuerzo 3 · pestañas hibernadas por Orca no salen en el panel (entrega 3)
deuda · código · impacto 2 · riesgo 2 · esfuerzo 2 · Telegram muestra abierta una pregunta contestada con texto libre

## 2026-12-23 · para retomar: integrar e instalar las tareas 8 y 9

Aprobada sobre `dafa1c3` (`r_34610557995c`). Los commits posteriores de la rama son solo de `intent/`. Durante el turno noche no se pidió el permiso ni se integró nada: falta el OK de Denis.

Desde este worktree, con `F=/home/denis/Proyectos/project-supervisor/supervisar/skills/supervisar/scripts/freno`:
1. `git fetch origin && git merge-base --is-ancestor origin/main HEAD`. Si `main` avanzó, traerla; si cambió código, repetir los checks y la prueba final.
2. Avisar al supervisor y a `run_173bb565bfbd`.
3. `python3 $F comprobar --operacion integrar --destino main` y, como va a pedir permiso, `python3 $F pedir --operacion integrar --destino main`. Desde ahí, ningún commit hasta integrar.
4. Con el `a` de Denis: anotar `<previo>` = `git rev-parse main`; `python3 $F integrar panel-reabrir/orq`; `python3 $F publicar main`.
5. En `~/Proyectos/project-supervisor`: `orca plugin update local.supervisar-orca` y `orca plugin restart local.supervisar-orca`.
6. Comprobar: `source.contentHash` de `orca plugin list --json` igual a `c3fe93358d246670398479ed9c504bcfc46e7df391239574aa4fdc3c403412b4`; tres `panel.refresh` seguidos sin `leer bandeja del vigía` en `failures`; y una pregunta con respuesta de texto libre que siga oculta después del `restart`.

**Entrega 3:** spec y plan en borrador en `entrega-3.md`, con cuatro decisiones para Denis. Sin implementar.

## 2026-12-23 · traspaso · sesión 088977db-4880-4ede-bbfa-ada5fb049863

Motivo: 30 % de contexto. El turno noche terminó y Denis reabrió la pestaña desde el panel a las 09:16. No hay workers trabajando, gates ni preguntas abiertas de este run. `main` sigue en `75aa093`, ya integrado. La rama no está pusheada. Rige foco.

**Lo próximo:**
1. **Integrar e instalar las tareas 8 y 9,** con los pasos de «para retomar: integrar e instalar las tareas 8 y 9». El permiso de `freno` todavía no se pidió. El «`run_173bb565bfbd`» que hay que avisar es `orq-segundo-plano`, que hoy también retomó.
2. **Avisar al supervisor cuando esté instalado:** espera eso para pasar el proyecto a segundo plano, si Denis lo ordena.
3. **Mandar a Denis las cuatro decisiones de `entrega-3.md`,** cada una como `pregunta:` y sin que frenen el paso 1. No commitear nada en la rama entre el pedido de permiso y la integración, tampoco sus respuestas.
4. **Con sus respuestas,** enmendar el intent en `## Cambios` solo por lo que apruebe, revisar el borrador (nadie más lo leyó), pasarlo a `spec.md` y `plan.md` y pedirle la aprobación. Primera tarea: la 10, la prueba en vivo con el plugin.

**Al cierre del intent:** a la limpieza ya anotada se suman `panel-reabrir-adv9` (`2727c4a`, tests del adversario, sin integrar a propósito) y `panel-reabrir-final5`.

## 2026-12-23 · tareas 8 y 9 integradas e instaladas · sesión e6f40c0e-2c87-4593-8b56-8110369e5235

Permiso de `freno`: `msg_ca3821818969`, "a) Autorizar". `<previo>` = `75aa09386af2ed37494a5ae5cf9a3a310f3ceb7c`, `<nuevo>` = `83e48af49da9fe2b87bfbe4b16a0846636209139`, publicado. `update` y `restart` hechos.

**Comprobación:**
- el `contentHash` instalado es el del catálogo, `c3fe9335…`;
- desde el reinicio, los `panel.refresh` salen con `failures` vacío; hasta el último anterior, todos daban `invalid_frame` en `leer bandeja del vigía`;
- `msg_6b8b285f317a`, contestada con texto libre, seguía después del `restart` en «Contestadas con otro texto», fuera de las preguntas abiertas de `estado`. No se miró el panel dibujado.

**Entrega 3:** Denis contestó tres de las cuatro decisiones (`entrega-3.md`); las dos que agrandan el intent están en sus `## Cambios`. Falta la 4: `msg_27a9c5919938`.

**Denis contestó la 4** (`msg_27a9c5919938`, a): enmienda en el intent y borrador completo en `entrega-3.md`, `02389f5`.

**Segundo plano desde las 09:29** (`msg_99e6a1ac7a61`, vía supervisor). El intent se aceptó en foco (`9505d5f`, 2026-12-22 14:36, `msg_35dac60d96d5`), antes del primer cambio de nivel (23:36): Denis sigue firmando el spec, el plan y las enmiendas, y los lanzamientos, ramas y cierre van con `aislado` y `freno`. Solo `claude-personal` o `codex`.

**Frenado:** no se lanza nada hasta que el supervisor avise que se renovó la certificación de ejecutores (`stale_executor`; la renueva `run_173bb565bfbd`). Lo primero es la revisión del borrador, de solo lectura: `~/.claude-personal/plans/panel-reabrir/brief-revision-entrega3.md`, Codex medio. Con sus arreglos, pedirle a Denis el spec y después el plan.

## 2026-12-23 · traspaso · sesión e6f40c0e-2c87-4593-8b56-8110369e5235

Motivo: lo pidió Denis, con 29 % de contexto. Las tareas 8 y 9 están integradas, publicadas e instaladas (`83e48af`). La rama tiene además commits solo de `intent/`, sin pushear ni integrar. No hay workers trabajando, gates ni preguntas abiertas de este run.

**Lo próximo:**
1. **Esperar el aviso del supervisor** de que se renovó la certificación de ejecutores. Hasta entonces no se lanza nada.
2. **Revisión fresca del borrador `entrega-3.md`:** Codex medio, con `aislado`, en un worktree `panel-reabrir-p<n>/…`. Brief listo: `~/.claude-personal/plans/panel-reabrir/brief-revision-entrega3.md`. Verificar cada hallazgo en el código, aplicar los que correspondan y registrarlos con `hallazgo`.
3. **Pedirle a Denis el spec y, con su OK, el plan,** cada uno como `pregunta:` al supervisor. Al pedir el spec, decir primero y aparte que un aviso por falla de la bandeja despierta a todos los supervisores disponibles y gasta cuota de cada uno.
4. **Con los dos aprobados,** pasar los requisitos a `spec.md` y las tareas a `plan.md`, crear los pasos 10 a 15 y empezar por la 10, la prueba en vivo. Frenar si la sesión dormida vuelve con menos restricciones.

**A mirar en la revisión:** el texto libre sin atender depende de que la bandeja traiga la respuesta ya leída; y un intent pausado con la pestaña dormida va a «Dormida», no a «Suspendido» (REQ-12), lo que matiza el REQ-6.

**Al integrar la entrega 3:** estos commits de `intent/` cambian el intent aceptado, así que `freno` va a pedir permiso; van en el mismo pedido.

**Al cierre del intent:** sigue pendiente la limpieza anotada en los traspasos anteriores: workers sin `released` y sus worktrees, incluidos `panel-reabrir-adv8` y `-adv9`, con tests sin integrar a propósito.

**Corrección, 09:34: volvimos a foco** (`msg_c5c282114e87`, vía supervisor en `msg_df2c9316740e`): git 2.98 rompió los commits dentro de `aislado`. El paso 1 de arriba ya no aplica: la revisión del borrador se lanza ya, sin `aislado`, con el lanzamiento habitual y Codex medio. No tocar `aislado` ni `probar-frenos`: los arregla `run_173bb565bfbd`. Se abrió `orq-hook-handoff`, que va a cambiar reglas de `supervisar`: puede chocar con esta rama al integrar.

## 2026-12-23 · revisión del borrador de la entrega 3 · sesión 9afeb284-c9ee-4e81-9651-394b8b1e11b1

Codex medio, contexto nuevo, dos pasadas (`ctx_c1fff80c9c81`, `ctx_e0bc7197b88a`): 12 y 4 hallazgos, comprobados en el código. Aplicados 14.
- **Lo central:** `orca terminal list` no dice qué sesión hay en una pestaña dormida. El panel la despierta sin texto, comprueba la conversación y recién ahí escribe. La tarea 10 dice si se puede; si no, frena la 12.
- **Dato nuevo:** Orca también duerme supervisores (hoy, dos de siete pestañas dormidas). De ahí sale el REQ-23.
- **Riesgo aceptado:** un aviso del vigía pendiente se pierde si se reinicia el plugin mientras `estado` sigue fallando; ya estaba en Concerns.
- **Descartado:** contar el despertar de `a` o `g` como el de `h`. Avisan cosas distintas, y Denis pidió despertar al que leyó y no atendió.

**Spec de la entrega 3 aceptado** (`msg_4215eca0a754`, a) y pasado a `spec.md`. Antes Denis había contestado con una pregunta (`msg_2561fdd6ada5`), que no contó como aprobación. El plan sigue en borrador en `entrega-3.md`.

## 2026-12-23 · traspaso · sesión 9afeb284-c9ee-4e81-9651-394b8b1e11b1

Motivo: plan recién aceptado (`msg_147ed8d917f3`, "a) Aprobar el plan"), con 25 % de contexto. Spec y plan de la entrega 3 están en `spec.md` y `plan.md`, «Entrega 3». Nada implementado. No hay workers trabajando ni preguntas abiertas de este run. Rama sin pushear, con commits solo de `intent/` después de `83e48af`. Rige foco.

**Pasos creados:** 10 `task_703dd8f276fb`, 11 `task_1de091b6bb05`, 12 `task_356a69a89576`, 13 `task_9ada243832e4`, 14 `task_462ce137a58b`, 15 `task_dbf725d15571`.

**Lo próximo:**
1. **Pasos 10 y 11 a la vez,** cada uno con un worker hijo (`--parent <paso>`). El 11, en un worktree propio desde esta rama. Los briefs anteriores de `~/.claude-personal/plans/panel-reabrir/` sirven de molde.
   - Paso 10: abrir primero la pestaña de prueba, porque Orca tarda unos 30 minutos quieta y fuera de foco en dormirla. Usar solo pestañas y workspaces descartables: hoy hay siete dormidas y varias son de otros proyectos. Denis ya sabe que se instala un plugin descartable, que se borra al terminar, y que Orca puede saltar de pestaña unos segundos.
   - No mandar un Enter para despertarla: puede aceptar un diálogo.
2. **Según el paso 10:** frenar la 12 y preguntarle a Denis si vuelve con menos restricciones, si no se puede comprobar la conversación antes de escribirle o si solo despierta al ir a ella. Su resultado sobre el correo define una rama de la 15.
3. **Después, de a una:** 13, 12, 14 y 15. Si la 12 está frenada, siguen la 14 y la 15.
4. **Al final:** adversario, `/code-review medium`, `/pr-review-toolkit:review-pr tests errors comments types`, tres audits, release, prueba final y permiso de `freno`. Los commits de `intent/` van en ese pedido. Avisar antes al supervisor y a `run_173bb565bfbd`.

**Hallazgos abiertos:** ninguno. Desenlaces de las dos revisiones en `r_2e6042af42c0` y `r_16f680aa91c2`, y en «revisión del borrador de la entrega 3».

**A tener en cuenta:** `orq-segundo-plano` y `orq-hook-handoff` cambian `supervisar` a la vez; quien integre después trae `main`.

**Al cierre del intent:** sigue la limpieza anotada en los traspasos anteriores.

## 2026-12-23 · ejecución de la entrega 3 · sesión c83a0e91-e662-48f8-a0b0-1f783a0cf9cb

- **Paso 10** (prueba en vivo): `task_4163f25be9a6`, `ctx_0831f3e15a7f`, Claude Sonnet 5.6 en medium, en este worktree y sin tocar el repo. Informe: `~/.claude-personal/plans/panel-reabrir/resultado-paso10.md`. Crea los workspaces `prueba-despertar-a` y `-b`, y los borra al terminar.
- **Paso 11** (`estado`): `task_3a5502260032`, `ctx_7c7a38779973`, Codex en medium, en `panel-reabrir-p11`.
- **Contrato para el panel:** `dormidas` tiene los campos de `caidos` más `terminal`, con `questions` vacío; cada pregunta abierta suma `replaces`, `[]` si no reemplaza a ninguna.
- **Codex:** al paso 11 le hizo falta un segundo mensaje, porque cerró el primer turno sin empezar. Tiene 89 % de la cuota semanal usada: los pasos 12 a 15 van con Sonnet o Antigravity si se corta.
- **Deuda 16** (`msg_e81291e8d1e0`, del supervisor): al tocar `worker.ts` (pasos 12 o 14), confirmar que `duration_ms` cubre verificar y enviar. Si es así, cerrar el ítem de `intent/deuda.md`: las últimas 20 respuestas dieron entre 628 y 785 ms.

**Paso 11 integrado, sin cerrar** (`4c64faf`, merge `6a6bdee`). Diff revisado. Corridos por el orquestador: suite de Python (801; fallan 2 de `test_aislado`, que también fallan en la base, y el `commit` del catálogo, que se fija en el release), copia, `orca plugin test` y `check`.
- **Falta por REQ-12:** `orq-conexion-simple` (flock-validate) duerme, pero su pestaña es `term_0f310a03…` y su alta dice `term_5cb12242…`. `estado` busca por el id del alta, como pide el plan, y no la informa: la da como «posible traspaso».
- **Qué falta saber:** cuándo cambia ese id. Se sumó a la medición del paso 10. Con eso se decide cómo reconocerla y recién ahí se acepta el paso.

**Paso 13 lanzado:** `task_dd800b9db777`, `ctx_5914c47a44e6`, Claude Sonnet 5.6 en medium (Codex tiene poca cuota semanal), en `panel-reabrir-p13`, rama `panel-reabrir-p13/reemplazo`.

**Paso 13 aceptado:** `a334226`, merge `c8619aa`. Diff revisado; `orca plugin test` (573), `check` y copia en verde, corridos por el orquestador. Se apartó del plan en que `ClosedNotice` no suma un campo: su id ya nombra la pregunta vieja. Falta mirarlo a 320 px (escenario `reemplazada` de `panel.check.ts`).

**Orden cambiado:** el 14 va antes que el 12, que espera el resultado del 10. `task_4879767ffdb6`, `ctx_e8e22cced86a`, Claude Sonnet 5.6 en medium, en `panel-reabrir-p14`, rama `panel-reabrir-p14/vigia-no-lee`.

**Deuda 16 cerrada:** `duration_ms` corre desde que el worker recibe el pedido hasta que termina el envío (`worker.ts`, `answerQuestion`), así que cubre verificar y enviar. Las últimas 20 respuestas dieron entre 628 y 785 ms, según el supervisor.

**Paso 14 revisado, con arreglo pedido** (`273b527`): 586 tests del plugin, `check` y copia en verde, corridos por el orquestador. Dos defectos: en «Solo registrar» una falla ya anotada pide una lectura por minuto mientras dure, y un proyecto sin carpeta o sin supervisor deja su falla pidiendo relecturas para siempre. Arreglo: `task_af1b23ca0e5a`, `ctx_4be7ef3a4065`, en `panel-reabrir-p14`.

**Paso 10, resultado parcial** (`resultado-paso10.md`; falta medir la segunda dormida):
- Ctrl+U por `orca terminal send`, sin Enter, despierta con el workspace inactivo, sin mover la vista y sin dejar borrador. Un correo a su run también. Sin texto, o con `terminal.focus`, no despierta.
- `agents.list` muestra la sesión de una dormida: se puede comprobar **antes** de despertar, pero no prueba que haya despertado. Eso lo dice `ptyId`.
- Vuelve con el mismo modelo y modo de permisos, un proceso y un mensaje. Se pierden las banderas de arranque (`--allowedTools`, y por inferencia `--disallowedTools` y `--settings`). Los orquestadores no se lanzan con esas.
- Ninguna condición de freno se cumple si el worker usa el CLI de Orca.
- El `handle` cambia al despertar abriendo el workspace; `tabId` y `leafId`, no.
- Una pestaña a la que se le mató solo Claude parece dormida a los 30 minutos, y el envío la retoma con su sesión: se acepta, porque es lo que se quiere al tocarla.

**Paso 11, arreglo:** `task` en `panel-reabrir-p11`: reconocer la pestaña también por `sender_pane_key` del alta (`tabId:leafId`). `orq-conexion-simple` queda afuera: se reabrió en otra pestaña sin mandar alta.

**Pasos 11 y 14 aceptados e integrados** (`8255526`, merge `7a6dfbe`; `821bcae`, merge `3e7553b`). En la rama combinada: `orca plugin test` 589 y `check` en verde antes de integrar el arreglo del 11, que solo toca `estado`; después, suite de Python (802 tests; fallan los 2 de `test_aislado`, que fallan también en la base, y el `commit` del catálogo) y copia. Worktrees y ramas de los pasos 11, 13 y 14, borrados.

## 2026-12-23 · traspaso · sesión c83a0e91-e662-48f8-a0b0-1f783a0cf9cb

Motivo: 29 % de contexto, antes de lanzar el paso 12. Aceptados: 11, 13 y 14. Sin preguntas ni gates abiertos. Rige foco. Rama sin pushear.

**Trabajando:** solo el paso 10, `task_4163f25be9a6`, `ctx_0831f3e15a7f` (Claude Sonnet, pestaña `paso10-prueba-viva`). Le falta medir la segunda dormida (hacia las 11:05), completar el informe y limpiar `prueba-despertar-a` y `-b` y el plugin descartable. No relanzarlo.

**Lo próximo:**
1. **Paso 12,** `task_356a69a89576`, sin esperar al 10: lo que falta medir no lo cambia. Worker hijo en un worktree propio desde esta rama; molde: `~/.claude-personal/plans/panel-reabrir/brief-paso14.md`.
2. **Al reportar el 10:** leer `resultado-paso10.md`, comprobar que la limpieza se hizo y cerrar `task_703dd8f276fb`.
3. **Paso 15,** `task_dbf725d15571`, después del 12. Al orquestador dormido se lo despierta por correo a su run: funciona y conserva el modo de permisos. Con una dormida, `agents.list` no prueba que esté despierta.
4. **Al final,** lo del punto 4 del traspaso anterior: adversario, `/code-review medium`, `/pr-review-toolkit:review-pr tests errors comments types`, tres audits, release, prueba final y permiso de `freno`, avisando antes al supervisor y a `run_173bb565bfbd`.

**Diseño del paso 12, según la prueba en vivo:**
- **Antes de despertar:** `agents.list` del workspace tiene que mostrar, para el `terminal` de la fila de `dormidas`, la sesión de esa fila. Si muestra otra o ninguna, no se manda nada y la fila lo dice.
- **Despertar:** desde el worker, con el CLI (`runProcess` y `cliDirectory`), `orca terminal send --terminal <handle> --text <U+0015>`, sin `--enter`. Justo antes, `orca terminal list --json` tiene que seguir dando los tres campos de una dormida: si ya despertó, no se manda, porque Ctrl+U borraría lo que Denis haya escrito.
- **Confirmar:** hasta 30 s, la fila con el mismo `tabId` y `leafId` con `ptyId` no nulo; de ahí sale el `handle` vigente. No exigir `connected` ni `live`: sin foco queda `unverifiable`.
- **Después:** `resume`, que enfoca, vuelve a comprobar la sesión y manda el mensaje una vez.
- **Cambia respecto del plan:** esperar a que `agents.list` muestre la sesión no alcanza, porque también la muestra dormida. La señal es `ptyId`.
- **Sin CLI** (`cliDirectory` nulo): no se puede despertar; la fila lo dice.

**Descartado:** despertar sin texto, con `terminal.focus` o activando el workspace (no despiertan, o mueven la vista y despiertan una sola); mandar el pedido de retomar por correo en lugar de `resume` (se aparta del plan aprobado sin necesidad).

**Hallazgos abiertos:**
- `sessions` de `estado` da por ausente, y como «posible traspaso», a una dormida cuyo id cambió. Es de antes y no afecta al panel.
- Falta mirar a 320 px el aviso «La reemplazó otra pregunta» (escenario `reemplazada`).
- README, vigía: dice que relee cada 60 s mientras haya una falla sin avisar; con «Solo registrar» ya no. Corregirlo en el paso 15, que toca ese archivo.

**Cuota:** Codex, 89 % de la semanal usada a las 09:52. Los pasos 13 y 14 los hizo Claude Sonnet en medium, sin problemas: pestaña propia con `--permission-mode auto` y `worker-start --terminal`.

**Al cierre del intent:** cerrar en `intent/deuda.md` el ítem de las pestañas hibernadas y hacer la limpieza anotada en los traspasos anteriores.

## 2026-12-23 · ejecución de la entrega 3 · sesión 4c82e6ee-8247-469c-94be-22515f124180

**Paso 12 lanzado:** `task_2b04afdd1312`, `ctx_796924ec36fa`, Claude Sonnet 5.6 en medium, en `panel-reabrir-p12`, rama `panel-reabrir-p12/dormidas`. Brief: `~/.claude-personal/plans/panel-reabrir/brief-paso12.md`, con el diseño del traspaso anterior y dos precisiones:
- `liveTerminal()` daría por viva a una dormida, porque `agents.list` la sigue mostrando: que está despierta lo dice solo `ptyId`.
- Si un toque anterior la despertó y venció antes de verla volver, el mensaje de retomar se manda una vez en el toque siguiente.

El paso 10 sigue trabajando. El 15 espera al 12, porque comparten archivos.

**Paso 12 revisado, con arreglo pedido** (`0d1350d`): diff leído; 608 tests del plugin, `check` y copia en verde, corridos por el orquestador. Defecto: si la sesión de la fila ya corre despierta en otra pestaña, el toque levanta un segundo proceso sobre la misma conversación. Arreglo: en `panel-reabrir-p12`, brief `brief-paso12-arreglo.md`.
- **Apartamientos aceptados:** otro toque con la pestaña todavía dormida vuelve a mandar Ctrl+U (se comprueba justo antes que siga dormida); sin CLI no hace nada, ni siquiera enfocar; una fila de «Pestaña cerrada» que la lectura fresca da como dormida pide actualizar.
- **Riesgo aceptado:** si la retomada falla y queda una shell, el pedido de retomar puede escribirse ahí; no lleva caracteres activos.
- **Para la prueba final:** despertar una pestaña de verdad desde el panel instalado; los tests usan un CLI falso.

**Paso 12 aceptado e integrado** (`694f37d`, merge `511f987`). En la rama combinada, corridos por el orquestador: `orca plugin test` 610, `check` y copia en verde. Worktree y rama borrados. Falta mirar a 320 px los escenarios `dormida` y `reemplazada`.

**Paso 15:** en `panel-reabrir-p15`, rama `panel-reabrir-p15/texto-libre`, brief `brief-paso15.md`. Precisión que el plan no trae: una dormida de un proyecto en segundo plano no se despierta por correo, porque Orca la retomaría sin `aislado`; el aviso va directo al supervisor.

**Hallazgo abierto, de antes:** `a` y `g` mandan correo a cualquier orquestador quieto, también a uno dormido en segundo plano, y eso lo retomaría sin `aislado` (inferido de la prueba del paso 10, sin probar). Queda fuera de esta entrega: proponerlo aparte.

**Reinicio de Orca (cerca de las 11:07):** los workers de los pasos 10 y 15 (`ctx_b57958fe6608`, `task_57d4390fec2b`) siguen vivos; no se relanzó nada.

**Falla del panel tras el reinicio** (`msg_f22c9c611bfa`, `msg_76714ba2b82b`): causa confirmada y arreglo aprobado como tarea 16 de `plan.md`. Pregunta `msg_8ce9a2d17bc4`, con gate sobre `task_5778de97cd35`. Si se aprueba, va después del 15. Captura: `~/.claude-personal/plans/panel-reabrir/captura-reinicio-pestana-cerrada.png`.

**Tarea 16 aprobada** (`msg_ae39db3b9e78`, "a) Sumarlo a la entrega 3 como tarea 16"): pasada a `plan.md`; gate `gate_8543f3fceaf8` resuelto. Paso `task_5778de97cd35`. Se lanza cuando se integre el 15, porque comparten el README.

**Paso 15 aceptado e integrado** (`efb2fc1`, merge `eed4fc2`; el plugin de la rama combinada es idéntico al probado). Diff leído; `orca plugin test` 631, `check` y copia en verde, corridos por el orquestador. Worktree y rama borrados.
- **Aceptado:** dos respuestas distintas sin atender del mismo run pueden dar dos despertares en la misma lectura (REQ-20 es uno por respuesta). El episodio de una respuesta superada queda guardado hasta que se cierra la pregunta.
- **Para el adversario:** el test «a project whose estado answers skip leaves no failure and no rereading» le falló una vez al worker (5 relecturas en vez de 4). No se repitió en ocho corridas simultáneas del archivo; causa sin conocer.
- **Para la prueba final:** el despertar por correo de una dormida se probó solo con un Orca simulado.

**Paso 16 lanzado:** `task_d49dbcd20580`, `ctx_6438b418d332`, Claude Sonnet 5.6 en medium, en `panel-reabrir-p16`, rama `panel-reabrir-p16/tras-reinicio`, brief `brief-paso16.md`. Precisión que el plan no trae: una fila de «Suspendido» en los primeros 30 s también vuelve provisoria la lectura, porque una pausada viva sin enganchar corre el mismo riesgo.

**Paso 10 aceptado** (`resultado-paso10.md`). Limpieza comprobada: sin pestañas, workspaces, ramas ni plugin de prueba. Lo que faltaba medir no cambia el paso 12:
- `tabId` y `leafId` tampoco cambiaron en la segunda dormida, que se volvió a despertar por correo.
- **Retomada fallida** (probada una vez): queda una shell con `ptyId` no nulo, `terminal.focus` da `true` y `agents.list` quita la sesión. El panel exige las dos cosas, `ptyId` y la sesión en `agents.list`, así que no escribe. No se midió cuánto tarda la lista en quitarla.
- El informe propone exigir además un proceso `--resume <sesión>`. **Descartado:** solo cubre ese intervalo, y el pedido de retomar no lleva caracteres activos de shell (riesgo ya aceptado).

## 2026-12-23 · traspaso · sesión 4c82e6ee-8247-469c-94be-22515f124180

Motivo: 30 % de contexto. Aceptados e integrados: 10 a 15. Sin preguntas ni gates abiertos. Rige foco. Rama sin pushear, desde `83e48af`.

**Trabajando:** solo el paso 16, `task_d49dbcd20580` (paso `task_5778de97cd35`), `ctx_6438b418d332`, Claude Sonnet, en `panel-reabrir-p16`. A las 11:47 tenía cambios sin commitear. No relanzarlo si sigue vivo. Si se cortó por cuota (la ventana estaba al 93 % a las 11:30 y se renueva a la 1:50), seguirlo con otro modelo del mismo nivel sobre esos cambios.

**Lo próximo:**
1. **Al reportar el 16:** leer el diff completo; correr `orca plugin test`, `check` y la copia, en paralelo; integrar, aceptar, borrar su worktree. El brief le pide frenar con ask si algún test actual queda desactualizado: no aflojarlos sin mirar el motivo.
2. **Cierre de la entrega 3,** sobre la rama integrada (`83e48af..HEAD`): adversario, `/code-review medium` y `/pr-review-toolkit:review-pr tests errors comments types`. Van a la vez y con una sola llamada a `hallazgo revision` por cada uno.
3. **Después:** tres audits (`unslop-anything`, `unslop`, `impeccable`) sobre el último commit que se instala, volver a fijar el release, prueba final y permiso de `freno`. Avisar antes al supervisor y a `run_173bb565bfbd`. Anotar el SHA de `main` antes del merge.
4. **Al informar el resultado del 16,** avisarle al supervisor: lo pidió en `msg_76714ba2b82b`.

**Para el adversario:**
- El test «a project whose estado answers skip leaves no failure and no rereading», que falló una vez sin causa conocida.
- Tiempo total de un toque a una dormida que no vuelve: el envío del byte puede tardar hasta 23 s (tope de `runProcess`) y los 30 s de espera corren después. REQ-14 dice 30 s.
- Las tareas 12 y 16 juntas: tocar una dormida justo tras reiniciar Orca.

**Para la prueba final:** despertar una dormida de verdad desde el panel instalado y un aviso por correo a otra; reiniciar Orca y mirar el panel los primeros 45 s (eso lo hace Denis: pedirlo); mirar a 320 px los escenarios `dormida`, `reemplazada` y el nuevo de la 16.

**Hallazgo abierto, fuera de esta entrega:** `a` y `g` mandan correo también a un orquestador dormido en segundo plano, y Orca lo retomaría sin `aislado` (inferido, sin probar). Falta proponérselo a Denis aparte.

**Al cierre del intent:** el ítem de las pestañas hibernadas en `intent/deuda.md` y la limpieza anotada en los traspasos anteriores.

## 2026-12-23 · cierre de la entrega 3 · sesión 1c173425-f721-45dc-b1a2-251dc3758d40

**Paso 16 aceptado e integrado** (`236423c`, merge `7738cf3`). Diff leído; `orca plugin test` 641, `check` y copia en verde, corridos por el orquestador. Worktree y rama borrados. Supervisor avisado (`msg_1f5d278deeac`).
- **Tests actuales:** unos 130 leían trabajos cerrados apenas montado el worker. Ahora montan con `mountStarted` (`test/started.fixture.ts`), que lo da por arrancado hace 31 s. Comprobado con un diff: solo cambian el nombre y el import; ningún assert.
- **Arreglo pedido en la revisión:** si falla la relectura de los 15 s, se programa otra mientras no pasen los 30 s.
- **Límites:** si `estado` falla en un solo proyecto durante la relectura, sigue el camino de siempre; una lectura a la vez truncada y provisoria no muestra el texto de lista incompleta hasta la siguiente.

**Revisiones en marcha sobre `83e48af..7738cf3`,** a la vez:
- Adversario: `task_d46892c31e7b`, `ctx_6f6dda15887a`, Claude Sonnet 5.6 en medium, en `panel-reabrir-adve3`. Codex (`task_425af420ee78`, cancelada) tomó el pedido como explotación de seguridad y no lo hizo; se la detuvo sin que leyera la aclaración que se le mandó. Brief: `~/.claude-personal/plans/panel-reabrir/brief-adversario-e3.md`.
- `/code-review medium` y `review-pr` (tests, errors, comments, types; subagentes en Sonnet), en esta sesión. Si la sesión se corta, se vuelven a correr.

**Revisiones terminadas:** `review-pr` `r_f0d190cbebad` (20 hallazgos: 17 a arreglar, 3 riesgos) y `/code-review medium` `r_859b43023334` (4 descartados; otros dos coinciden con los de `review-pr`). Ninguno crítico. Los importantes de código:
- `h_556f27e465cd`: un orquestador que despertó con otro handle y no mandó alta recibe un «no se pudo despertar» falso ante el supervisor. Se arregla con un campo opcional `terminal` en la salida de `estado`.
- `h_f6993f151e9b`: tocar una dormida durante la lectura provisoria da un error que no explica la espera. **Decisión:** se sigue sin despertar nada en esa ventana, porque no se sabe qué informa Orca antes de enganchar las pestañas y Ctrl+U podría borrar un borrador; cambia solo el mensaje.

**Descartados:** que el pedido del panel venza a los 30 s (pide 90 s y Orca acepta hasta 120 s); que el aviso `h` salga con el orquestador trabajando (REQ-21 pide avisar si no la atendió); el reemplazo que llega en otra lectura sin borrador; y el release sin fijar, que va después de los arreglos.

**Arreglos:** brief en `~/.claude-personal/plans/panel-reabrir/brief-arreglos-e3.md`. Se lanza cuando reporte el adversario, sumando lo suyo.

**Adversario terminado** (`77c2f66`, sin integrar): `r_1aa9c5a538ea`. Un defecto importante, confirmado: `h_0aa389e28572`, en la lectura provisoria el vigía avisa que no pudo despertar a un orquestador cuya pestaña todavía no se enganchó, y después ya no lo despierta. Coincide además en `h_556f27e465cd` y `h_f6993f151e9b`. Cuatro riesgos aceptados y un descarte.
- **Test intermitente, causa encontrada:** es del test. `advanceAndFlush` no espera la E/S real del refresco del bot; reproducido ocupando los hilos de libuv.

**Arreglos lanzados:** `task_2cdc2225bfa2`, `ctx_bafab05df044`, Claude Sonnet 5.6 en medium, en `panel-reabrir-fixe3`, rama `panel-reabrir-fixe3/arreglos`, que parte de `77c2f66`. Al integrarla entran también los tests del adversario; después se borran los dos worktrees.

**Arreglos aceptados e integrados** (`dc36e3f`, merge `d8877d7`; incluye los tests del adversario, `77c2f66`). Diff leído; corridos por el orquestador: `orca plugin test` 657, `check` y copia en verde; Python, 804 tests con los tres fallos conocidos (el `commit` del catálogo y dos de `test_aislado`). Un assert de `reabrir.test.ts` cambió porque cambió el mensaje pedido en `h_f6993f151e9b`. Worktrees y ramas `adve3` y `fixe3`, borrados.

**`main` (`6264419`) integrado** en `0ccb00f`, sin conflictos y sin cambios en `supervisar-orca/`. `test_nivel`, `test_correr_escenario` y `test_estado`, en verde.

**Audits en marcha sobre `dc36e3f`** (`unslop-anything`, `unslop` e `impeccable`), en subagentes de esta sesión, sobre lo que cambió desde `c9d1988`. `orca plugin shot --scenario` sigue sin poder usarse: la captura a 320 px va con el panel instalado.

**Audits terminados** sobre `dc36e3f` (`r_6a38735fe658`): `unslop-anything` e `impeccable`, aprobados; `unslop`, con cambios. Se arreglan cinco en un retoque: `h_49f17d52fe5e` (importante: «Abrila en Orca» no dice que falta escribirle «seguí»), `h_61c38be15fb9`, `h_3cd9bd332868`, `h_804a67ac7a89` y `h_9770ba578272`. Tres quedan como riesgo; el aviso de lectura fallida no nombra el proyecto, pero cada supervisor cubre uno solo.

## 2026-12-23 · traspaso · sesión 1c173425-f721-45dc-b1a2-251dc3758d40

Motivo: 29 % de contexto. Pasos 10 a 16, adversario, `/code-review`, `review-pr` y sus arreglos: aceptados e integrados. Sin preguntas ni gates abiertos. Rige foco. Rama sin pushear, desde `83e48af`.

**Trabajando:** solo el retoque de los audits, `task_ce54e92ad0de`, `ctx_4462e0003de5`, Codex `gpt-6.2-sol` en low, en `panel-reabrir-ret3`. Brief: `~/.claude-personal/plans/panel-reabrir/brief-retoque-audits-e3.md`. Si se corta por cuota (la semanal de Codex estaba al 89 % a las 09:52), seguirlo con Claude Sonnet en una pestaña propia.

**Lo próximo:**
1. **Al reportar el retoque:** leer el diff, correr `orca plugin test` (hoy 657), `check` y copia en paralelo, integrar y borrar el worktree.
2. **Repetir los tres audits** solo sobre el diff del retoque: la regla de Denis pide que cubran el último commit que se instala.
3. **Fijar el release** en `supervisar/orca-catalog.json`, según «Entrega» del `CLAUDE.md` del repo. Con eso `test_catalogo` pasa a verde.
4. **Prueba final** (paso 8 de `supervisar`), sobre el commit con el release fijado.
5. **Integrar:** avisar antes al supervisor y a `run_173bb565bfbd`, `freno` (la rama toca scripts de `supervisar`), anotar el SHA de `main`, merge, `update`, `restart` y comprobar el `contentHash`.
6. **Con el panel instalado:** capturar a 320 px; despertar una dormida de verdad y mandar un aviso por correo a otra; y pedirle a Denis, por el panel, que reinicie Orca y lo mire los primeros 45 s.

**Para proponerle a Denis aparte, sin frenar esta entrega:**
- `supervisar/SKILL.md` no dice qué hace el supervisor con `vigía: no puedo leer` ni `vigía: respuesta sin atender`. Cambiarla pide su OK.
- `a` y `g` mandan correo también a un orquestador dormido en segundo plano, y Orca lo retomaría sin `aislado` (inferido, sin probar).

**Al cierre del intent:** el ítem de las pestañas hibernadas en `intent/deuda.md`; y los worktrees `adv8`, `adv9` y `final2` a `final5`, con sus ramas.

## 2026-12-23 · release de la entrega 3 · sesión 6d7e1ec8-ec06-4a7a-8161-5d6f2f87a285

**Retoque aceptado e integrado** (`d611a84`, merge `2fc0737`). Diff leído; corridos por el orquestador: `orca plugin test` 659, `check` y copia en verde. Worktree y rama borrados.

**Audits repetidos** sobre `f8140ef..d611a84` (`r_77ae2e17272d`): `unslop-anything`, `unslop` e `impeccable`, aprobados. Cuatro menores quedan como riesgo aceptado y uno se descarta: ninguno falla en el uso normal. `d611a84` es el último commit que toca `supervisar-orca/`.

**Release fijado:** `67ef3f98bbb083c057b86f73cdf6a6ce5b55494b`, con `contentHash` `b3913b6a2c8a708a106a2a86cc413f238616c2de5bf43c783862f79c7dafe7c2`; `test_catalogo` en verde. `main` sigue en `6264419`, ya integrado.

**Prueba final frenada:** `test_aislado` tiene dos fallos (`test_large_fetch_inside_still_works` y `test_loose_object_folder_cannot_be_renamed_and_new_objects_still_land_in_it`) y el plan pide todo en exit 0. La rama no cambia `aislado` ni ese test respecto de `main` (`6264419`). Coinciden con la falla de git 2.98.0, actualizado hoy, que `segundo-plano` tiene en arreglo.
- Pregunta `msg_7a91453139ef` (a: aceptar esos dos y seguir; b: esperar a que el arreglo esté en `main`), con gate sobre `task_e50cdfa0af87`. Sin respuesta no hay excepción: no escribirla en el brief.
- El spec de esa tarea es provisorio: con la respuesta, cancelarla y lanzar otra con el spec completo. Base: `~/.claude-personal/plans/panel-reabrir/prueba-final-8-9.md`, con los REQ-12 a 23, la tarea 16 y el SHA nuevo. Con b, antes se integra `main`.

**Respuesta de Denis** (`msg_2290c7c5bc17`): "a) Aceptar esos dos fallos y seguir ahora". Vale solo para esos dos tests y por ese motivo. Gate resuelto y tarea provisoria cancelada; la prueba final va sobre este commit.

## 2026-12-23 · prueba final · run run_65ac91c463f9 · task_8da45ac208c6

Entrega 3, sobre `9d41d29`, con Claude Sonnet.

prueba final: aprueba · commit 9d41d29e6c004e6c0a6df2652f9bdbec779d49b7

No hay repos adicionales.

## Chequeos
Antes de probar: `git rev-parse HEAD` = 9d41d29 y `git status --porcelain` vacío. Al final, lo mismo, ya borrados los `__pycache__`.
Régimen de firmas: el intent se aceptó el 2026-12-22 17:36Z (`traza panel-reabrir`), antes del primer cambio de `niveles.jsonl` (2026-12-23 02:36Z, anterior: foco). Rige foco, sin `firma verificar`.
`grafos` → exit 0 (al_dia)
`orca plugin test supervisar-orca` → exit 0 (659 tests, 0 fallas, 0 skips)
`orca plugin check supervisar-orca` → exit 0
`bash tests/readme.sh` → exit 0
`bash tests/supervisar-orca-copia.sh` → exit 0
`bash tests/espejos.sh` → exit 0 (294 s)
`git merge-base --is-ancestor origin/main HEAD` → exit 0 (origin/main 6264419)
`python3 -m unittest discover -s ai-native-sdlc/tests` → exit 0 (26 tests)
`bash tests/plugin.sh < /dev/null` → exit 1, solo por la falla aceptada (807 tests, 2 fallas, 10 expected failures). Los pasos anteriores del script pasaron y `supervisar/tests` es el último, así que no quedó nada por correr aparte.
  falla aceptada: `test_aislado.test_large_fetch_inside_still_works` (línea 1190): `128 != 0`; `error: no es posible escribir archivo …/.git/objects/86/43cf…: Enlace cruzado entre dispositivos no permitido`, `unable to migrate temporary objects`.
  falla aceptada: `test_aislado.test_loose_object_folder_cannot_be_renamed_and_new_objects_still_land_in_it` (línea 1405): `128 != 0`; mismo error «Enlace cruzado entre dispositivos no permitido».
  `git diff 6264419 HEAD -- …/scripts/aislado …/tests/test_aislado.py` → vacío

## Escenarios
Probados con los tests y carpetas temporales, no con el Orca real.
Dormida en su grupo, plegado, fuera del contador, y no dada por caída (REQ-12, REQ-16) → pasa (test_estado.py:294-397; panel.test.tsx:3955; test_guardia.py:810; guardia:399-400)
Dos toques: misma pestaña, conversación comprobada, un solo pedido, sin crear nada (REQ-13) → pasa (reabrir.test.ts:521, 646, 816)
30 s sin volver u otra conversación: no escribe; segundo plano o nivel ilegible: no despierta (REQ-14, REQ-15) → pasa (reabrir.test.ts:838, 888, 896, 915)
«Ir a la nueva» con el texto, también tras un rechazo, sin enviar ni pisar un borrador (REQ-17, REQ-18) → pasa (panel.test.tsx:3853-3950; test_estado.py:415)
Tres lecturas con error: un aviso con lectura y código, también tras reiniciar (REQ-19) → pasa (vigia-worker.test.ts, «the third failed read notifies each supervisor once per failure, across restarts»)
Texto libre sin atender: despierta una vez, avisa al supervisor, queda pendiente, solo registrar no envía (REQ-20 a REQ-23) → pasa (vigia-worker.test.ts, casos «free text: …»; vigia.test.ts:148-182)
Recién iniciado: «comprobando las pestañas» y nada dado por cerrado (tarea 16) → pasa (reabrir.test.ts:1032-1100; panel.test.tsx:3995; vigia-worker.test.ts, «a startup read does not report a fallen orchestrator…»)
Release = subtree split y contentHash → pasa (commit 67ef3f98bbb083c057b86f73cdf6a6ce5b55494b; contentHash b3913b6a2c8a708a106a2a86cc413f238616c2de5bf43c783862f79c7dafe7c2)

## Entrega
`## Entrega y vuelta atrás` → pasa: la entrega 3 remite a «La de arriba», que tiene los cinco campos, y suma su comprobación y su señal.
Antes de la prueba final → pasa. Comprobado aquí: suites (con la excepción), `main` integrado, b6b8fef ancestro, CLAUDE.md:21, release fijado. Por registro de avance.md, sin repetirlo: adversario r_1aa9c5a538ea, /code-review medium r_859b43023334 (sobre 83e48af..HEAD, el rango de la entrega 3), review-pr r_f0d190cbebad y audits r_6a38735fe658 y r_77ae2e17272d; d611a84 es el último commit que toca supervisar-orca/.
Después del merge y Comprobación → no verificable (update, restart, hash instalado, dormir y despertar de verdad, correo a una dormida, reinicio de Orca, capturas a 320 px).

## Revisión de cierre
La hice yo, sin delegar; para los chequeos también leí spec, plan y avance.
Resultado 1 · «si hago clic que me lleve directamente a la pestaña o que me la reabra» → cumple · reabrir.ts:164-430, reabrir.test.ts:521 y 816; en el panel instalado, no comprobado para dormidas
Resultado 2 · «poder ir… a la pestaña» → cumple · panel.tsx:448
Resultado 3 · «2 s o menos» → no verificable · este commit no está instalado; hay registro de la entrega 1 (mediana 754 ms, avance.md:318) y worker.ts:506-524 sigue midiendo duration_ms
Restricción · «Reabrir gasta cuota: el clic es el OK» → cumple · panel.test.tsx:3955 (despierta al tocar)
Restricción · «Dos clics no abren dos pestañas… nunca una sesión distinta» → cumple · reabrir.test.ts:646, 816, 896, 908, con la excepción aprobada
Restricción · «Si no se puede reabrir, la fila lo dice y no abre nada» → cumple · reabrir.test.ts:915-945
Restricción · «se sigue comprobando que la pregunta esté abierta, y nada se envía dos veces» → cumple · tests de envío y de reemplazo en verde (panel.test.tsx:3901)
Restricción · auditorías sobre el último commit que se instala → cumple · avance.md, «release de la entrega 3» (por registro)
Cambio · orden de las preguntas → cumple · estado:101, test_estado.py:108 y 125
Cambio · excepción de la sesión vieja con el mismo título → cumple · reabrir.test.ts:896
Cambio · «Ir a la nueva» conserva el texto → cumple · panel.tsx:494, panel.test.tsx:3853-3932
Cambio · aviso cuando el vigía no lee → cumple · vigia-worker.ts:177-220 y sus tests
Cambio · texto libre sin atender → cumple · vigia.test.ts:148-182 y casos «free text» de vigia-worker.test.ts
Fuera de alcance · reabrir sin un clic → cumple · el panel reabre solo al tocar; el despertar por correo del vigía es la enmienda aprobada
Fuera de alcance · sesión nueva sin sesión guardada → cumple · reabrir.ts:13 y 190 (sin_sesion)
Fuera de alcance · pausar o reanudar desde el panel → cumple · panel.tsx no tiene ese control
Pregunta abierta · cómo se muestra el punto 2 → cumple · panel.tsx:448
Pregunta abierta · «Suspendido» → cumple · panel.tsx:38 y 1129
Pregunta abierta · carpeta que ya no existe → cumple · avance.md:177 (menu-canales reabierta)
Finalización · intent, spec y plan aceptados, plan hecho, nada sin commitear → cumple · cabeceras, merges en avance.md (las casillas del plan siguen sin marcar), git status vacío
Flujo de punta a punta → no verificable · solo tests y `orca plugin check`; no se usó el Orca real

## Para decidir (no hace fallar)
Los 30 s de REQ-14 empiezan después de que Orca acepta el byte para despertar (reabrir.ts, `deadline`), y ese envío puede tardar hasta su tope de 23 s; en ese caso la fila avisa más tarde que 30 s desde el toque.
deuda · código · impacto 4 · riesgo 3 · esfuerzo 2 · el vigía (condiciones a y g) manda correo a un orquestador dormido en segundo plano y Orca lo retomaría sin `aislado` (inferido en avance.md, sin probar)
deuda · documentación · impacto 3 · riesgo 2 · esfuerzo 1 · supervisar/SKILL.md no dice qué hace el supervisor con los avisos `vigía: no puedo leer` y `vigía: respuesta sin atender`
deuda · pruebas · impacto 3 · riesgo 2 · esfuerzo 2 · dos tests de test_aislado fallan con git 2.98.0 (arreglo en segundo-plano)

Logs de las corridas: /tmp/prueba-final-kMHI1B/

## 2026-12-23 · entrega 3 integrada e instalada · sesión 6d7e1ec8-ec06-4a7a-8161-5d6f2f87a285

Permiso de `freno`: `msg_d9a0d932de6a`, "a) Autorizar". `<previo>` = `626441986496e3e34241419dbee04bc2b3414496`, `<nuevo>` = `ccdbc64e68a2889bbb150db9aba575fffb5ac369`, publicado. `update` y `restart` hechos. Supervisor y `run_173bb565bfbd` avisados.

**Comprobado:**
- el `contentHash` instalado es el del catálogo, `b3913b6a…`, y el plugin está en `running`;
- los `panel.refresh` de las 15:50:51 y 15:52:24 salen con `failures` vacío (el plan pide tres seguidos: falta uno);
- el panel se dibuja bien a su ancho real, 371 px. A 320 px no se puede ver: `shot --width` recorta la imagen;
- la última respuesta por el panel tardó 782 ms, medida justo antes del `update`; con la versión nueva todavía no hay ninguna.

**Falta comprobar:** despertar una dormida, el reemplazo de una pregunta con texto escrito, una respuesta con la versión nueva y el panel tras reiniciar Orca.

## 2026-12-23 · traspaso · sesión 6d7e1ec8-ec06-4a7a-8161-5d6f2f87a285

Motivo: 29 % de contexto. Sin workers trabajando, gates ni preguntas abiertas. Rige foco. La rama solo adelanta a `main` con este registro.

**En curso:** una pestaña de prueba descartable, `orq-prueba-dormida` (`term_10db1a7e-cc21-47b0-9ee1-22027de4d9a4`, run `run_51d1a973c58f`, sesión `2a768731-dab1-41a7-81e0-ee24f73659ea`, Haiku en auto), en el worktree `prueba-dormida-e3`, con alta como `intent/prueba-dormida/intent.md`. Terminó su turno cerca de las 15:55; Orca la duerme unos 31 minutos después, si nadie la enfoca. El supervisor sabe que no la tiene que tocar.

**Lo próximo:**
1. **Pasadas las 16:28,** comprobar sin escribirle ni enfocarla que duerme: `ptyId` nulo en `orca terminal list --json`, y que `estado --json` la da en `dormidas`.
2. **Entonces, una `pregunta:` a Denis** para que abra «Dormida» en el panel y la toque dos veces. `--act` no sirve con la ventana a la vista. Después comprobar: misma pestaña (`tabId` `58993973-9e7b-44a3-a05c-f80baa05ab43`), un solo proceso con `--resume 2a768731…`, un solo pedido de retomar en su transcript y la fila fuera de la lista.
3. **Reemplazo:** con su respuesta a la anterior, mandar una pregunta de prueba que le pida escribir un texto sin enviarlo y, unos 90 s después, otra con `reemplaza a <msg_id>`. Tiene que ver «Ir a la nueva» y su texto en el campo.
4. **Reinicio de Orca,** en la última pregunta: que lo haga cuando le quede bien y mire el panel los primeros 45 s. En las pruebas anteriores reiniciar la app no cortó las sesiones, porque `orca-terminal-host` siguió vivo; decirlo así, sin prometerlo.
5. **Medir** `duration_ms` de esas respuestas en `orca plugin logs local.supervisar-orca`: 2000 o menos.
6. **Si aparece la señal para volver atrás** del plan, deshacer con `<previo>..<nuevo>`.

**Sin prueba en vivo prevista:** los avisos del vigía por texto libre sin atender y por lectura fallida. El despertar por correo se probó en la tarea 10; desde el vigía, solo con un Orca simulado. Decírselo a Denis al cierre.

**Al cerrar la prueba:** desde el run de la prueba, o con su terminal, `cierre: intent/prueba-dormida/intent.md` con `resultado: abandonado · prueba descartable`; cerrar su pestaña y borrar el worktree y la rama `Ranteck/prueba-dormida-e3`.

**Al cierre del intent** (paso 6 de `supervisar`): cerrar `task_42e19de57e60`; el ítem de las pestañas hibernadas en `intent/deuda.md`; los worktrees `adv8`, `adv9` y `final2` a `final6`, con sus ramas; proponerle a Denis los dos puntos del traspaso anterior, que ya están en la deuda; archivar y mandar `cierre:`.

## 2026-12-23 · comprobaciones con el panel instalado · sesión ffa3addc-88cd-448c-9c83-94e9b1f18974

- **Refrescos:** cuatro `panel.refresh` seguidos con `failures` vacío, de 15:50:51 a 15:55:06. Cumple los tres del plan.
- **Dormida:** a las 16:30 la pestaña de prueba tiene `ptyId` nulo, ningún proceso de su sesión y figura en `dormidas`. Su transcript tenía 125 líneas antes del toque.
- **En curso:** `msg_8a5bbb495c7e` le pide a Denis los dos toques; gate `gate_c824d0017cce` sobre `task_42e19de57e60`. Con la respuesta, seguir por el paso 2 del traspaso anterior.

**Dos toques sobre la dormida (16:31):** misma pestaña (`tabId` `58993973…`), un proceso con `--resume 2a768731…`, un solo pedido de retomar en el transcript, fila fuera de `dormidas` y un `panel.reopen` con `woke` y `notified`. La respuesta tardó 919 ms. Denis contestó b y mandó una captura con la pestaña en blanco, cerca de las 16:31:11, con el agente ya trabajando. A las 16:31:34 la pantalla leída por CLI estaba completa. Causa sin determinar.

**La pestaña de prueba ya no está (16:33:13):** la cerró la interfaz de Orca, no el plugin. La traza de Orca muestra `openAgentSessionTab` (16:33:11,97) y `closeTabs` (16:33:12,05), y el daemon `operator_close`; el plugin no registra nada entre las 16:33:00 y las 16:34. En su lugar quedó un «Claude Chat» vacío; el transcript sigue en disco. No cuenta como señal para volver atrás. No se sabe si fue un clic o algo de Orca.

**Reemplazo, sin probar todavía:** `msg_be606d9b914c` se reemplazó por `msg_e706397ddd36` a las 16:36:54, pero Denis no tenía texto escrito. Repetir: que escriba en la nueva sin enviar, avise en la pestaña y recién ahí reemplazarla. Gate abierto: `gate_14b7c20814e4`.

**Pantalla en blanco:** Denis abrió el «Claude Chat» a mano («continuar en el chat») para ver si era un problema de dibujo. O sea que la pestaña seguía en blanco unos dos minutos después de despertar, con el agente ya terminado. Pedido a Denis, sin respuesta todavía: abrir desde la barra de Orca, sin el panel, la dormida «Prueba final panel-reabrir» de `panel-reabrir-final6`. Si también queda en blanco, es de Orca; si no, lo provoca despertarla en segundo plano y va un plan de arreglo.

**Pregunta de prueba cerrada:** Denis marcó `msg_e706397ddd36` como «ya resuelta» (16:44). El reemplazo con texto escrito sigue sin probar.

## 2026-12-23 · encargo: el vigía y las dormidas aisladas · sesión ffa3addc-88cd-448c-9c83-94e9b1f18974

Pedido del supervisor (`msg_65f60d9cea24`), decidido por Denis en el panel (`msg_a0583c6f62ae`: "a) Sí, arreglarlo primero"). En orden: comprobar si Orca retoma sin `aislado` una dormida que recibe correo; ver si pasa con cualquier correo y, si pasa, contarle al supervisor el alcance y las opciones sin arreglarlo; si se confirma, arreglar `a` y `g` con el test que falle antes. Plan a Denis antes de tocar código. Volver a segundo plano espera este resultado.

`main` (`b436913`) integrado en la rama (`b74b52b`).

**En curso:** dos pestañas descartables con `aislado`, en `prueba-dormida-e3`: `prueba-aislado-a` (`run_28509179135d`) recibirá un `send --type handoff`, como el del vigía; `prueba-aislado-b` (`run_fac1a7f7eb71`), una respuesta (`reply` a `msg_f3f2615b67ea`). Terminaron su turno a las 17:16. `/tmp/medir-aislado.py`, en segundo plano en esta sesión, espera a que duerman, manda los dos correos y mira si el proceso retomado cuelga de `bwrap`. No enfocarlas. Al terminar, cerrarlas.

**Resultado: no se confirma, no se toca código.** Una pestaña lanzada con `aislado` no se duerme, así que ningún correo la despierta.
- **En vivo:** `prueba-aislado-a` y `-b` seguían despiertas a las 18:07, 50 minutos después de terminar su turno (17:17); Orca las enganchó por última vez a las 17:16 y 17:31, y su umbral es de 30 minutos. La prueba común se durmió a los 31. No se mandó ningún correo: no había dormidas a las que mandárselo.
- **En el código de Orca 1.4.321:** `agent-hibernation-host-evidence` descarta al agente sin `providerSession`, y `agent-hibernation-planner` usa 30 minutos. En `worktree ps`, las aisladas no traen `orcaSessionId`; las comunes, sí.
- **Por qué:** `aislado` tapa `~/.config/orca/agent-hooks` y no pasa `ORCA_AGENT_HOOK_*` desde `958bbb8` (2026-12-22), justamente para esto. `segundo-plano` ya había medido 46 minutos sin dormirse.
- **Lo que queda:** una pestaña común que se durmió en foco y sigue dormida al pasar a segundo plano. A esa, cualquier correo la retoma sin aislar (el despertar común está probado; con el nivel cambiado, no). Arreglar `a` y `g` cubriría solo el correo del vigía. El ítem de `intent/deuda.md` quedó corregido con esto.
- **Límite:** depende de que Orca siga necesitando esos hooks; ya está en la deuda de `segundo-plano`.

Las dos pestañas de prueba están cerradas.

**Segundo y tercer despertar desde el panel (19:55):** Denis tocó dos dormidas reales, esta sesión y `segundo-plano`. Las dos dieron `panel.reopen` con `woke` y `notified`, en su misma pestaña. En esta quedó un solo proceso con `--resume ffa3addc…` y llegó un solo pedido de retomar. Falta saber si se vieron en blanco.

**En curso:** `msg_6db26774ee5f` pregunta eso y prepara el reemplazo. Denis escribe sin enviar y avisa «listo» en la pestaña; recién ahí se manda otra con `reemplaza a msg_6db26774ee5f`. `main` (`5135267`) integrado. Denis eligió pasar a segundo plano al cerrar este intent y `hook-handoff` (`msg_5e7953790e0c`).

**Pantalla en blanco, cerrado:** Denis le contestó al supervisor «mostro conversacion» sobre despertar desde el panel (`msg_217a4eca467a`). Pasó una vez y no se repitió; causa sin determinar, anotada en `intent/deuda.md`. Ya no hace falta la prueba con `panel-reabrir-final6`.

**Faltan dos pruebas:** el reemplazo con texto escrito (`msg_6db26774ee5f` sigue abierta; esperar el «listo») y el reinicio de Orca, que puede llegar en cualquier momento. No hay nada corriendo en segundo plano. Tras el reinicio: mirar que el panel no dé trabajos por cerrados en los primeros 45 s, revisar `orca plugin logs local.supervisar-orca` y seguir acá.

**Reemplazo con texto escrito: pasa** (REQ-17, REQ-18). Denis escribió «se vieron bien» en `msg_6db26774ee5f`, sin enviar; al reemplazarla (19:57:17), el panel avisó «La reemplazó otra pregunta» con su borrador. Con «Ir a la nueva», el texto quedó en el campo de `msg_e93f7a4dd866`, sin enviarse, y lo mandó él (capturas suyas). Si se entra tocando la fila, el campo está vacío y el aviso sigue ofreciendo el texto: es lo diseñado. Las dos pestañas reales se vieron bien al despertar.

**Respuestas con la versión instalada: pasa.** Ocho desde las 16:31, entre 682 y 922 ms (límite, 2000).

**Falta solo el reinicio de Orca** (proceso `2460577` antes de reiniciar). Después: cierre del intent.

## 2026-12-23 · cierre · sesión ffa3addc-88cd-448c-9c83-94e9b1f18974

**Reinicio de Orca: pasa.** Denis lo reinició (21:06:27) y mandó una captura al supervisor: «creo que sigue todo normal» (`msg_b8ff2acce670`). La primera lectura del panel, a las 21:06:33, dio `caidos: 0` y sin fallas, igual que la siguiente; las sesiones siguieron vivas. Es una captura, no los 45 s completos.

**Comprobación del plan, completa.** No apareció ninguna señal para volver atrás.

**Sin prueba en vivo:** los avisos del vigía por texto libre sin atender y por lectura fallida, y su correo a una dormida; están cubiertos por tests. A 320 px exactos no se pudo ver: el panel mide 371.

**Limpieza:** borrados `final2` a `final6` y `prueba-dormida-e3` con sus ramas; run de prueba cerrado como abandonado; workers terminados; tareas pendientes cerradas; fuera de la deuda el ítem de las pestañas hibernadas. `adv8` (`cbb0fe8`) y `adv9` (`2727c4a`) no están integradas: `msg_8d0b1c35aec0` le pregunta a Denis si se borran.

**Al llegar la respuesta:** aplicarla, archivar en `intent/archivo/panel-reabrir/`, integrar en `main` (`freno comprobar` dio «No requiere permiso»), push y `cierre:` con el commit probado `9d41d29`.

**Ramas de tests borradas:** Denis, `msg_52031e6a44f4`: "a) Borrarlas". Se borraron `Ranteck/panel-reabrir-adv8` (`cbb0fe8`) y `-adv9` (`2727c4a`) con sus worktrees. También sale de la deuda «Suspendido» en el panel: ya está hecho y con tests, según la prueba final.

**Intent terminado.** Commit probado: `9d41d29`. Se archiva en `intent/archivo/panel-reabrir/`.
