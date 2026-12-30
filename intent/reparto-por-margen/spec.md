# Spec: reparto-por-margen (desde intent.md 2026-12-30, con la enmienda aceptada)
Estado: aceptado (Denis, 2026-12-30, `msg_4281d3563284`, a; enmendado con `msg_7995e5ed7722`, `msg_1811b7147041` y `msg_2421be98def9`, las tres a)

**Cruzada:** revisión cruzada de arquitectura, dos lanzamientos por cuenta. **Consulta:** otra pregunta a Fable. **Rutina:** lo
demás que lanza `repartir`.

## Costos y mínimos
Puntos de 5 horas / de semana (`medicion.md`; dos cruzadas, tres de integridad). Un mínimo suma lo que protege y lo que gasta
quien sale. (p): provisorio.

| | Claude personal | Codex |
| --- | --- | --- |
| Cruzada entera | 21 / 1,4 | 45 / 7 |
| Su segunda parte | 6 / 0,5 | 11 / 1 |
| Consulta | 6 / 0,5 | no aplica |
| Integridad | no aplica | 14 / 2 (p) |
| Worker bajo, medio, alto | 3 / 0,1 | 11 / 2, 17 / 3, 28 / 5 |
| **Mínimo para rutina** | **24 / 10** | **70 / 11, 76 / 12, 87 / 14** |
| **Mínimo para integridad** | no aplica | **59 / 9** |

La semana de Claude personal conserva el 10 % de Denis. Antigravity sigue con los mínimos de hoy (p).

## Requisitos
- REQ-1 MUST: cada cuenta usa sus costos, también al descontar lo recién lanzado. Origen: «lo medido en esa cuenta».
- REQ-2 MUST: la rutina sale por Claude personal o Codex solo si llegan al mínimo de la tabla. Origen: «Reserva por
  cuenta».
- REQ-3 MUST: si Sonnet alcanza, primero Claude personal; si no llega, la que más semana libre tenga para el tiempo que falta
  hasta renovarse. Las desconocidas, al final. Origen: «Elección».
- REQ-4 MUST: un concilio común respeta la reserva; si Codex no llega, entra Claude personal. Origen: «Preguntas
  abiertas».
- REQ-5 MUST: un modelo fijado para rutina no se sustituye y espera si no llega. Origen: «Siguen igual».
- REQ-6 MUST: una cruzada empieza si la cuenta tiene libre su costo entero; su segunda parte y una consulta, el suyo. Origen: «Prioridad».
- REQ-7 MUST: si no alcanza, no se lanza ni cambia de modelo o esfuerzo: devuelve la pregunta para Denis, con lo que
  queda. Quien lanza usa antes el respaldo Neon de la regla de Denis; la pregunta es para cuando no alcanza. Origen: «Sin
  cuota para una revisión crítica».
- REQ-8 MUST: la revisión de integridad reserva y cierra con un comando (`decisiones/1-interfaz-integridad.md`); dos a la
  vez no cuentan la misma cuota. Con lectura desconocida no arranca. Origen: «no arranca si usaría la reserva».
- REQ-9 MUST: el motivo dice qué cuentas se descartaron y por qué mínimo. Origen: «registra el motivo».
- REQ-10 MUST: `concilio` y `revision` avisan si salieron con un nivel más bajo. Origen: enmienda, punto 5.
- REQ-11 MUST: House Rules 8.4, `CLAUDE.md` global y «Sin cuota» de `repartir` cambian solo con otro OK de Denis
  sobre el texto exacto. Origen: «Cambia cuatro reglas de agentes».
- REQ-12 MUST: `adversario` sale por una familia distinta de la que implementó, si alguna llega a su mínimo; si no, sale
  igual y lo avisa. Con autor desconocido, supone Claude. Origen: «No contradice las investigaciones».

## Escenarios
- Reserva (REQ-1, 2, 3, 9): GIVEN Claude personal con 20 %, Codex con 60 % y Gemini con 80 % · WHEN se pide implementar ·
  THEN sale Gemini y el motivo nombra 24 y 76; con Claude en 30 %, Sonnet.
- Semana (REQ-3): GIVEN Claude personal sin lugar, Codex con 75 % a seis días de renovarse y Gemini con 50 % a uno ·
  WHEN se pide implementar · THEN sale Gemini.
- Concilio común (REQ-4): GIVEN Codex con 50 % y Claude personal con 60 % · WHEN se pide `concilio` · THEN salen Claude
  personal y Gemini.
- Fijado (REQ-5): GIVEN Codex con 50 % · WHEN se fija su modelo · THEN no sale y dice cuándo se renueva.
- Cruzada (REQ-6, 7): GIVEN Codex con 30 % · WHEN empieza una cruzada · THEN devuelve la pregunta; la segunda
  parte sale.
- Integridad (REQ-8): GIVEN Codex con 60 % · WHEN se piden dos reservas juntas · THEN sale una; al anularla, entra otra.
- Bajar (REQ-10): GIVEN un `concilio` que solo entra en bajo · WHEN sale · THEN lo avisa.
- Reglas (REQ-11): GIVEN el texto sin OK · WHEN se integra · THEN siguen igual.
- Otra familia (REQ-12): GIVEN un paso que implementó Sonnet y Gemini con lugar · WHEN se pide `adversario` · THEN sale Gemini;
  si solo llega Claude personal, sale Claude y lo avisa.

## Concerns
- **Orquestadores:** gastan 69 % de la cuenta de Fable y nada de esto los frena: 26 % del tiempo no habría lugar para una
  cruzada (hoy, 25 %).
- **Margen de Claude personal:** baja de 35 a 24 % en 5 horas. Con 35 hay 9 esperas, no 4, y Fable gana un punto.
- **Semana de Codex:** se renovó cinco veces antes de fecha, sin causa; si no, Gemini baja a 7 %.
- **Integridad:** 2 de cada 5 corridas esperan cuota, 3 horas de mediana y hasta 12.
- **Más esperas:** 4 de 12 fijados en Codex; en segundo plano, sin Gemini, no está medido.
