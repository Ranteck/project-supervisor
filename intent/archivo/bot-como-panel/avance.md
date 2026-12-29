# Avance: bot-como-panel

## 2026-12-27 · traspaso · sesión e582b598-93a5-400d-85a8-f8cf41b20c19

**Hecho:** intent aceptado por Denis en el bot (`msg_a9bd9021c679`, a; respuesta `msg_d3d3b83f514b`,
canal `bot`). Relevamiento de Orca 1.4.323 en `relevamiento.md`. `spec.md` en borrador, sin mandar a
aprobar.

**Decisiones del orquestador (técnicas, van en el spec):**
- La explicación va en el comentario del ítem y el proyecto dentro de la pregunta: la tarjeta de Orca
  no muestra el comentario.
- El tope real de la pregunta es 500 caracteres; los 140 son un consejo de Orca. El título del ítem
  tiene tope de 200, así que deja de ser igual a la pregunta. `matchesPublication` compara
  `made.title` con la pregunta: hay que cuidar los ítems viejos.
- El bot sigue cerrando el ítem al recibir la respuesta y el plugin lo reabre si no se pudo entregar.
  Orca pide dos pasos: `in-progress` y después `needs-you`.
- El texto libre llega como en el panel. Los frenos ya comparan con `_etiqueta_estricta`
  (`control.py`), que no acepta un comentario agregado.

**Condición de Denis después de aprobar** (`msg_e37684fc81e5`, ítem 93, evento e500 comprobado):
«También revisa que siga funcionando las preguntas como está ahora, sino voy por telegram». Está en
REQ-11, y su caso (comentar un ítem cerrado) en REQ-12. No obliga a enmendar el intent.

**Descartado:**
- Enlaces `orca://`: el ítem no los abre y no llevan a una pestaña.
- Copiar el criterio de Telegram: con opciones, también rechaza el texto propio.
- Mandar el correo al bot en nombre del orquestador para que su fila abra la pestaña: cambia quién
  figura como remitente.

**Abierto:**
- `msg_90538eb6f663`: Denis prueba en el celular la fila «Ir a la pestaña» del ítem 97. El supervisor
  pasa las capturas. Define REQ-10.
- El spec tiene unas 750 palabras; conviene recortarlo antes de mandarlo.

**Lo próximo:** con la respuesta, cerrar REQ-10, sacar «pendiente», mandar el spec como `pregunta:` y,
aceptado, escribir el plan con `superpowers:writing-plans`. Para el plan: cómo crea el plugin el
despacho desde su terminal temporal (el run queda atado a quien lo coordina: a otra terminal con run
propio le dio `consumer_fenced`; sin probar con una sin run), y que `estado` no cuente esas tareas.

**De la prueba, para limpiar después de la respuesta:** ítem 97 (lo cierra el bot al contestarlo),
pestañas «PRUEBA llegaste» (`term_ce81e055-773e-4577-9f49-a6219ad45009`) y «prueba-coord»
(`term_2a667054-3ac0-468e-8f66-dc50c824cd5f`), runs descartables `run_275091f8686d` y
`run_e790ddbffac2`, y la copia del código de Orca en `/tmp/orca-src-dcWv/orca`.

## 2026-12-27 · retomado · sesión 6a2e3c24-5504-46e4-bfcc-f311eec22408

- Caso nuevo (`msg_c8fdb1417c88`): lo que pasa con un comentario en un ítem cerrado depende hoy de lo
  que decida el bot, y Denis no sabe a quién le escribe. REQ-12 pide siempre el mismo aviso y REQ-13,
  nuevo, que el ítem diga quién recibe la respuesta. No obliga a enmendar el intent.
- El motivo de que el bot siga cerrando el ítem al recibir la respuesta, que salió del spec al
  recortarlo: cerrarlo recién al confirmar gastaría un turno más del bot por pregunta.
- Enfoques descartados, que también salieron del spec: poner todo en la descripción (Orca la pliega y
  no marca la recomendada) y poner la explicación en la pregunta (alarga mucho la tarjeta).
- El spec se recortó a 650 palabras o menos.
- Respuesta a `msg_90538eb6f663`: «a) Esto pasó. […] me mandó a la terminal. No sé si eso está bien o
  no». La fila sirve y REQ-10 queda cerrado. Caer en la terminal es lo normal; el detalle está en
  `relevamiento.md` y en los Concerns del spec.
- Concern que salió del spec al recortarlo: la fila usa un despacho de Orca ya cerrado, y una versión
  nueva podría cambiarlo.
- Para la prueba en el celular con Denis: tarjeta del chat, fila hacia un orquestador real (terminal y
  «Cambiar al chat») y fila hacia una pestaña dormida.
- Limpieza de la prueba: ítem 97 terminado y las dos pestañas cerradas. Los runs descartables quedan
  sin trabajo pendiente (Orca no los borra). La copia del código de Orca se borra al cerrar el intent.
- Spec aceptado por Denis en el bot (`msg_9d5d094b71df`, a; respuesta `msg_404b40e27b8c`, canal `bot`,
  ítem 99, evento e537). Después comentó el ítem ya cerrado (e540): «Igual no estoy viendo la pestaña ni
  el botón para ir». No cambia la aprobación: el botón todavía no existe, y hay que aclarárselo al
  pedirle el plan. Es otro caso de REQ-12.

## 2026-12-27 · traspaso · sesión 6a2e3c24-5504-46e4-bfcc-f311eec22408

**Hecho:** spec aceptado. Del plan no hay nada escrito: se leyó el código (sin CodeGraph, que no
respondió) y el hook de contexto pidió traspasar.

**Límites del encargo, siguen vigentes:**
- Todo lo de Claude va con `claude-personal`. Todas las pruebas, sin recortes. Lo técnico se decide con
  evidencia y no se le pregunta a Denis.
- El bot está en uso: no pausarlo, no reiniciar su chat ni contestar ítems de Denis.
- Sin código hasta el plan aceptado. El repo es público: no copiar preguntas ajenas ni fallas de otros
  proyectos, y las capturas no se commitean.
- Por tocar `supervisar-orca/`: los tres audits, release en el catálogo y captura real. La del celular
  la saca Denis.
- `orq-aviso-frenada` archivaba en `main`: traer `main` antes de la prueba final y pedirle el turno al
  supervisor antes de `freno pedir`.
- Denis contesta por el bot, que hoy muestra solo el asunto y las opciones: el asunto se entiende solo
  (hasta 138 caracteres), `contexto:` lleva la ruta y `resumen:` la explicación.

**Leído en `supervisar-orca/src` para el plan** (hechos, sin decidir cómo resolverlos):
- `bot.ts:136` `botBrief` arma título y pregunta con el mismo texto y corta en 138 caracteres más «?».
  `matchesPublication` (75-84) exige que el título del ítem sea igual a la pregunta. La marca guarda
  `publication`, pero una marca vieja sin ella se compara con un `botBrief` nuevo (`bot-worker.ts:480`):
  ahí se rompería REQ-8.
- `ownerChoice` (100-119) rechaza el texto propio con `opcion_invalida` y los saltos de línea con
  `multilinea`. `botRead` (`fuentes.ts`) mide los 500 caracteres antes de normalizar.
- Un rechazo queda en la marca como `answer: 'rechazada'` con `noted` y `choiceEventId`, y `noteBotItem`
  cierra el ítem con el motivo como código. Las respuestas posteriores exigen `!mark.answer`: para
  REQ-7 hay que limpiar esos campos al reabrir. La pregunta republicada es la que cuenta, porque
  `ownerEvent` mira la última.
