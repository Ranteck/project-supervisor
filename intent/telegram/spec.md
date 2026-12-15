# Spec: preguntas de los supervisores por Telegram (desde intent.md 2026-12-15)
Estado: borrador

Diseño y revisión cruzada (Fable y Astra, effort max): `arquitectura/revision-cruzada.md`.

## Requisitos
- REQ-1 MUST: cada pregunta abierta de los proyectos con supervisor llega sola al chat de Denis
  con proyecto, orquestador, pregunta y un botón por opción. Origen: Resultado esperado,
  "le llega a Telegram […] opciones como botones".
- REQ-2 MUST: tocar un botón responde esa pregunta, y ninguna otra, con el identificador exacto
  de la opción. Origen: Resultado esperado; Restricciones.
- REQ-3 MUST: la opción recomendada por el orquestador lleva ★; el bot no agrega ni cambia
  recomendaciones. Origen: Resultado esperado, "Telegram la muestra, no la decide".
- REQ-4 MUST: lo respondido por otro canal pierde los botones en Telegram y lo dice; lo
  respondido en Telegram deja de figurar en el panel y el supervisor. Origen: Resultado esperado,
  "desaparece del panel y del supervisor, y al revés".
- REQ-5 MUST: el orquestador puede sumar a la `pregunta:` un resumen breve que "Más" muestra sin
  LLM (sin resumen, sin botón); nunca cambia opciones, recomendada ni contexto en ningún lector. Origen: Resultado esperado, "Un botón 'Más'".
- REQ-6 MUST: una pregunta sin opciones se contesta respondiendo a su mensaje con texto, que pasa
  tal cual; un texto que no responde a una pregunta abierta no se envía y el bot lo avisa. Origen:
  Cambios 2026-12-15.
- REQ-7 MUST: no se responde una pregunta cerrada o cambiada desde que se publicó, ni desde una
  copia vieja, ni dos veces. Origen: Restricciones, "siguen el
  protocolo de `supervisar`".
- REQ-8 MUST: el bot atiende solo el chat de Denis; el token no está en el repo ni en los logs; sin
  configuración válida no arranca. Origen: Restricciones.
- REQ-9 MUST: funciona sin el relay ni el bot de Orca, Remote Control ni cuota de Claude. Origen:
  Restricciones (alcance de "Orca abierto" en Concerns).
- REQ-10 SHOULD: si el bot no puede leer las preguntas, avisa en vez de callar y rechaza los
  toques con el motivo. Origen: Resultado esperado, "le llega".
- REQ-11 SHOULD: corre en la PC, arranca con la sesión y se recupera solo. Origen: Cambios
  2026-12-15.

## Capacidades y escenarios
### Recibir y responder (REQ-1, 2, 3, 4, 7)
- GIVEN una pregunta con opciones a y b (recomendada)
- WHEN el bot la lee
- THEN llega con proyecto, `orq-<slug>` y botones a y b ★
- WHEN Denis toca b
- THEN el orquestador recibe `b` y el mensaje queda sin botones
- WHEN, en cambio, Denis la responde en el panel
- THEN el mensaje pierde sus botones, dice "respondida" y un toque viejo no envía nada

### Más y texto libre (REQ-5, 6)
- GIVEN un resumen que contiene ` · opciones: x) …`
- WHEN Denis toca "Más"
- THEN ve el resumen, y opciones y ★ no cambian en Telegram, `estado` ni el panel
- GIVEN una pregunta sin opciones
- WHEN Denis responde a su mensaje "usá la rama vieja"
- THEN el orquestador recibe ese texto; un texto suelto no se envía

### Rechazos (REQ-8, 10)
- GIVEN otro chat → se ignora; GIVEN Orca inaccesible → aviso y toques rechazados

## Concerns
- **Alcance de "sin Orca abierto" (decide Denis):** las preguntas viven en el runtime de Orca, que
  hoy sirve la app de escritorio. El spec lo lee como "Orca corriendo en la PC, sin su relay ni su
  bot". Cerrar la ventana no se probó; Orca sin ventana iría en otro intent.
- Preguntas y resúmenes pasan por Telegram; quien controle esa cuenta responde por Denis
  (conviene verificación en dos pasos).
- Los agentes, mismo usuario, pueden leer el token: el plan suma una regla de permisos.
- El plan prueba primero que un `reply` sin terminal de Orca se aplica, y actualiza los lectores
  del resumen antes que la regla de los orquestadores.
