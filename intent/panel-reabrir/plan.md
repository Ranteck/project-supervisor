# Reabrir pestañas desde el panel: plan de implementación (desde spec.md e intent.md, 2026-12-22)
Estado: aceptado

> **Para quien lo ejecute:** cada tarea va a un worker, con test primero, y el orquestador revisa el diff.

**Objetivo:** tocar un trabajo sin pestaña la reabre, después de responder se puede ir a la pestaña, y responder tarda 2 s o menos.

**Arquitectura:** el worker verifica y envía con procesos propios; para enviar abre una terminal vacía que solo hace de remitente. Sin el CLI de Orca, conserva las terminales de antes como respaldo. Reabrir vive en un módulo nuevo, `reabrir.ts`, que usa la API de Orca. El panel solo pide y muestra.

**Tecnología:** TypeScript (`orca/worker`, `orca`), Python 3 de biblioteca estándar. Sin dependencias ni permisos nuevos.

**Spec:** `intent/panel-reabrir/spec.md`

## Por qué sin terminal
Medido hoy: una terminal tarda de 1,5 a 1,9 s en arrancar. Verificar en ella y responder después da más de 2 s aun con una sola. Con el mismo programa, `PATH` y variables del worker, verificar tarda 0,4 s y una llamada a `orca` 0,03 s. El worker no encuentra `orca` en su `PATH`: está en `$ORCA_USER_DATA_PATH/linux-orca-cli-shim`. Si esa carpeta no existe (otro sistema u otra versión), sigue por terminal como hoy. No suma poder: el plugin ya corre comandos por terminal.

Corregido al ejecutar (2026-12-22): `orca orchestration reply` y `send` exigen una terminal remitente (`no_active_sender_terminal`). Verificar va sin terminal; para enviar se abre una propia, sin comando y sin esperar su shell. Medido desde el CLI: crearla, 0,18 a 0,22 s; enviar, 0,07 a 0,10 s. Falta medirlo con el panel instalado.

## Restricciones globales
- Reabrir solo con un clic. Nunca dos pestañas para la misma sesión.
- Reabrir no tiene tope de tiempo: "Si es reabrir pestañas y eso tarda, bueno, se acepta" (Denis, 2026-12-22). El tope de 2 s es solo para responder.
- Nada se envía dos veces: ante la duda, el resultado es «Puede que haya llegado».
- `estado` cambia igual en `supervisar/skills/supervisar/scripts/` y en `supervisar-orca/scripts/`.
- Los tests nunca tocan el Orca real: borran `ORCA_USER_DATA_PATH` antes de activar el worker.
- Los logs no llevan el texto de las respuestas ni de las preguntas.

## Foco de revisión
1. El proceso se corta después de enviar: se informa como incierto, no como fallo (tarea 2).
2. Una respuesta con comillas, `$` o que empieza con `-` llega igual (tarea 2).
3. La pestaña reabierta se cierra a mano y se toca otra vez: se reabre, no queda «ya abierta» (tarea 3).
4. El trabajo volvió por otra vía mientras la fila era vieja: no se abre otra (tarea 3).
5. La confirmación llega cuando ya se está en otra pregunta: el aviso lleva a la pestaña correcta (tarea 5).

## Tareas
Las tareas 1, 2 y 5 van en paralelo. Después, la 3 y la 4, también en paralelo (entrega 1, terminada). La entrega 2 es la 7 y después la 6.

### Tarea 1: orden de envío
**Archivos:** `estado` (las dos copias), `supervisar/tests/test_estado.py`.

- [ ] Test que falla: cuatro preguntas con el mismo `created_at`, `sequence` 1 a 4 e ids en orden inverso salen en el orden de `sequence`. Otro: dos respuestas en el mismo segundo, vale la de menor `sequence`.
- [ ] `order(row)` devuelve `(created_at, sequence, id)`; sin `sequence`, 0.
- [ ] `python3 supervisar/tests/test_estado.py` y `tests/supervisar-orca-copia.sh` pasan. Commit con `Fixes:` si se ubica el commit de origen.

### Tarea 2: responder sin esperar una terminal
**Archivos:** `supervisar-orca/src/fuentes.ts`, `src/worker.ts`, `test/worker.test.ts`, `README.md`.