- `bot-worker.ts:508`: si la pregunta quedó contestada con texto libre (`free_text`), una respuesta en
  curso pasa a `respuesta_sin_confirmar`. Con texto desde el bot, ese caso pasa a ser normal.
- `bot-worker.ts:594-597` borra la marca cuando la pregunta y el ítem están cerrados: después nadie lee
  los comentarios. REQ-12 necesita seguir mirándolos un tiempo o que lo resuelva el encargo al bot.
- El comando de la terminal temporal tiene tope de 4096 caracteres (`runBotCommand`): medirlo antes de
  agrandar `botRead`. El texto del encargo va por archivo y no cuenta.
- El panel ya decide si el contexto es una ruta (`PATH`) y cómo nombrar al orquestador (`jobLabel`),
  los dos en `panel.tsx`: reusarlos, no copiarlos.
- Tests que cambian por el pedido, a explicar en el plan: en `bot.test.ts`, «a handwritten label or
  changed option blocks…» (REQ-5) y «the brief quotes only allowed fields…», que hoy prohíbe el contexto
  y el orquestador (REQ-1 y REQ-13), además de los casos `multilinea`.

**Sin mirar todavía:** cómo reconocer una pregunta de freno para no mostrar su texto técnico (REQ-9),
y cómo enlaza el plugin el despacho de la fila (ver `consumer_fenced` arriba).

**Lo próximo:** escribir `intent/bot-como-panel/plan.md` con `superpowers:writing-plans`, cada REQ con su
test, `## Entrega y vuelta atrás`, y mandarlo a aprobar. En el `resumen:` de esa pregunta, aclararle a
Denis que el botón a la pestaña todavía no está y que aparece cuando esto se instale (comentario e540).

**Abierto:** ninguna pregunta sin respuesta, ni workers, despertadores o procesos de fondo. Sigue en
disco `/tmp/orca-src-dcWv/orca` (código de Orca, para consultar).

## 2026-12-27 · retomado · sesión 3fe9f51a-3aba-412d-ae86-5b06a77de719

- `plan.md` en borrador, cinco tareas. Resuelve lo que faltaba mirar: el pedido de un freno llega a
  `estado` sin contexto y con el JSON en otro campo, así que no hace falta reconocerlo (REQ-9), y la
  fila usa un run propio por pregunta (detalle en `relevamiento.md`).
- Decisiones técnicas: las publicaciones viejas se reconocen porque no tienen título aparte; la opción
  se busca por su lugar, no recalculando el botón; el ítem que no coincide con lo pedido se reabre una
  vez con su motivo.
- En el storage del plugin hay una sola marca vieja, ya rechazada antes de este cambio y con su
  pregunta todavía abierta. No se reabre sola: se contesta desde el panel.

## 2026-12-27 · traspaso · sesión 3fe9f51a-3aba-412d-ae86-5b06a77de719

**Hecho:** `plan.md` en borrador, mandado a aprobar (`msg_898b0c19db04`, a) aprobar, b) cambiar algo).
Ya le aclara a Denis que el botón a la pestaña todavía no existe. Sin código, pasos ni workers.

**Límites del encargo:** los del traspaso anterior siguen vigentes, enteros.

**Lo próximo:** con «a» sola, marcar `Estado: aceptado` en `plan.md`, commitearlo, crear un paso por
tarea (`paso <n>: <título>`, texto textual del plan) y traspasar en medium. Con otra respuesta, corregir
el plan y repreguntar con `reemplaza a msg_898b0c19db04`. Orden: tarea 1; después la 2 y la 4 en paralelo,
cada una en su worktree; después la 3 y la 5.

**Sin revisar:** el plan lo revisó solo quien lo escribió. Los comandos y tests que nombra están
comprobados en el código; las suites no se corrieron en esta sesión.

**Abierto:** `msg_898b0c19db04`. Sin workers, despertadores ni procesos de fondo. Las dos pestañas de la
prueba de la fila están cerradas; el run descartable `run_6a05c17f2742` lo borra Orca solo. Sigue en disco
`/tmp/orca-src-dcWv/orca` (código de Orca, para consultar; se borra al cerrar el intent).

## 2026-12-27 · retomado · sesión 8854ee20-33af-4056-98f9-e38413d75386

- Pedido del supervisor (`msg_7fdd50035644`): que la fila siga a la pestaña tras un traspaso, y una revisión
  fresca del plan. Se puede con una segunda fila; la evidencia está en `relevamiento.md`.
- Plan aprobado por Denis en el bot (`msg_898b0c19db04`, a; respuesta `msg_74e53e86e4e9`, canal `bot`), en la
  versión `9d9a8afe`. El agregado de la tarea 4 es posterior a la pregunta: se le pregunta aparte, y la
  tarea 4 no arranca sin su OK.
- Revisión fresca del plan en curso (Codex, `ctx_3b65a33bb1dc`, solo lectura). Los pasos se crean después,
  porque copian el texto del plan.
- Revisión fresca del plan (Codex, gpt-6.2-sol, `ctx_3b65a33bb1dc`): aprobado con cambios. Verificados en el
  código, se aplicaron: el cierre después de pedir una reapertura, el ítem que no coincide y no tiene
  arreglo, `tab` en `save`, la condición para enlazar, el corte de una opción sin espacios, los tests actuales
  que cambian y `replyBodyError` sin tocar. Riesgo aceptado: Orca rechaza el enlace al crear el ítem y la
  pregunta sale sin fila.

## 2026-12-27 · traspaso · sesión 8854ee20-33af-4056-98f9-e38413d75386

**Hecho:** plan aceptado y corregido con la revisión fresca (`40c75e76`). Pasos creados, uno por tarea:
1 `task_b4835fb901e6`, 2 `task_fd63d619d8d4`, 3 `task_85d94fb09a7c`, 4 `task_672775e52632`,
5 `task_a5b7bbf2bdeb`. Sin código. Revisión registrada como `r_baea66ef9962`.

**Límites del encargo:** los de «Límites del encargo» del traspaso de la sesión 6a2e3c24, enteros. «Sin código
hasta el plan aceptado» ya se cumplió para las tareas 1 y 2.

**Lo próximo:** despachar la tarea 1 con `repartir despachar … --parent task_b4835fb901e6`, revisarla (8.2) e
integrarla. Después la 2, y la 4 en paralelo si ya está aprobada, cada una en su worktree con
`--base-branch` de esta rama; luego la 3 y la 5. Todo brief dice que el bot está en uso y no se toca.

**Abierto:** `msg_4d62cdd872ca` (la fila tras un traspaso y lo corregido en la tarea 3), con gate en la 3
(`gate_7f56f8fc33e2`) y en la 4 (`gate_d4dcdf6e72d1`).
- Con «a» sola: resolver los dos gates y sacar del encabezado de `plan.md` que falta el OK.
- Con «b»: sacar de la tarea 4 «Cuando la pregunta cambia de pestaña», sus tests y su parte de la prueba en el
  celular; cancelar el paso 4 y crearlo de nuevo con el texto corregido. Lo mismo con el 5.
- Con «c»: corregir y repreguntar.
La pregunta no lleva «reemplaza a `msg_898b0c19db04`» para no anular esa aprobación.

Sin workers activos (el revisor terminó y se cierra solo), despertadores ni procesos de fondo. Sigue en disco
`/tmp/orca-src-dcWv/orca` (código de Orca, para consultar; se borra al cerrar el intent).

## 2026-12-27 · retomado · sesión 5a7234c0-fea7-4abe-a920-a42f22274a70

