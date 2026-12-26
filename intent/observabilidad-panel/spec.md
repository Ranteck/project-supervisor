# Spec: por qué está cerrada cada pestaña y si te toca algo (desde intent.md 2026-12-24)
Estado: aceptado · Firmó: Denis (`msg_5026eb528802`, a; REQ-11 y REQ-12, `msg_e37d550a3bbf`, a; ancho de REQ-12, `msg_7f03d6eff20a`, b)

Primera entrega; la línea de tiempo va aparte. Los orígenes sin sección son de Resultado, primera entrega.

## Requisitos
- REQ-1 MUST: cada fila de «Pestaña cerrada», «Suspendido» y «Dormida» dice qué espera: «Espera tu respuesta: …», «Espera <motivo>» o
  «No avisó qué espera». Si también está en «En espera», dice lo mismo. Origen: "por qué están las pestañas cerradas".
- REQ-2 MUST: lleva la marca «Te toca», también en «En espera», si hay una pregunta sin contestar o en conflicto, o si el orquestador,
  cerrado o dormido, no leyó una respuesta de Denis; ahí dice que hay que reabrirlo. Un motivo, o su falta, no la lleva.
  Origen: "si le toca hacer algo".
- REQ-3 MUST: lo que le toca a Denis gana sobre el motivo; la fila nombra lo más viejo y cuántos más hay, sin repetir preguntas.
  Una contestada con otro texto no figura como sin contestar. Origen: "la fila lo marca y dice qué".
- REQ-4 MUST: el título de cada grupo, aun plegado, dice cuántas marcas tiene. Origen: "si le toca hacer algo".
- REQ-5 MUST: sin pestaña, el motivo es el último avisado y dice hace cuánto. No vale si después el orquestador mandó mensajes o creó
  otras tareas; lo de sus workers no cuenta. Origen: "no se inventa uno".
- REQ-6 MUST: un orquestador que cierra sin terminar el intent, salvo en un traspaso, avisa antes por qué. Origen: "último motivo que avisó".
- REQ-7 MUST: si Denis tiene que abrir un link o correr un comando, el orquestador lo manda como pregunta, con qué hacer y cómo decir que
  está hecho, sin secretos. Origen: "correr un link, por ejemplo, o un script".
- REQ-8 MUST: `estado` informa lo mismo, en texto y en JSON. Origen: Usuarios, "`estado`".
- REQ-9 MUST: no cambian qué entra en cada grupo, qué se puede reabrir, el contador, cómo se contesta, ni los avisos del vigía y la
  guardia. Origen: Restricciones, "No rompe", y `msg_0fa12f22a62f`, a.
- REQ-10 MUST: con un `estado` anterior, el panel muestra las filas como hoy. Origen: Restricciones, "No rompe".
- REQ-11 MUST: En espera, Cerrada, Suspendido y Dormida van juntos en un recuadro gris con borde fino y el título «Trabajos quietos», debajo de
  las preguntas; sin ninguno de los cuatro, no hay recuadro ni título. Origen: Cambios, 2026-12-25.
- REQ-12 MUST: «Pestaña cerrada» pasa a «Cerrada, no sigue sola», con «Los mensajes esperan hasta que la abras.»; «Dormida», a «Dormida, se
  despierta sola», con «Sigue cuando le llega un mensaje.». Se leen enteros a 371 px, con la cantidad y «te toca N»; por debajo de unos 340 px se cortan con puntos suspensivos.
  Origen: Cambios, 2026-12-25. Reemplaza los textos de `msg_b0f3c9a1924a`, que Orca corta.

## Escenarios
### Cerrada en pausa (REQ-1, REQ-5, REQ-6, REQ-8)
- GIVEN un orquestador que cierra sin terminar
- WHEN después entrega un worker suyo y Denis abre el grupo o corre `estado`
- THEN lee el motivo avisado al cerrar, y hace cuánto, sin marca

### Te toca correr algo (REQ-2, REQ-3, REQ-4, REQ-7)
- GIVEN un orquestador que necesita que Denis corra un script, con otra pregunta posterior
- WHEN su pestaña se duerme o se cierra
- THEN el grupo plegado dice que una le toca; la fila tiene marca, pedido y «1 más»

### Respuesta sin leer (REQ-2)
- GIVEN un trabajo cerrado que no leyó la opción que eligió Denis
- WHEN mira la fila
- THEN ve la marca y que hay que reabrirlo

### Sin motivo vigente (REQ-5)
- GIVEN un trabajo que avisó, siguió y se cayó, y otro que nunca avisó
- WHEN Denis mira sus filas
- THEN dicen «No avisó qué espera», sin marca

### Como hoy (REQ-9, REQ-10)
- GIVEN un trabajo caído con motivo
- WHEN pasa el vigía o Denis abre el panel
- THEN aviso, contador, grupo y reapertura son los de hoy; con un `estado` anterior, también la fila

### Zona aparte (REQ-11, REQ-12)
- GIVEN una pregunta abierta, un trabajo cerrado y otro dormido
- WHEN Denis abre el panel
- THEN ve la pregunta arriba y, en el recuadro, los dos grupos con su nombre nuevo; sin trabajos quietos, el recuadro no está

## Concerns
- A los 7 días de su última alta, un trabajo cerrado sale del panel con sus preguntas, aunque le toque a Denis. Ya pasa hoy.
- Uno que se cae esperando deja el mismo motivo que uno cerrado a propósito.
- REQ-6 y REQ-7 cambian reglas de los agentes, que tienen que cumplirlas: concilio y OK de Denis antes de integrar.
- Si siguió sin mensajes ni tareas, se ve un motivo viejo, con su hora.
