# Spec: métricas de project-supervisor (desde intent.md 2026-12-15)
Estado: borrador

## Requisitos
- REQ-1 MUST: por cada intent, el supervisor muestra a pedido cuánto esperó cada pregunta, desde
  que se envió hasta su primera respuesta válida, y la mayor y la mediana del intent; las
  preguntas abiertas cuentan su espera hasta ahora. Origen: Resultado esperado, "tiempo de
  espera", "las preguntas esperan menos".
- REQ-2 MUST: por cada intent, muestra cuántas veces intervino Denis y dónde: respuestas desde
  Telegram, el bot, el panel o el supervisor, y respuestas o mensajes escritos en la pestaña de un
  orquestador. Origen: Resultado esperado, "intervenciones", "Denis entra menos a las pestañas".
- REQ-3 MUST: por cada intent, muestra los tokens y el costo por agente y por fase (intent, spec,
  plan, pasos, prueba final). Origen: Resultado esperado, "tokens".
- REQ-4 MUST: por cada intent, señala las vueltas y lo desperdiciado, con los tokens de cada uno:
  arreglos de un mismo paso, pruebas finales que fallaron, workers parados o relanzados sin entrega
  aceptada y sesiones que consumieron tokens sin aportar un commit ni una decisión. Origen:
  Resultado esperado, "hay cosas que no sirven, muchas vueltas o se desperdician".
- REQ-5 MUST: un resumen del proyecto compara REQ-1 a REQ-4 entre los intents de un período, para
  ver si las métricas mejoran. Origen: Resultado esperado, "esperan menos", "entra menos".
- REQ-6 MUST: un dato que no se pudo medir se muestra como "sin datos", con el motivo; nunca como
  cero. Origen: Resultado esperado, "se ve si los tokens están bien".
- REQ-7 SHOULD: los tokens y lo desperdiciado se pueden revisar también en Langfuse, con el mismo
  intent como agrupador. Origen: Resultado esperado, "para eso está Langfuse".

## Capacidades y escenarios
### Espera de preguntas (REQ-1, REQ-6)
- GIVEN un intent con una pregunta respondida a los 40 min y otra abierta hace 10 min
- WHEN Denis pide sus métricas
- THEN ve 40 min y "abierta, 10 min", con mayor 40 min y mediana 25 min
- GIVEN una pregunta cuyo envío no tiene fecha legible
- THEN su espera figura "sin datos: fecha de envío ilegible" y no entra en la mediana

### Intervenciones (REQ-2)
- GIVEN tres respuestas por Telegram y una escrita en la pestaña del orquestador
- WHEN Denis pide las métricas del intent
- THEN ve 4 intervenciones: 3 desde Telegram y 1 en pestaña

### Tokens por fase (REQ-3, REQ-6)
- GIVEN un worker con telemetría y otro sin ella
- WHEN Denis pide las métricas
- THEN ve los tokens del primero en su fase, y el segundo como "sin datos: sin telemetría"

### Vueltas y desperdicio (REQ-4)
- GIVEN un paso con dos arreglos y una prueba final que falló
- WHEN Denis pide las métricas
- THEN ve los dos arreglos y la prueba fallida, cada uno con sus tokens y su total
- GIVEN un intent sin arreglos ni fallos
- THEN la sección dice "sin vueltas", no aparece vacía

### Comparación entre intents (REQ-5)
- GIVEN dos intents cerrados en el período
- WHEN Denis pide el resumen del proyecto
- THEN ve por intent la mayor espera, las intervenciones en pestaña, los tokens y lo desperdiciado

## Concerns
- Los umbrales siguen abiertos en el intent. Este spec mide y compara pero no marca nada como
  "mal": cuando Denis dé los números, se enmienda el intent y se suma un REQ.
- Una intervención en pestaña solo se ve si deja rastro (una `decisión:` o un mensaje de Orca).
  Lo que Denis escribe sin `decisión:` puede no contarse; el plan tiene que decir qué se puede
  detectar y marcar el resto como "sin datos".
- "Sin aportar un commit ni una decisión" puede marcar como desperdicio una exploración útil.
  Es una señal para revisar, no un veredicto.
- `traza` ya mide parte de REQ-1 y REQ-3 por intent. El plan debe reusar eso y no duplicarlo.
- Se cruza con `intent/observabilidad-panel/` (línea de tiempo en el panel): este spec define qué
  se mide; dónde se ve más allá de lo que se pide al supervisor lo decide esa feature.
- Las corridas de la migración usaban la misma ruta `intent/intent.md`, así que pueden mezclarse
  con el intent nuevo en REQ-5.
