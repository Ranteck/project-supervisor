# Spec: línea de tiempo en el panel (desde intent.md 2026-12-14)
Estado: borrador

«Trabajo» es un intent con su orquestador. «En curso»: `estado` lo da por abierto. «Agente»: una sesión del
orquestador, un worker, un concilio, una consulta o una prueba final.

## Requisitos
- REQ-1 MUST: un trabajo en segundo plano informa tokens y costo a `traza` igual que uno en foco, con cada ejecutor
  certificado. Se entrega antes que la vista. Origen: Resultado, "Primero se arregla que los trabajos en segundo plano
  informen tokens y costo".
- REQ-2 MUST: esa telemetría sale solo hacia el colector local, sin prompts, respuestas ni secretos, y lo que haya en el
  entorno no puede cambiarle el destino ni sumarle contenido. Origen: Restricciones, "No muestra prompts ni secretos".
- REQ-3 MUST: el panel tiene una sección con un renglón por trabajo en curso y por trabajo cerrado en los últimos 7 días,
  también archivado: nombre, fase, duración, tiempo bloqueado, tokens y costo. Origen: Resultado, "por cada intent en
  curso y por los cerrados en los últimos 7 días".
- REQ-4 MUST: al tocar un renglón se ven sus fases con fecha y sus agentes con rol, estado, duración, tokens y costo, y
  se puede volver. Origen: Resultado, "sus fases, sesiones y workers, con su estado y su duración".
- REQ-5 MUST: el tiempo bloqueado se separa en esperando respuesta y agente quieto. Origen: Resultado, "esperando
  respuesta o quieto".
- REQ-6 MUST: lo que falta dice «sin datos», nunca 0; un total incompleto dice que es parcial, y una duración sin
  telemetría, que es aproximada. Origen: Resultado, "cuando hay telemetría".
- REQ-7 MUST: un agente lleva la marca «Sin entregar» si terminó parado, fallido o cancelado, y «Repetido» si `metricas` lo
  cuenta como vuelta. Uno que sigue trabajando no lleva «Sin entregar». El renglón dice cuántas marcas hay.
  Origen: Resultado, "una marca en lo que terminó sin entregar y en lo que hubo que repetir".
- REQ-8 MUST: los valores del panel son los de `traza <slug>` sobre los mismos datos, con el mismo `trace_id`. Origen:
  Restricciones, "mismos cálculos".
- REQ-9 MUST: con la sección abierta, los trabajos en curso se actualizan sin que Denis toque nada, con un atraso máximo de
  5 minutos mientras haya actividad de agentes, y se ve la hora del cálculo. Origen: Resultado, "La vista se actualiza
  sola".
- REQ-10 MUST: la vista nunca demora, oculta ni cambia preguntas, contador, grupos, respuestas ni vigía, tampoco si el
  cálculo tarda o falla. Una falla se dice en el renglón o en la sección, y los demás trabajos se ven igual. Origen:
  Restricciones, "No rompe las preguntas ni el vigía".
- REQ-11 MUST: la vista muestra nombres de trabajos y títulos de tareas, pero no textos de preguntas, respuestas, mensajes
  ni cierres. Los registros del plugin no llevan títulos. Origen: Restricciones, "No muestra prompts ni secretos".
- REQ-12 MUST: funciona con Langfuse apagado, y solo muestra: no tiene acciones sobre los trabajos. Origen:
  Restricciones, "Langfuse sigue siendo opcional"; Fuera de alcance, "el panel solo muestra".

## Escenarios
### Consumo en segundo plano (REQ-1, REQ-2)
- GIVEN un worker lanzado aislado, con un destino de telemetría ajeno en el entorno
- WHEN termina un turno
- THEN `traza` muestra sus tokens y su costo, y nada llegó al destino ajeno

### Mirar un trabajo (REQ-3 a REQ-5, REQ-8, REQ-11)
- GIVEN un trabajo en curso con dos sesiones, un worker y una pregunta contestada
- WHEN Denis abre la sección y toca su renglón
- THEN ve los mismos tiempos, tokens y costo que `traza`, y no el texto de la pregunta

### Qué trabajos salen (REQ-3)
- GIVEN un trabajo cerrado y archivado hace 6 días, otro hace 8 y uno reemplazado por otra corrida
- WHEN Denis abre la sección
- THEN ve solo el primero

### Marcas y datos que faltan (REQ-6, REQ-7)
- GIVEN un worker parado, un arreglo, uno trabajando y uno sin telemetría
- WHEN Denis abre el detalle
- THEN lee «Sin entregar» en el primero, «Repetido» en el segundo, ninguna en el tercero y «sin datos» en el cuarto

### Cálculo lento o roto (REQ-9, REQ-10, REQ-12)
- GIVEN Langfuse apagado, un trabajo cuyo cálculo falla y otro que tarda 20 segundos
- WHEN Denis abre el panel y contesta una pregunta
- THEN la respuesta sale como hoy, la falla se lee en su renglón y el lento aparece cuando termina

## Concerns
- Al instalar REQ-1 vencen los certificados: nada se lanza en segundo plano hasta repetir la prueba, afuera. Pide un OK aparte.
- Lo que corrió aislado antes del arreglo queda «sin datos».
- El costo es una estimación a precio de API, no lo que se paga por el plan.
- «Quieto» incluye las horas en que nadie esperaba nada, como la noche.
- Un título de tarea puede traer algo privado si alguien lo escribe ahí; ya se ve en Orca.