- Denis aprobó en el bot la fila tras un traspaso y lo corregido en la tarea 3 (`msg_4d62cdd872ca`, a; respuesta
  `msg_795dc4ed8263`, canal `bot`). Gates de los pasos 3 y 4 resueltos.
- Tarea 1 entregada en `a8c52243` (Codex, gpt-6.2-sol, `ctx_bee9ef7f6b86`) y diff revisado. `test_catalogo.py`
  queda en rojo desde ese commit hasta la tarea 5, que fija el release: es lo esperado.
- Pedido del supervisor (`msg_acd2411548b2`): que un comentario en un ítem ya contestado le llegue a quien
  preguntó, también con capturas. Cambia REQ-12, así que necesita el OK de Denis. En evaluación; no frena
  las tareas 2 a 4.
- Paso 1 aceptado: CI completa con 1837 corridas y solo el rojo esperado del catálogo. Tareas 2 (`ctx_5e2a31a37c24`,
  worktree `bcp-t2`) y 4 (`ctx_4ece0b041b00`, `bcp-t4`) en curso, las dos con Antigravity.
- Preguntado a Denis (`msg_aa807a32de9b`, gate en el paso 5): enmienda de REQ-12 en `enmienda-req12.md`. Con «a»: pasarla al
  spec y al plan como tarea 6 y crear su paso. Con «b»: queda el REQ-12 aprobado.
- Para la prueba en el celular (`msg_35971363de86`): sumar un texto propio en una pregunta con opciones, que hoy se
  pierde.
- Denis aprobó la enmienda de REQ-12 (`msg_aa807a32de9b`, a; respuesta `msg_44a3a154d431`, canal `bot`). Está en el spec y
  en el plan como tarea 6, después de la 3 y antes de la 5.

## 2026-12-27 · traspaso · sesión 5a7234c0-fea7-4abe-a920-a42f22274a70

**Hecho:** paso 1 aceptado. Tareas 2 y 4 entregadas y con el diff revisado, sin aceptar ni integrar: cada una necesita un
arreglo chico. Paso 6 creado (`task_95a322936fce`). Sin preguntas abiertas ni gates.

**Arreglos por lanzar, en paralelo** (briefs en `~/.cache/bot-como-panel/`):
- `arreglo2.md`, en `bcp-t2` sobre `2c927cec`, padre `task_fd63d619d8d4`: tocar un botón manda la opción con los espacios
  colapsados, y el control estricto de los frenos compara el texto exacto.
- `arreglo4.md`, en `bcp-t4` sobre `ba466e82`, padre `task_672775e52632`: si se pierde la respuesta de `dispatch` o falla
  `task-update`, el despacho queda abierto y Orca trata al orquestador como worker de ese run.

**Comprobado de la tarea 4 contra el Orca real,** con dos pestañas descartables ya cerradas: los cuatro comandos dan la forma
que espera el código, el despacho queda completado y el run de quien lo corre no cambia. Falta el enlace desde el bot.

**Checks propios, a repetir después de los arreglos y sin otras suites a la vez:**
- Tarea 2: `orca plugin test`, 887 pasan y ninguna falla, pero lo cortó un tope mío de 110 s con la máquina cargada. El
  worker dijo que se cuelga en `reabrir.test.ts`; en la tarea 1 pasó entero.
- Tarea 4: `orca plugin check` bien; `orca plugin test`, 900 de 901, con «REQ-14: property-based…» cancelado a los 5 s.
  Parece la carga, sin confirmar. El worker tuvo 901 de 901.
- CI de la tarea 4: 56 de 58 partes, con solo el rojo esperado del catálogo; las otras dos no terminaron.

**Después:** aceptar 2 y 4, integrarlas (las dos tocan `bot-worker.ts`, `fuentes.ts` y sus tests), correr todo sobre la unión,
borrar sus worktrees y despachar la 3, la 6 y la 5, en ese orden. A la tarea 3 y a la 6 hay que decirles que el bot está en uso.

**Límites del encargo:** los del traspaso de la sesión 6a2e3c24, enteros. «Sin código hasta el plan aceptado» ya se cumplió
para todas las tareas.

**Para tener a mano:** `~/.cache/bot-como-panel/partes.sh <repo> <carpeta de logs>` corre la CI completa en partes simultáneas
(unos 8 minutos). Sigue en disco `/tmp/orca-src-dcWv/orca` (se borra al cerrar el intent).

## 2026-12-27 · retomado · sesión 012ea4bb-15d0-49ec-880f-77d077c44162

- Arreglos despachados en paralelo con Antigravity (gemini-helium-medium): tarea 2 `ctx_69b9bd62a687` (`bcp-t2`) y tarea 4
  `ctx_8d15431d2371` (`bcp-t4`). Los briefs suman `flock /tmp/bcp-suites.lock` para que sus suites no se pisen.
- Pedido de la estrella en la recomendada (supervisor, `msg_d4eec459aa4d`): Orca no admite un ícono en una opción del bot, solo
  una línea de detalle. Pregunté si sumarla como tarea 7 (`msg_ae950b552911`); Denis lo retiró antes de contestar, porque el celular
  ya marca «Recomendado» (`msg_75432a0730c9`). Pregunta anulada, gate resuelto, sin cambios en spec ni plan.
- Arreglo 2 entregado (`ctx_69b9bd62a687`) y revisado: bien. Le sumé `Severity: menor`, ahora `a0f4096e`. Mis checks del plugin
  sobre `a0f4096e`: `orca plugin test` 888 de 888 y `ok: true`. De `plugin check` solo quedó la cola de la salida: repetirlo.
- Arreglo 4 entregado (`ctx_8d15431d2371`, `477efe28`), sin aceptar: `close_task` deja a `task-update` 2 s aunque sobre plazo, y con
  carga pierde el enlace. Brief listo en `~/.cache/bot-como-panel/arreglo4b.md`, sin despachar: `repartir despachar --tipo arreglo
  --sonnet-alcanza --worktree path:…/bcp-t4 --titulo "arreglo paso 4: conservar el plazo del cierre" --parent task_672775e52632`.
- Paso 2 aceptado e integrado (`a0f4096e`): `plugin test` 888 de 888 y `plugin check` `ok: true`, corridos por mí. Su worktree
  `bcp-t2` se borra después de la CI sobre la unión con la 4.
- Segundo arreglo de la 4 despachado (Codex, `ctx_37f6ffb3212f`).
- Pedido del supervisor (`msg_515077043bcb`): arreglar el texto «¿Mandar la anterior al bot de Orca?» de `panel.tsx`. Toca «Fuera de
  alcance» del intent (cambiar el panel), así que se le preguntó a Denis (`msg_7e75040cf323`, gate `gate_566441d96297` en el paso 5).
  Con «a»: entrada en `## Cambios` del intent, cambio de texto y de los dos tests de `panel.test.tsx` (2999 y 3027). Con «b»: nada.
- Denis aprobó sumar el texto del panel (`msg_7e75040cf323`, a; gate resuelto). Enmienda en `## Cambios` del intent y cambio en
  `311189fa`: 5 asserts de `panel.test.tsx` cambian porque Denis pidió otro texto. `plugin test` 888 de 888.
- Segundo arreglo de la 4 (`e874275a`, Codex `ctx_37f6ffb3212f`) revisado: bien. Tarea 4 integrada en `6bb38510`. Corren sobre la
  unión `plugin test`, `plugin check` y la CI (`/tmp/bcp-union-*`); con eso en verde se acepta el paso 4 y se borran `bcp-t2` y `bcp-t4`.
