# Spec: línea de tiempo en el panel (desde intent.md 2026-12-14)
Estado: borrador

«Trabajo»: un intent con su orquestador; «en curso», si `estado` lo da por abierto. «Agente»: sesión,
worker, concilio, consulta o prueba final.

## Requisitos
- REQ-1 MUST: un trabajo en segundo plano informa tokens y costo a `traza`, con cada ejecutor certificado. Se
  entrega antes que la vista. Origen: Resultado, "Primero se arregla".
- REQ-2 MUST: esa telemetría va solo al colector local, sin prompts, respuestas ni secretos, y el entorno no cambia su
  destino ni su contenido. Origen: Restricciones, "No muestra prompts ni secretos".
- REQ-3 MUST: una sección del panel tiene un renglón por trabajo en curso o cerrado en los últimos 7 días, también
  archivado: nombre, fase, duración, tiempo bloqueado, tokens (la caché, aparte) y costo.
  Origen: Resultado, "por cada intent".
- REQ-4 MUST: al tocarlo se ven sus fases con fecha y sus agentes con rol, estado, duración, tokens y costo.
  Origen: Resultado, "sus fases".
- REQ-5 MUST: el tiempo bloqueado separa esperando respuesta de agente quieto; lo inexplicado va aparte, «sin causa».
  Origen: Resultado, "tiempo bloqueado".
- REQ-6 MUST: lo que falta dice «sin datos», nunca 0; un total incompleto, «parcial»; una duración sin telemetría,
  «aproximada». Origen: Resultado, "cuando hay".
- REQ-7 MUST: «Sin entregar» marca al agente que terminó parado, fallido o cancelado, nunca al que trabaja; «Repetido»,
  todo arreglo, relanzamiento o prueba final fallida. El renglón las cuenta. Origen: Resultado, "una marca".
- REQ-8 MUST: los valores y el `trace_id` son los de `traza <slug>`, sin sumar el consumo del supervisor.
  Origen: Restricciones, "mismos cálculos".
- REQ-9 MUST: con la sección abierta y agentes activos, lo que está en curso se actualiza solo con hasta 5 minutos de
  atraso, y se ve la hora del cálculo. Origen: Resultado, "se actualiza sola".
- REQ-10 MUST: si el cálculo tarda o falla, no demora, oculta ni cambia preguntas, contador, grupos, respuestas ni
  vigía. La falla se dice en su renglón. Origen: Restricciones, "No rompe".
- REQ-11 MUST: muestra nombres de trabajos y títulos de tareas, no textos de preguntas, respuestas, mensajes ni cierres.
  Los registros del plugin no llevan títulos. Origen: Restricciones, "No muestra prompts".
- REQ-12 MUST: funciona con Langfuse apagado y no actúa sobre los trabajos. Origen: Restricciones, "Langfuse";
  Fuera de alcance, "solo muestra".

## Escenarios
### Consumo en segundo plano (REQ-1, REQ-2)
- GIVEN un worker aislado por ejecutor certificado, con otro destino y prompts activados en el entorno
- WHEN termina un turno
- THEN `traza` muestra sus tokens y costo, nada llegó al destino ajeno y el colector no guardó textos

### Mirar un trabajo (REQ-3 a REQ-5, REQ-8, REQ-9, REQ-11)
- GIVEN un trabajo en curso con dos sesiones, un worker y una pregunta contestada
- WHEN Denis toca su renglón
- THEN ve los valores de `traza`, no el texto de la pregunta, y la hora del cálculo avanza sola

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
- Instalar REQ-1 frena segundo plano hasta repetir la prueba afuera.
- Lo que corrió aislado antes queda «sin datos».
- El costo es a precio de API.
- «Quieto» y «sin causa» incluyen la noche.