**Produce:**
- `orcaCliDirectory(env = process.env): string | null`: la carpeta del CLI si tiene un `orca` ejecutable.
- `readProjectState(…, cliDirectory: string | null)` y `sendPanelResponse(…, cliDirectory: string | null)`: con carpeta corren un proceso; con `null`, la terminal de hoy.

- [ ] Tests que fallan, con un `orca` falso en una carpeta temporal:
  - verificar no llama a `terminal.create`; enviar crea una sola terminal, sin comando, como remitente, y el `orca` falso, que rechaza envíos sin remitente, recibe un solo `reply` con el texto exacto, también con `'`, `$HOME` y `-x`;
  - una pregunta ya respondida no genera ningún `reply` y da el mismo aviso que hoy;
  - un proceso cortado por tiempo al enviar da `{ ok: false, uncertain: true }`;
  - la salida 3 de `responder` da lo mismo, por proceso y por terminal (hoy dice «No se envió»);
  - sin la carpeta, abre las terminales de hoy.
- [ ] Implementar con `execFile`, reutilizando los programas y el decodificador de marcos actuales. Tope de 23 s por proceso, como hoy. `PATH` = carpeta del CLI + el del worker.
- [ ] El log `panel.responder` suma `duration_ms`, desde que llega el pedido, y `transport` (`process` o `terminal`), con test.
- [ ] `orca plugin test` pasa. Commit.

### Tarea 3: reabrir, en el worker
**Archivos:** crear `supervisar-orca/src/reabrir.ts` y `test/reabrir.test.ts`; cambiar `src/protocol.ts`, `src/fuentes.ts`, `src/worker.ts`, `estado` (las dos copias) y `test_estado.py`.

**Produce:**
- `Fallen` suma `effort: 'medium' | 'high'` (el que `estado` ya calcula para su comando) y `blocked: 'sin_sesion' | 'sin_perfil' | 'sin_conversacion' | null`.
- Pedido `reabrir`: entrada `{ project: string; run: string }`, salida `{ opened: boolean; focused: boolean }`.

- [ ] Tests que fallan:
  - abre una terminal en el workspace de la carpeta con `<perfil> --resume <sesión> --effort <effort> --autocompact 500k -- <mensaje>`, título `orq-<slug>`, y la enfoca;
  - dos pedidos a la vez crean una sola terminal y reciben el mismo resultado;
  - si `agents.list` muestra esa sesión en algún workspace del proyecto, la enfoca sin crear;
  - si la pestaña recordada ya no existe, crea otra;
  - si al releer el trabajo ya no está caído, no crea nada y lo dice;
  - sin la carpeta, abre en la principal y el mensaje lo avisa;
  - sin sesión, sin perfil o sin `~/.claude[-personal]/projects/*/<sesión>.jsonl`, `blocked` dice cuál y el pedido se rechaza;
  - una entrada con campos de más o ids inválidos se rechaza.
- [ ] Orden: buscar la pestaña viva; releer con `inflight ?? read()`; crear; enfocar. La pestaña nueva no va en `own`: el vigía la tiene que seguir.
- [ ] Mensaje: «El usuario reabrió tu pestaña desde el panel. Corré `orca orchestration run-use --id <run>`, cargá `supervisar`, leé los mensajes sin leer, mandá el alta de nuevo y seguí con lo pendiente.» Sin carpeta, suma: «Tu carpeta <ruta> ya no está disponible: estás en la principal del proyecto.»
- [ ] Log `panel.reopen` con `run`, `outcome`, `opened`, `focused`, `fallback_directory` y, si falla, `operation` y `code`.
- [ ] `orca plugin test` y `test_estado.py` pasan. Commit.

### Tarea 4: reabrir, en el panel
**Archivos:** `supervisar-orca/src/panel.tsx`, `src/panel.check.ts`, `test/panel.test.tsx`, `README.md`.
**Usa:** el pedido `reabrir` y `Fallen.blocked` de la tarea 3.

- [ ] Tests que fallan:
  - tocar la fila manda `{ project, run }` una sola vez aunque se toque dos veces, y mientras tanto dice «Abriendo…»;
  - una fila con `blocked` no se puede tocar y dice el motivo;
  - un error se ve en esa fila, y tocarla otra vez reintenta.
