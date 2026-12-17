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
- REQ-9 MUST: cada paso de verificación (concilio, adversario, revisión, consulta a Fable, prueba
  final) deja sus hallazgos en un registro de formato fijo: paso, revisor, modelo y effort,
  severidad, desenlace (aplicado, riesgo aceptado o descartado) y qué otro paso también lo
  encontró. Un escape (un defecto que pasó de largo y apareció después: en un paso posterior, en
  la prueba manual o como bug de otro intent) se anota cuando aparece, con el paso que debió
  atraparlo. Origen: Resultado esperado, "cosas que no sirven"; Denis, "cómo vamos a hacer las
  pruebas de que esos tokens sirvan" (`msg_7e96ffea8a1a`).
- REQ-10 MUST: por run y en el resumen por rango, cada paso de verificación muestra sus hallazgos
  aplicados por severidad, sus tokens y el cociente entre ambos, sus hallazgos únicos (los que
  ningún otro paso encontró) y sus escapes. Origen: el mismo de REQ-9.
- REQ-11 MUST: por run y en el resumen por rango, el costo por paso aceptado y por intent
  cerrado. Origen: Resultado esperado, "tokens", "se desperdician".
- REQ-12 SHOULD: por run, los turnos sin acción (un turno de la telemetría que no deja mensaje de
  Orca, commit ni tarea) con sus tokens. Origen: Resultado esperado, "se desperdician".
- REQ-13 MAY: una comparación retrospectiva que pasa la variante más barata de un paso (menos
  effort, modelo más chico o un revisor en vez de dos) sobre diffs pasados con defectos ya
  confirmados y muestra qué encontró cada variante. Corre solo con el OK de Denis para esa
  corrida y nunca sobre corridas nuevas de producción. Origen: Denis, "Tal vez no es lineal".
- REQ-6 rige también para REQ-9 a REQ-12: un paso sin registro de hallazgos figura "sin datos:
  sin registro", nunca como cero hallazgos.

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

### Rendimiento de una verificación (REQ-9, REQ-10)
- GIVEN un concilio con 3 hallazgos aplicados (1 alto, 2 medios) y 1 descartado, y una prueba
  final que encontró uno de los medios
- WHEN Denis pide las métricas del run
- THEN ve en el concilio 3 aplicados por severidad, sus tokens, el cociente y 2 únicos

### Escape (REQ-9, REQ-10)
- GIVEN un defecto anotado como bug de otro intent, atribuido a la revisión de un paso
- WHEN Denis pide el resumen del rango
- THEN esa revisión muestra 1 escape

### Paso sin registro (REQ-6, REQ-10)
- GIVEN un run anterior a la enmienda, sin registro de hallazgos
- WHEN Denis pide sus métricas
- THEN cada paso de verificación figura "sin datos: sin registro"

### Turno sin acción (REQ-12)
- GIVEN un turno del orquestador que consumió tokens y no dejó mensaje, commit ni tarea
- WHEN Denis pide las métricas del run
- THEN lo ve listado con sus tokens

## Concerns
- Los umbrales siguen abiertos, también para sacar o abaratar un paso: el spec mide y compara,
  no juzga.
- REQ-12 une el turno, no la sesión, con lo que dejó; un turno que solo lee o piensa para el
  siguiente puede figurar sin acción aunque haya servido.
- La retrospectiva (REQ-13) gasta tokens; cada corrida pide OK antes.
- Los datos de REQ-9 existen desde esta enmienda; los runs anteriores quedan sin datos salvo que
  se carguen a mano desde `avance.md`.
- Se cruza con `intent/observabilidad-panel/`, que decide si esto se ve en el panel.

## Cambios
- 2026-12-15: REQ-5 suma la línea "supervisor" (Denis, `msg_f843ba5748b2`, a).
- 2026-12-16: suma REQ-9 a REQ-13 para probar si el gasto de tokens vale (Denis,
  `msg_7e96ffea8a1a`; aprobada con `a` en `msg_86eea9819ad9`, que acepta pasar el tope de 650
  palabras).
