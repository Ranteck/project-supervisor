# Spec: por qué está cerrada cada pestaña y si te toca algo (desde intent.md 2026-12-24)
Estado: borrador

Primera entrega; la línea de tiempo va aparte. «Trabajo»: un intent abierto con su orquestador. Sin otra aclaración, el origen
es Resultado, primera entrega.

## Requisitos
- REQ-1 MUST: cada fila de «Pestaña cerrada», «Suspendido» y «Dormida» dice qué espera el trabajo, como «En espera»: «Espera tu
  respuesta: …», «Espera <motivo>» o «No avisó qué espera». Origen: "por qué están las pestañas cerradas".
- REQ-2 MUST: lleva la marca «Te toca» si hay una pregunta sin contestar o en conflicto, o una respuesta de Denis que el
  orquestador no leyó. También en «En espera». Un motivo, o su falta, no la lleva. Origen: "si le toca hacer algo".
- REQ-3 MUST: lo que le toca a Denis gana sobre el motivo; la fila nombra lo más viejo y cuántos más hay. Origen: "la fila lo marca y dice qué".
- REQ-4 MUST: el título de cada grupo, aun plegado, dice cuántas filas llevan la marca. Origen: "si le toca hacer algo".
- REQ-5 MUST: en esos tres grupos, el motivo es el último avisado y dice hace cuánto. Si después el trabajo mandó mensajes o creó
  tareas, no vale: «No avisó qué espera». Origen: "no se inventa uno".
- REQ-6 MUST: un orquestador que cierra su pestaña sin terminar el intent, salvo en un traspaso, avisa antes por qué. Origen: "el
  último motivo que avisó".
- REQ-7 MUST: si Denis tiene que abrir un link o correr un comando, el orquestador lo manda como pregunta, con qué hacer y cómo decir que
  está hecho, sin secretos. Origen: "correr un link, por ejemplo, o un script".
- REQ-8 MUST: `estado` informa lo mismo, en texto y en JSON. Origen: Usuarios, "`estado`".
- REQ-9 MUST: no cambian qué entra en cada grupo, qué se puede reabrir, el contador, cómo se contesta, ni los avisos del vigía y la
  guardia. Origen: Restricciones, "No rompe", y `msg_0fa12f22a62f`, a.
- REQ-10 MUST: con un `estado` anterior, el panel muestra las filas como hoy. Origen: Restricciones, "No rompe".

## Escenarios
### Cerrada en pausa (REQ-1, REQ-5, REQ-6, REQ-8)
- GIVEN un orquestador que avisó por qué paraba y cerró su pestaña hace 3 horas
- WHEN Denis abre el grupo o corre `estado`
- THEN lee ese motivo, de hace 3 horas, sin la marca

### Te toca correr algo (REQ-2, REQ-3, REQ-4, REQ-7)
- GIVEN un trabajo dormido o cerrado que pidió correr un script y además avisó un motivo
- WHEN Denis mira el panel
- THEN el título del grupo plegado dice que una le toca y, al abrirlo, la fila tiene la marca y el pedido

### Respuesta sin leer (REQ-2)
- GIVEN un trabajo cerrado con una respuesta que nadie leyó
- WHEN Denis mira la fila
- THEN ve la marca y que hay que reabrirlo para que la lea

### Sin motivo vigente (REQ-5)
- GIVEN un trabajo que avisó, siguió y se cayó, y otro que nunca avisó
- WHEN Denis mira sus filas
- THEN las dos dicen «No avisó qué espera», sin la marca

### Como hoy (REQ-9, REQ-10)
- GIVEN un trabajo caído con motivo, o un `estado` anterior
- WHEN pasa el vigía, o Denis abre el panel
- THEN el aviso, el contador y las filas son los de hoy

## Concerns
- Un motivo no prueba que se cerró a propósito: uno que se cae mientras espera deja el mismo.
- Una pestaña cerrada no se entera de que lo que esperaba ya pasó: hay que reabrirla.
- REQ-6 y REQ-7 cambian reglas de los agentes: concilio y OK de Denis antes de integrar. Dependen de que el agente las cumpla; el
  control es de `preguntas-al-panel`, que todavía no reconoce un pedido como «corré esto».
- Si siguió sin mensajes ni tareas, puede verse un motivo viejo; por eso va la hora.
- Las preguntas de un caído siguen fuera del contador, como hoy.