- Checks sobre la unión (`6bb38510`): `plugin check` `ok: true`; CI 58 partes, 1838 corridas, solo el rojo esperado del catálogo;
  `plugin test` 909 de 910, con «REQ-14: property-based…» (`adversario-panel.test.tsx`, tope de 5 s) vencido. Solo, ese archivo
  tarda 1,4 s igual en la rama que en la base `67987d15`: es la carga de la suite entera, no una regresión.
- Paso 4 aceptado (`e874275a`). Workers de las tareas 2 y 4 parados; worktrees `bcp-t2` y `bcp-t4` y sus ramas, borrados.
- Tarea 3 despachada (Codex gpt-6.2-sol medium, `ctx_75215471d24d`, worktree `bcp-t3` sobre `c02a4a22`, brief
  `~/.cache/bot-como-panel/tarea3.md`).
- Pregunta del worker de la 3 (`msg_0fbfb159934d`), decidida: `adversario.test.ts:451` pasa a exigir la reapertura y los cierres
  del ítem distinto (lo pide el plan; el motivo del válido sigue siendo «respondida»). `worker.test.ts:2344` no cambia: un ítem que
  ya tomó otra marca no recibe avisos de esta, para no reabrir el ítem de otra pregunta contestada.
- Codex se quedó sin cuota en la 3 (`ctx_75215471d24d`, renueva 2026-12-28 05:27 UTC) con trabajo sin commitear en `bcp-t3`. Parado y
  relanzado en el mismo worktree con Antigravity gemini-helium-high (`ctx_bacf894254e7`); le mandé seguir desde ese diff y las tres
  decisiones de tests (la de `msg_cd2eee8443d7`: solo `send: sendOk` y un assert del aviso nuevo en dos dobles de `adversario.test.ts`).
- Tarea 3 entregada (Antigravity `ctx_bacf894254e7`, `e4ef944e`) y diff revisado: bien. Comprobado en el código de Orca que
  `--comment-file -` lee la entrada estándar y que la reapertura (`--status`, `--ask`) no deja un evento `edited`, así que el ítem
  reabierto sigue reconociéndose. `worker.test.ts:2344` quedó sin tocar, como se decidió. Integrada en `56f4814a`; corren `plugin test`,
  `plugin check` y la CI (`/tmp/bcp-t3u-*`). Brief de la 6 listo en `~/.cache/bot-como-panel/tarea6.md`.
- Checks tras la 3 (`56f4814a`): `plugin test` 916 de 916, `plugin check` `ok: true`, CI 58 partes y 1838 corridas con solo el rojo
  esperado del catálogo. Paso 3 aceptado; worktree `bcp-t3` y su rama, borrados.
- Tarea 6 despachada (Antigravity gemini-helium-high, `ctx_fb47749168b6`, worktree `bcp-t6` sobre `bf95360d`).
- Preguntas del worker de la 6, decididas (`msg_36536b3c6d38`, `msg_7d213c1cea18`): `worker.test.ts:2320` pasa a exigir la marca guardada
  7 días; se vigilan solo las marcas con el ítem cerrado o contestadas desde el bot; puede completar dobles sin tocar asserts.

## 2026-12-28 · traspaso · sesión 012ea4bb-15d0-49ec-880f-77d077c44162

La PC se apagó a las 00:31 y volvió a las 09:16; Denis aprobó retomar (`msg_5ac4f2f3e543`, a, según el supervisor). Alta mandada otra vez.

**Hecho:** pasos 1 a 4 aceptados e integrados. El texto del panel, con su enmienda del intent, está en `311189fa`. La tarea 6 se entregó
antes del apagado (`91deb810`, `ctx_fb47749168b6`, worktree `bcp-t6` limpio): diff revisado, sin aceptar ni integrar.

**Revisión de la 6:**
- Hallazgo (importante): si falla el envío del comentario y Orca rechaza también el aviso, el comentario se pierde sin que el ítem lo diga
  (REQ-12). Faltan tests del envío fallido. Brief listo, sin despachar: `~/.cache/bot-como-panel/arreglo6.md`.
  causa: el cursor de comentarios se guardaba antes de mandar el aviso de la falla y, si Orca lo rechazaba, nadie lo reintentaba · capa: test · cambio: `worker.test.ts` «REQ-12: rejected send, notice rejected once» y «unconfirmed send, notice rejected once» (`b8c98420`), que fallan sobre `91deb810` y pasan con el arreglo; los mismos envíos con el aviso aceptado no fallan en ninguno de los dos
- Comprobado: `estado` da `terminal` en toda pregunta cerrada, y en cuatro ítems reales (solo lectura) un comentario posterior al cierre
  deja el ítem en `done`, así que la vigilancia lo ve.
- Los checks de la 6 son los que informó su worker (928 de 928, `check` bien, CI con solo el catálogo en rojo). Falta correrlos yo.

**Lo próximo:**
1. `repartir despachar --tipo arreglo --sonnet-alcanza --worktree path:/home/denis/orca/workspaces/project-supervisor/bcp-t6
   --titulo "arreglo paso 6: avisar siempre que un comentario no llega" --spec-file ~/.cache/bot-como-panel/arreglo6.md
   --parent task_95a322936fce`.
2. Revisarlo, integrar `bot-como-panel/t6`, correr `plugin test`, `plugin check` y la CI sobre la unión, aceptar el paso 6 y borrar `bcp-t6`.
3. Tarea 5 (`task_a5b7bbf2bdeb`, sin gates): traer `main` primero. Avanzó a `37eee9d9`: `guardia-celular` cambió `supervisar-orca/scripts` y
   el catálogo, y este intent entra segundo, así que el release se vuelve a fijar. Pedirle el turno de `main` al supervisor al llegar.

**A tener en cuenta:**
- En los textos del panel para los audits de la 5: el cambio de `311189fa` es la única excepción a «Cambiar el panel».
- «REQ-14: property-based…» (`adversario-panel.test.tsx`) vence a veces a los 5 s con la suite entera; solo tarda 1,4 s, igual en la base.
- La estrella en la recomendada quedó descartada por Denis (`msg_75432a0730c9`).
- Las revisiones de las entregas 2, 3, 4 y 6 no se registraron con `hallazgo revision`.
- El código de Orca que estaba en `/tmp/orca-src-dcWv` se perdió con el apagado; se puede leer otra vez del AppImage montado.
- Sin probar con el bot real: reabrir un ítem, la fila a la pestaña y el aviso de un comentario. Va en la prueba en el celular (5, paso 4).

**Límites del encargo:** los del traspaso de la sesión 6a2e3c24, enteros, salvo «sin código hasta el plan aceptado», ya cumplido.

**Abierto:** ninguna pregunta sin respuesta, gate, worker activo, despertador ni proceso de fondo.

## 2026-12-28 · retomado · sesión 399825d8-f216-4fac-9f2f-032c50604a47

- Arreglo de la 6 despachado (Claude personal, Sonnet 5.6 low, `ctx_b79553890edb`, worktree `bcp-t6` sobre `91deb810`).
- Arreglo de la 6 (`b8c98420`) revisado: bien. Integrada en `ae599666`. Checks míos sobre la unión: `plugin test` y `plugin check` con salida 0; CI
  58 partes y 1838 corridas, solo el rojo esperado del catálogo. Paso 6 aceptado; `bcp-t6` y su rama, borrados. Hallazgo `h_d27cc8371913`.