- [ ] Cada trabajo es un `ListItem`. Textos:
  - «Tocá para reabrirla: retoma el trabajo sola y gasta cuota. Si lo pausaste, no hagas nada: sale de la lista a los 7 días.»
  - «No se puede reabrir desde acá: no quedó guardada su sesión.» / «… no se sabe con qué perfil corría.» / «… su conversación ya no está en el disco.», y en los tres: «Pedile al supervisor que lo retome.»
- [ ] Escenarios de `panel.check.ts`: trabajo que se puede reabrir y trabajo bloqueado. `orca plugin test` y `check` pasan. Commit.

### Tarea 5: ir a la pestaña al responder
**Archivos:** `supervisar-orca/src/panel.tsx`, `test/panel.test.tsx`, `README.md`.

- [ ] Tests que fallan:
  - con un envío en curso, «Ir a la pestaña» está activo, tocarlo pide `ir-a-pestana` y no manda otro `responder`; opciones, Enviar y «Ya resuelta» siguen apagados;
  - al tocar una opción con otra en cola, tras confirmarse aparece «Enviado a …» en la caja de abajo, y su botón pide la pestaña de la primera;
  - si la pregunta no tiene pestaña, el aviso va sin botón; si el envío falla, no hay aviso de éxito.
- [ ] `NoticeState` suma `terminal?: string` y `below?: boolean`. El detalle muestra arriba los avisos comunes y abajo los `below`; la lista, los dos.
- [ ] Cambiar los tests que exigían no avisar tras el avance automático: Denis lo cambió en `msg_5770361bd89a`. Decirlo en el commit.
- [ ] `orca plugin test` y `check` pasan. Commit.

### Tarea 7: pestañas dormidas (defecto 4)
Aprobada por Denis el 2026-12-22 (`msg_ec5d4d32f0d6`, a). Va antes que la 6, porque comparten archivos.
**Archivos:** `supervisar-orca/src/reabrir.ts`, `src/panel.tsx`, `README.md`, `test/reabrir.test.ts`, `test/panel.test.tsx`.

- [ ] **Prueba previa en Orca real, antes de escribir código:** con un workspace y un plugin descartables, y Denis cerrando y abriendo Orca una vez, ver si `terminal.read` del plugin despierta la pestaña (desde el CLI anduvo, en unos 2 s) y desde qué momento acepta un mensaje. Si no la despierta, frenar y traerle otro diseño a Denis.
- [ ] Tests que fallan. Sin sesión viva, se buscan en el workspace de la carpeta (o en la principal, si la carpeta no existe) las pestañas con título `orq-<slug>`, sin las que `agents.list` muestra con otra sesión:
  - ninguna: crea una, como hoy;
  - una: `terminal.read` la despierta, `agents.list` se consulta cada segundo hasta 30 s, y al aparecer **esa** sesión se usa el `terminalId` nuevo, se manda una sola vez el mensaje de retomar y se enfoca;
  - una que despierta con otra sesión: no se le escribe ni se la enfoca, y se crea la correcta;
  - una que no vuelve: no crea nada, y la fila pide cerrarla en Orca y tocar de nuevo;
  - varias: no despierta ninguna y la fila lo dice;
  - vuelve, pero falla el mensaje: la enfoca y la fila pide escribirle a mano; otro toque no repite el mensaje;
  - lista truncada: no crea nada;
  - dos toques seguidos: un solo despertar, un solo mensaje y una sola sesión.
- [ ] El panel pide `reabrir` con `timeoutMs: 90_000`. `panel.reopen` suma `woke` y `notified`.
- [ ] `orca plugin test` y `check` pasan. Commit.

### Tarea 6: «Suspendido»
Aprobada para esta entrega (`msg_57282b159553`, a). Las pausas ya están en `main`.
**Archivos:** `estado` (las dos copias), `fuentes.ts`, `protocol.ts`, `worker.ts`, `reabrir.ts`, `panel.tsx`, `panel.check.ts`, `README.md` y sus tests.

