# Avance: panel-claridad

## 2026-12-15 · concilio del spec · run run_c32b1dc5f516
Revisores en solo lectura sobre el spec de 3dd28e2: Codex `gpt-6.2-sol` medium
(task_c47fcea63113) y Antigravity `gemini-4-hydrogen-high` (task_501532350f47). Los dos:
aprobado con cambios. Las citas al código se comprobaron antes de aplicar.

Veredicto del concilio: aprobado con cambios, aplicados en el spec.
- Doble toque tras avanzar (Codex): REQ-9 con la opción habilitada y F3 con la siguiente en el
  mismo lugar dejan que un segundo toque conteste a otro orquestador. → REQ-2, guarda de 1 s;
  REQ-9 identifica la opción por posición.
- Borrador perdido y falso cierre (los dos): el aviso es volátil (`panel.tsx:27`, se limpia en
  `go`, `changeForm`, `changeDraft`), tiene tono `success` y una lectura con error podía parecer un
  cierre; borrar el borrador iba contra REQ-8 de RDP. → REQ-11: solo con lectura completa y sin
  envío propio; aviso `warning` que queda hasta cerrarlo, y recién ahí se borra.
- Pendientes del bot sin pregunta en la cola (los dos) y `ListItem` con `onPress` sin controles
  adentro (tipos del kit). → REQ-7.
- Título: tope de la primera oración, saltos de línea y formato; desplazamiento también para
  preguntas cortas (los dos). → REQ-5.
- Entrega incierta: separar de la falla confirmada y del timeout del pedido; "Ya resuelta" va al
  supervisor, no a la pestaña (`fuentes.ts:897-925`). → REQ-10, solo respuestas.
- Criterio de coincidencia de conflictos (Codex). → REQ-13.
- "Colapsa espacios" cambiaba espacios escritos a propósito; umbral del contador (los dos). → REQ-14.
- Error de "Volví" oculto en el plegable; el `Switch` enmienda REQ-6 de BS (Antigravity). → REQ-6
  e intent, Cambios.
- REQ-15 parecía cambiar la etiqueta del botón (Antigravity). → redacción.
- Escenarios faltantes (los dos): se sumaron los de rechazo; el escenario de 150 caracteres
  contradecía `title()` y salió.

Al plan, no al spec: el nombre accesible del grupo (`Stack` no tiene `label`; `Field` sí), la
tabla de tests por desenlace (499/500, último de la cola, umbral positivo) y `README.md:73`.

Descartados: ninguno. Riesgo anotado: el spec quedó en ~860 palabras, sobre el tope de 650.

## 2026-12-15 · concilio del plan · run run_c32b1dc5f516
Revisores en solo lectura sobre el plan de abd79f9: Codex `gpt-6.2-sol` medium
(task_54405468382d) y Antigravity `gemini-4-hydrogen-high` (task_c153409b7bd2). Los dos:
aprobado con cambios. Comprobado en el código antes de aplicar.

Veredicto del concilio: aprobado con cambios, aplicados en el plan.
- La copia de `estado` del plugin difería de la canónica (`tests/supervisar-orca-copia.sh` fallaba
  en `main`): el supervisor la sincronizó (`806dc00`, `msg_c9b7bafd9f3d`, b) y se integró `main`.
- REQ-11: el panel recibía `incomplete` pero no `complete` (`fuentes.ts:1090`) → `Snapshot.complete`;
  el detalle sigue en lecturas parciales; `panel.test.tsx:757` cambia por eso.
- REQ-10: `uncertain` solo en el handler del panel; timeout previo al intento como `action_failed`;
  la tarea 1 ya consume el resultado nuevo (sin avanzar ni borrar el borrador).
- REQ-13: `SourceFileLoader` sobre la copia propia (el archivo no tiene extensión y los tests
  reemplazan `estadoPath` con dobles que no exportan `answer_label`); sin opciones, `label` nulo.
- REQ-6 y REQ-8: umbral desde la primera lectura y en respuestas degradadas; el reinicio distingue
  guardado, falla y sin confirmar.
- Compilación con `strict`: la tarea 1 actualiza los literales existentes de tests y escenarios.
- `check` no simula toques (`CheckScenario`): la entrega incierta queda sin escenario y el aviso de
  REQ-11 persiste.
- Tabla de tests completada (resto exacto, desplazamiento con título corto, opciones de igual
  texto, último de la cola, "a ↵ b", 449/450/500); captura a 390 px antes de aceptar la tarea 2.

Descartados: ninguno. El plan quedó en ~945 palabras, sobre el tope de 750.

