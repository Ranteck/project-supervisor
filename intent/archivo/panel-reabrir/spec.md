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

# Entrega 3: pestañas dormidas, preguntas reemplazadas y avisos del vigía
Estado: aceptado · Denis, 2026-12-23, por el panel (`msg_4215eca0a754`, sobre `msg_870eab8fff35`): "a) Aprobar el spec, con el aviso a todos los supervisores"

## Qué pasa hoy
- Orca duerme a un agente que terminó su turno tras unos 30 minutos fuera de foco: el proceso termina y
  la pestaña queda. `estado` la cuenta como viva, así que el panel no muestra ese trabajo.
- Si otra pregunta reemplaza a la que Denis contesta, el panel le dice que ya no está y le muestra su
  borrador, pero no lo lleva a la nueva ni le pasa el texto.
- Si el vigía no puede leer, solo queda en el log: el 2026-12-22 pasó horas así.
- Una respuesta en texto libre que el orquestador leyó y no atendió queda oculta en el panel.

## Requisitos
Dormidas:
- REQ-12 MUST: un trabajo cuya pestaña durmió Orca sale en «Dormida», plegado y sin sumar al contador, y
  no sale también en «Pestaña cerrada» ni en «Suspendido». Origen: Resultado 1.
- REQ-13 MUST: al tocarlo, el panel despierta su pestaña, comprueba que volvió la conversación de esa fila,
  va a ella y le manda el pedido de retomar, una sola vez, sin crear otra pestaña ni otra sesión.
  Origen: Resultado 1 y Restricciones.
- REQ-14 MUST: si a los 30 segundos no volvió, o volvió otra conversación, la fila lo dice y el panel no
  escribe nada. Origen: Restricciones, "Si no se puede reabrir, la fila lo dice".
- REQ-15 MUST: con el proyecto en segundo plano o el nivel ilegible, no se despierta: rigen los bloqueos
  de «Pestaña cerrada». Origen: Restricciones, "nunca se abre una sesión distinta".
- REQ-16 MUST: un orquestador dormido no pasa a caído para la guardia, el vigía ni `estado`.
  Origen: Fuera de alcance, "Reabrir trabajos […] sin un clic".

Pregunta reemplazada (Origen: Cambios, 2026-12-23):
- REQ-17 MUST: si la pregunta abierta en el panel fue reemplazada, el aviso lo dice y ofrece ir a la
  nueva. También si el panel se entera porque el envío fue rechazado.
- REQ-18 MUST: al ir, el texto escrito queda en el campo de la nueva, sin enviarse y sin elegir opción. Si
  la nueva ya tenía un borrador, no se pisa y el texto viejo sigue a la vista.

Vigía (Origen: Cambios, 2026-12-23):
- REQ-19 MUST: tras tres lecturas seguidas con error, el vigía le avisa al supervisor de cada proyecto
  afectado, una vez por falla, también si el plugin se reinicia: qué lectura falla y con qué código. La falla
  termina cuando esa misma lectura sale bien.
- REQ-20 MUST: si una respuesta en texto libre ya leída sigue sin atender al pasar el umbral de espera (15
  minutos por defecto), el vigía despierta al orquestador, una vez por respuesta. Atendida es que la
  pregunta se cerró o se reemplazó.
- REQ-21 MUST: si pasa otro umbral y sigue sin atender, o no se pudo despertar al orquestador (también si
  está dormido y un correo no lo despierta), el vigía le avisa al supervisor, una vez. Si la atendió, no hay aviso.
- REQ-23 MUST: si el supervisor no está o está ocupado, los avisos de REQ-19 y REQ-21 quedan pendientes
  hasta que se puedan entregar o dejen de hacer falta.
- REQ-22 MUST: con «Solo registrar despertares» activado, nada de esto se envía: queda en el log.

## Escenarios
### Despertar (REQ-12, REQ-13, REQ-16)
- GIVEN un orquestador que Orca durmió mientras esperaba
- WHEN Denis abre «Dormida» y lo toca dos veces seguidas
- THEN la misma sesión vuelve, el panel va a ella, recibe un solo mensaje y la fila sale de la lista

### No vuelve, o no se puede (REQ-14, REQ-15)
- GIVEN una pestaña dormida que no reacciona, otra que vuelve con otra conversación y otra de un proyecto en
  segundo plano
- WHEN Denis toca las tres
- THEN cada fila dice el motivo, ninguna recibe texto y la tercera no se despierta

### Reemplazo (REQ-17, REQ-18)
- GIVEN Denis escribiendo en una pregunta
- WHEN llega otra que la reemplaza y toca «Ir a la nueva»
- THEN ve la nueva con su texto en el campo, y no se envió nada

### El vigía no lee (REQ-19, REQ-22)
- GIVEN tres lecturas seguidas de la bandeja con error
- WHEN sigue fallando
- THEN el supervisor recibió un solo aviso con el código

### Texto libre olvidado (REQ-20, REQ-21, REQ-23)
- GIVEN una respuesta en texto libre que el orquestador leyó y no atendió
- WHEN pasa el umbral, y después otro
- THEN primero se despierta al orquestador y después se avisa al supervisor; si no estaba, le llega cuando vuelve

## Concerns
- **Permisos al despertar:** Orca retomó las sesiones de prueba sin el modelo ni el modo de permisos con
  que se abrieron. La tarea 10 mira con cuáles vuelven. Si vuelven con menos restricciones, se frena y
  decide Denis.
- **Cuota:** despertar una sesión gasta. Una falla de la bandeja afecta a todos los proyectos, así que
  avisa a todos los supervisores disponibles.
- **Supervisores dormidos:** Orca también los duerme (el 2026-12-23 había dos). Si un correo no los
  despierta, el aviso les llega recién cuando vuelven. La tarea 10 lo mira.
- **Límite de REQ-19:** si Orca no responde o el plugin no corre, no hay por dónde avisar. Si `estado`
  falla desde que arrancó el plugin, no se sabe quién es el supervisor: queda en el log.
- Cómo se reconoce una pestaña dormida no está documentado por Orca y puede cambiar al actualizarlo.
