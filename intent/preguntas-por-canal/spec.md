# Spec: preguntas por el canal elegido (desde intent.md 2026-12-29)
Estado: borrador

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
  haya podido mandar, sale un aviso a la PC y al celular que no pasa por el bot, con el proyecto y la pestaña,
  sin el texto. Una vez por pregunta; las juntas van en uno.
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
- GIVEN un ítem con pregunta y opciones correctas y el resto en otro campo
- WHEN Denis elige `a)`
- THEN quien preguntó recibe `a)`

### Distinto o ausente (REQ-2, REQ-3)
- GIVEN un ítem con otra opción, o ninguno
- WHEN Denis contesta, o pasan 10 minutos
- THEN el ítem lo dice, o llega el aviso al celular

### Ventana (REQ-4, REQ-5)
- GIVEN solo el canal `bot`
- WHEN el supervisor pide una ventana
- THEN no se abre y Denis la ve en el bot

### Suelta (REQ-6, REQ-8)
- GIVEN una suelta que preguntó algo
- WHEN pasan 10 minutos sin respuesta
- THEN llega el aviso y se va cuando Denis contesta ahí

### Afuera (REQ-7)
- GIVEN un worker u Orca caído
- WHEN termina con una pregunta
- THEN nada cambia

## Enfoques
- **Reconocer lo que Denis ve**, en vez de corregir la instrucción, que depende del modelo, o crear el ítem por código, que
  Orca rechaza.
- **Avisar tarde en las sueltas**, en vez de frenarlas: de 90 preguntas desde el 22/12, 51 se contestaron en 10 minutos.

## Concerns
- Serían unos 5 avisos por día. Una pregunta retórica también avisa.
- El aviso al celular gasta cuota de Claude; sin cuota, llega solo a la PC.