## 2026-12-15 · paso 2 · captura a 390 px pendiente
El paso 2 (`Ranteck/panel-claridad-p2`, af3755f y beb7f0d) pasa las verificaciones repetidas por
el orquestador (249/249, `plugin check` válido, copia de `estado` idéntica) y el test de F21 falla
en af3755f, antes del arreglo (6.3). Su aceptación espera la captura a 390 px de una opción larga
que pide el plan. `orca plugin shot --scenario` exige la ventana de Orca oculta o minimizada:
minimizarla desde Umbriel (`window-toggle-floating` + `window-minimize` por id, con la sesión sin
foco) no le llega a Orca bajo Wayland, que sigue rechazando la captura; la ventana se devolvió a su
lugar. Queda para cuando Denis minimice Orca desde su propio botón. Mientras tanto, un arreglo hijo
saca la etiqueta repetida de las opciones (R6).

## 2026-12-15 · pasos 2 a 4 entregados, aceptación pendiente de la captura
- Paso 2: `Ranteck/panel-claridad-p2` (af3755f, beb7f0d) y su arreglo `Ranteck/panel-claridad-p2a`
  (0fe3fa9, etiqueta de opciones repetida, R6). 249/249.
- Paso 3: `Ranteck/panel-claridad-p3` (3686cfb), sobre el arreglo. 256/256; las aserciones
  borradas (texto "Encendido"/"Apagado", un aviso por pendiente) tienen reemplazo con el valor del
  `Switch` y el aviso único.
- Paso 4: `Ranteck/panel-claridad-p4` (036553c), 10 escenarios válidos, 256/256.
Verificaciones repetidas por el orquestador en cada rama (suite, `plugin check`, copia de
`estado`). Se aceptan e integran en orden cuando la captura a 390 px de la opción larga
(escenario `detalle`) confirme el salto de línea del botón. Mientras tanto corre el adversario
6.4 sobre `Ranteck/panel-claridad-p4`.

## 2026-12-15 · adversario 6.4 (task_d81ba2da65ac, 5a3d0ba)
Antigravity `gemini-4-hydrogen-high` sobre `Ranteck/panel-claridad-p4`: 274 tests, 6 en rojo
(repetido por el orquestador). Veredicto:
- Piden cambio (arreglo hijo del paso 2, `Ranteck/panel-claridad-p2b`): un fallo de "Ir a la
  pestaña" cuenta como envío propio y deja el panel en una pregunta cerrada (REQ-11); cerrar el
  aviso borra el borrador de una pregunta que volvió a la cola (REQ-11, pierde datos);
  `cleanDraft` deja dos espacios en `'a\n \nb'` y el tope de 500 corta un par sustituto (REQ-14,
  cambia el texto enviado); `cutTitle` corta un par sustituto (REQ-5).
- Se descartan: `created_at` inválido rompe `RelativeTime` (`fuentes.ts:431` lo rechaza al leer,
  y es previo a este intent); `saved` false tras "Volví" o el interruptor (`bot-worker.ts:125`
  da `refresh` true con `away`, así que no ocurre).
Resistieron: doble toque y guarda de 1 s, Enter, opciones de igual texto, último ítem, entrega
incierta y `timeout`, lecturas parciales, envío propio y recarga, títulos de 200 y 201
caracteres, rótulos de conflicto en mayúsculas o ambiguos, errores de "Volví", del interruptor y
del reinicio.

## 2026-12-15 · revisiones de main...Ranteck/panel-claridad-p2b
`/code-review medium` y `/pr-review-toolkit:review-pr tests errors comments types` (cuatro
agentes en paralelo). Arreglo hijo del paso 2 (`Ranteck/panel-claridad-p2c`):
- REQ-11: un "No se envió" confirmado contaba como envío propio (el spec dice "en curso"); al
  reabrir el panel no había aviso y el borrador quedaba huérfano; un proyecto salteado hacía
  anunciar como cerrada una pregunta abierta.
- REQ-13: una respuesta con rótulo de opción y más texto ocultaba su condición.
- REQ-6: el error del interruptor o del reinicio no se veía con el plegable cerrado.
- `bot-worker.ts:546` pisaba el umbral sincronizado.
- `saved` del pedido `bot` nunca era false para el panel: se saca del contrato con su rama de
  aviso (el plan se actualiza al cierre).
- Tests: falta el vencimiento de la terminal tras el intento (REQ-10); títulos que describen el
  bug o afirman de más; código muerto; comentarios de por qué.
