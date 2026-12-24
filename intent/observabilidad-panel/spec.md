# Spec: línea de tiempo en el panel (desde intent.md 2026-12-14)
Estado: borrador

«Trabajo»: un intent con su orquestador; «en curso», si `estado` lo da por abierto. «Agente»: sesión del orquestador,
worker, concilio, consulta o prueba final.

## Requisitos
- REQ-1 MUST: un trabajo en segundo plano informa tokens y costo a `traza` igual que uno en foco, con cada ejecutor
  certificado. Se entrega antes que la vista. Origen: Resultado, "Primero se arregla".
- REQ-2 MUST: esa telemetría va solo al colector local, sin prompts, respuestas ni secretos, y el entorno no puede
  cambiarle el destino ni sumarle contenido. Origen: Restricciones, "No muestra prompts ni secretos".
- REQ-3 MUST: una sección del panel tiene un renglón por trabajo en curso o cerrado en los últimos 7 días, también
  archivado: nombre, fase, duración, tiempo bloqueado, tokens y costo. Origen: Resultado, "por cada intent".
- REQ-4 MUST: al tocarlo se ven sus fases con fecha y sus agentes con rol, estado, duración, tokens y costo, y se puede
  volver. Origen: Resultado, "sus fases".
- REQ-5 MUST: el tiempo bloqueado separa esperando respuesta de agente quieto. Origen: Resultado, "tiempo bloqueado".
- REQ-6 MUST: lo que falta dice «sin datos», nunca 0; un total incompleto, «parcial»; una duración sin telemetría,
  «aproximada». Origen: Resultado, "cuando hay".
- REQ-7 MUST: «Sin entregar» marca al agente que terminó parado, fallido o cancelado, nunca al que trabaja; «Repetido»,
  lo que `metricas` cuenta como vuelta. El renglón dice cuántas marcas hay. Origen: Resultado, "una marca".
- REQ-8 MUST: los valores y el `trace_id` son los de `traza <slug>` sobre los mismos datos. Origen: Restricciones,
  "mismos cálculos".
- REQ-9 MUST: con la sección abierta, lo que está en curso se actualiza solo, con 5 minutos de atraso como máximo mientras
  haya actividad de agentes, y se ve la hora del cálculo. Origen: Resultado, "se actualiza sola".
- REQ-10 MUST: aunque el cálculo tarde o falle, no demora, oculta ni cambia preguntas, contador, grupos, respuestas ni
  vigía. La falla se dice en su renglón y los demás se ven igual. Origen: Restricciones, "No rompe".
- REQ-11 MUST: muestra nombres de trabajos y títulos de tareas, no textos de preguntas, respuestas, mensajes ni cierres.
  Los registros del plugin no llevan títulos. Origen: Restricciones, "No muestra prompts".
- REQ-12 MUST: funciona con Langfuse apagado y no tiene acciones sobre los trabajos. Origen: Restricciones, "Langfuse";
  Fuera de alcance, "solo muestra".

## Escenarios
### Consumo en segundo plano (REQ-1, REQ-2)
- GIVEN un worker aislado, con un destino de telemetría ajeno en el entorno
- WHEN termina un turno
- THEN `traza` muestra sus tokens y costo, y nada llegó al destino ajeno

### Mirar un trabajo (REQ-3 a REQ-5, REQ-8, REQ-11)
- GIVEN un trabajo en curso con dos sesiones, un worker y una pregunta contestada
- WHEN Denis abre la sección y toca su renglón
- THEN ve los tiempos, tokens y costo de `traza`, y no el texto de la pregunta

### Qué trabajos salen (REQ-3)
- GIVEN uno cerrado y archivado hace 6 días, otro hace 8 y uno reemplazado por otra corrida
- WHEN Denis abre la sección
- THEN ve solo el primero

### Marcas y faltantes (REQ-6, REQ-7)
- GIVEN un worker parado, un arreglo, uno trabajando y uno sin telemetría
- WHEN Denis abre el detalle
- THEN lee, en orden, «Sin entregar», «Repetido», ninguna marca y «sin datos»

### Cálculo lento o roto (REQ-9, REQ-10, REQ-12)
- GIVEN Langfuse apagado, un trabajo cuyo cálculo falla y otro que tarda 20 segundos
- WHEN Denis abre el panel y contesta una pregunta
- THEN la respuesta sale como hoy, la falla se lee en su renglón y el lento aparece al terminar

## Concerns
- Instalar REQ-1 vence los certificados: nada se lanza en segundo plano hasta repetir la prueba afuera.
- Lo que corrió aislado antes queda «sin datos».
- El costo es a precio de API, no del plan.
- «Quieto» incluye la noche.