- Riesgo aceptado: si el proceso muere justo entre guardar un comentario rechazado y avisarlo, el aviso no sale.
- Tarea 5 en curso. `main` integrado (`100beacc`, sin conflictos) y README al día (`fc84fdd2`). Sobre `fc84fdd2` corren las suites
  (`/tmp/bcp-t5-*`), el concilio (Codex `ctx_9722dde1ddce`, `bcp-con1`; Antigravity `ctx_b60f2dd05604`, `bcp-con2`), el adversario (Codex
  `ctx_6c86651b0bdd`, `bcp-adv`), `/code-review medium` y los cuatro agentes de `pr-review-toolkit` (Sonnet). Briefs en
  `~/.cache/bot-como-panel/*5.md`. Los tres audits van después de los arreglos, sobre el commit que se instala.
- Suites con `main` adentro (`fc84fdd2`): `plugin test` y `plugin check` con salida 0; CI 60 partes y 1873 corridas, solo el rojo del catálogo.
- Concilio: Codex rechazado, Antigravity aprobado con cambios. Hallazgos confirmados en el código y riesgos aceptados, con su motivo, en
  `~/.cache/bot-como-panel/hallazgos5.md`. El más grave: tras contestar con texto propio, un comentario posterior no llega y el ítem dice en falso que
  la pestaña ya no está. Brief del arreglo listo en `~/.cache/bot-como-panel/arreglo5.md`; espera lo que encuentre el adversario.
  causa: la pestaña del comentario se buscaba solo en las preguntas cerradas, y una contestada con texto propio sigue en `questions` con `free_text` · capa: test · cambio: `adversario-bot-como-panel.test.ts` «REQ-12: a free reply still has a live orchestrator…» (`687d0d5f`), en rojo antes de `8889419a` y verde después; las contestadas con el botón ya pasaban
- Adversario (`359e32a3` verdes, `687d0d5f` con 3 rojos) revisado: sus tres fallas ya estaban en el brief. Revisiones registradas: `r_bba8715cb537`
  (concilio), `r_cb7655768e86` (adversario) y `r_162f796742a5` (code-review y pr-review-toolkit). `bcp-con1` y `bcp-con2`, borrados.
- Arreglo de la 5 despachado (Codex gpt-6.2-sol medium, `ctx_dfab8f3322e4`, worktree `bcp-adv`, rama `bot-como-panel/arreglo5` sobre `687d0d5f`).
  Después: revisarlo, integrarlo, borrar `bcp-adv` y las ramas `bot-como-panel/adv` y `arreglo5`, los tres audits, la prueba en el celular y el release.
- Codex se quedó sin cuota en ese arreglo (renueva 2026-12-28 17:40 UTC): dejó el README en `ac460fd6` y, sin commitear, `bot.ts` y tests. Relanzado en el
  mismo worktree con Antigravity gemini-helium-high (`ctx_d714254fad65`), avisado de seguir desde ese diff.
- Pregunta del worker del arreglo (`msg_20826912cb13`), decidida: el assert de texto de «review 2.1» en `worker.test.ts` pasa de «quien preguntó» al
  nombre del orquestador, porque ahora la marca lo conoce (REQ-13). Ningún otro cambio de aserciones.
- Arreglo de las revisiones (`ac460fd6`, `8889419a`) revisado: bien, integrado; `bcp-adv` y sus ramas, borrados. Corren las suites (`/tmp/bcp-t5b-*`), los
  tres audits y una pasada más de `/code-review medium` sobre el arreglo, porque tocó la lógica de entrega.

## 2026-12-28 · traspaso · sesión 399825d8-f216-4fac-9f2f-032c50604a47

**Hecho:** tarea 6 aceptada. De la 5: `main` integrado una vez (`100beacc`), README, revisiones y arreglos (código hasta `cc3b9e49`). Sin pushear.
- Segunda pasada de `/code-review` y los tres audits (sin render) sobre `d8b7eb71`: sin críticos. Lo confirmado está aplicado: un comentario que no pudo
  escribir su archivo temporal se reintenta, «Aviso de cerrado:» pasa a «Si comentás después de cerrado:», y tres textos.
- Checks sobre `cc3b9e49`: `plugin test` 964 de 964 y `plugin check` `ok: true`. La CI completa corrió sobre `d8b7eb71` (60 partes, 1873 corridas, solo el rojo del
  catálogo); no sobre los dos commits posteriores. En esa tanda «REQ-14: property-based…» venció a los 5 s por la carga; sola, pasa.
- Riesgos aceptados y descartes, con motivo: `~/.cache/bot-como-panel/hallazgos5.md`.

**Turno de `main`:** lo tiene `dividir-supervisar` (`msg_69eb996fedc9`). No pedir el freno: el supervisor avisa el SHA para traer `main` y fijar el release.

**Lo próximo:** la prueba en el celular (tarea 5, paso 4), que no espera el turno. Sin empezar; diseño decidido:
- El plugin nuevo no se instala ni se carga con `plugin dev load`: habría dos versiones publicando en el mismo bot.
- Un script aparte (no se commitea) corre `botRelay` del código nuevo con un host simulado, como `relayFixture` de
  `adversario-bot-como-panel.test.ts`: una pregunta de prueba fija, `readState` y `answerQuestion` simulados y storage en un archivo.
- `terminal.create/read/close` van a terminales temporales reales con `orca terminal …`. **Nunca correr esos comandos en la pestaña del orquestador:** la
  fila crea un run y le quitaría el suyo.
- `bot:chat` se carga antes con el Inicio actual (`{id, count: 0}`) y el script rechaza todo comando con `new-chat`: sin eso, reinicia el chat del bot.
- Un ítem apunta a un orquestador real y otro a una pestaña dormida; el traspaso se simula cambiando la terminal de la pregunta. `orca terminal` no tiene un
  comando para dormir una pestaña.
- A Denis le llega una sola `pregunta:` con los pasos: tarjeta, explicación, fila, fila nueva primera, contestar con texto propio y dos comentarios.
Después: con el SHA, traer `main`, todas las suites, los audits si cambió `supervisar-orca/`, fijar el release, prueba final, freno y merge.

**Límites del encargo:** los del traspaso de la sesión 6a2e3c24, enteros, salvo «sin código hasta el plan aceptado», ya cumplido.

**Abierto:** ninguna pregunta sin respuesta, gate, worker, worktree propio, despertador ni proceso de fondo.

## 2026-12-28 · retomado · sesión dd979858-cd8a-4d2d-945e-df3846d21ae4

- Prueba en el celular armada con `~/.cache/bot-como-panel/celular/prueba.ts` (el `botRelay` nuevo, sin instalar el plugin). Publicó los ítems 162
  (pestaña vieja, después la de este orquestador) y 163 (pestaña dormida `term_5503af79-a900-4bfd-8100-88a8b34747c8`).
- Falla encontrada antes de avisarle a Denis: el bot no enlazó la segunda fila porque el correo con `--item` no le muestra a qué ítem llegó, y los
  avisos «Enlazar pestaña» y «Avisar en ítem» no lo nombraban. Arreglado: todo aviso nombra su ítem. Repetido con el bot real, la fila quedó puesta.
  causa: se dio por hecho que Orca le muestra al bot el número del ítem · capa: test · cambio: `worker.test.ts` «every notice names its item…», que falla antes del arreglo y pasa después
- Pasos mandados a Denis en `msg_17b9bc01f662`, con gate en el paso 5 (`gate_7bc6dad1ebd9`). Con «a»: comprobar en `prueba.log` las dos respuestas y los dos
  comentarios, y seguir con el turno de `main`. Con «b»: leer su comentario del 162 y arreglar.
- El relé corre de fondo hasta 10 horas y termina solo al completarse los pasos; si se corta, se relanza con el mismo comando y retoma de `estado.json`.
  Al terminar, cerrar la pestaña «PRUEBA pestaña vieja» (su id está en `celular/vieja`).