Descartados: la creación fallida de la terminal ya se marca incierta (`fuentes.ts:938`, `:953`);
la importación del rótulo falla junto con `estado`; un error en otra lectura solo apaga el aviso
(dirección segura); un worker que muere a mitad del envío no se distingue de uno que no arrancó
(riesgo aceptado). Ningún revisor marcó un hallazgo Critical fuera del de reabrir el panel.
Pendiente para la prueba manual: pegar texto con saltos de línea en el campo real (el `Input`
de Orca es de una línea; los tests usan el harness).

## 2026-12-15 · arreglo de las revisiones (task_39552939017b)
`Ranteck/panel-claridad-p2c` (075aab7, dfa55b7, c9d39b2, ace04cd) sobre `p2b`. Revisado por el
orquestador: diff completo de `src` y de las aserciones de tests quitadas (las de REQ-11 cambian
por el spec, "en curso"; las de `saved` prueban el campo quitado; el resto solo se reindentó);
278/278, `plugin check` válido, copia de `estado` idéntica. El worker vio fallar cada test de bug
antes del arreglo y el de `terminal_timeout` con el mutante de `!attempted`. Sin otra pasada de
`/code-review`: el arreglo es chico (+56/-30 en `src`). Nit aceptado: `entryProjectId` trata un id
ilegible como proyecto presente sin comentario (los ids los arma el propio panel).
Falta, con Denis en la PC (msg_6d3210176c1d: a, esperar): capturas a 390 px (Orca minimizada con su botón), aceptar e integrar
los pasos 2 a 4, crítica de Fable, prueba final y prueba manual (incluido pegar texto con saltos
de línea en el campo real).

## 2026-12-15 · captura en vivo a 390 px y opciones en filas
`shot --scenario` no funciona bajo Umbriel: Orca no puede minimizarse ahí (Denis). Con su OK
(msg_56afabb3a053, a) se cargó `panel-claridad-p2c` como plugin de desarrollo y se capturó el
panel en vivo (`orca plugin shot local.supervisar-orca --width 390`): el detalle de una pregunta
real mostró que el `Button` del kit no hace salto de línea (opción de ~100 caracteres cortada,
scroll horizontal, estrella fuera de vista). Se descargó la rama; el plugin instalado quedó
pidiendo reconsentimiento y se volvió a habilitar con su huella (`running`). Denis eligió volver a
`ListItem` (msg_f7cc48073b55, a): REQ-3 enmendado (057d4cb) y arreglo hijo del paso 2
(`Ranteck/panel-claridad-p2d`). La captura de la lista quedó sin sacar (el panel abrió la
pregunta guardada en `selected`).

## 2026-12-15 · pasos 2 a 4 aceptados e integrados (111b7bf)
Opciones en filas (`Ranteck/panel-claridad-p2d`, e8b596e): revisado el diff y las aserciones
quitadas (solo las propias de `Button`); 279/279, `plugin check` válido, copia idéntica. Que
`ListItem` hace salto de línea se ve en la captura del panel de main. Merge de `p2d` en
`feat/panel-claridad` (111b7bf), verificado otra vez; pasos 2, 3 y 4 en `completed`; workers
parados; worktrees y ramas `p2`, `p2a`, `p3`, `p4`, `adv`, `p2b`, `p2c`, `p2d` borrados. Turno
noche: sin merge a main ni push. Fable repite la crítica (pestaña `fable-critica`, consulta con el
diff contra 877f35a, las capturas disponibles, los tests y lo que quedó sin verificar).

## 2026-12-16 · crítica repetida por Fable
Fable 5.2 (consulta de solo lectura, pestaña `fable-critica`): **28/40 contra 24/40**; 17 de los
21 hallazgos resueltos y 4 parciales (F7, F14, F18, F24). Capturas de los 10 escenarios dibujadas
con el CSS del kit en Chrome sin ventana (`orca plugin shot --scenario` no funciona bajo Umbriel).
Informe y capturas fuera del repo (scratchpad del orquestador y de Fable).
- Arreglo en curso (task_3befe66d27e8, `panel-claridad-fab`): N1 (P1, la tarjeta de contexto se
  encoge hasta 0 px con el panel bajo), N2, N4, N5, N6, N7, N8 y N11, verificados en el código
  antes de lanzarlo; completan hallazgos o reglas del alcance o corrigen lo que introdujo el cambio.
- Para Denis (cambian el spec): N3 REQ-5 (msg_011e13c520b9), N9 REQ-11 (msg_27668a422dc1), N16
  REQ-6 (msg_1e59fd7d35ff). La prueba final (task_2b01f8335349) espera esas respuestas.