- [ ] Tests que fallan: un trabajo pausado y sin pestaña sale en `suspendidos` (misma forma que `caidos`) y no en `caidos`, también pasados los 7 días; sus preguntas siguen en la lista común; un `estado` anterior, sin ese campo, da una lista vacía; el vigía no lo da por caído; el panel lo muestra en «Suspendido · N» y se puede tocar, con los mismos bloqueos.
- [ ] La fila dice que reabrirlo no le quita la pausa y que la saca el supervisor. Se borra «Si lo pausaste, no hagas nada…» del panel y del README.
- [ ] Implementar y commitear.

### Tarea 8: el vigía vuelve a leer su bandeja (fix aparte, antes de la entrega 3)
Aprobada por Denis el 2026-12-22 (`msg_db1f87806011`, a, sobre `msg_4b07b794e396`).
**Archivos:** `supervisar-orca/src/fuentes.ts`, `src/worker.ts`, `test/worker.test.ts`, `test/vigia-worker.test.ts`.

La lectura de la bandeja falla con `invalid_frame` porque `terminal.read` entrega solo los últimos 32.768 caracteres y ya ocupa 45.730.

- [ ] Tests que fallan primero:
  - una terminal que recorta a los últimos 32.768 caracteres, con una bandeja de unos 33.700 bytes de datos: con el CLI de Orca, la bandeja se lee completa y no hay fallas;
  - una bandeja de más de 45.000 bytes de datos se lee completa como proceso;
  - por terminal, más de 24.000 bytes de datos da `output_too_large` y no `invalid_frame`;
  - por terminal, varios proyectos que juntos pasan el recorte: los que se pierden salen con error, nunca con datos a medias;
  - el tiempo máximo del proceso es de 23 s para la bandeja y 23 s por proyecto para el estado.
- [ ] `snapshot` recibe `cliDirectory` y lo usa en `readProjects` y `readMail`, con `runProcess`. Sin CLI, sigue la terminal.
- [ ] El tope de `frame` pasa a ser de 500.000 bytes por proceso y 24.000 por terminal. La salida del proceso admite el lote completo.
- [ ] Implementar y commitear.

### Tarea 9: una respuesta con texto libre deja de figurar abierta (fix aparte, antes de la entrega 3)
Aprobada por Denis el 2026-12-22 (`msg_fd1ba35505e6`, a, sobre `msg_58b222b7c43e`). Va después de la 8: comparten `fuentes.ts` y `worker.ts`.
**Archivos:** `estado` en `supervisar-orca/scripts/` y en `supervisar/skills/supervisar/scripts/` (dos copias iguales), `supervisar-orca/src/fuentes.ts`, `src/worker.ts`, `src/bot-worker.ts`, `src/protocol.ts`, `supervisar/tests/test_estado.py`, `supervisar-orca/test/worker.test.ts`, `test/bot.test.ts`.

Una respuesta que no coincide con ninguna opción no queda en `estado`: la pregunta sigue abierta sin decir que ya se contestó. El panel la oculta con una lista en memoria (`answered`) y, al reiniciarse, la vuelve a mostrar.

- [ ] Tests que fallan primero:
  - `estado`: una pregunta con opciones y una respuesta de texto libre sigue en `questions` con `free_text`, el último texto recibido;
  - `estado`, en texto: sale en una sección aparte, «Contestadas con otro texto, a la espera del orquestador», sin número; las abiertas conservan números seguidos;
  - una opción válida posterior la cierra como hoy, y `definitiva:` también;
  - panel y bot: con el worker recién iniciado, una pregunta con `free_text` no se muestra ni se vuelve a mandar;
  - una respuesta de texto libre sigue sin autorizar firma, freno, cierre ni tanda.
- [ ] La fila sigue en `questions`: no cambian `closed_questions`, `conflicts` ni el estado de las tandas. `free_text` sale solo de una respuesta `Re:` a una pregunta con opciones, no de `decisión:` ni de `definitiva:`.
- [ ] El panel, el bot y los pendientes del vigía ocultan la fila por `free_text`. `answered` se conserva para el rato entre el envío y la siguiente lectura. Un `estado` anterior, sin el campo, se comporta como hoy.
- [ ] Implementar y commitear.

