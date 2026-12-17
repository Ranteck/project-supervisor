# Enmienda al spec raíz: probar si el gasto de tokens vale
Estado: borrador · Fecha: 2026-12-16 · Para: `intent/spec.md` (aceptado, no se toca hasta tu OK)

Origen: Denis, 2026-12-16: "Mi gran duda es cómo vamos a hacer las pruebas de que esos tokens
sirvan o termina siendo un gastadero. De que todos los procesos realmente valgan la pena o no."
Sobre la propuesta: "Sí, mandásela al supervisor como enmienda" (`msg_7e96ffea8a1a`). Retoma
`msg_031ba21669b6`: "si mayor consumo significa mejores cosas o no. Tal vez no es lineal".
Propuesta completa: `docs/revision-tokens-2026-12-16.md`, sección 11.

El intent no cambia: ya pide que "se ve si los tokens 'están bien o hay cosas que no sirven,
muchas vueltas o se desperdician'".

## Requisitos que se suman

- REQ-9 MUST: cada paso de verificación (concilio, adversario, revisión, consulta a Fable, prueba
  final) deja sus hallazgos en un registro de formato fijo: paso, revisor, modelo y effort,
  severidad, desenlace (aplicado, riesgo aceptado o descartado) y qué otro paso también lo
  encontró. Un escape (un defecto que pasó de largo y apareció después: en un paso posterior, en
  la prueba manual o como bug de otro intent) se anota cuando aparece, con el paso que debió
  atraparlo. Origen: Resultado esperado, "cosas que no sirven"; Denis, "cómo vamos a hacer las
  pruebas de que esos tokens sirvan".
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

REQ-6 rige también acá: un paso sin registro de hallazgos figura "sin datos: sin registro", nunca
como cero hallazgos.

## Escenarios que se suman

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

## Cambios en Concerns

- Reemplaza "Sesiones que gastan tokens sin aportar quedan fuera de REQ-4" por: "REQ-12 une el
  turno, no la sesión, con lo que dejó; un turno que solo lee o piensa para el siguiente puede
  figurar sin acción aunque haya servido."
- Suma: "Los umbrales para sacar o abaratar un paso siguen siendo de Denis: la enmienda mide, no
  juzga."
- Suma: "La retrospectiva (REQ-13) gasta tokens; cada corrida pide OK antes."
- Suma: "Los datos de REQ-9 existen desde la enmienda en adelante; los runs anteriores quedan sin
  datos salvo que se carguen a mano desde `avance.md`."

## Entrada en `## Cambios` del spec

- <fecha del OK>: suma REQ-9 a REQ-13 para probar si el gasto de tokens vale (Denis,
  `msg_7e96ffea8a1a` y la respuesta a esta enmienda).

## Contradicción a resolver

El spec raíz ya tiene 650 palabras, el tope de `ai-native-sdlc`. Con la enmienda pasa a unas
1.000. Opciones: subir el tope para este spec, abrir una feature `intent/valor-tokens/` con su
propio spec (mismo texto) o compactar el spec actual.