- Backlog, fuera de este intent: N10 (pendientes del bot plegables), N12 ("Enviando…" en segunda
  línea), N13 (incierta con la pregunta ya cerrada), N14 (motivo del rechazo en el aviso), N15
  (aviso de cerrada cuando la pregunta vuelve), N17 (contador en `warning` a 500).

## 2026-12-16 · arreglos de la crítica repetida integrados (4a9e670)
- `Ranteck/panel-claridad-fab` (92dca16): N1, N2, N4-N8 y N11. Revisado el diff; los tests que
  buscaban el aviso de cerrada por texto pasaron a buscarlo por su título, sin perder ninguna
  comprobación de ausencia.
- El primer arreglo del texto del aviso de cerrada (task_93ff4d73b943) no arrancó: Antigravity
  falló con "plan model not specified" tras el reinicio de la PC. Quedó en `failed`.
- Denis contestó a a N3 (msg_011e13c520b9) y a N9 (msg_27668a422dc1): REQ-5 y REQ-11 enmendados
  (ab360c7). `Ranteck/panel-claridad-fab3` (59c79e0, task_81e982b40f27): el resto de la pregunta
  va debajo del título y la caja de 240 px lleva solo el contexto; sin borrador, el aviso común;
  con borrador, la advertencia con una oración completa. Las aserciones quitadas son las de la
  advertencia sin borrador, reemplazadas por las del aviso común.
- Merge de `fab3` (contiene `fab`): 288/288, `plugin check` válido sin issues, copia idéntica.
  Workers parados; worktrees y ramas `fab`, `fab2` y `fab3` borrados.
- Pendiente: N16 (msg_1e59fd7d35ff) y la propuesta de Fable para el control "Fuera de la PC",
  pedida por Denis (pestaña `fable-fuera-pc`).

## 2026-12-16 · control "Fuera de la PC"
Denis pidió a Fable revisar el control para hacerlo más bonito; Fable recomendó la opción A
(recuadro con el interruptor sin rebote, franja para "Volví", línea del plegable cerrado), que
cabe en REQ-6 y cierra N6. N16 (a, msg_1e59fd7d35ff) enmendó el escenario del umbral (9d6cfc1).
Denis eligió a (msg_d7eeeeada35b): arreglo task_5efd104acd6d en `panel-claridad-fpc`.

## 2026-12-16 · revisiones de cierre
- `/code-review medium main...feat/panel-claridad`: sin hallazgos importantes.
- `/pr-review-toolkit:review-pr tests errors comments types` sobre `ace04cd...feat/panel-claridad`
  (lo no revisado en la pasada anterior): sin `Critical`. Confirmados en el código y al arreglo
  task_eaa2e848ce89 (`panel-claridad-rev2`):
  - tests (Important): nada verifica que "Sacando…" no aparezca al enviar una respuesta; una
    búsqueda por título (`panel.test.tsx:1592`) dejó de ver el aviso común;
  - comentarios (Important): la condición de cierre de `refresh()` omite el envío ya recibido;
  - sugerencias que fallan en el uso normal: "Listo" para una pregunta cerrada por otro,
    "Guardando…" con cualquier acción del bot, "Actualizá" sin botón en el detalle, el aviso de
    cierre que pisa "Enviado a…", la advertencia que sigue tras enviar el borrador de una
    pregunta que volvió; más tres huecos de tests y docstrings.
- Riesgo aceptado, sin arreglo: si el pedido del bot vence después de aplicarse, el interruptor
  vuelve y dice "No se pudo…" aunque el cambio entró (anterior a este rango; la lectura
  siguiente lo corrige). Fuera de alcance: las aserciones de "Elegida por" buscan en toda la
  pantalla (anterior).