## Construido distinto de lo planeado
Ningún cambio toca un requisito. Salen de las revisiones y los audits; el detalle está en `avance.md`.
- **Reabrir, worker (tarea 3):** la sesión viva se busca en todos los workspaces locales, no solo en los del proyecto, y otra vez justo antes de crear. Las aperturas van de a una. La pestaña recordada vale 60 s si Orca no ve un agente adentro, y se olvida si tiene otra sesión. Tras una apertura sin confirmar, no se abre otra durante 60 s.
- **`effort`:** si el `estado` instalado es anterior y no lo manda, se usa `high`.
- **Reabrir, panel (tarea 4):** si la pestaña se abrió pero no se pudo ir a ella, la fila lo dice, y tocarla de nuevo va a esa pestaña. Si Orca no confirma a tiempo, pide fijarse antes de tocar otra vez.
- **Pestañas dormidas (tarea 7):** primero se enfoca la pestaña y después se manda el mensaje. `terminal.sendText` solo escribe en el workspace activo, así que se espera a que `workspace.readContext` muestre esa terminal y se manda una sola vez. Si no llega a estar activo, la fila pide escribirle a mano.
- **Responder, panel (tarea 5):** el aviso recorta la respuesta a 90 caracteres y su botón dice «Ir a la pestaña contestada»: con el nombre del orquestador no entraba a 320 px, y el mismo texto que el botón del encabezado los confundía. `NoticeState` suma también `entryId` y `tabError`.

## Tests por requisito
| Requisito | Tests |
| --- | --- |
| REQ-1, REQ-2, REQ-3 | tareas 3 y 4 |
| REQ-4 | tarea 3, sin la carpeta |
| REQ-5 | tareas 3 y 4, `blocked` |
| REQ-1, REQ-2, REQ-3 con la pestaña dormida | tarea 7 |
| REQ-6 | tarea 6 |
| REQ-7, REQ-8 | tarea 5 |
| REQ-9 | tarea 2, `duration_ms`; mediana con el panel instalado |
| REQ-10 | tarea 2, pregunta ya respondida |
| REQ-11 | tarea 1 |

## Riesgos
- Orca no dice qué sesión tiene una pestaña dormida: se puede despertar una sesión vieja con el mismo título. Denis lo aceptó (`msg_ec5d4d32f0d6`).
- La carpeta del CLI es interna de Orca: si cambia, se vuelve a la terminal y al tiempo de hoy. Se ve en `transport`.
- `segundo-plano` también cambia `estado` y el catálogo: quien mergee segundo integra `main` y vuelve a fijar el release.
- No está comprobado que Orca deje abiertas las pestañas que creó el plugin al reiniciarlo o actualizarlo. Se prueba con `menu-canales`, que está sin uso: si se cierra, su conversación sigue en el disco.

## Entrega y vuelta atrás
Antes de la prueba final: suites completas; un agente nuevo intenta romper el cambio; `/code-review medium main...feat/panel-reabrir`; `/pr-review-toolkit:review-pr tests errors comments types`; la línea de «Entrega» del `CLAUDE.md` dice «sobre el último commit que se instala»; `main` integrado; `unslop-anything`, `unslop` e `impeccable` sobre ese último commit, incluido `b6b8fef`; release fijado en `supervisar/orca-catalog.json`.
Después del merge: en `~/Proyectos/project-supervisor`, `orca plugin update local.supervisar-orca` y `orca plugin restart local.supervisar-orca`.
Comprobación: `contentHash` instalado igual al del catálogo; Denis reabre `menu-canales` y se abre una sola pestaña con su conversación; esa pestaña sigue abierta después de otro `restart` y otro `update`; mediana de `duration_ms` de cinco respuestas, 2000 o menos; capturas de la lista a 320 px. Entrega 2: tocar un trabajo con la pestaña dormida y contar un solo proceso de esa sesión; el caso real, en el próximo reinicio de la PC.
Señal para volver atrás: una respuesta perdida o duplicada, un mensaje de retomar repetido, una sesión abierta dos veces o equivocada, o una pestaña de trabajo cerrada por el plugin.
Cómo deshacer: `git diff --binary <previo> <nuevo> | git apply -R --index`, `git commit -m "revert: panel-reabrir"`, push, `update`, `restart` y comprobar el hash previo.