- Checks sobre `f96b64c9`: `plugin test` 965 de 965 y `plugin check` con salida 0.
- Denis canceló los ítems 162 y 163 y apagó el bot a las 11:48 (`msg_23b5778be835`): la prueba no se hizo. Relé parado. No prender el bot: cuando el
  supervisor avise que está prendido, borrar `celular/estado.json`, republicar y repreguntar con `reemplaza a msg_17b9bc01f662` y su gate.
- Ítem cancelado con la pregunta abierta: el código nuevo no manda nada, no reabre ni republica, y la pregunta sigue en el panel. Pero un comentario
  en ese ítem no llega hasta que la pregunta se cierra, y REQ-12 lo pide. Arreglo despachado (Claude personal, Sonnet 5.6 low, `ctx_49902d203db9`,
  worktree `bcp-can`, rama `bot-como-panel/cancelado`, brief `~/.cache/bot-como-panel/cancelado.md`).
  causa: la vigilancia de comentarios supuso que un ítem solo se cierra cuando se cierra la pregunta · capa: test · cambio: tests del ítem cancelado con la pregunta abierta, en el arreglo despachado
- Denis contestó «a) Hice los pasos y todo anduvo» a `msg_17b9bc01f662`, pero los eventos de los ítems 162 y 163 no tienen respuesta ni comentarios, solo
  su cancelación. No se da por hecha: repreguntado en `msg_f17f9b90684b` (gate en el paso 5). Con «a», republicar cuando el supervisor avise que el bot está
  prendido. Con «b», seguir sin la prueba y dejarlo dicho en el cierre.
- CI sobre `f96b64c9`: 60 partes, 1873 corridas, solo el rojo del catálogo. `main` (`88689424`) integrado en `871d6835`; no tocó `supervisar-orca/`.
- Arreglo del ítem cancelado (`f317b88f`) revisado: bien, integrado en `1ef22af7`; `bcp-can` y su rama, borrados. Sobre `1ef22af7` corren las suites
  (`/tmp/bcp-t5e`), los tres audits (subagente) y el adversario (Claude personal, `ctx_7e9b000efb49`, worktree `bcp-adv2`).
- Audits de Unslop, Unslop-anything e Impeccable sobre `1ef22af7` (sin render): sin críticos. Aplicado lo único confirmado, una ambigüedad del README.

## 2026-12-28 · traspaso · sesión dd979858-cd8a-4d2d-945e-df3846d21ae4

**Hecho:** `main` (`88689424`) integrado, dos fallas halladas por la prueba en el celular arregladas (avisos sin número de ítem y comentarios en un ítem
cancelado con la pregunta abierta) y audits. Sin pushear.

**En curso:** el adversario de esos dos arreglos (Claude personal, `ctx_7e9b000efb49`, worktree `bcp-adv2`, rama `bot-como-panel/adv2`, brief
`~/.cache/bot-como-panel/adversario-cancelado.md`). No relanzarlo: su entrega llega a la bandeja del run.

**Checks sin hacer sobre el código actual:** corté las suites porque el README cambió y el adversario puede pedir otro arreglo. Lo último verde es
`f96b64c9` (CI y plugin) y `f317b88f` (`plugin test` 970 de 970, según su worker). La revisión de seguridad automática de `f96b64c9` no se completó (HTTP 429).

**Lo próximo:**
1. Revisar el adversario, registrarlo con `hallazgo revision`, arreglar lo confirmado, integrar sus tests y borrar `bcp-adv2` y su rama.
2. `plugin test`, `plugin check` y la CI (`bash ~/.cache/bot-como-panel/partes.sh "$PWD" <logs>`, unos 9 minutos) sobre lo unido. Solo puede fallar el catálogo.
   Si el arreglo cambió textos, repetir los audits.
3. Fijar el release: `chore(supervisar-orca): pin the bot-como-panel release`; con eso `test_catalogo.py` pasa.
4. Prueba en el celular: Denis contestó «a) Sí, mandame ítems nuevos cuando el bot esté prendido» (`msg_f17f9b90684b`, gate resuelto) y deja el bot apagado
   por ahora (`msg_d6f8f814ef2c`). No prenderlo; el paso 5 no se acepta ni se integra sin esta prueba. Cuando el supervisor avise que está prendido:
   - Borrar `estado.json` y `prueba.log` de `~/.cache/bot-como-panel/celular/` y sacar de nuevo el id del Inicio con `orca bot chats --bot Supervisor --json`.
   - De fondo: `bun ~/.cache/bot-como-panel/celular/prueba.ts <Inicio> $(cat ~/.cache/bot-como-panel/celular/vieja) $ORCA_TERMINAL_HANDLE term_5503af79-a900-4bfd-8100-88a8b34747c8 --ciclos 600`.
   - Comprobar con `orca bot item show` que el primer ítem tiene las dos filas, y recién ahí mandar los pasos, con los números nuevos, como en `msg_17b9bc01f662`.
   - Dar la prueba por buena solo si `prueba.log` muestra las dos respuestas y los dos comentarios.
5. Con todo listo, pedirle el turno de `main` al supervisor, y seguir con prueba final, freno y merge.

**Límites del encargo:** los del traspaso de la sesión 6a2e3c24, enteros, salvo «sin código hasta el plan aceptado», ya cumplido. El script de la prueba
rechaza `new-chat`: no sacarle ese control ni correr sus comandos en la pestaña del orquestador.

**Abierto:** el worker de arriba; ninguna pregunta sin respuesta. Sin despertadores ni procesos de fondo. La pestaña «PRUEBA pestaña vieja»
(`term_030bf194-d441-46cd-949f-44fa41a45d75`) se cierra al terminar la prueba.

## 2026-12-28 · retomado · sesión 24254c15-ff44-44c0-a943-b77b2b45e1a5

- Adversario del ítem cancelado (`6ebdf2b3`, `ctx_7e9b000efb49`) revisado, `r_6cc95328345e`: 976 de 982 en verde y seis fallas nuevas. Cinco se arreglan. Se
  descarta la quinta (un comentario anterior a la respuesta sale después de contestar): llega una sola vez y no autoriza. `estado` arma la
  pregunta con el mismo `msg_id` cuando el orquestador se retoma, así que las fallas 1 y 2 pasan en el uso normal.
  causa: al volver a abrirse la pregunta, el relé borra la marca sin distinguir si el ítem lo cerró el plugin o lo canceló el dueño · capa: test · cambio: `adversario-cancelado.test.ts`, en rojo sobre `6ebdf2b3`; pasa con el arreglo despachado
- Arreglo despachado (Claude personal, Sonnet 5.6 low, `ctx_a6ce4f0aeaf2`, mismo worktree `bcp-adv2`, brief `~/.cache/bot-como-panel/arreglo-adv2.md`).
  Después: revisarlo, integrar `bot-como-panel/adv2`, borrar `bcp-adv2`, suites, audits si cambiaron textos y release.
- Arreglo (`a887e8c7`) revisado: bien, integrado; `bcp-adv2` y su rama, borrados. Riesgo aceptado: si falta el `workspaceId` justo entre que la pregunta vuelve y
  se cierra otra vez, los 7 días cuentan desde el primer cierre. Sobre la unión corren las suites (`/tmp/bcp-t5f`) y los tres audits.
- Checks sobre `c9ee9364`: `plugin test` y `plugin check` con salida 0; CI 61 partes y 1935 corridas, solo el rojo del catálogo. Los tres audits (sin render), sin
  críticos; descartado aclarar «del cierre de la pregunta» en `bot.ts:226`, porque el error de lectura solo alarga el plazo.
