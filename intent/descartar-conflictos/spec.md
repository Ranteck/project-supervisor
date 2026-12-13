# Spec: descartar conflictos desde el panel (desde intent.md 2026-12-13)
Estado: borrador

Parte de las reglas de `bot-supervisor` (REQ-11 de su spec: vale la primera respuesta válida, dos
respuestas con el mismo rótulo no son conflicto, rótulos distintos sí). Este spec cubre lo que
queda: conflictos que siguen en el panel y respuestas dadas fuera del panel y del supervisor.

## Requisitos
- REQ-1 MUST: en el detalle de un conflicto, "Ya resuelta" lo saca del panel, del contador
  "Te necesitan N", de la barra y de la lista de `estado` del supervisor, con la misma
  confirmación de dos pasos que en una pregunta normal. Origen: Resultado esperado, "Desde el
  detalle de un conflicto, Denis lo descarta cuando ya está resuelto y deja de verlo en la lista y
  en el contador".
- REQ-2 MUST: descartar no le manda nada al orquestador. Origen: Restricciones, "Descartar no le
  manda nada al orquestador".
- REQ-3 MUST: en el detalle de un conflicto, Denis responde como en una pregunta normal (un toque
  en una opción o el campo de texto). El orquestador recibe esa respuesta marcada como la que vale
  por encima de las anteriores, y el conflicto sale del panel y del contador. Origen: Resultado
  esperado, "también lo responde con lo que él decida, y esa respuesta le llega al orquestador
  como la que vale"; Cambios 2026-12-13.
- REQ-4 MUST: el detalle de un conflicto sigue mostrando las dos respuestas y "Ir a la pestaña".
  Origen: Problema, "Puedo ir a la pestaña solamente y resolver el conflicto desde ahí".
- REQ-5 MUST: una pregunta que Denis respondió en la pestaña del orquestador (escribiendo ahí o
  por Remote Control, que es la misma sesión) sale del panel, del contador y de la lista de
  `estado` en el siguiente refresco, aunque el orquestador no mande `decisión:`. Cuenta como
  respuesta un turno de Denis en esa sesión, posterior a la pregunta, que sea una respuesta válida
  según REQ-11 de `bot-supervisor`; los avisos que Orca escribe en la pestaña no cuentan. Origen:
  Resultado esperado, "Una pregunta que Denis ya respondió en otro chat desaparece del panel".
- REQ-6 SHOULD: si `estado` no puede leer la sesión del orquestador, la pregunta queda abierta y
  el panel avisa que no se pudo comprobar la pestaña, sin descartarla. Origen: Problema, "si la
  responde en otro chat y esa `decisión:` no llega, la pregunta sigue en el panel" (no se
  reemplaza un falso abierto por un falso cerrado).

## Capacidades y escenarios
### Descartar un conflicto (REQ-1, REQ-2)
- GIVEN un conflicto con respuestas `a` (supervisor) y `b` (pestaña)
- WHEN Denis toca "Ya resuelta" y "Confirmar" en su detalle
- THEN el conflicto sale de la lista, del contador y de `estado`, y el orquestador no recibe
  ningún mensaje
- GIVEN el mismo conflicto
- WHEN Denis toca "Ya resuelta" y después "Cancelar"
- THEN el conflicto sigue igual

### Responder un conflicto (REQ-3, REQ-4)
- GIVEN un conflicto con opciones `a) sí · b) no` y respuestas `a` y `b`
- WHEN Denis toca `b) no` en su detalle
- THEN el orquestador recibe `b) no` marcada como definitiva, la aplica aunque ya haya visto `a`,
  y el conflicto sale del panel
- GIVEN un conflicto
- WHEN otro canal lo cierra mientras Denis está en su detalle y él responde
- THEN el panel avisa que ya no está abierta y no envía nada

### Respuesta en la pestaña (REQ-5, REQ-6)
- GIVEN una pregunta abierta con opciones `a) sí · b) no`
- WHEN Denis escribe "b" en la pestaña del orquestador y el orquestador no manda `decisión:`
- THEN en el siguiente refresco la pregunta sale del panel y del contador
- GIVEN la misma pregunta
- WHEN Denis escribe "esperá, primero mirá el log" en la pestaña
- THEN la pregunta sigue abierta (no es una respuesta válida)
- GIVEN la misma pregunta
- WHEN la pestaña solo recibe un aviso de Orca ("You have 1 orchestration message")
- THEN la pregunta sigue abierta
- GIVEN una pregunta cuyo orquestador no tiene sesión legible
- WHEN el panel se refresca
- THEN la pregunta sigue abierta y el panel avisa que no se pudo comprobar la pestaña

## Concerns
- Depende de que `bot-supervisor` mergee antes sus cambios a `estado`, `SKILL.md` y al handler
  `responder` (acordado con `orq-bot-supervisor`, `msg_d01e46fbbeb3`).
- REQ-3 cambia las reglas del orquestador en `SKILL.md`: un orquestador viejo, con las reglas
  anteriores, puede tomar la respuesta definitiva como un tercer voto y preguntar de nuevo.
- REQ-5: con dos preguntas abiertas del mismo orquestador, un turno de Denis puede responder a
  una y cerrar las dos si su rótulo vale para ambas.
- Un mal toque en "Ya resuelta" saca el conflicto sin deshacer, como hoy en una pregunta normal.