## Prueba
`orca plugin test` y `orca plugin check` en `supervisar-orca/`; los módulos de `supervisar/tests`; `tests/plugin.sh`, `tests/readme.sh`, `tests/supervisar-orca-copia.sh` y `tests/espejos.sh` (tope de 25 minutos). Todo en exit 0.

# Entrega 3: pestañas dormidas, preguntas reemplazadas y avisos del vigía
Estado: aceptado · Denis, 2026-12-23, por el panel (`msg_147ed8d917f3`, sobre `msg_5c74de513f19`): "a) Aprobar el plan"

**Restricciones:** las globales de arriba. Tests primero en cada tarea. Sin permisos ni dependencias
nuevas. `estado` cambia igual en sus dos copias.

## Orden de trabajo
La 10 y la 11 van en paralelo. Después, de a una, porque comparten archivos: 13, 12, 14, 15 y 16. Si la 10 frena
la 12, siguen la 14 y la 15.

### Tarea 10: comprobar en vivo (sin código de producto)
Con un plugin y un workspace descartables, sobre una pestaña de Claude dormida de verdad:
- [ ] cómo despertarla sin entregarle texto ni un Enter, que podría aceptar un diálogo. En este orden:
  `orca terminal send` sin texto desde un proceso del worker; `terminal.sendText` sin texto; `terminal.focus`;
- [ ] que después `agents.list` muestre su sesión, con un solo proceso, y qué muestra mientras duerme;
- [ ] que el mensaje, enviado recién entonces, llegue una vez;
- [ ] si un correo de `orchestration` la despierta: define si los avisos llegan a un supervisor dormido;
- [ ] con qué modelo y modo de permisos vuelve;
- [ ] qué da `terminal list` para una pestaña de Claude cuyo proceso se mató: no puede parecer dormida.

Frenar y volver a Denis si vuelve con menos restricciones, si no hay forma de comprobar la conversación antes
de escribirle, o si solo despierta al ir a ella: el intent dice que el panel no va a una sesión distinta.

### Tarea 11: `estado` informa las dormidas y los reemplazos (REQ-12, REQ-16, REQ-17)
**Archivos:** las dos copias de `estado`, `supervisar/tests/test_estado.py`.
- [ ] Una pestaña con `ptyId` presente y nulo, `connected: true` y `verdict: exited`, que sea la del último
  alta de un intent abierto y siga en su carpeta, sale en una lista nueva, `dormidas`, con los campos de
  `caidos` y el handle de esa pestaña. También si está pausado: en ese caso no sale en `suspendidos`.
- [ ] Una viva, una caída, una sin el campo `ptyId`, un `cierre:` y un intent archivado siguen como hoy. Sus
  preguntas siguen en la lista común.
- [ ] Cada pregunta abierta trae `replaces`: los ids que reemplaza, también a través de otras (A → B → C: C
  trae A y B). Sale de la misma regla que hoy cierra las reemplazadas.
- [ ] No cambia `is_live_terminal`; `test_guardia.py` pasa sin tocarlo.

### Tarea 12: el panel las muestra y las despierta (REQ-12 a REQ-15)
**Archivos:** `src/protocol.ts`, `src/fuentes.ts`, `src/worker.ts`, `src/reabrir.ts`, `src/panel.tsx`,
`src/panel.check.ts`, `README.md`, `test/reabrir.test.ts`, `test/worker.test.ts`, `test/panel.test.tsx`.
- [ ] Grupo «Dormida · N», plegado, fuera del contador. Un `estado` anterior, sin `dormidas`, da lista vacía.
- [ ] `reabrir` acepta una dormida: despierta la pestaña de ese handle, sin buscarla por título, como diga la
  tarea 10; espera hasta 30 s a que `agents.list` muestre esa sesión en esa pestaña, y recién ahí usa
  `resume`, que ya enfoca, vuelve a comprobar y manda el mensaje una vez. No crea pestañas.
- [ ] Tests: dos toques, un mensaje; dos pestañas con el mismo título, solo la de la fila; no vuelve, cero
  mensajes, y otro toque después tampoco duplica; vuelve otra sesión, cero mensajes y sin ir a ella; ya había
  vuelto sola, solo enfoca; segundo plano y control ilegible; envío no aceptado o incierto, no se repite.

