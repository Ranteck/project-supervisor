# Spec: por qué está cerrada cada pestaña y si te toca algo (desde intent.md 2026-12-24)
Estado: borrador

Primera entrega; la línea de tiempo va aparte. «Trabajo»: un intent abierto con su orquestador. «Te toca»: el trabajo no sigue hasta que
Denis conteste o haga algo. Origen de los REQ: Resultado esperado, primera entrega, salvo donde se aclara.

## Requisitos
- REQ-1 MUST: cada fila de «Pestaña cerrada», «Suspendido» y «Dormida» dice qué espera el trabajo, con las palabras que ya usa «En
  espera»: «Espera tu respuesta: …», «Espera <motivo>» o «No avisó qué espera». Origen: "por qué están las pestañas cerradas".
- REQ-2 MUST: la fila lleva la marca «Te toca» si hay una pregunta sin contestar o en conflicto, o una respuesta de Denis
  que el orquestador no leyó. También en «En espera». Un motivo avisado o su falta no la llevan. Origen: "saber si por ahí tengo que hacer algo yo".
- REQ-3 MUST: lo que le toca a Denis gana sobre el motivo: la fila nombra lo más viejo y cuántos más hay. Origen: "la pregunta que espera respuesta".
- REQ-4 MUST: con el grupo plegado, su título dice cuántas filas llevan la marca. Origen: "yo no sabía que tenía que hacer algo".
- REQ-5 MUST: sin pestaña o dormido, el motivo es el último que avisó y la fila dice hace cuánto. Si después el trabajo mandó
  mensajes o creó tareas, ese motivo ya no vale y dice «No avisó qué espera». Origen: "no se inventa uno".
- REQ-6 MUST: un orquestador que cierra su pestaña sin terminar el intent avisa antes por qué la cierra. En un traspaso no hace falta.
  Origen: "el último motivo que avisó".
- REQ-7 MUST: si Denis tiene que abrir un link, correr un comando o hacer algo a mano, el orquestador lo manda como pregunta, con qué
  hacer y cómo avisar que está hecho, sin secretos. Origen: "correr un link, por ejemplo, o un script".
- REQ-8 MUST: `estado` informa lo mismo que el panel, en su texto y en su JSON. Origen: Usuarios, "`estado`".
- REQ-9 MUST: no cambian qué trabajos entran en cada grupo, qué se puede reabrir, el contador, cómo se contesta, ni los avisos
  del vigía y la guardia. Origen: Restricciones, "No rompe las preguntas ni el vigía", y `msg_0fa12f22a62f`, a.
- REQ-10 MUST: con un `estado` anterior, el panel muestra las filas como hoy, sin fallar. Origen: Restricciones, "No rompe".

## Escenarios
### Cerrada en pausa (REQ-1, REQ-5, REQ-6, REQ-8)
- GIVEN un orquestador en pausa que avisó por qué y cerró su pestaña hace 3 horas
- WHEN Denis abre el grupo o corre `estado`
- THEN lee el mismo motivo, avisado hace 3 horas, sin la marca

### Te toca correr algo (REQ-2, REQ-3, REQ-4, REQ-7)
- GIVEN un trabajo dormido o cerrado que pidió correr un script y además avisó un motivo
- WHEN Denis abre el panel, con el grupo plegado
- THEN el título dice que una fila le toca; al abrirlo, ve la marca y el pedido en lugar del motivo

### Respuesta sin leer (REQ-2)
- GIVEN un trabajo cerrado con una respuesta de Denis que nadie leyó
- WHEN Denis mira la fila
- THEN ve la marca y que hay que reabrirlo para que la lea

### Motivo viejo o ninguno (REQ-5)
- GIVEN un trabajo que avisó un motivo, siguió trabajando y se cayó, y otro que nunca avisó
- WHEN Denis mira sus filas
- THEN las dos dicen «No avisó qué espera», sin la marca

### Como hoy (REQ-9, REQ-10)
- GIVEN un trabajo caído con un motivo avisado
- WHEN pasan el vigía y la guardia
- THEN avisan igual que hoy, y el contador no cambia

## Concerns
- Un motivo no prueba que se cerró a propósito: un orquestador que se cae mientras espera deja el mismo.
- Si lo que esperaba ya pasó, la fila no lo sabe: una pestaña cerrada no se entera, y hay que reabrirla.
- REQ-6 y REQ-7 cambian reglas de los agentes: concilio y OK de Denis antes de integrar. Dependen de que el agente las cumpla; el
  control de que no se olvide es de `preguntas-al-panel`, que hoy no reconoce un pedido sin «?» como «corré esto».
- Si el trabajo siguió sin mandar mensajes ni crear tareas, puede verse un motivo viejo; por eso va la hora.
- Las preguntas de un trabajo caído siguen fuera del contador, como hoy; las muestra el título del grupo.
