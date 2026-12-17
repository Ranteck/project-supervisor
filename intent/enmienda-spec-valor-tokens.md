# Enmienda al spec raíz: los tres cambios de Fable a REQ-9..REQ-13
Estado: borrador · Fecha: 2026-12-16 · Para: `intent/spec.md` (aceptado, `3a7059a`; no se toca hasta tu OK)

Origen: Denis aprobó (a) redactarla con los tres cambios de la consulta a Fable (`msg_f347e0b92c83`,
sección 3). Fable: "REQ-9 a REQ-13 van en la dirección correcta; tal como están, dejan sin dato a
las verificaciones más caras". Los límites siguen: umbrales de Denis y retrospectiva con su OK previo.

## Cambio 1 · Todo paso de verificación tiene su consumo

REQ-9, al final de su primera oración, suma: "… y qué otro paso también lo encontró, el commit
revisado y la clave que lo une a su consumo (dispatch, terminal de la consulta, o sesión y turno si
corrió en subagentes)."

Nuevo:
- REQ-14 MUST: el consumo de un run incluye a los workers de Antigravity, leído de su registro
  local de uso (solo números e id de dispatch, nunca el texto de las conversaciones), separa los
  subagentes del agente que los lanzó y muestra modelo y effort de cada agente. Origen: Resultado
  esperado, "tokens", "cosas que no sirven"; Fable: "sin esto, REQ-10 sale 'sin datos' justo donde
  más se gasta".

Escenario nuevo:
### Consumo de una verificación en subagentes (REQ-9, REQ-14)
- GIVEN una revisión que el orquestador corrió en subagentes y un arreglo hecho por Antigravity
- WHEN Denis pide las métricas del run
- THEN la revisión figura con sus tokens, fuera de "orquestador" y de "sin tarea", y el arreglo con
  los suyos, con modelo y effort

## Cambio 2 · Comparar solo lo comparable

REQ-10 queda: "por run y en el resumen por rango, cada paso de verificación muestra sus hallazgos
confirmados por severidad, su costo en dólares de lista con los tokens al lado, el cociente entre
ambos, sus hallazgos únicos y sus escapes. Un hallazgo cuenta si alguien distinto del revisor lo
confirmó en el código; es único si ningún otro revisor del mismo commit lo encontró."

REQ-9 suma: "Cada arreglo enlaza al hallazgo que lo motivó; REQ-4 lo muestra como fruto de la
revisión, aparte de las vueltas evitables."

El escenario «Rendimiento de una verificación» se reemplaza (el actual compara pasos en serie: el
primero siempre parece único):
- GIVEN dos revisores del mismo commit: uno con 3 hallazgos confirmados y otro con 2, uno de ellos
  compartido
- WHEN Denis pide las métricas del run
- THEN ve 2 únicos en el primero y 1 en el segundo, cada uno con su costo en dólares de lista, sus
  tokens y el cociente

## Cambio 3 · REQ-12 deja de medir turnos sin acción

REQ-12 queda: "SHOULD: por run y en el resumen por rango, el costo por turno del supervisor y del
orquestador según tamaño de contexto, modelo y effort. Origen: Resultado esperado, 'se
desperdician'; Fable: con los datos de hoy, 23 de los 40 turnos 'sin acción' lanzaban subagentes de
revisión, y el gasto grande está en turnos con contexto o modelo caros."

El escenario «Turno sin acción» se reemplaza:
- GIVEN dos turnos del orquestador, uno con contexto chico en Opus y otro con contexto grande en Fable
- WHEN Denis pide las métricas del run
- THEN ve el costo de cada turno con su tamaño de contexto, modelo y effort

## Concerns y orden

- El Concern de REQ-12 ("une el turno, no la sesión…") se borra.
- Suma: "Con pocos runs, que un paso no encuentre nada puede ser azar: ningún paso sale solo por
  REQ-10. REQ-13 se corre para los pasos que REQ-10 deje en duda, con el OK de Denis."
- Suma: "El formato del registro de uso de Antigravity no está documentado: su consumo es un piso."
- REQ-13 suma al final: "Se aplica a los pasos que REQ-10 deje en duda."

## Entrada en `## Cambios` del spec

- <fecha del OK>: REQ-9, REQ-10, REQ-12 y REQ-13 cambian, y se suma REQ-14, según los tres
  cambios de Fable (`msg_f347e0b92c83`; aprobada en <msg de la respuesta>).
