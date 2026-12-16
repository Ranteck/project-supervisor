# Spec: métricas de project-supervisor (desde intent.md 2026-12-15)
Estado: aceptado

## Requisitos
- REQ-1 MUST: por run, el supervisor muestra a pedido la espera de cada pregunta hasta su primera
  respuesta válida según `supervisar` (abierta: hasta ahora; anulada: hasta su `anulada:`;
  reemplazada: hasta la respuesta de la que la reemplaza), con la mayor y la mediana. Origen:
  Resultado esperado, "tiempo de espera".
- REQ-2 MUST: por run, muestra cuántas preguntas respondió Denis por canal: Telegram, bot, panel,
  supervisor o pestaña (`decisión:`). Cada canal marca su origen y un relé no cuenta doble. Los
  mensajes libres en una pestaña no se cuentan, y el resumen lo dice. Origen: Resultado esperado,
  "intervenciones", "Denis entra menos a las pestañas".
- REQ-3 MUST: por run, muestra los tokens por agente y por tarea (paso, arreglo, prueba final,
  concilio); lo no atribuible va a "sin tarea". Origen: Resultado esperado, "tokens".
- REQ-4 MUST: por run, señala las vueltas con sus tokens: arreglos de un mismo paso, pruebas
  finales fallidas y workers parados o relanzados cuyo paso no quedó aceptado, sin contar dos
  veces una tarea. Origen: Resultado esperado, "muchas vueltas o se desperdician".
- REQ-5 MUST: un resumen compara los runs con alta en un rango de fechas, una fila por run aunque
  compartan intent, con su estado, mayor espera, respuestas desde la pestaña, tokens y tokens de
  vueltas. Una línea "supervisor" suma su consumo en el rango, fuera de los runs; lo no
  atribuible figura "sin atribuir". Origen: Resultado
  esperado, "esperan menos", "entra menos", "tokens"; Denis, `msg_f843ba5748b2`, a.
- REQ-6 MUST: un dato no medido figura "sin datos" con su motivo, nunca como cero, y un total
  parcial lo dice. Origen: Resultado esperado, "se ve si los tokens están bien".
- REQ-7 SHOULD: los tokens por tarea y las vueltas se ven también en Langfuse, por run. Origen:
  Resultado esperado, "para eso está Langfuse".
- REQ-8 MAY: un costo estimado desde los tokens, rotulado como estimación. Origen: "tokens".

## Capacidades y escenarios
### Espera (REQ-1, REQ-6)
- GIVEN una pregunta respondida a los 40 min y otra abierta hace 10 min
- WHEN Denis pide las métricas del run
- THEN ve 40 min y "abierta, 10 min", mayor 40 y mediana 25
- GIVEN una pregunta con fecha de envío ilegible
- WHEN Denis pide las métricas del run
- THEN figura "sin datos: fecha ilegible", fuera de la mediana, y el resto se muestra

### Canales (REQ-2)
- GIVEN tres respuestas por Telegram, una `decisión:` y un `reply` sin marca de canal
- WHEN Denis pide las métricas del run
- THEN ve 3 por Telegram, 1 por pestaña y 1 "canal sin datos"

### Tokens (REQ-3, REQ-6)
- GIVEN un worker con telemetría y otro sin ella
- WHEN Denis pide las métricas del run
- THEN ve los tokens del primero en su tarea, el segundo "sin datos: sin telemetría" y el total
  marcado parcial

### Vueltas (REQ-4)
- GIVEN un paso con dos arreglos, uno relanzado, y una prueba final fallida
- WHEN Denis pide las métricas del run
- THEN ve tres vueltas con sus tokens, sin duplicar el relanzado

### Comparación (REQ-5)
- GIVEN dos runs con alta en el rango, uno cerrado y otro abierto
- WHEN Denis pide el resumen del proyecto
- THEN ve una fila por run con su estado y sus métricas, y la línea "supervisor"

### Langfuse (REQ-7)
- GIVEN un run exportado
- WHEN Denis lo filtra en Langfuse
- THEN ve tokens por tarea y vueltas

## Concerns
- Los umbrales siguen abiertos: el spec mide y compara, no juzga.
- Sesiones que gastan tokens sin aportar quedan fuera de REQ-4: no hay cómo unir una sesión con
  su commit o su decisión.
- Se cruza con `intent/observabilidad-panel/`, que decide si esto se ve en el panel.

## Cambios
- 2026-12-15: REQ-5 suma la línea "supervisor" (Denis, `msg_f843ba5748b2`, a).