### Tarea 13: ir a la pregunta que reemplaza (REQ-17, REQ-18)
**Archivos:** `src/protocol.ts`, `src/fuentes.ts`, `src/panel.tsx`, `src/panel.check.ts`, `README.md`,
`test/worker.test.ts`, `test/panel.test.tsx`.
- [ ] La nueva es la pregunta abierta del mismo proyecto cuyo `replaces` incluye a la vieja. Un `estado`
  anterior, sin ese campo, deja el aviso sin botón. `ClosedNotice` suma a qué pregunta ir.
- [ ] Tests: con borrador y sin él; rechazo del envío; la nueva con borrador propio; A → B → C sin haber leído
  B, el botón va a C; la nueva ya cerrada, aviso sin botón; otro proyecto, sin botón; en ningún caso sale un
  `responder`.

### Tarea 14: avisar que el vigía no lee (REQ-19, REQ-22, REQ-23)
**Archivos:** `src/fuentes.ts`, `src/worker.ts`, `src/vigia-worker.ts`, `README.md`, `test/worker.test.ts`,
`test/vigia-worker.test.ts`.
- [ ] `snapshot` devuelve por proyecto y por lectura (`estado`, bandeja) si salió bien, falló y con qué código, o
  no se intentó. Solo un éxito de esa lectura reinicia su cuenta; «no se intentó» no la mueve.
- [ ] A la tercera falla envía `vigía: no puedo leer` con la operación y el código, aunque no se haya podido leer
  ningún proyecto: usa el run, la pestaña y el workspace del supervisor de la última lectura buena.
- [ ] El aviso entregado o incierto se guarda en `storage` y se borra con el éxito de esa lectura. Un rechazo
  confirmado se reintenta.
- [ ] Mientras haya una falla sin avisar, relee cada 60 s, también si la lectura entera terminó en excepción.
- [ ] Tests: dos fallas y una buena, nada; tres, un aviso; cuatro, el mismo; se recupera y vuelve a fallar, otro;
  reinicio, ninguno más; falla la bandeja, después `estado` y después otra vez la bandeja, la cuenta sigue;
  fallan todos los `estado`; dos proyectos con códigos distintos; supervisor ocupado o ausente, le llega
  después; solo registrar, no envía.

### Tarea 15: texto libre sin atender (REQ-20 a REQ-23)
**Archivos:** `src/fuentes.ts`, `src/vigia.ts`, `src/vigia-worker.ts`, `README.md`, `test/vigia.test.ts`,
`test/vigia-worker.test.ts`.
- [ ] Condición nueva, `h`: pregunta abierta con `free_text`, todas sus respuestas en la bandeja (mismo hilo) ya
  leídas y el orquestador quieto. Vence al umbral desde lo último entre la respuesta más nueva y el comienzo de
  su quietud; esa respuesta identifica el episodio. Con una sin leer siguen `a` y `g`.
- [ ] La bandeja trae también las respuestas a los runs con `free_text` abierto cuya pestaña no figura. Sin
  ninguna respuesta a la vista, `h` no da por leída la pregunta.
- [ ] Si `g` o `a` ya despertaron ese run en la misma lectura, `h` espera a la siguiente. Ese despertar no
  reemplaza al de `h`: uno avisa que hay algo sin leer y el otro, que lo leyó y no lo atendió.
- [ ] Orquestador dormido, con la lectura completa: se lo despierta por correo si la tarea 10 mostró que
  funciona y vuelve con los mismos permisos; si no, directo al supervisor. Sin pestaña, directo al supervisor.
- [ ] El episodio va en `storage`, pero no copia el cierre de `g`: el segundo plazo es el umbral configurado, no
  dos minutos; antes de avisar comprueba que siga sin atender; y sin supervisor queda pendiente, no cerrado.
- [ ] Tests: atendida antes, nada; despierta una vez; sigue igual, un aviso; atendida entre medio, ninguno;
  dormido; sin pestaña en la lista; dos respuestas, la última sin leer, nada; pasa de no leída a leída tras un
  aviso de `a` o `g`; `g` y `h` a la vez, un solo despertar; otro texto libre, otro episodio; proyecto ilegible,
  no se cierra; supervisor ausente u ocupado, le llega después; reinicio.

