# Respuesta de Fable (arquitecto): spec `descartar-conflictos`

Veredicto: **aprobado con cambios**. REQ-1, REQ-2 y REQ-4 quedan como están. REQ-3 fija su
forma, REQ-5 se reescribe, la lectura de transcripciones (REQ-6) sale y entran dos reglas de
`SKILL.md` que evitan el conflicto en origen.

## Lo que verifiqué (2026-12-13, solo lectura)
- Buzón del proyecto, mensajes al run del supervisor: 164 `pregunta:`, 157 con opciones. 139 se
  respondieron solo con `Re:`, 5 solo con `decisión:` de pestaña y 2 con las dos. 18 cerraron sin
  respuesta registrada (9 `superseded`, 7 `missing_tab`, 2 `closed`).
- Transcripciones de las 30 sesiones de Claude en los worktrees de este proyecto: 170 turnos con
  `origin.kind: human`. 137 son avisos de Orca, 26 el primer prompt de la sesión y 7 de Denis
  ("dale, seguí", "Archivá y hacé un intent aparte…"). Ninguno tiene forma de rótulo.
- Caso `msg_8af722a9c189`: `Re:` del supervisor a las 15:26:10 y `decisión:` a las 15:26:12. El
  lado de la pestaña fue un permiso aprobado en el diálogo: en la transcripción figura como
  `origin.kind: auto-continuation`, no como turno humano.
- `estado` lee el buzón global (`inbox()` sin filtro; `questions(messages, mail, …)`), así que ve
  cualquier `Re:` del hilo sin copia al supervisor. `orca orchestration reply` no tiene
  `--subject`. `estado` tarda 5,6 s en este proyecto.
- La Tarea 1 de bot-supervisor ya está en su rama (`8e4ea52`): `answer_label` toma como rótulo lo
  que hay antes del primer `)`, y sin opciones da por válido cualquier texto.

## Decisiones

### 1. Equivalencia de respuestas: (a), más el rótulo en la `decisión:`. No (b).
(b) saca de la comparación justo el caso que el conflicto existe para mostrar: el supervisor dijo
`a` y en la pestaña Denis dijo otra cosa en texto libre. `estado` informaría «respondida: a»
mientras el orquestador aplicó lo otro.

El único que puede juzgar que dos textos dicen lo mismo es el orquestador, y ya lo hace al
aplicar la respuesta. Que lo deje escrito: en la fila `decisión:` de `SKILL.md`, si la pregunta
tiene opciones, el cuerpo empieza con el rótulo de la opción que aplica (`a) <respuesta
textual>`). Con el `answer_label` de `8e4ea52`, `a) Permission granted…` y el `a) …` del
supervisor caen en el mismo rótulo y la pregunta cierra como `answered`: el caso real deja de ser
conflicto sin comparar texto en `estado`. Quedan para "Ya resuelta" las 7 de 164 sin opciones y
los orquestadores con reglas viejas.

### 2. Confirmación al descartar: (a), los dos pasos de hoy.
Es el mismo bloque del detalle, sin código nuevo, y un descarte por error no tiene deshacer.

### 3. Forma de la respuesta definitiva: (a), un solo `Re:` con cuerpo `definitiva: <respuesta>`. No (b).
- (b) son dos envíos: si el segundo falla, el orquestador ya aplicó la respuesta y el conflicto
  sigue en el panel, o Denis reintenta y llega dos veces.
- `--to run:<orquestador>` no existe para una pregunta cuyo remitente no tiene alta (`run: null`
  en `estado`); `reply` va por el hilo, como toda otra respuesta.
- Un asunto propio obliga a usar `send`: `reply` no lo admite. Al orquestador le llega suelto y
  tiene que buscar a qué pregunta corresponde el `msg_id`; un `Re: pregunta: …` ya la trae.
- La condición de bot-supervisor (distinguible de un `Re:` común) la cumple el prefijo: `estado`
  lo mira antes de `answer_label`, y hoy su `answer_label` ya no le da rótulo a
  `definitiva: b) no`.

