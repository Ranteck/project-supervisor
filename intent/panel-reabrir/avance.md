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