### Tarea 16: tras reiniciar Orca, el panel no da por cerrado lo que sigue vivo
Aprobada por Denis el 2026-12-23 por el panel (`msg_ae39db3b9e78`, a, sobre `msg_8ce9a2d17bc4`).
**Pedido:** «si es un bug hay que fixear» (Denis, 2026-12-23, vía supervisor, `msg_76714ba2b82b`).

**Causa**
- El plugin arranca con Orca y lee una vez. El 2026-12-23 esa lectura terminó a las 11:07:37,7 y Orca volvió a
  enganchar las pestañas entre las 11:07:41 y las 11:07:42 (`daemon.log`, `session-attached`). `estado` no
  encontró vivos a los orquestadores: dio 6 caídos y sacó sus preguntas de la lista.
- La lectura salió como `success`: nada la marcó incompleta, y no quedó otra programada.
- Se corrigió sola a las 11:09:47 (0 caídos), 2 min 10 s después: hay un mínimo de un minuto entre lecturas y,
  pasado ese minuto, hace falta un cambio de estado de un agente. Cada cambio reinicia la espera de 5 s, así que
  muchos agentes activos pueden demorarla más (inferido del código, sin medir).
- **Al tocar una fila:** `reabrir` vuelve a leer `estado` y busca la sesión antes de crear una pestaña. A las
  11:08 `estado` ya daba vivos a tres, así que a esa hora solo habría ido a la pestaña. En los primeros segundos
  sí podía duplicar la sesión.

**Cambio**
**Archivos:** `src/worker.ts`, `src/panel.tsx`, `README.md`, `test/worker.test.ts`, `test/panel.test.tsx`.
- [ ] Una lectura empezada en los primeros 30 s del plugin que da trabajos caídos es provisoria: sale como
  incompleta (`incomplete`), sin esas filas. Con eso ya no se puede reabrir ni aparece «Nadie te necesita», y el
  vigía y el bot no avisan ni cierran nada por ella. El panel dice que está comprobando las pestañas.
- [ ] Relee a los 15 s, sin esperar el minuto y sin que un cambio de estado la postergue, hasta una lectura sin
  caídos o empezada después de los 30 s: esa vale.
- [ ] Un trabajo cerrado de verdad aparece igual, a lo sumo unos 45 s después de arrancar.
- [ ] Tests, primero en rojo: la secuencia real (6 caídos y después 0); una caída real tras el arranque; pasados
  los 30 s, una caída sale enseguida, como hoy; tocar una fila durante la espera no crea nada; el vigía no avisa
  `orquestador caído`; cambios de estado seguidos no postergan la relectura.

**Límite:** 30 s es un margen elegido sobre una sola medición (unos 5 s). Si Orca tarda más, vuelve a pasar.
**Descartado:** reconocerlas por los campos de la pestaña. No sé qué daba Orca en ese momento, y habría que
reiniciarlo para medirlo.

## Tests por requisito
| Requisito | Tarea |
| --- | --- |
| REQ-12 | 11 y 12 |
| REQ-13, REQ-14, REQ-15 | 12 |
| REQ-16 | 11, con `test_guardia.py` sin cambios |
| REQ-17 | 11 y 13 |
| REQ-18 | 13 |
| REQ-19 | 14 |
| REQ-20, REQ-21 | 15 |
| REQ-22, REQ-23 | 14 y 15 |

## Riesgos
- Confundir dormida con muerta: por eso se exigen los tres campos juntos. El 2026-12-23, de 44 pestañas, los
  cumplían siete, todas de agentes; las 28 cerradas tenían `connected: false`.
- Que el vigía despierte de más: una vez por respuesta y solo si el orquestador está quieto.
- Las tareas 14 y 15 cambian `vigia-worker.ts`, que ya avisa hoy: sus tests actuales pasan sin editarse.

## Entrega y vuelta atrás
La de arriba: revisiones, tres audits, release, prueba final, `freno`, `update` y `restart`.
Comprobación: dormir un trabajo de prueba y tocarlo con el panel instalado: una pestaña, un proceso y un
mensaje. Reemplazar una pregunta de prueba con texto escrito. Tres `panel.refresh` seguidos sin fallas.
Señal para volver atrás: la de arriba, más un aviso del vigía repetido o un borrador perdido.
