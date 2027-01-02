# Spec: preguntas al panel (desde intent.md 2026-12-24)
Estado: aceptado · Firmó: Denis · `msg_c5415d5f8b7d`

- **Pestaña del flujo:** en un repo con supervisor, la suya o la de un orquestador que no mandó su cierre
  (`msg_1cde5ae41e30`).
- **Pregunta:** en el texto final de un turno, cada frase con «?» fuera de código y citas, y cada pedido a Denis de la
  lista de `decisiones/1-reconocer-preguntas.md`.
  Ampliación del 2027-01-01 (Denis, `msg_6644de14e1e1`, a): la lista suma `contame`, `mandame`, `fijate` y `te necesito`.
- **Está en el panel:** hay una pregunta abierta con el mismo texto, o el agente pone al lado el `msg_…` de una abierta.
- **Aviso de pestaña:** un renglón del panel, entre las preguntas, con un «?», que suma al contador, dice qué pestaña es
  y lleva a ella. No es una `pregunta:`: no se contesta ahí. Hay uno por pestaña, como mucho.

## Requisitos
- REQ-1 MUST: en una pestaña del flujo, un turno con una pregunta que no está en el panel no termina: el agente
  recibe cuál es y cómo mandarla.
  Origen: Resultado, «aparece en el panel Supervisar aunque el agente no se acuerde de mandarla».
- REQ-2 MUST: si después de eso el agente termina igual, el turno termina y sale un aviso de pestaña, sin el
  texto de la pregunta. Se va cuando la pestaña sigue trabajando.
  Origen: el mismo, y Restricciones, «no saca secretos de la pestaña».
- REQ-3 MUST: una frase con «?» cuenta como pregunta aunque parezca retórica.
  Origen: pregunta abierta 4 (`msg_c26cd9a2ea65`, a: que llegue de más).
- REQ-4 MUST: una pestaña del flujo frenada por un cartel de permiso o de auto mode tiene su aviso de pestaña, con
  el tipo de cartel y sin el comando ni el archivo. Sale en la lectura siguiente del panel; el de auto mode, en
  5 minutos como mucho. Se va cuando el cartel se cierra. Se contesta en la pestaña.
  Origen: pregunta abierta 2 (`msg_7b63570d28da`, a) y Denis en la pestaña: «Igual me tiene que saltar en el
  panel con un signo de interrogación».
- REQ-5 MUST: si el supervisor vuelve a hacer una pregunta ya contestada, el agente recibe además esa respuesta. Corrige
  el texto o, si es para otra operación o versión, la manda como pregunta nueva. Si insiste, vale REQ-2.
  Origen: pregunta abierta 3 (`msg_56ad082cd7d4`, a).
- REQ-6 MUST: fuera de las pestañas del flujo no hace nada. En `turno-noche`, tampoco.
  Origen: Restricciones, «En un repo sin supervisor no hace nada». Lo de `turno-noche` es decisión del spec: de noche
  no se mandan preguntas.
  Aclaración del 2026-12-25 (Denis, `msg_0d218b5f3015`, a): en `turno-noche` no frena ni avisa preguntas sin mandar, pero
  los avisos de cartel (REQ-4) salen igual, porque dicen por qué una pestaña quedó frenada.
- REQ-7 MUST: si no puede comprobar el panel, el turno termina y la pestaña lo avisa. Por este control, un agente
  recibe como mucho un freno por turno.
  Origen: Restricciones, «Convive con los hooks de traspaso y no rompe el panel».
- REQ-8 MUST: responder, `metricas`, el traspaso y los grupos de hoy del panel no cambian.
  Origen: Restricciones, «no rompe el panel, `responder` ni `metricas`».
- REQ-9 MUST: a los siete días de instalado, una revisión de las sesiones de esas pestañas no encuentra preguntas
  a Denis fuera del panel. Informa cuántos turnos miró, cuáles se escaparon y cuántas llegaron solo como aviso.
  Origen: Resultado, medida (`msg_240be69c422f`, a).

## Escenarios
### Se olvidó de mandarla (REQ-1, REQ-3)
- GIVEN el supervisor escribe en su chat «¿Borro el worktree?» sin mandarla
- WHEN va a terminar el turno
- THEN sigue, la manda, y Denis la ve en el panel

### Insiste (REQ-2, REQ-7)
- GIVEN ese freno ya dado en el turno
- WHEN termina otra vez sin mandarla
- THEN el turno termina y el panel muestra un aviso de esa pestaña, sin el texto

### Ya está en el panel (REQ-1)
- GIVEN una pregunta abierta
- WHEN el agente la repite igual, o la nombra con su `msg_…`
- THEN el turno termina sin freno

### Ya contestada (REQ-5)
- GIVEN una pregunta que Denis contestó en el panel
- WHEN el supervisor la vuelve a hacer en su chat
- THEN recibe la respuesta y corrige, y en el panel no aparece nada nuevo

### Cartel (REQ-4)
- GIVEN un orquestador frenado por un permiso
- WHEN Denis abre el panel
- THEN ve su aviso con «?» entre las preguntas; al contestar el cartel en la pestaña, desaparece

### Afuera o sin panel (REQ-6, REQ-7, REQ-8)
- GIVEN una sesión suelta, un worker, un repo sin supervisor, `turno-noche`, u Orca que no responde
- WHEN termina un turno con una pregunta
- THEN termina como hoy; solo en el último caso la pestaña avisa

## Enfoques
Ver `decisiones/1-reconocer-preguntas.md`: se mira el texto final, en lugar de exigir una declaración en cada turno o
de usar un modelo que lo lea.

## Concerns
- Un aviso de pestaña obliga a mirar esa pestaña. Es el costo de no copiar texto que puede traer secretos.
- Un pedido sin «?» con una forma que no esté en la lista se escapa; lo busca REQ-9.
- No se comprobó si Orca informa el cartel de auto mode. Si no, se lee la pantalla de esas pestañas.
- Si Denis contesta en la pestaña, la pregunta sigue en el panel hasta que el agente avise, como hoy.
- La decisión de diseño está sin revisar por Fable.
- Cambia reglas de los agentes: concilio y OK de Denis antes de integrar.