Contrato para el plan:
- Worker: `answerQuestion(…, 'reply', body, 'panel')` sobre un `msg_id` que la lectura fresca de
  `estado` trae en `conflicts` manda `orca orchestration reply --id <msg_id> --body "definitiva:
  <body>"`; `'resuelta'` también se acepta sobre un conflicto. Con `origin: 'bot'` un conflicto
  sigue devolviendo `{ closed: 'conflict' }`. Sin acción nueva en `protocol.ts`: decide el worker
  con el estado fresco, no el panel con su vista.
- `estado`: un `Re:` del hilo cuyo cuerpo empieza con `definitiva: ` cierra la pregunta como
  `answered` con `answers: [<respuesta sin el prefijo>]`, haya lo que haya antes; si hay más de
  uno, vale el último. `ya resuelta (panel)` cierra con `reason: resolved` aunque haya dos o más
  respuestas.
- `SKILL.md`, paso 4 del orquestador: un `Re:` que empieza con `definitiva:` es el fallo de
  Denis; se aplica por encima de las respuestas anteriores y, si había mandado una `pregunta:` de
  conflicto, la cierra con `decisión: <su msg_id>` y ese cuerpo.
- `SKILL.md`, paso 3 del supervisor: después de «mostrá ambas y preguntá cuál vale», manda la
  elección con `reply --id <msg_id> --body "definitiva: <elección>"`. Sin esto, un tercer `Re:`
  del supervisor no cierra el conflicto en `estado`.

### 4. Respondida en otro chat: ninguna de a–d. La señal es la `decisión:` del orquestador.
La pestaña del orquestador es el único chat sin cubrir, y ahí la señal ya existe. Leer la
transcripción (a) no la mejora:
- No cerraría nada: Denis no responde con rótulos en las pestañas (0 de 7 turnos), y en el caso
  real el lado de la pestaña ni siquiera fue un turno humano.
- Cerraría de más: en una pregunta sin opciones cualquier texto vale, así que cualquier turno de
  Denis en esa pestaña ("avisame cuando termine la prueba final") la sacaría del panel con el
  orquestador todavía esperando. Es el falso cerrado que el borrador quería evitar.
- Ata `estado` al JSONL interno de Claude Code, que no está documentado, y le suma lectura de
  archivos a un script que ya tarda 5,6 s.

(c) cierra de más con dos preguntas a la vez; (d) un hook no sabe si un prompt responde una
pregunta ni cuál; (b) lo descarta la consulta.

Con dos preguntas abiertas del mismo orquestador no hay nada que decidir: cada `decisión:`
nombra su `msg_id`, una por pregunta.

Lo que queda sin cubrir: si el orquestador no manda la `decisión:`, la pregunta sigue hasta que
Denis toca "Ya resuelta" o el supervisor la encuentra con el `orca search` del paso 3, que no
se toca. Cota superior medida: 18 de 164. Si vuelve a molestar, el paso siguiente es un
recordatorio por hook `UserPromptSubmit` del plugin, en un intent aparte, no la transcripción.

### 5. "Anything else": ningún control más en el detalle; sí una regla más en origen.
Tocar una opción ya es elegir cuál vale. Lo que falta es que un conflicto real no deje dos ítems:
con REQ-11, el orquestador que detecta el conflicto manda una `pregunta:` nueva y la vieja queda
en el panel como conflicto aunque Denis responda la nueva. Que esa `pregunta:` lleve `reemplaza a
<msg_id>` (hoy la Tarea 2 de bot-supervisor lo pide solo ante un `Re:` no válido): `estado` ya
cierra la reemplazada, y la nueva se responde desde el panel, el bot y el supervisor sin código.

## Cambios concretos al spec
- **REQ-3**, segunda oración: «La respuesta sale como `Re:` del hilo con cuerpo `definitiva:
  <respuesta>`: el orquestador la aplica por encima de las anteriores y el conflicto sale del
  panel, del contador y de `estado`, que la deja como única respuesta. El supervisor usa la misma
  forma cuando Denis le dice cuál vale.»