## 2026-12-16 · prueba final · run run_c32b1dc5f516 · task_6078cd2d6487
prueba final: falla · commit 80f5902828194894315a85d207adfa98e87daaca
cd supervisar-orca && orca plugin test . --json → exit 0
cd supervisar-orca && orca plugin check . --json → exit 0
bash tests/supervisar-orca-copia.sh → exit 0
orca plugin test 296 pass / 0 fail → pasa
orca plugin check valid: true, 10 escenarios, sin issues → pasa
diff supervisar-orca sin nombres reales de proyectos → pasa
python3 -m unittest discover -s supervisar/tests → exit 1 (falla test_catalogo.py:51: supervisar/orca-catalog.json fija 000d6aa721563af9dc0940b4a659b22fe49e0fbc y subtree split HEAD es f9753bd97caa71935588d085fb70b61854a9fe0a)
sh orquestar/tests/check.sh → exit 0
bash handoff-clear/tests/test_contexto.sh → exit 0
bash tests/plugin.sh → exit 1 (falla en el paso supervisar/tests por test_catalogo.py:51)
bash tests/readme.sh → exit 0
bash tests/espejos.sh → exit 0
Resultado esperado · "Los 3 P1 y los P2 que no cambian nada que ya decidiste ni piden soporte del kit (21 hallazgos: F2-F5, F7-F21, F24, F26)" → cumple · supervisar-orca/src/panel.tsx:200-271,291-301,365-451,470-618,652-656,703-734, worker.ts:366-367, fuentes.ts:38-53, bot-worker.ts:104-107 y README.md:73-80 implementan F2-F5 (F4 cerrado por F5/F13 en ListItem) y F7-F26
Resultado esperado · "Fila: La pregunta arriba, hasta 90 caracteres; orquestador y antigüedad en la segunda línea" → cumple · supervisar-orca/src/panel.tsx:291-294,434-451 y escenarios de orca plugin check . --json (lista)
Resultado esperado · "Bot: Debajo de la cola, en un plegable 'Bot del celular' con un Switch y un texto que dice cuándo reenvía. Arriba solo aparece una línea con 'Volví' mientras el modo fuera está encendido" → cumple · supervisar-orca/src/panel.tsx:400-432,703-711,734 y escenarios lista y modo-fuera de orca plugin check . --json
Resultado esperado · "Las 8 reglas de diseño de tarea-critica.md valen para todo el panel" → cumple · supervisar-orca/src/panel.tsx:231,296-301,312,372,419-421,438-449,474,539,550-553,584,591,607-612,680-734
Restricciones · "Siguen valiendo los REQ de responder-desde-panel, bot-supervisor y descartar-conflictos, salvo lo que Denis enmienda acá" → cumple · supervisar-orca/src/panel.tsx, worker.ts, bot-worker.ts y fuentes.ts, 296/296 tests en orca plugin test . --json y tests/supervisar-orca-copia.sh exit 0
Restricciones · "Solo componentes del kit de Orca. Repo público: tests con nombres inventados" → cumple · supervisar-orca/src/panel.tsx:1-3 importa solo de 'orca' y git diff main...80f5902828194894315a85d207adfa98e87daaca -- supervisar-orca usa solo alpha, beta, orq-* e inventados
Restricciones · "Ningún test se afloja; los que cambian dicen por qué pedido" → cumple · diff sin skip/todo/only y cambios justificados en intent/panel-claridad/plan.md:45-47 y commits 836f0e1, d4c9103, e8b596e, 59c79e0, 7cadc8b
Restricciones · "Fable repite la crítica antes de la prueba manual de Denis" → cumple · intent/panel-claridad/plan.md:94 y commits 068f957, 7777348, 749bd23 registran la crítica repetida previa
Cambios · "2026-12-14: la opción tocada sigue habilitada mientras envía; feature nueva antes que observabilidad-panel; 2026-12-15: Switch de F10 enmienda REQ-6" → cumple · supervisar-orca/src/panel.tsx:195,419-420,566 y carpeta nueva intent/panel-claridad/ sin tocar intent/archivo/responder-desde-panel/
Fuera de alcance · "un toque envía sin deshacer (F1), el pie fijo (F6, F29), 'Sin nadie esperando · N' (F22), 'Ir a la pestaña' deshabilitado sin pestaña (REQ-9), F23, F25, foco y anuncio de F26, P3 (F27-F42) y línea de tiempo de observabilidad-panel" → cumple · supervisar-orca/src/panel.tsx:472,567,594-623,722 conserva lo previo y no incorpora elementos fuera de alcance
Preguntas abiertas · "Ninguna" → cumple · intent/panel-claridad/intent.md:36-37
Flujo · "Flujo de punta a punta del panel (lectura, respuesta, conflicto, cierre externo y bot)" → cumple · orca plugin test . --json (296 pass, 0 fail), orca plugin check . --json (valid: true, 10 escenarios, 0 issues) y bash tests/supervisar-orca-copia.sh (exit 0)
Visual · "Captura y lectura visual en pantalla a ~390 px (orca plugin shot --scenario)" → no verificable · orca plugin shot --scenario no funciona en esta máquina bajo Umbriel
Finalización · "intent, spec y plan en Estado: aceptado, plan hecho y nada sin commitear" → cumple · intent/panel-claridad/{intent,spec,plan}.md:2 en Estado: aceptado, plan.md:87-96 actualizado y git status --porcelain vacío

