# Spec: responder desde el panel de Supervisar (desde intent.md 2026-12-11, con enmienda propuesta)
Estado: aceptado

Diseño de Fable 5.2; depende de la enmienda propuesta del intent.

## Requisitos
- REQ-1 MUST: panel y supervisor listan una pregunta solo si su run no tiene `cierre:`, no fue
  reemplazado por un alta más nueva de otro run del mismo intent y, si su remitente no tiene alta,
  su pestaña sigue existiendo. Origen: Resultado 1.
- REQ-2 MUST: cada pregunta trae todas sus opciones, una por una, y su archivo de contexto, en el
  panel y en el supervisor (hoy `estado` las corta en la primera). Origen: Resultado 2.
- REQ-3 MUST: al abrir, el panel dice cuántas esperan; con cero, un único estado vacío, y nunca
  dibuja proyectos sin pendientes. La barra muestra el mismo número y se oculta en
  cero. Origen: Resultado 6 (enmienda).
- REQ-4 MUST: cada proyecto es un grupo plegable con su contador (SHOULD: recuerda si quedó plegado); cada pregunta es una fila de una línea que se expande, una a la vez. Origen:
  Resultado 6 (enmienda).
- REQ-5 MUST: la pregunta expandida muestra texto completo, contexto y orquestador, con sus
  opciones elegibles y "Enviar", que manda `reply` al `msg_id` con la letra y el texto elegidos.
  Origen: Resultado 2.
- REQ-6 SHOULD: "Otra respuesta" acepta una línea sin caracteres de control, con tope de largo,
  y avisa que el orquestador puede repreguntar. Origen: Resultado 2.
- REQ-7 MUST: "Ya resuelta" saca la pregunta del panel y del supervisor sin que el orquestador
  reciba nada. Origen: Resultado 5 (enmienda).
- REQ-8 MUST: antes de enviar, se relee la pregunta; si ya no está abierta, no se envía y se
  avisa. Mientras envía, los controles se deshabilitan; con éxito, la pregunta desaparece
  al instante y no vuelve; con falla, se ve el error, el texto se conserva y sigue abierta.
  Origen: Resultado 3 y Restricciones.
- REQ-9 SHOULD: "Ir a la pestaña" enfoca la pestaña del orquestador; sin pestaña, queda
  deshabilitado. Origen: Resultado 4.
- REQ-10 MUST: los conflictos (con ambas respuestas) y los caídos son filas compactas dentro de su
  proyecto. Origen: Resultado 6 (enmienda).
- REQ-11 MUST: el supervisor responde como hoy, y lo respondido en un lado desaparece del otro.
  Origen: Restricciones.
- REQ-12 MUST: un evento de log por envío con `msg_id`, acción, resultado y código, sin el texto.
  Origen: Restricciones.

## Capacidades y escenarios
### Lista sin ruido (REQ-1, REQ-2, REQ-11)
- GIVEN una pregunta de un run reemplazado, otra `orq-?` sin pestaña y otra viva con
  `opciones: a) sí · b) no · contexto: intent/x/plan.md`
- WHEN el panel o el supervisor piden el estado
- THEN solo figura la viva, con sus dos opciones y su contexto

### Abrir compacto (REQ-3, REQ-4, REQ-10)
- GIVEN dos proyectos, uno sin pendientes, WHEN Denis abre el panel, THEN ve "Te esperan N" y
  solo el proyecto con pendientes, plegable, con filas de una línea
- GIVEN cero pendientes, WHEN abre el panel, THEN ve un único estado vacío y la barra no muestra
  número

### Responder (REQ-5, REQ-6, REQ-8)
- GIVEN una pregunta expandida, WHEN elige "b) no" y toca "Enviar", THEN el orquestador recibe
  `Re:` con "b) no" y la fila desaparece al instante
- GIVEN ya respondida por el supervisor, o un envío que Orca rechaza, WHEN Denis envía, THEN no
  sale nada (o falla), el panel avisa y su texto sigue ahí

### Ya resuelta (REQ-7)
- GIVEN una respondida en la pestaña sin `decisión:`, WHEN toca "Ya resuelta", THEN desaparece
  del panel y del supervisor y el orquestador no recibe nada

### Ir a la pestaña (REQ-9)
- GIVEN pestaña viva, WHEN la toca, THEN Orca la enfoca; cerrada, el botón está deshabilitado

## Concerns
- Opción elegida más "Enviar" y no un botón por opción: un clic errado no se deshace.
- Respondida en la pestaña sin `decisión:` con orquestador vivo (15 % histórico): sigue hasta
  "Ya resuelta"; prevenirlo es otro intent.
- Dos runs a propósito sobre el mismo intent: REQ-1 oculta las del viejo (`estado` ya avisa el
  duplicado).
- "Ya resuelta" despierta al supervisor un turno corto.
