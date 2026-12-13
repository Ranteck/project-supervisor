# Spec: descartar conflictos desde el panel (desde intent.md 2026-12-13)
Estado: borrador

Parte de las reglas de `bot-supervisor` (REQ-11 de su spec: vale la primera respuesta válida, dos
respuestas con el mismo rótulo no son conflicto, rótulos distintos sí). Este spec cubre lo que
queda: conflictos que siguen en el panel y respuestas dadas fuera del panel y del supervisor.
Decisiones de diseño: Fable, `fable-respuesta-spec.md`.

## Requisitos
- REQ-1 MUST: en el detalle de un conflicto, "Ya resuelta" lo saca del panel, del contador
  "Te necesitan N", de la barra y de la lista de `estado` del supervisor, con la misma
  confirmación de dos pasos que en una pregunta normal. Origen: Resultado esperado, "Desde el
  detalle de un conflicto, Denis lo descarta cuando ya está resuelto y deja de verlo en la lista y
  en el contador".
- REQ-2 MUST: descartar no le manda nada al orquestador. Origen: Restricciones, "Descartar no le
  manda nada al orquestador".
- REQ-3 MUST: en el detalle de un conflicto, Denis responde como en una pregunta normal (un toque
  en una opción o el campo de texto). La respuesta sale como `Re:` del hilo con cuerpo
  `definitiva: <respuesta>`: el orquestador la aplica por encima de las anteriores y el conflicto
  sale del panel, del contador y de `estado`, que la deja como única respuesta. El supervisor usa
  la misma forma cuando Denis le dice cuál vale. Origen: Resultado esperado, "también lo responde
  con lo que él decida, y esa respuesta le llega al orquestador como la que vale"; Cambios
  2026-12-13.
- REQ-4 MUST: el detalle de un conflicto sigue mostrando las dos respuestas y "Ir a la pestaña",
  y su aviso deja de decir que no se responde desde ahí. Origen: Problema, "Puedo ir a la pestaña
  solamente y resolver el conflicto desde ahí"; Cambios 2026-12-13.
- REQ-5 MUST: una pregunta que Denis respondió en otro chat sale del panel, del contador y de la
  lista de `estado` en el siguiente refresco: por el `Re:` del supervisor, del panel o del bot, o
  por la `decisión:` del orquestador cuando respondió en su pestaña (directo o por Remote
  Control). Si la pregunta tiene opciones, la `decisión:` empieza con el rótulo de la opción que
  el orquestador aplica, así responder lo mismo en dos chats no deja un conflicto. Origen:
  Resultado esperado, "Una pregunta que Denis ya respondió en otro chat desaparece del panel";
  Problema, caso `msg_8af722a9c189`.
- REQ-6 MUST: cuando el orquestador detecta un conflicto y vuelve a preguntar, su `pregunta:`
  lleva `reemplaza a <msg_id>`: la pregunta en conflicto sale del panel y queda una sola, que se
  responde como cualquier otra. Origen: Resultado esperado, "deja de verlo en la lista y en el
  contador"; Cambios 2026-12-13, "You should resolve it in the case in the future appear any
  conflict questions".

## Capacidades y escenarios
### Descartar un conflicto (REQ-1, REQ-2)
- GIVEN un conflicto con respuestas `a` (supervisor) y `b` (pestaña)
- WHEN Denis toca "Ya resuelta" y "Confirmar" en su detalle
- THEN el conflicto sale de la lista, del contador y de `estado`, y el orquestador no recibe nada
- GIVEN el mismo conflicto WHEN Denis toca "Ya resuelta" y después "Cancelar" THEN sigue igual

### Responder un conflicto (REQ-3, REQ-4)
- GIVEN un conflicto con opciones `a) sí · b) no` y respuestas `a` y `b`
- WHEN Denis toca `b) no` en su detalle
- THEN el orquestador recibe `definitiva: b) no`, la aplica, y el conflicto sale del panel
- GIVEN un conflicto sin opciones WHEN Denis escribe "dejalo como está" y toca Enviar
- THEN el orquestador recibe `definitiva: dejalo como está` y el conflicto sale del panel
- GIVEN un conflicto WHEN otro canal lo cierra mientras Denis está en su detalle y él responde
- THEN el panel avisa que ya no está abierta y no envía nada
- GIVEN un conflicto WHEN Denis le dice al supervisor cuál vale
- THEN el orquestador recibe `definitiva: …` y el conflicto sale del panel
- GIVEN un conflicto WHEN llega una elección desde la app del bot
- THEN no se envía (REQ-5 de bot-supervisor, sin cambios)

### Respuesta en otro chat (REQ-5, REQ-6)
- GIVEN una pregunta `a) sí · b) no` WHEN Denis responde en la pestaña y el orquestador manda
  `decisión:` con `b) dale, la segunda` THEN sale del panel en el siguiente refresco
- GIVEN la misma pregunta WHEN el supervisor responde `a) aprobado` y el orquestador manda
  `decisión:` con `a) Permission granted…` THEN cierra como respondida, sin conflicto
- GIVEN respuestas `a` del supervisor y `b) …` de la pestaña WHEN el orquestador manda
  `pregunta: … (reemplaza a <msg_id>)` THEN el conflicto sale y la nueva es una pregunta normal

## Concerns
- Depende del merge de `bot-supervisor`: las líneas de `estado`, del handler `responder` y de
  `SKILL.md` que toca su Tarea 2 (pasos 3 y 4, fila `decisión:`) se editan después (acordado con
  `orq-bot-supervisor`, `msg_d01e46fbbeb3` y `msg_3592561957f2`).
- Un orquestador con reglas viejas manda la `decisión:` sin rótulo y no usa `reemplaza a`: ese
  conflicto se descarta a mano.
- Una respuesta en la pestaña que el orquestador no informa con `decisión:` sigue en el panel
  hasta "Ya resuelta" o hasta que el supervisor la encuentra con su `orca search` (cota medida: 18
  de 164 preguntas). Leer la transcripción se descartó: Denis no responde con rótulos en las
  pestañas y en preguntas sin opciones cerraría de más.
- Si una pregunta pasa a conflicto entre que Denis la ve y la toca, su respuesta sale como
  definitiva: vale lo último que él eligió.
- Un mal toque en "Ya resuelta" saca el conflicto sin deshacer, como hoy en una pregunta normal.
- Fuera de este spec: el `answer_label` de `bot-supervisor` no reconoce `a — <texto>` (53 de 142
  `Re:`); Fable lo propone a `orq-bot-supervisor`. Si no entra antes de su merge, va acá en REQ-5.
