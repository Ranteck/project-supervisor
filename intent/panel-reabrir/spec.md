# Spec: ir a la pestaña de un trabajo, o reabrirla (desde intent.md 2026-12-22)
Estado: aceptado

## Requisitos
Reabrir:
- REQ-1 MUST: en «Pestaña cerrada», cada trabajo se puede tocar. Si su sesión ya corre en una pestaña,
  el panel va a ella; si no, la reabre con la misma sesión y perfil, en su carpeta, y va a la nueva.
  Origen: Resultado 1.
- REQ-2 MUST: la sesión reabierta retoma su trabajo sola: vuelve a su run, lee sus mensajes, avisa al
  supervisor y sigue. Origen: Restricciones, "el clic es el OK de Denis para retomar".
- REQ-3 MUST: mientras abre, la fila dice «Abriendo…», y tocarla de nuevo no abre otra pestaña.
  Origen: Restricciones, "Dos clics no abren dos pestañas".
- REQ-4 MUST: si la carpeta ya no existe, se reabre en la carpeta principal del proyecto y la sesión
  recibe ese aviso. Origen: Preguntas abiertas (`menu-canales`).
- REQ-5 MUST: sin sesión guardada, sin perfil o sin la conversación en el disco, la fila dice por qué
  no se puede y no abre nada. Origen: Restricciones, "Si no se puede reabrir".
- REQ-6 SHOULD: con las pausas de `segundo-plano` en `main`, los trabajos pausados se muestran como
  «Suspendido». Origen: Resultado 1.

Responder:
- REQ-7 MUST: «Ir a la pestaña» funciona mientras se envía, sin cortar el envío; lo que podría enviar
  dos veces sigue apagado. Origen: Problema y Restricciones.
- REQ-8 MUST: al confirmarse una respuesta aparece «Enviado a …» con «Ir a la pestaña» de la pregunta
  contestada, también si el panel pasó solo a la siguiente, debajo de las
  opciones y sin correrlas. Si esa pestaña está cerrada, va sin botón. Origen: Resultado 2 (`msg_5770361bd89a`, a).
- REQ-9 MUST: responder tarda 2 s o menos, de mediana en cinco respuestas con el panel instalado.
  Origen: Resultado 3.
- REQ-10 MUST: si la pregunta ya se cerró, no se envía nada y se avisa como hoy. Origen: Restricciones.

- REQ-11 MUST: las preguntas mandadas en el mismo segundo se muestran en el orden en que se enviaron.
  Origen: Cambios, 2026-12-22. Criterio: cuatro enviadas seguidas se ven 1/4, 2/4, 3/4 y 4/4.

## Lo que cambia de specs anteriores
- `canales`, REQ-13 ("avisa solo si el envío falla"): lo reemplaza REQ-8.
- `responder-desde-panel`, REQ-6 ("tocar una opción envía su texto"): rige la opción más el comentario,
  si hay (`msg_03312592ba59`).

## Escenarios
### Reabrir (REQ-1, REQ-2, REQ-3)
- GIVEN un trabajo sin pestaña y con sesión guardada
- WHEN Denis lo toca dos veces seguidas
- THEN se abre y enfoca una sola pestaña con esa sesión, que manda su alta, y la fila sale de la lista; si la toca antes, va a esa misma pestaña

### Carpeta borrada (REQ-4)
- GIVEN un trabajo cuya carpeta ya no existe
- WHEN Denis lo toca
- THEN su sesión se abre en la carpeta principal y sabe que la suya no está

### No se puede (REQ-5)
- GIVEN un trabajo sin sesión guardada
- WHEN Denis mira la fila
- THEN lee el motivo y no se abre nada

### Suspendido (REQ-6)
- GIVEN un trabajo pausado
- WHEN Denis abre el panel
- THEN lo ve como «Suspendido»

### Ir a la pestaña (REQ-7, REQ-8)
- GIVEN dos preguntas abiertas
- WHEN Denis responde la primera y va a su pestaña, durante el envío o desde el aviso
- THEN llega a la pestaña de la primera y la respuesta sale una sola vez

### Rapidez y cierre (REQ-9, REQ-10)
- GIVEN una pregunta abierta y otra ya respondida en su pestaña
- WHEN Denis contesta las dos
- THEN la primera se confirma en 2 s o menos y la segunda no se envía

## Concerns
- Al reabrir, la sesión gasta cuota enseguida, sin esperar otra indicación (REQ-2).
- REQ-9 puede no alcanzarse con una sola terminal: medí 1,5 a 1,9 s solo para arrancarla y 0,3 s para
  verificar. Si no llega, se prueba sin terminal, si Orca lo permite; si tampoco, te pregunto.
- Retomar sin la carpeta anduvo en un repo de prueba; falta `menu-canales`.