## 2026-12-16 · prueba final · run run_c32b1dc5f516 · task_40f00faadb66
prueba final: aprueba · commit a1b95d3489d16753c9b9e0a517cb16749a7e631b
cd supervisar-orca && orca plugin test . --json → exit 0
cd supervisar-orca && orca plugin check . --json → exit 0
bash tests/supervisar-orca-copia.sh → exit 0
python3 -m unittest discover -s supervisar/tests → exit 0
sh orquestar/tests/check.sh → exit 0
bash handoff-clear/tests/test_contexto.sh → exit 0
bash tests/plugin.sh → exit 0
bash tests/readme.sh → exit 0
bash tests/espejos.sh → exit 0
orca plugin test . --json (296 pass, 0 fail) → pasa
orca plugin check . --json (valid: true, 10 escenarios, sin issues) → pasa
git diff main...a1b95d3489d16753c9b9e0a517cb16749a7e631b -- supervisar-orca (sin nombres reales de proyectos) → pasa
Resultado esperado · "Los 3 P1 y los P2 que no cambian nada que ya decidiste ni piden soporte del kit (21 hallazgos: F2-F5, F7-F21, F24, F26)" → cumple · supervisar-orca/src/panel.tsx:200-271,291-301,365-451,470-622,652-656,703-734, worker.ts:325-333,366-368, fuentes.ts:30-53, bot-worker.ts:88-107,545 y README.md:73-82 implementan F2-F3, F4-F5 (en ListItem por enmienda de REQ-3 en spec.md:82-84) y F7-F26
Resultado esperado · "Fila: La pregunta arriba, hasta 90 caracteres; orquestador y antigüedad en la segunda línea" → cumple · supervisar-orca/src/panel.tsx:291-294,434-451 y salida de orca plugin check . --json (escenario lista)
Resultado esperado · "Bot: Debajo de la cola, en un plegable 'Bot del celular' con un Switch y un texto que dice cuándo reenvía. Arriba solo aparece una línea con 'Volví' mientras el modo fuera está encendido" → cumple · supervisar-orca/src/panel.tsx:400-432,703-711,734 y salida de orca plugin check . --json (escenarios lista y modo-fuera)
Resultado esperado · "Las 8 reglas de diseño de tarea-critica.md valen para todo el panel" → cumple · supervisar-orca/src/panel.tsx:230-239,296-301,312,372,419-421,438-449,474,539,550-553,584,591,607-615,680-734
Usuarios y sistemas afectados · "Solo supervisar-orca/; el bot y estado no cambian" → cumple · git diff --name-only main...a1b95d3489d16753c9b9e0a517cb16749a7e631b toca solo supervisar-orca/, intent/panel-claridad/ y supervisar/orca-catalog.json (pin de release para test_catalogo.py:51); bash tests/supervisar-orca-copia.sh exit 0
Restricciones · "Siguen valiendo los REQ de responder-desde-panel, bot-supervisor y descartar-conflictos, salvo lo que Denis enmienda acá" → cumple · supervisar-orca/src/{panel.tsx,worker.ts,bot-worker.ts,fuentes.ts}, orca plugin test . --json (296 pass, 0 fail) y bash tests/supervisar-orca-copia.sh exit 0
Restricciones · "Solo componentes del kit de Orca. Repo público: tests con nombres inventados" → cumple · supervisar-orca/src/panel.tsx:1-3 importa solo de 'orca' y git diff main...a1b95d3489d16753c9b9e0a517cb16749a7e631b -- supervisar-orca usa solo alpha, beta, Demo/demo y orq-*
Restricciones · "Ningún test se afloja; los que cambian dicen por qué pedido" → cumple · diff de supervisar-orca/test sin skip/only/todo y cambios documentados en intent/panel-claridad/plan.md:45-47 y commits e8b596e, 59c79e0, 7cadc8b, 836f0e1, d4c9103
Restricciones · "Fable repite la crítica antes de la prueba manual de Denis" → cumple · intent/panel-claridad/avance.md:149-162 y commits 068f957, 7777348 registran la crítica repetida (28/40)
Cambios · "2026-12-14: la opción tocada sigue habilitada mientras envía; feature nueva antes que observabilidad-panel; 2026-12-15: Switch de F10 enmienda REQ-6" → cumple · supervisar-orca/src/panel.tsx:195,419-420,566 y carpeta intent/panel-claridad/ sin modificar intent/archivo/responder-desde-panel/
Fuera de alcance · "un toque envía sin deshacer (F1), el pie fijo (F6, F29), 'Sin nadie esperando · N' (F22), 'Ir a la pestaña' deshabilitado sin pestaña (REQ-9), F23, F25, foco y anuncio de F26, P3 (F27-F42) y línea de tiempo de observabilidad-panel" → cumple · supervisar-orca/src/panel.tsx:472,567,594-623,722 conserva lo previo y no agrega elementos fuera de alcance
Preguntas abiertas · "Ninguna" → cumple · intent/panel-claridad/intent.md:36-37
Flujo · "Flujo de punta a punta del panel (lectura, respuesta, conflicto, cierre externo y bot)" → cumple · orca plugin test . --json (296 pass, 0 fail), orca plugin check . --json (valid: true, 10 escenarios, issues: []) y bash tests/supervisar-orca-copia.sh (exit 0)
Visual · "Comprobación visual en pantalla a ~390 px (orca plugin shot --scenario)" → no verificable · orca plugin shot --scenario no funciona en esta máquina bajo Umbriel
Finalización · "intent, spec y plan en Estado: aceptado, plan hecho y nada sin commitear" → cumple · intent/panel-claridad/{intent,spec,plan}.md:2 en Estado: aceptado, plan.md:87-96 actualizado y git status --porcelain vacío

