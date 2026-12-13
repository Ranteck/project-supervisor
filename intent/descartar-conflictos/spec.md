# Spec: descartar conflictos desde el panel (desde intent.md 2026-12-13)
Estado: borrador

Parte de REQ-11 de `bot-supervisor` (vale la primera respuesta válida; conflicto = rótulos
distintos). Diseño: Fable, `fable-respuesta-spec.md`.

## Requisitos
- REQ-1 MUST: en el detalle de un conflicto, "Ya resuelta", con la confirmación de dos pasos de
  hoy, lo saca del panel, de "Te necesitan N", de la barra y de `estado`. Origen: Resultado
  esperado, "Denis lo descarta cuando ya está resuelto y deja de verlo en la lista y en el contador".
- REQ-2 MUST: descartar no le manda nada al orquestador. Origen: Restricciones, misma frase.
- REQ-3 MUST: en el detalle de un conflicto, Denis responde como en una pregunta normal (toque en
  una opción o texto). Sale como `Re:` del hilo con cuerpo `definitiva: <respuesta>`; el
  orquestador la aplica por encima de las anteriores y `estado` la deja como única respuesta, así
  el conflicto sale del panel y del contador. El supervisor usa la misma forma cuando Denis le dice
  cuál vale. Origen: Resultado esperado, "esa respuesta le llega al orquestador como la que vale".
- REQ-4 MUST: el detalle sigue mostrando las dos respuestas e "Ir a la pestaña", y su aviso deja de
  decir que no se responde desde ahí. Origen: Problema, "Puedo ir a la pestaña solamente".
- REQ-5 MUST: una pregunta respondida en otro chat sale del panel, del contador y de `estado` en
  el siguiente refresco: por el `Re:` del supervisor, del panel o del bot, o por la `decisión:`
  del orquestador si Denis respondió en su pestaña (directo o por Remote Control). Con opciones,
  la `decisión:` empieza con el rótulo que el orquestador aplica, así la misma respuesta en dos
  chats no es conflicto. Origen: Resultado esperado, "Una pregunta que Denis ya respondió en otro
  chat desaparece del panel"; caso `msg_8af722a9c189`.
- REQ-6 MUST: cuando el orquestador detecta un conflicto y vuelve a preguntar, su `pregunta:`
  lleva `reemplaza a <msg_id>`, así queda una sola pregunta normal. Origen: Cambios 2026-12-13,
  "You should resolve it in the case in the future appear any conflict questions".

## Capacidades y escenarios
### Descartar (REQ-1, REQ-2)
- GIVEN un conflicto `a` / `b` WHEN Denis toca "Ya resuelta" y "Confirmar" THEN sale de la lista,
  del contador y de `estado`, y el orquestador no recibe nada
- GIVEN el mismo WHEN toca "Ya resuelta" y "Cancelar" THEN sigue igual

### Responder un conflicto (REQ-3, REQ-4)
- GIVEN un conflicto `a) sí · b) no` con `a` y `b` WHEN Denis toca `b) no` THEN el orquestador
  recibe `definitiva: b) no` y el conflicto sale del panel
- GIVEN un conflicto sin opciones WHEN Denis escribe "dejalo así" y envía THEN llega
  `definitiva: dejalo así` y sale del panel
- GIVEN un conflicto que otro canal cierra mientras Denis lo mira WHEN responde THEN el panel
  avisa que ya no está abierta y no envía nada
- GIVEN un conflicto WHEN Denis le dice al supervisor cuál vale THEN llega `definitiva: …` y sale
- GIVEN un conflicto WHEN llega una elección desde la app del bot THEN no se envía (REQ-5 de
  bot-supervisor)

### Respuesta en otro chat (REQ-5, REQ-6)
- GIVEN `a) sí · b) no` WHEN Denis responde en la pestaña y llega `decisión:` `b) dale` THEN sale
  del panel en el siguiente refresco
- GIVEN la misma WHEN el supervisor responde `a) aprobado` y llega `decisión:`
  `a) Permission granted…` THEN cierra como respondida, sin conflicto
- GIVEN respuestas `a` y `b) …` WHEN llega `pregunta: … (reemplaza a <msg_id>)` THEN el conflicto
  sale y la nueva es una pregunta normal

## Concerns
- Depende del merge de `bot-supervisor`: `estado`, el handler `responder` y los pasos 3 y 4 y la
  fila `decisión:` de `SKILL.md` se editan después (acordado, `msg_3592561957f2`).
- Un orquestador con reglas viejas manda `decisión:` sin rótulo y no usa `reemplaza a`: ese
  conflicto se descarta a mano.
- Una respuesta en la pestaña sin `decisión:` sigue en el panel hasta "Ya resuelta" o el
  `orca search` del supervisor (18 de 164 preguntas). Leer la transcripción se descartó: Denis no
  responde con rótulos en las pestañas y, sin opciones, cerraría de más.
- Si la pregunta pasa a conflicto entre que Denis la ve y la toca, su respuesta sale como
  definitiva.
- Un mal toque en "Ya resuelta" no se deshace, como hoy.
- Fuera de este spec: `answer_label` de `bot-supervisor` no reconoce `a — <texto>` (53 de 142
  `Re:`); Fable lo propone a `orq-bot-supervisor`. Si no entra antes de su merge, va en REQ-5.