- Release fijado en el catálogo; con eso `test_catalogo.py` pasa. Si `main` trae cambios en `supervisar-orca/`, se vuelve a fijar. Falta la prueba en el celular
  (paso 5): espera que el supervisor avise que el bot está prendido.
- El supervisor pasó el turno de `main` (`msg_25445416416f`): `main` (`e2b8d65e`) integrado en `71c5a8ff`, sin cambios en `supervisar-orca/`; el release fijado sigue
  valiendo. Antes de pedirle a Denis integrar y publicar, avisarle al supervisor, que lee el diff primero.
- Checks sobre `0da51052` (con `main` integrado): `plugin test` y `plugin check` con salida 0; CI completa en verde, 71 partes y 1935 corridas, catálogo incluido. La corre
  `~/.cache/bot-como-panel/partes2.sh <repo> <logs>`, un proceso por archivo. Solo falta la prueba en el celular para lanzar la prueba final.

## 2026-12-29 · prueba en el celular

- Denis prendió el bot a las 09:2x (`msg_5eeb9c86f6f5`). La PC se había reiniciado: pestaña vieja recreada y la anterior, sin conexión, hace de dormida. Los ids de las preguntas de prueba
  son nuevos, porque con los de ayer el relé las enlazaría a los ítems cancelados. Ítems 165 (dos filas puestas) y 166.
- Ítem 166: Denis lo contestó con el botón, «a) Sí, avisa», y la respuesta llegó. La fila a una pestaña dormida avisa.
- Ítem 165: lo contestó con un botón antes de leer los pasos; llegó. Para probar el texto propio se sumó el ítem 170, que se explica solo: contestó «a ver si llega» y llegó entero.
- Lo que falta, en `msg_663eaf00694b` (reemplaza a `msg_c97cafcdd2a9`), con gate en el paso 5: dos comentarios en el 170 ya cerrado, uno con captura, y las dos filas del 165. Los
  comentarios se dan por buenos solo si están en `celular/prueba.log` y en la bandeja de este run. El relé corre de fondo hasta 10 horas; si se corta, desde
  `~/.cache/bot-como-panel/celular`: `read H V N D < args; bun prueba.ts $H $V $N $D --ciclos 600`.
- Primer comentario en el 170 ya cerrado, con captura (e987): llegó a la bandeja de este run, una sola vez, marcado como comentario y con la ruta de la imagen. Falta el segundo.
- Segundo comentario, en el 165 ya cerrado, también con captura (e991): «ok, funciono entonces». Llegó una sola vez. La captura muestra que «Ir a la pestaña» lo llevó a la pestaña vieja; de los pasos
  1 y 2 dijo «1 y 2 bien». Los dos comentarios fueron a ítems distintos: dos en el mismo ítem quedan cubiertos solo por los tests.
- Contestó `msg_663eaf00694b` con texto en el bot instalado, que lo rechazó («Elección rechazada»): es la falla que corrige esta rama. Lo que escribió se leyó en el ítem 172.
- Sus capturas son de la PC y el intent pide verlo y contestar desde el celular: preguntado en `msg_b87931db6719` (reemplaza a `msg_663eaf00694b`), con gate en el paso 5. Con a o b, aceptar el paso 5,
  parar el relé, cerrar las dos pestañas «PRUEBA…» y lanzar la prueba final.
- Denis: «b) En la PC, y me alcanza así» (`msg_b87931db6719`, b; respuesta `msg_ba7c9790d804`). Queda en `## Cambios` del intent. Relé parado y pestañas de prueba cerradas. Plan al
  día con lo construido. Paso 5 aceptado. El celular en sí queda sin verificar; el bot sigue prendido por decisión de Denis.
- Prueba final lanzada sobre este commit, en `bcp-final`. Con `aprueba`: registrar, avisarle al supervisor antes de pedir integrar, freno, merge y `Después del merge:`.

## 2026-12-29 · traspaso · sesión 24254c15-ff44-44c0-a943-b77b2b45e1a5

**Hecho:** pasos 1 a 6 aceptados, `main` (`e2b8d65e`) integrado, release fijado (`dae11d87`), prueba con el bot real aceptada por Denis. Sin pushear.

**En curso:** la prueba final sobre `da26c37e` (Claude personal, Sonnet 5.6 medium, `ctx_9b60efdeeedf`, terminal `term_7e0abb61-52c1-4e0c-93b0-73febeeebb02`, worktree `bcp-final`, brief
`~/.cache/bot-como-panel/prueba-final.md`). No relanzarla: su entrega llega a la bandeja del run. No correr nada en `bcp-final` mientras tanto.

**Lo próximo:**
1. Registrar su `body` acá con el título que pide el paso 8 de `orquestador.md`, sumar sus líneas `deuda · …` con `scripts/deuda agregar`, y anotarla con `hallazgo revision`. Si falla:
   línea de causa, arreglo como hija de la prueba final y otra prueba final.
2. Con `aprueba`, avisarle al supervisor antes de pedir integrar y publicar: quiere leer el diff antes de recomendarle a Denis (`msg_25445416416f`). El turno de `main` es nuestro; si `main`
   avanzó, traerlo antes.
3. `freno comprobar` y, si pide OK, `freno pedir` para integrar y publicar, con la salida exacta como `pregunta:` y su gate. Denis usa solo el bot, y el instalado rechaza el texto propio: contesta con el botón.
4. Merge en `main` anotando el SHA previo, push, y `Después del merge:` con su `Comprobación:` del plan. El bot instalado cambia recién con `orca plugin update`: avisarle al supervisor antes.
5. Limpieza (`bcp-final` y su rama, después de integrar), archivo, `cierre:`.

**A tener en cuenta:**
- El intent tiene una entrada nueva en `## Cambios`, con la respuesta textual de Denis: la prueba se dio por buena en la PC. El celular en sí quedó sin verificar.
- El bot sigue prendido por decisión de Denis y es su único canal de avisos: no pausarlo, tampoco al terminar.
- Los ítems 165, 166 y 170 ya no tienen relé: un comentario nuevo ahí no llega hasta que haya otro. El plugin instalado no los conoce.
- La CI completa corre en unos 10 minutos con `bash ~/.cache/bot-como-panel/partes2.sh "$PWD" <logs>`.

**Límites del encargo:** los del traspaso de la sesión 6a2e3c24, enteros, salvo «sin código hasta el plan aceptado», ya cumplido.

**Abierto:** el worker de arriba. Ninguna pregunta sin respuesta, gate, despertador ni proceso de fondo.

## 2026-12-29 · prueba final · run run_4ba268416d83 · task_8b5a35c4d095

prueba final: aprueba · commit da26c37e7f4b9a0b588ed27fd8cc94b028796403

git rev-parse HEAD → exit 0
git status --porcelain → exit 0
scripts/nivel --proyecto → exit 0
scripts/grafos → exit 0
orca plugin test . --json → exit 0
orca plugin check . --json → exit 0
bash ~/.cache/bot-como-panel/partes2.sh (tests/ci.py por archivo: 71 de 71 descubiertos, 1935 corridas, ninguna parte distinta de 0; 1 test salteado, test_aislado «uv offline»: pytest no está en la caché de uv) → exit 0
git subtree split --quiet --prefix=supervisar-orca HEAD (c103cde3, igual al catálogo) → exit 0
orca plugin release-entry supervisar-orca --json (contentHash c34b514a…, igual al catálogo) → exit 0
orca bot item show 165 → exit 0
orca bot item show 166 → exit 0
orca bot item show 170 → exit 0
orca plugin test ./esc (mis escenarios, sobre una copia del plugin en mi scratchpad) → exit 1
orca plugin test ./esc (mis escenarios, sobre una copia del plugin en mi scratchpad) → exit 0
(El exit 1 fue un error de mi script: un caso previo dejaba la pregunta compartida sin pestaña. Corregido, 16 de 16.)