## 2026-12-16 · prueba final · run run_c32b1dc5f516 · task_4de50e23c51c
prueba final: aprueba · commit 76995bf275b742f1cd37e8e224e7b0139f436efd
git rev-parse HEAD && git status --porcelain → exit 0 (HEAD 76995bf275b742f1cd37e8e224e7b0139f436efd, estado limpio)
cd supervisar-orca && orca plugin test . --json → exit 0
cd supervisar-orca && orca plugin check . --json → exit 0
bash tests/supervisar-orca-copia.sh → exit 0
escenario plugin test (296 pass, 0 fail) → pasa
escenario plugin check (valid: true, 10 escenarios, 0 issues) → pasa
escenario diff público (sin nombres reales fuera de alpha, beta, orq-* e inventados) → pasa
python3 -m unittest discover -s supervisar/tests → exit 0 (167 tests OK, expected failures=8)
sh orquestar/tests/check.sh → exit 0
bash handoff-clear/tests/test_contexto.sh → exit 0
bash tests/plugin.sh → exit 0
bash tests/readme.sh → exit 0
bash tests/espejos.sh → exit 0
Resultado esperado · "Los 3 P1 y los P2 que no cambian nada que ya decidiste ni piden soporte del kit (F2-F5, F7-F21, F24, F26)" → cumple · implementados en supervisar-orca/src/panel.tsx, protocol.ts, bot-worker.ts, worker.ts, fuentes.ts y README.md:73-82 (con F4 cerrado en ListItem de salto de línea según lo previsto en tarea-critica.md:96-97 y spec.md:82-84)
Resultado esperado · "Fila: La pregunta arriba, hasta 90 caracteres; orquestador y antigüedad en la segunda línea. Entran menos filas por pantalla" → cumple · supervisar-orca/src/panel.tsx:434-451 y árbol del escenario lista de orca plugin check . --json (title(item.question, 90) arriba; orquestador, Badge Conflicto y RelativeTime en fila inferior)
Resultado esperado · "Bot: Debajo de la cola, en un plegable Bot del celular con un Switch y un texto que dice cuándo reenvía. Arriba solo aparece una línea con Volví mientras el modo fuera está encendido" → cumple · supervisar-orca/src/panel.tsx:400-432, 703-711, 734 y escenarios lista / modo-fuera de orca plugin check . --json
Resultado esperado · "Las 8 reglas de diseño de tarea-critica.md valen para todo el panel" → cumple · R1-R8 verificadas en supervisar-orca/src/panel.tsx:230-239, 296-301, 406-451, 470-476, 521-536, 550-623, 680-735
Usuarios y sistemas / Restricciones · "Solo supervisar-orca/; el bot y estado no cambian" → cumple · git diff --stat main...76995bf275b742f1cd37e8e224e7b0139f436efd solo toca supervisar-orca/, intent/panel-claridad/ y el pin de release en supervisar/orca-catalog.json; ni el bot ni supervisar/scripts/estado cambiaron
Restricciones · "Siguen valiendo los REQ de responder-desde-panel, bot-supervisor y descartar-conflictos, salvo lo que Denis enmienda acá" → cumple · orca plugin test . --json 296/296 pass, supervisar/tests 167 OK y bash tests/supervisar-orca-copia.sh ok
Restricciones · "Solo componentes del kit de Orca. Repo público: tests con nombres inventados" → cumple · supervisar-orca/src/panel.tsx:1-3 solo importa de orca; orca plugin check . --json valid: true sin issues; diff de supervisar-orca solo usa alpha, beta, demo, o y orq-*
Restricciones · "Ningún test se afloja; los que cambian dicen por qué pedido" → cumple · commits (p. ej. 7cadc8b, e8b596e, ace04cd) documentan cada ajuste de aserción por cambio de diseño/spec y agregan cobertura nueva en panel.test.tsx, adversario-panel.test.tsx, adversario-panel-worker.test.ts y worker.test.ts
Restricciones · "Fable repite la crítica antes de la prueba manual de Denis" → cumple · re-crítica registrada en commit 068f957 e intent/panel-claridad/avance.md antes de la prueba final
Cambios · "2026-12-14: se enmienda REQ-8 de responder-desde-panel: la opción tocada sigue habilitada mientras envía" → cumple · supervisar-orca/src/panel.tsx:566 (disabled={sending && !sendingThis})
Cambios · "2026-12-14: va antes que observabilidad-panel, y parte de main tras Ranteck/fix-bot-timeout" → cumple · intent/observabilidad-panel/ sigue posterior y git log main..76995bf parte de main con ad75603/56bd73b integrados
Cambios · "2026-12-14: feature nueva, no reapertura de responder-desde-panel" → cumple · vive en intent/panel-claridad/ sin reabrir intent/archivo/responder-desde-panel/
Cambios · "2026-12-15: el Switch de F10 enmienda REQ-6 de bot-supervisor" → cumple · supervisar-orca/src/panel.tsx:419 (<Switch label="Fuera de la PC" ... />)
Fuera de alcance · "un toque envía sin deshacer (F1), el pie fijo (F6, F29), Sin nadie esperando · N (F22), Ir a la pestaña deshabilitado sin pestaña (REQ-9), F23 y F25, foco y anuncio de F26, P3 (F27-F42), línea de tiempo de observabilidad-panel" → cumple · supervisar-orca/src/panel.tsx:472, 567, 594-623, 722 conserva ese comportamiento sin agregar funciones excluidas
Preguntas abiertas · "Ninguna" → cumple · intent/panel-claridad/intent.md:36-37 sin preguntas abiertas
Flujo de punta a punta · "Lectura, cola, detalle, respuestas, entrega incierta, cierres externos, conflictos, bot y limpieza de borrador" → cumple · ejercitado con orca plugin test . --json (296 pass, 0 fail), orca plugin check . --json (10 escenarios sin issues) y suites completas en exit 0
Flujo visual en pantalla · "Apariencia en vivo del panel a ~390 px (alto de filas, salto de línea de opciones en ListItem, Switch en Collapsible y visibilidad de opciones bajo Notice)" → no verificable · orca plugin shot --scenario no funciona en esta máquina bajo Umbriel; queda pendiente de la prueba manual en pantalla de Denis
Finalización · "intent, spec y plan en Estado: aceptado, plan hecho y nada sin commitear" → cumple · intent/panel-claridad/intent.md:2, spec.md:2 y plan.md:2 en Estado: aceptado; tareas 1-4 y pin 76995bf completos; git status --porcelain vacío en 76995bf275b742f1cd37e8e224e7b0139f436efd
Denis eligió b (msg_7eefc0645de5): merge a main y prueba manual sobre el plugin instalado.

## 2026-12-16 · merge a main
`main` avanzó a c9b4ba0 (fast-forward) y se pusheó; el workflow "Sincronizar espejos" dejó
`Ranteck/supervisar-orca` en 40e8e6b, el commit fijado. Plugin instalado actualizado con
`orca plugin update` (contentHash fde0322…, aprobación conservada) y worker reiniciado. Aviso a
`orq-project-supervisor` (run_e692f911affd). Falta la prueba manual de Denis (b, msg_7eefc0645de5).

## 2026-12-16 · cierre
Denis aprobó la prueba manual sobre main (a, msg_6dedc1d2d37e): acepta la línea visual
`no verificable` de la prueba final. Workers parados; worktrees y ramas de las pruebas finales
(`pf`, `pf2`, `pf3`) borrados; pestaña `fable-fuera-pc` cerrada. Commit probado: 76995bf.
