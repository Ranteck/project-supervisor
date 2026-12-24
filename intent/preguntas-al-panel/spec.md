# Spec: preguntas al panel (desde intent.md 2026-12-24)
Estado: borrador

«Pestaña del flujo»: la del supervisor o la de un orquestador con su trabajo abierto (`msg_1cde5ae41e30`).
«Pregunta»: lo que el texto final de un turno le pregunta o le pide a Denis.

## Requisitos
- REQ-1 MUST: en una pestaña del flujo, un turno no termina mientras su texto final tenga una pregunta que no
  corresponda a una abierta en el panel. El agente recibe cuál es y cómo mandarla.
  Origen: Resultado, «aparece en el panel Supervisar aunque el agente no se acuerde de mandarla».
- REQ-2 MUST: si después del aviso el agente termina igual, el panel recibe solo una pregunta que dice qué pestaña
  le preguntó algo y ofrece ir a ella. No copia el texto de la pestaña.
  Origen: el mismo, y Restricciones, «no saca secretos de la pestaña».
- REQ-3 MUST: ante la duda, cuenta como pregunta.
  Origen: pregunta abierta 4 (`msg_c26cd9a2ea65`, a).
- REQ-4 MUST: una pestaña del flujo frenada por un cartel (permiso, auto mode u otro diálogo) aparece en el panel
  entre las preguntas, con un «?», y suma al contador. Dice qué pestaña es y qué tipo de cartel, sin el comando
  ni el archivo. Se va sola cuando la pestaña sigue. El cartel se contesta en la pestaña.
  Origen: pregunta abierta 2 (`msg_7b63570d28da`, a) y Denis en la pestaña: «Igual me tiene que saltar en el
  panel con un signo de interrogación».
- REQ-5 MUST: si el texto final vuelve a hacer una pregunta que Denis ya contestó, el turno no termina: el agente
  recibe esa respuesta y corrige el texto. Eso nunca crea una pregunta nueva en el panel.
  Origen: pregunta abierta 3 (`msg_56ad082cd7d4`, a).
- REQ-6 MUST: fuera de las pestañas del flujo, en un repo sin supervisor y en `turno-noche` no hace nada.
  Origen: Restricciones, «En un repo sin supervisor no hace nada»; `turno-noche` no manda preguntas.
- REQ-7 MUST: si no puede comprobar el panel, el turno termina y la pestaña lo avisa. Nunca deja a un agente
  sin poder terminar.
  Origen: Restricciones, «Convive con los hooks de traspaso y no rompe el panel».
- REQ-8 MUST: responder, `metricas`, el traspaso y los grupos del panel siguen como hoy.
  Origen: Restricciones, «no rompe el panel, `responder` ni `metricas`».
- REQ-9 MUST: a los siete días de instalado, una revisión de las sesiones de esas pestañas no encuentra
  preguntas a Denis fuera del panel. Informa cuántas miró y cuáles se escaparon.
  Origen: Resultado, medida (`msg_240be69c422f`, a).

## Escenarios
### Se olvidó de mandarla (REQ-1, REQ-3)
- GIVEN el supervisor escribe en su chat «¿Borro el worktree?» sin mandarla
- WHEN va a terminar el turno
- THEN sigue, la manda, y Denis la ve en el panel con sus opciones

### Insiste (REQ-2)
- GIVEN ese aviso ya dado en el turno
- WHEN termina otra vez sin mandarla
- THEN el turno termina y el panel muestra que esa pestaña le preguntó algo, sin su texto

### Ya está en el panel (REQ-1)
- GIVEN una pregunta abierta
- WHEN el agente la repite igual, o la nombra con su `msg_…`
- THEN el turno termina sin aviso

### Ya contestada (REQ-5)
- GIVEN una pregunta que Denis contestó en el panel
- WHEN el supervisor la vuelve a hacer en su chat
- THEN recibe la respuesta y corrige; en el panel no aparece nada nuevo

### Cartel (REQ-4)
- GIVEN un orquestador frenado por un permiso
- WHEN Denis abre el panel
- THEN lo ve con «?» entre las preguntas y el contador lo suma; al contestarlo en la pestaña, desaparece

### Afuera o sin panel (REQ-6, REQ-7)
- GIVEN una sesión suelta, un worker, un repo sin supervisor, `turno-noche`, u Orca que no responde
- WHEN termina un turno con una pregunta
- THEN termina como hoy; solo en el último caso la pestaña avisa

## Enfoques
Ver `decisiones/1-reconocer-preguntas.md`: se mira el texto final, en lugar de exigir una declaración en cada turno o
de usar un modelo que lo lea.

## Concerns
- Un pedido sin «?» con una forma que no esté en la lista se escapa; lo cubre REQ-9.
- El cartel de auto mode no tiene aviso oficial. Si Orca tampoco lo informa, se lee la pantalla y puede tardar.
- Si Denis contesta en la pestaña, la pregunta sigue en el panel hasta que el agente avise, como hoy.
- La decisión de diseño está sin revisar por Fable.
- Cambia reglas de los agentes: concilio y OK de Denis antes de integrar.
