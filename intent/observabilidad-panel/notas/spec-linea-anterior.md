# Spec: línea de tiempo en el panel (desde intent.md 2026-12-14)

> Borrador viejo de la línea de tiempo, sin aceptar. Se reescribe cuando se retome; `spec.md` es el de la primera entrega.
Estado: borrador

«Trabajo»: un intent con su orquestador; «en curso», si `estado` lo da por abierto. «Agente»: sesión,
worker, concilio, consulta o prueba final; una terminal sin agente no cuenta. «Fase»: intent, spec o plan hasta aceptarse;
después, implementación.

## Requisitos
- REQ-1 MUST: un trabajo en segundo plano informa tokens y costo a `traza`, con cada ejecutor certificado. Va antes
  que la vista. Origen: Resultado, "Primero se arregla".
- REQ-2 MUST: esa telemetría va solo al colector local, sin prompts, respuestas ni secretos, aunque el
  entorno pida otra cosa. Origen: Restricciones, "No muestra".
- REQ-3 MUST: una sección tiene un renglón por trabajo en curso o cerrado en los últimos 7 días, también
  archivado: nombre, fase actual, duración, tiempo bloqueado, tokens (la caché, aparte) y costo.
  Origen: Resultado, "por cada intent".
- REQ-4 MUST: al tocarlo se ven sus fases con estado, fecha y duración, y sus agentes con rol, estado, duración, tokens y costo.
  Origen: Resultado, "sus fases".
- REQ-5 MUST: el tiempo bloqueado separa esperando respuesta de agente quieto; lo inexplicado va aparte, «sin causa».
  En curso, todo corre hasta el cálculo.
  Origen: Resultado, "tiempo bloqueado".
- REQ-6 MUST: lo que falta dice «sin datos», nunca 0; un total incompleto, «parcial»; una duración sin telemetría,
  «aproximada». Origen: Resultado, "cuando hay".
- REQ-7 MUST: «Sin entregar» marca al agente que terminó parado, fallido o cancelado; «Repetido»,
  todo arreglo, relanzamiento, revisión repetida o prueba final fallida. El renglón las cuenta. Origen: Resultado, "una marca".
- REQ-8 MUST: los valores y el `trace_id` son los de `traza <slug>`, sin sumar el consumo del supervisor.
  Origen: Restricciones, "mismos cálculos".
- REQ-9 MUST: con la sección abierta y agentes activos, lo en curso se actualiza solo con hasta 5 minutos de
  atraso, y se ve la hora del cálculo. Origen: Resultado, "se actualiza sola".
- REQ-10 MUST: un cálculo lento o fallido no afecta preguntas, contador, grupos, respuestas ni vigía. La falla se
  dice en su renglón. Origen: Restricciones, "No rompe".
- REQ-11 MUST: muestra nombres de trabajos y títulos de tareas, no textos de preguntas, respuestas, mensajes ni cierres.
  Los registros del plugin no llevan títulos. Origen: Restricciones, "No muestra".
- REQ-12 MUST: funciona con Langfuse apagado y no actúa sobre los trabajos. Origen: Restricciones, "Langfuse".

## Escenarios
### Consumo en segundo plano (REQ-1, REQ-2)
- GIVEN un worker por ejecutor certificado, con otro destino y prompts activados
- WHEN termina un turno
- THEN `traza` muestra sus tokens y costo, nada llegó al destino ajeno y el colector no guardó textos

### Mirar un trabajo (REQ-3 a REQ-5, REQ-8, REQ-9, REQ-11)
- GIVEN un trabajo en curso con dos sesiones, un worker y una pregunta contestada
- WHEN Denis toca su renglón
- THEN ve fases, agentes y valores de `traza`, sin el consumo del supervisor ni el texto de la pregunta, y la hora avanza

### Qué trabajos salen (REQ-3, REQ-5)
- GIVEN uno sin actividad desde que preguntó hace dos horas, uno archivado hace 6 días, otro hace 8 y uno reemplazado
- WHEN Denis abre la sección
- THEN ve los dos primeros; el que preguntó, dos horas esperando respuesta

### Marcas y faltantes (REQ-6, REQ-7)
- GIVEN un worker parado, un arreglo, uno trabajando y uno sin telemetría
- WHEN Denis abre el detalle
- THEN lee «Sin entregar», «Repetido», ninguna marca y «sin datos»

### Cálculo lento o roto (REQ-9, REQ-10, REQ-12)
- GIVEN Langfuse apagado, un cálculo que falla y otro de 20 segundos
- WHEN Denis contesta una pregunta
- THEN la respuesta sale, la falla se lee y el lento aparece al terminar

## Concerns
- Instalar REQ-1 frena segundo plano hasta repetir la prueba afuera.
- Lo aislado anterior queda «sin datos».
- El costo es a precio de API.
- «Quieto» y «sin causa» incluyen noche y espera previa.
