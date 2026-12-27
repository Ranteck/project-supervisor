# Spec: el bot explica cada pregunta como el panel (desde intent.md 2026-12-27)
Estado: borrador

## Requisitos
- REQ-1 MUST: el ítem trae la explicación (`resumen:`) y, si es texto y no una ruta, el contexto.
  Origen: Resultado 1.
- REQ-2 MUST: la tarjeta del chat empieza con el nombre del proyecto. Origen: Resultado 2.
- REQ-3 MUST: ningún texto se corta a mitad de palabra; si hay que cortar, termina en «…» y el texto
  entero está en el ítem. Origen: Resultado 3.
- REQ-4 MUST: la opción recomendada sale marcada. Origen: Resultado 4.
- REQ-5 MUST: una respuesta escrita llega al orquestador igual que desde el panel, también en una
  pregunta con opciones; los saltos de línea pasan a espacios. Origen: Resultado 5.
- REQ-6 MUST: un texto libre no autoriza un freno ni un intent. Origen: Restricciones.
- REQ-7 MUST: si la respuesta no se pudo entregar y la pregunta sigue abierta, el ítem vuelve a «Te
  necesita» con el motivo y se puede contestar de nuevo. Si no se sabe si llegó, lo dice y no se
  reenvía sola. Origen: Resultado 5.
- REQ-8 MUST: los ítems publicados antes del cambio se contestan, también con texto. Origen:
  Restricciones.
- REQ-9 MUST: una pregunta sin explicación se publica igual, y el texto técnico de un freno no se
  muestra. Origen: Restricciones.
- REQ-10 MUST (pendiente de la prueba en el celular): el ítem tiene una fila que abre la pestaña que
  pregunta, sin escribir en ella ni cambiar su correo. Sin pestaña, se publica sin la fila.
  Origen: Resultado 6.
- REQ-11 MUST: lo que hoy anda sigue igual: la pregunta llega al bot, se contesta con el botón, el
  ítem se cierra, y el panel no cambia. Origen: Denis, ítem 93, 2026-12-27: «También revisa que siga
  funcionando las preguntas como está ahora, sino voy por telegram» (`msg_e37684fc81e5`).
- REQ-12 MUST: si Denis comenta un ítem ya cerrado, el ítem le dice que no llegó al orquestador y
  dónde escribirlo. Origen: Resultado 5.

## Capacidades y escenarios
### Publicar (REQ-1, REQ-2, REQ-3, REQ-4, REQ-9, REQ-10)
- GIVEN una pregunta de 300 caracteres, con resumen, recomendada y pestaña abierta
- WHEN el plugin la manda al bot
- THEN la tarjeta muestra el proyecto y la pregunta entera, con la recomendada primero; el ítem
  abierto muestra el resumen, la marca y la fila de la pestaña
- GIVEN una pregunta de freno, o una sin resumen
- THEN se publica con sus opciones, sin JSON ni comentario vacío

### Contestar con texto (REQ-5, REQ-6, REQ-8)
- GIVEN un ítem con opciones, nuevo o anterior al cambio
- WHEN Denis escribe «mejor el lunes» en «Otra opción…»
- THEN el orquestador recibe ese texto y la pregunta figura como contestada con texto
- GIVEN un freno abierto
- WHEN Denis escribe «dale» o marca una opción y le agrega un comentario
- THEN el texto llega y el freno sigue sin autorizar

### No se pudo entregar (REQ-7)
- GIVEN una respuesta de más de 500 caracteres
- WHEN el plugin la rechaza
- THEN el ítem vuelve a «Te necesita», dice «más de 500 caracteres» y acepta otra respuesta
- GIVEN una pregunta ya contestada
- WHEN Denis la contesta en el bot o comenta el ítem cerrado
- THEN el ítem dice que ese texto no llegó, y por qué

### Lo de siempre (REQ-11)
- GIVEN una pregunta con opciones, publicada con el formato nuevo o el viejo
- WHEN Denis toca un botón
- THEN el orquestador recibe esa opción exacta, el ítem se cierra y el panel la saca de la lista

## Enfoques
1. **Usar los campos de Orca** (comentario, recomendada, enlace). Elegido: la app ya los muestra.
2. Todo en la descripción: Orca la pliega y no marca la recomendada.
3. La explicación en la pregunta: se ve en la tarjeta, pero la alarga mucho.

Para REQ-7, el bot sigue cerrando el ítem al recibir la respuesta y el plugin lo hace reabrir si
falla. Cerrarlo recién al confirmar gastaría un turno más del bot por pregunta.

## Concerns
- La explicación se lee al abrir el ítem: la tarjeta de Orca no la muestra.
- Entre la respuesta y su rechazo, el ítem puede verse terminado hasta un minuto.
- Con el bot pausado no se puede reabrir un ítem: el rechazo se ve solo en el panel.
- La fila de la pestaña usa un despacho de Orca ya cerrado; una versión nueva podría cambiarlo.
