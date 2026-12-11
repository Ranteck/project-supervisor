# Spec: responder desde el panel de Supervisar (desde intent.md 2026-12-11)
Estado: borrador

## Requisitos
- REQ-1 MUST: la lista de preguntas abiertas (panel y resumen del supervisor) excluye, además de
  las de runs con `cierre:` (ya excluidas hoy), las de un run reemplazado por un alta más nueva de
  otro run para el mismo intent. Origen: Resultado 1, "reemplazados por un alta más nueva".
- REQ-2 MUST: cada pregunta del panel muestra la pregunta completa, sus opciones, el archivo de
  contexto y `orq-<slug>`, con un botón por opción y un campo de texto libre. Origen: Resultado 2.
- REQ-3 MUST: responder envía `reply` al `msg_id` con la opción elegida (letra y texto) o el texto
  escrito; desde ahí la pregunta deja de figurar abierta en el panel y en el supervisor. Origen:
  Resultado 2, "`reply` al `msg_id`".
- REQ-4 MUST: justo antes de enviar, el panel relee esa pregunta; si ya no está abierta o tiene
  otra respuesta (del supervisor o una `decisión:`), no envía y muestra ambas. Origen: Resultado 3
  y Restricciones, "nunca pisa otra".
- REQ-5 SHOULD: ese chequeo también busca una respuesta escrita en la pestaña del orquestador sin
  `decisión:`, como el supervisor con `orca search`. Origen: Resultado 3.
- REQ-6 MUST: si el envío falla, el panel muestra el error, conserva el texto y la pregunta sigue
  abierta. Origen: Resultado 2, "le llega al orquestador".
- REQ-7 SHOULD: "Ir a la pestaña" muestra en Orca la pestaña del orquestador; si ya no existe, lo
  indica y no hace nada más. Origen: Resultado 4.
- REQ-8 MUST: "Descartar" pide confirmación en el panel y después envía `reply` con "descartada
  desde el panel"; desde ahí deja de figurar. Origen: Resultado 5.
- REQ-9 MUST: el supervisor sigue mostrando y respondiendo como hoy, y sus respuestas y las del
  panel se ven mutuamente. Origen: Restricciones, "el supervisor sigue respondiendo como hoy".

## Capacidades y escenarios
### Lista sin ruido (REQ-1, REQ-9)
- GIVEN dos runs con alta para el mismo intent y una pregunta sin responder del más viejo
- WHEN el panel o el supervisor piden el estado
- THEN esa pregunta no figura y las del run más nuevo sí

### Responder (REQ-2, REQ-3)
- GIVEN una pregunta abierta con `opciones: a) sí · b) no`
- WHEN Denis toca "a) sí", o escribe "b, pero mañana" y envía
- THEN el orquestador recibe `Re:` con ese texto y la pregunta ya no figura en el panel ni en el
  supervisor

### Chequeo antes de enviar (REQ-4, REQ-5)
- GIVEN una pregunta que el supervisor respondió, o que se respondió en la pestaña sin
  `decisión:`, después de que el panel la mostró
- WHEN Denis envía otra respuesta desde el panel
- THEN no se envía nada y el panel muestra lo existente junto a lo suyo

### Falla de envío (REQ-6)
- GIVEN Orca rechaza el `reply`, WHEN Denis envía, THEN ve el error, su texto sigue en el campo y
  la pregunta sigue abierta

### Ir a la pestaña (REQ-7)
- GIVEN pestaña viva, WHEN Denis toca "Ir a la pestaña", THEN Orca la muestra
- GIVEN pestaña cerrada, WHEN la toca, THEN el panel dice "pestaña ausente"

### Descartar (REQ-8)
- GIVEN una pregunta `orq-?` vieja, WHEN Denis toca "Descartar" y confirma, THEN se envía
  "descartada desde el panel" y deja de figurar; sin confirmar, no se envía nada

## Concerns
- Las `orq-?` (remitente sin alta) no salen con REQ-1: hoy son 7 y se descartan a mano.
- Una respuesta fuera de las opciones (texto libre o "descartada") hace que un orquestador vivo
  repregunte (paso 4 de `supervisar`); es lo esperado.
- REQ-5 es heurístico: puede no ver una respuesta escrita con otras palabras.
- Si responder pide un permiso nuevo del plugin, lo aprobás vos antes de instalar.
- Logs: un evento por envío con `msg_id`, acción, resultado y código, sin el texto.
