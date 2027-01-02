# Spec: preguntas por el canal elegido (desde intent.md 2026-12-29)
Estado: aceptado · 2026-12-29 (`msg_974732e89f6f`, a)

**Sesión suelta:** la de Claude en una pestaña de Orca, en un proyecto con supervisor, que no es supervisor, orquestador,
worker ni chat del bot. Para ellas reemplaza el REQ-6 de `intent/preguntas-al-panel/spec.md`, que define qué es una pregunta.

## Requisitos
Parte 1, respuestas perdidas:
- REQ-1 MUST: una respuesta en el bot se aplica si el ítem muestra la pregunta y las opciones que se mandaron, aunque el
  resto haya quedado en otro campo. Vale para las abiertas al instalarlo, aunque Denis ya haya contestado.
  Origen: «aunque el bot haya guardado mal».
- REQ-2 MUST: no se aplica, y el ítem lo dice, si muestra otra cosa, si está cortada sin su texto completo o si puede ser
  de dos preguntas abiertas.
  Origen: «Denis se entera».
- REQ-3 MUST: si a los 10 minutos, con el bot prendido, una pregunta sigue abierta y sin ítem reconocible, aunque no se
  haya podido mandar, sale un aviso con el proyecto y la pestaña, sin el texto: en la PC y por Orca con «a) Visto».
  Uno por pregunta, juntas si coinciden; un aviso que falla no genera otro.
  Origen: «sin mirar el panel».

Parte 2, control de preguntas:
- REQ-4 MUST: el freno del supervisor y de los orquestadores nombra los canales prendidos, no siempre el panel.
  Origen: «salen por el canal que él eligió».
- REQ-5 MUST: en un orquestador, una ventana de opciones no se abre y el agente recibe cómo mandar la pregunta. En el
  supervisor se abre solo con el panel prendido y la pregunta ya mandada.
  Origen: «ventanas de opciones».
- REQ-6 MUST: si una sesión suelta termina un turno con una pregunta, o abre una ventana de opciones, y en 10 minutos
  Denis no contesta ahí, sale un aviso por su canal con el proyecto y la pestaña, sin el texto. Se contesta en la
  pestaña; si él escribe en el aviso, le dice que no llegó. Hay uno vigente por pestaña y se va cuando Denis escribe
  en ella o la cierra. Nunca la frena.
  Origen: «le llega un aviso por su canal».
- REQ-7 MUST: en workers, proyectos sin supervisor y `turno-noche` nada cambia. Si el control falla, el turno termina y la
  ventana se abre.
  Origen: Fuera de alcance.
- REQ-8 MUST: el aviso de REQ-6 no cuenta como pregunta en `metricas`, y contestarlo no autoriza nada.
  Origen: «sin autorizar un freno ni un intent».

Entrega:
- REQ-9 MUST: la parte 2 se instala con el concilio y el OK de Denis, y después de registrar la medida del 2027-01-01.
  Origen: Restricciones.
- REQ-10 MUST: a los siete días de cada parte se informa cuánto se revisó y dan cero: respuestas del bot que no llegaron,
  preguntas del supervisor u orquestadores solo en el chat, y de sueltas sin respuesta ni aviso.
  Origen: Medida.

## Escenarios
### Mal guardado (REQ-1)
- GIVEN un ítem con el resto en otro campo
- WHEN Denis elige `a)`
- THEN quien preguntó recibe `a)`

### Distinto o ausente (REQ-2, REQ-3)
- GIVEN un ítem con otra opción, o ninguno
- WHEN Denis contesta, o pasan 10 minutos
- THEN el ítem lo dice, o sale el aviso en la PC y por Orca

### Ventana (REQ-4, REQ-5)
- GIVEN solo el canal `bot`
- WHEN el supervisor pide una ventana
- THEN no se abre y Denis la ve en el bot

### Suelta (REQ-6, REQ-8)
- GIVEN una suelta que preguntó
- WHEN pasan 10 minutos sin respuesta
- THEN llega el aviso; se va cuando Denis contesta ahí

### Afuera (REQ-7)
- GIVEN un worker u Orca caído
- WHEN termina con una pregunta
- THEN nada cambia

## Enfoques
- **Reconocer lo que Denis ve**, en vez de corregir la instrucción (depende del modelo) o crear el ítem por código (Orca lo
  rechaza).
- **Avisar tarde en las sueltas**, en vez de frenarlas: 51 de 90 preguntas se contestaron en 10 minutos.

## Concerns
- Unos 5 avisos por día; una pregunta retórica también avisa.
- Con el bot caído, el aviso se ve en la PC y en la lista del panel; con Orca caído, solo en la PC. Denis lo aceptó el 2026-12-29.

## Cambios
2026-12-29: REQ-3 y el concern del bot caído, sin el push de Claude. Denis: «b) si, saca lo de haiku» (`msg_89f15a6ffb3c`, a `msg_9d6da5870127`).
