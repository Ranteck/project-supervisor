# Spec: línea de tiempo en el panel (desde intent.md 2026-12-24)
Estado: aceptado · Firmó: Denis (`msg_1c03c8650d6a`, a)

La primera entrega, en `notas/spec-primera-entrega.md`. Orígenes sin sección: Resultado esperado.

«Trabajo»: un intent con su orquestador; «en curso», si `estado` lo da por abierto. «Agente»: sesión del orquestador, worker, concilio,
consulta o prueba final. «Fase»: intent, spec o plan hasta aceptarse; después, implementación. El cálculo de cada dato está en
`decisiones/1-contrato-de-la-linea.md`, parte de este spec.

## Requisitos
- REQ-1 MUST: la sección «Línea de tiempo», al final y plegada al empezar, tiene una fila por trabajo en curso o cerrado en los
  últimos 7 días, también archivado: nombre, fase o hace cuánto cerró, duración, tiempo bloqueado y costo. Origen: "por cada intent".
- REQ-2 MUST: una barra reparte la duración de la fila entre trabajando, espera respuesta, quieto y sin causa, con el nombre de cada
  color a la vista. Origen: Problema, "algo más visual"; `msg_624181902413`, a.
- REQ-3 MUST: al tocarla se ven los cuatro tiempos, tokens (caché aparte), costo, fases con estado, fecha y duración, y
  agentes con rol, estado, duración, tokens y costo. Origen: "sus fases, sesiones y workers".
- REQ-4 MUST: el tiempo bloqueado es esperar respuesta más quieto; lo inexplicado va aparte, «sin causa». En curso, todo corre
  hasta el cálculo. Origen: "el tiempo bloqueado".
- REQ-5 MUST: «Sin entregar» marca al agente parado, fallido o cancelado sin entrega aceptada; «Repetido», todo arreglo, relanzamiento, revisión
  repetida o prueba final fallida. La fila los cuenta. Origen: "una marca".
- REQ-6 MUST: el panel muestra lo que entrega `traza`, con el mismo `trace_id`, en un solo cálculo, también para `traza <slug>` y
  Langfuse, sin sumar el consumo del supervisor. Origen: Restricciones, "mismos cálculos".
- REQ-7 MUST: con la sección abierta, lo en curso se actualiza solo con hasta 5 minutos de atraso, y muestra la hora del
  cálculo. Origen: "se actualiza sola".
- REQ-8 MUST: un cálculo lento o fallido no afecta preguntas, contador, grupos, respuestas ni vigía; la falla se dice en su fila.
  Origen: Restricciones, "No rompe".
- REQ-9 MUST: muestra solo campos permitidos, como nombres de trabajos y títulos de tareas; nunca prompts, secretos ni textos de mensajes. Los registros del
  plugin no llevan títulos. Origen: Restricciones, "No muestra".
- REQ-10 MUST: funciona con Langfuse apagado y no actúa sobre los trabajos. Origen: Restricciones, "Langfuse".
- REQ-11 MUST: lo que falta dice «sin datos», nunca 0; un total incompleto, «parcial»; una duración sin telemetría, «aproximada».
  Origen: "cuando hay telemetría".

## Escenarios
### Mirar un trabajo (REQ-1 a REQ-4, REQ-6, REQ-7 y REQ-9)
- GIVEN un trabajo en curso con dos sesiones, un worker y una pregunta contestada
- WHEN Denis abre la sección y toca su fila
- THEN ve la barra y los valores de `traza`, sin el consumo del supervisor ni el texto de la pregunta, y la hora avanza en 5 minutos

### Qué trabajos salen (REQ-1, REQ-4)
- GIVEN uno que preguntó hace dos horas, uno archivado hace 6 días y otro hace 8
- WHEN Denis abre la sección
- THEN ve los dos primeros; el primero, dos horas esperando respuesta

### Marcas y faltantes (REQ-5, REQ-11)
- GIVEN un worker parado, un arreglo, uno trabajando y uno sin telemetría
- WHEN Denis abre el detalle
- THEN lee «Sin entregar», «Repetido», ninguna marca y «sin datos», y el total dice «parcial»

### Cálculo lento o roto (REQ-8, REQ-10)
- GIVEN Langfuse apagado, un cálculo que falla y otro de 20 segundos
- WHEN Denis contesta una pregunta
- THEN la respuesta sale, la falla se lee en su fila y el lento aparece al terminar

## Concerns
- «Sin causa» suele ganar: incluye noches y sesiones paradas (25 de 29 horas en `telemetria-aislado`).
- El costo es a precio de API.
- Lo que corrió aislado antes del 2026-12-25, y Antigravity, quedan «sin datos».
- Corregir `traza` cambia los totales que van a Langfuse.