Publicar: 300 caracteres con resumen, recomendada y pestaña → pasa
Publicar: freno (generado con freno.compose) y pregunta sin resumen, sin JSON a la vista → pasa
Contestar con texto: ítem nuevo y anterior al cambio → pasa
Contestar con texto: freno con «dale», con opción más comentario en la misma respuesta → pasa (el texto llega; control._etiqueta_estricta no da etiqueta)
No se pudo entregar: respuesta de más de 500 caracteres → pasa
No se pudo entregar: comentario con captura en ítem contestado, una sola vez → pasa
No se pudo entregar: «a) Autorizar» como comentario en freno rechazado → pasa
No se pudo entregar: comentario con la pestaña cerrada → pasa
Lo de siempre: botón manda la opción exacta, nuevo y viejo, y el panel deja de tener la pregunta abierta sin reenvíos → pasa
Ítem cancelado con la pregunta abierta: llega, no se repite ni se republica al caer y retomar → pasa
Bot real 165, 166, 170: proyecto, explicación, recomendada (165 y 170; 166 no tiene), filas, respuestas y comentarios → pasa
Entrega: cinco campos completos y pasos previos (audits sobre c9ee9364 sin cambios posteriores en supervisar-orca; revisiones y turno de main según avance.md; release fijado; paso 4 contestado; main integrado) → pasa

Revisión de cierre (la hice yo, sin agente nuevo, porque el encargo pide no delegar; para los pasos de entrega leí también plan y avance):
Resultado 1 · «la misma explicación que en el panel» → cumple · bot.ts botBrief (resumen y contexto al comentario); ítems 165/166/170
Resultado 2 · «de qué proyecto es sin abrirla» → cumple · títulos «project-supervisor: …»
Resultado 3 · «se corta entre palabras» → cumple · título del 165; escenario de 300 caracteres
Resultado 4 · «La opción recomendada está marcada» → cumple · recommended en 165 y 170
Resultado 5 · «con sus palabras llega… no queda como terminado» → cumple · ítem 170 «a ver si llega»; escenarios de texto y de rechazo
Resultado 6 · «que me lleve a la pestaña» → cumple · enlaces dispatch en 165/166/170; el toque lo observó Denis (avance.md), yo no puedo tocar la app
Resultado · «Denis lo ve y contesta» (enmendado a la PC) → cumple · respuestas del dueño en 165/166/170
Restricciones · «Un texto libre nunca autoriza» → cumple · escenarios de freno; control.respuesta_de_denis con estricta=True
Restricciones · «El bot solo publica y cierra ítems; la respuesta la manda el plugin» → cumple · la respuesta la manda el plugin; a la letra, el bot ahora además reabre, avisa y enlaza en el ítem (spec aceptado, REQ-7/10/12), sin enmienda del intent sobre esa frase
Restricciones · «Las preguntas ya publicadas se siguen pudiendo contestar» → cumple · escenarios con ítem anterior
Restricciones · «El texto técnico de un freno no se muestra» → cumple · escenario de freno
Restricciones · «Una pregunta sin explicación se publica igual» → cumple · escenario sin resumen
Fuera de alcance · Telegram, panel, decidir por Denis → cumple · diff main...HEAD: sin Telegram; panel.tsx solo el texto enmendado y funciones movidas a pregunta.ts
Cambios · aceptación, punto 5 y prueba en la PC → cumple · intent.md ## Cambios; escenarios; ítems reales
Cambios · texto «¿Mandar la anterior…?» → cumple · panel.tsx:721 en el diff (no lo miré renderizado)
Preguntas abiertas · pestaña desde el celular; tarjeta frente a ítem → cumple · relevamiento.md
Flujo de punta a punta → cumple · mis 16 casos con dobles e ítems reales
Finalización · intent, spec y plan aceptados, plan hecho, nada sin commitear → cumple · los tres dicen aceptado (intent.md:2, spec.md:2, plan.md:2), plan.md sin casillas abiertas y git status vacío en da26c37e
causa: falta en «comentario perdido si Orca rechaza envío y aviso (revisión de la 6)»: línea causa
causa: falta en «tras texto propio, un comentario posterior no llega (concilio de la 5)»: línea causa
deuda · pruebas · impacto 3 · riesgo 2 · esfuerzo 1 · probar en el celular el ítem, la respuesta y la fila a una pestaña dormida
deuda · pruebas · impacto 2 · riesgo 2 · esfuerzo 1 · probar con el bot real dos comentarios en un mismo ítem

## 2026-12-29 · retomado · revisión de la prueba final

- Comprobado por mí sobre `de899a48`: `plugin test` 982 de 982, `plugin check` con salida 0, y `commit` y `contentHash` del release iguales a los del catálogo. Desde
  `da26c37e` solo cambia `avance.md`.
- Las dos causas que faltaban están completadas arriba. La del aviso rechazado la reproduje en una copia temporal de `91deb810`.
- `main` avanzó a `62b3ee07`, solo con el registro de `guardia-celular`: integrado en `fff94f00`, sin conflictos. El release fijado sigue valiendo.
- CI completa sobre `78cb9a39`, con `main` integrado: 71 partes y 1935 corridas, en verde. El supervisor leyó el diff entero, sin objeciones (`msg_f1ab8e597f1d`,
  `msg_047a0b77314f`).
- Denis aprobó actualizar la frase del intent sobre lo que hace el bot (`msg_72613164e83f`, a; respuesta `msg_9e9b16e4ae1a`). Sigue el freno.

## 2026-12-29 · entrega

- Denis autorizó integrar y publicar (`msg_6370fd8dc436` y `msg_7cf0d19c3194`, a). `main` y `origin/main` pasaron de `62b3ee07` (`<previo>`) a `750012ce` (`<nuevo>`).
- `Después del merge:` hecho. `orca plugin update` y `restart` de `local.supervisar-orca`: `contentHash` instalado `c34b514a…`, igual al del release (antes, `63f32c3e…`). El plugin
  `project-supervisor` quedó en `750012cea5b7` en los dos perfiles; las sesiones abiertas lo toman al reiniciarse.
- `Comprobación:` la primera pregunta de este run con el bot nuevo (`msg_022a0dd1bdef`, ítem 190) salió con el proyecto, la explicación, quién recibe la respuesta y la fila a
  la pestaña. Denis contestó con el botón «a) Sí, se ve todo» y llegó una sola vez (`msg_ef17d4058a54`); el ítem se cerró solo. El registro del plugin no muestra errores desde la actualización.
- Worktree `bcp-final` y su rama, borrados.
- Falla al archivar: la CI completa sobre `fca29084` dio 70 de 71 partes en verde y `test_cierre.py` en rojo, porque la línea «Finalización» de la prueba final no traía su
  evidencia. La completé yo en el informe, después de comprobarla sobre `da26c37e`; el veredicto no cambia y el test tampoco.
  causa: guardé el informe sin revisar que cada línea de la revisión de cierre trajera su evidencia · capa: test · cambio: ninguno nuevo, `test_cierre.py` «test_parser_avance_real_en_intent_archivo» ya la atrapa antes del push: falla sobre `fca29084` y pasa con la línea completa