- **REQ-4**: agregar que el aviso del detalle cambia de texto; hoy dice «no se responde desde acá».
- **REQ-5** (reemplaza): «MUST: una pregunta que Denis respondió en otro chat sale del panel, del
  contador y de la lista de `estado` en el siguiente refresco: por el `Re:` del supervisor, del
  panel o del bot, o por la `decisión:` del orquestador cuando respondió en su pestaña (directo o
  por Remote Control). Si la pregunta tiene opciones, la `decisión:` empieza con el rótulo de la
  opción que el orquestador aplica, así responder lo mismo en dos chats no deja un conflicto.
  Origen: Resultado esperado, "Una pregunta que Denis ya respondió en otro chat desaparece del
  panel"; Problema, caso `msg_8af722a9c189`.»
- **REQ-6** (reemplaza): «MUST: cuando el orquestador detecta un conflicto y vuelve a preguntar,
  su `pregunta:` lleva `reemplaza a <msg_id>`: la pregunta en conflicto sale del panel y queda una
  sola, que se responde como cualquier otra. Origen: Resultado esperado, "deja de verlo en la
  lista y en el contador"; Cambios 2026-12-13, "You should resolve it in the case in the future
  appear any conflict questions".»
- **Escenarios**, reemplazar «Respuesta en la pestaña» por:
  - GIVEN una pregunta `a) sí · b) no` WHEN Denis responde en la pestaña y el orquestador manda
    `decisión:` con `b) dale, la segunda` THEN sale del panel en el siguiente refresco.
  - GIVEN la misma pregunta WHEN el supervisor responde `a) aprobado` y el orquestador manda
    `decisión:` con `a) Permission granted…` THEN cierra como respondida, sin conflicto.
  - GIVEN respuestas `a` del supervisor y `b) …` de la pestaña WHEN el orquestador manda
    `pregunta: … (reemplaza a <msg_id>)` THEN el conflicto sale y la nueva es una pregunta normal.
  - GIVEN un conflicto WHEN Denis le dice al supervisor cuál vale THEN el orquestador recibe
    `definitiva: …` y el conflicto sale del panel.
  - GIVEN un conflicto WHEN llega una elección desde la app del bot THEN no se envía (REQ-5 de
    bot-supervisor, sin cambios).
- **Escenarios**, en «Responder un conflicto»: sumar uno con el campo de texto en una pregunta
  sin opciones.
- **Concerns**: sacar el de dos preguntas abiertas; el de bot-supervisor pasa a «las líneas de
  `SKILL.md` que toca su Tarea 2 (pasos 3 y 4, fila `decisión:`) se editan después de su merge»;
  sumar:
  - Un orquestador con reglas viejas manda la `decisión:` sin rótulo y no usa `reemplaza a`: ese
    conflicto se descarta a mano.
  - Una respuesta en la pestaña que el orquestador no informa con `decisión:` sigue en el panel
    hasta "Ya resuelta" (cota: 18 de 164).
  - Si una pregunta pasa a conflicto entre que Denis la ve y la toca, su respuesta sale como
    definitiva: vale lo último que él eligió.

## Fuera de este spec: `answer_label` no reconoce `a — <texto>`
53 de los 142 `Re:` del buzón tienen esa forma, el del caso real incluido. Con el `answer_label`
de `8e4ea52` no dan rótulo, así que con REQ-11 ese `Re:` no cuenta y la pregunta queda abierta en
el panel aunque el orquestador la recibió. La Tarea 2 de bot-supervisor le pide al supervisor `a`
o `a) <texto>`, pero las sesiones abiertas siguen con la regla vieja. Propuesta: aceptar el
rótulo seguido de fin, `)` o un separador (`—`, `–`, `-`, `:`, `.`, `,`); `a + c` y `a en …`
siguen sin valer. Se lo paso al supervisor para que lo reparta a `orq-bot-supervisor`. Si no
entra antes de su merge, va en este spec dentro de REQ-5.
