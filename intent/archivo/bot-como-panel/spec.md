# Spec: el bot explica cada pregunta como el panel (desde intent.md 2026-12-27)
Estado: aceptado

## Requisitos
- REQ-1 MUST: el ítem trae la explicación (`resumen:`) y el contexto, si no es una ruta.
  Origen: Resultado 1.
- REQ-2 MUST: la tarjeta del chat empieza con el nombre del proyecto. Origen: Resultado 2.
- REQ-3 MUST: ningún texto se corta a mitad de palabra; si se corta, termina en «…» y está entero en
  el ítem. Origen: Resultado 3.
- REQ-4 MUST: la opción recomendada sale marcada. Origen: Resultado 4.
- REQ-5 MUST: una respuesta escrita llega al orquestador como desde el panel, también con opciones;
  los saltos de línea pasan a espacios. Origen: Resultado 5.
- REQ-6 MUST: un texto libre no autoriza un freno ni un intent. Origen: Restricciones.
- REQ-7 MUST: si la respuesta no se entregó y la pregunta sigue abierta, el ítem vuelve a «Te
  necesita» con el motivo. Si no se sabe si llegó, lo dice y no la reenvía. Origen: Resultado 5.
- REQ-8 MUST: los ítems publicados antes del cambio se contestan, también con texto. Origen:
  Restricciones.
- REQ-9 MUST: sin explicación se publica igual, y el texto técnico de un freno no se muestra.
  Origen: Restricciones.
- REQ-10 MUST: una fila del ítem abre la pestaña que pregunta, sin escribir en ella ni
  cambiar su correo. Sin pestaña, no hay fila. Origen: Resultado 6.
- REQ-11 MUST: la pregunta llega al bot, se contesta con el botón, el ítem se cierra y el panel no
  cambia. Origen: Denis, «También revisa que siga funcionando las preguntas como está ahora»
  (`msg_e37684fc81e5`).
- REQ-12 MUST: un comentario en un ítem cerrado o ya contestado le llega a quien preguntó, con la
  ruta de cada captura, marcado como comentario. No cuenta como respuesta ni autoriza. Si no hay
  pestaña o no se sabe si llegó, el ítem lo dice. Origen: Resultado 5 (enmendado el 2026-12-27,
  `msg_aa807a32de9b`).
- REQ-13 MUST: el ítem dice qué orquestador, de qué proyecto, recibe la respuesta. Origen: Resultado
  5 y `msg_c8fdb1417c88`.

## Capacidades y escenarios
### Publicar (REQ-1, REQ-2, REQ-3, REQ-4, REQ-9, REQ-10, REQ-13)
- GIVEN una pregunta de 300 caracteres, con resumen, recomendada y pestaña abierta
- WHEN el plugin la manda al bot
- THEN la tarjeta muestra el proyecto y la pregunta entera, con la recomendada primero; el ítem
  abierto muestra el resumen, la marca, quién recibe la respuesta y la fila de la pestaña
- GIVEN un freno, o una pregunta sin resumen
- THEN se publica con sus opciones, sin JSON

### Contestar con texto (REQ-5, REQ-6, REQ-8)
- GIVEN un ítem con opciones, nuevo o anterior al cambio
- WHEN Denis escribe «mejor el lunes» en «Otra opción…»
- THEN el orquestador recibe ese texto
- GIVEN un freno abierto
- WHEN Denis escribe «dale», o marca una opción y agrega un comentario
- THEN el texto llega y el freno sigue sin autorizar

### No se pudo entregar (REQ-7, REQ-12)
- GIVEN una respuesta de más de 500 caracteres
- WHEN el plugin la rechaza
- THEN el ítem vuelve a «Te necesita», dice por qué y acepta otra
- GIVEN un ítem contestado y la pestaña abierta
- WHEN Denis comenta con una captura
- THEN el orquestador recibe el texto y la ruta una sola vez, y la respuesta anterior sigue valiendo
- GIVEN un freno rechazado
- WHEN Denis comenta «a) Autorizar»
- THEN el comentario llega y el freno sigue rechazado
- GIVEN la pestaña cerrada
- WHEN Denis comenta
- THEN el ítem dice que no llegó

### Lo de siempre (REQ-11)
- GIVEN una pregunta con opciones, nueva o vieja
- WHEN Denis toca un botón
- THEN el orquestador recibe esa opción exacta, el ítem se cierra y sale del panel

## Concerns
- La explicación se lee al abrir el ítem, no en la tarjeta.
- Un rechazo tarda hasta un minuto en verse; con el bot pausado, solo en el panel.
- El acuse de un comentario lo escribe un agente: se prueba, no se garantiza. La entrega la hace el plugin.
- Un comentario llega hasta 7 días después del cierre; con la pestaña dormida, no llega y el ítem lo dice.
- La fila abre la pestaña en vista de terminal. En «⋯», «Cambiar al chat» la
  muestra como conversación. En las dos podés escribirle.
- Si la pestaña está dormida o cerrada, la fila no la abre ni la despierta: la app avisa. Falta
  probarlo en el celular.
