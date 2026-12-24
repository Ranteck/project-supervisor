# Respuesta de Fable: por dónde viaja el motivo de espera

Modelo: claude-fable-5-2 · 2026-12-24 · solo lectura (no toqué código, spec ni reglas).

## Decisión
1. **Canal: C**, tarea `espera: <motivo>` en el run propio. Es el único canal que es por run, trae fecha, no
   despierta al supervisor y que `estado` ya lee. B no trae fecha y sin fecha el punto 3 no se puede resolver.
2. **Deducir solo la pregunta abierta.** Un `pregunta:` es un aviso del propio orquestador, con sus palabras y con
   cierre exacto (deja de estar abierta al responderla): mostrarlo no inventa nada. **Sacá la deducción «espera que
   termine <título>»**: una tarea despachada sin terminar no prueba que el orquestador espere eso (puede esperar otra
   cosa, o el worker murió), y la fila le diría a Denis que no hace falta despertarla justo cuando hace falta. Eso sí
   es inventar. Si hay pregunta abierta y motivo avisado a la vez, gana la pregunta: es lo que le pide algo a Denis.
3. **Vigencia por una sola comparación, sin depender de que el orquestador borre nada.** Vale la última tarea
   `espera:` del run, no completada, si `created_at >= stateStartedAt − margen` del agente del orquestador, y solo
   mientras ese agente no esté `working`. Un lado solo: si se creó después de quedar quieto, vale. Margen: una
   constante con nombre (propongo 5 min).

## Qué cambiaría de tu elección
- **La regla del orquestador queda en un comando, no dos.** Con la comparación de 3, completar la tarea al retomar
  no hace falta para que el motivo deje de verse (mientras trabaja no se muestra; al volver a quedar quieto, la fecha
  vieja lo descarta). Una tarea completada se toma como motivo retirado, pero no se exige. Menos regla que olvidar.
- **El estado se lee del agente, no del worktree.** `estado` hoy usa `tree["status"]`, que es el agregado: ahora
  mismo este worktree figura `working` por mi pestaña mientras el orquestador está `done`. Hay que tomar la fila de
  `agents[]` cuyo `paneKey` es el `sender_pane_key` del alta (o cuyo `address` es su terminal vigente).
- Usar el `state` de arriba de la fila, no `mainAgent.state`: el supervisor figura `working` arriba y `done` en
  `mainAgent` mientras monitorea; para «quieto» vale el de arriba.

## Riesgos y cómo comprobarlos
- **Formato de fecha.** La tarea trae `created_at: "2026-12-24 13:15:46"` (sin zona, con espacio) y `stateStartedAt`
  es epoch en ms. Si se interpreta como hora local, todo motivo queda 3 h viejo. Test con ese formato exacto, leído
  como UTC (`completed_at` de la misma tarea trae `Z` y coincide).
- **Margen.** Un motivo viejo se sigue mostrando si el trabajo retomó y volvió a quedar quieto dentro del margen
  desde que avisó; uno bueno se pierde si el orquestador avisa y sigue trabajando más que el margen. La regla dice
  «avisá como último paso del turno». Tests en los dos bordes. Lo doy como riesgo aceptado: el error es acotado y el
  segundo cae del lado honesto («No avisó qué espera»).
- **Tareas `espera:` pendientes que se acumulan en el run.** Comprobar en un run descartable que no cambian el
  avance, el cierre ni la prueba final (`task_status` las ignora, medido; lo que haga Orca con ellas, no).

## Qué no pude verificar
- Si `stateStartedAt` se renueva en cada turno de una pestaña aislada, también en turnos muy cortos. Si Orca se
  pierde un turno corto, un motivo viejo seguiría vigente. Probarlo con un turno de un solo comando.
- Si despertar una pestaña dormida cambia `stateStartedAt` sin que el agente haga un turno. Si lo cambia, la fila
  pasaría a «No avisó qué espera» al despertarla. Medí que una pestaña dormida conserva su fila con `state` y
  `stateStartedAt` (p. ej. `orq-conexion-simple`), no qué pasa al despertarla.
- No leí el código del daemon para ninguna de las dos.

## Descartes
- Leer el motivo del último mensaje del agente (`lastAssistantMessage`): sería cero comandos y sin problema de
  vigencia, pero en las pestañas aisladas viene `null` (medido en los dos orquestadores abiertos).
- A, B y D, por lo que dice la consulta.

## Efecto en el borrador de spec
Los requisitos no cambian; hay que tocar tres cosas:
- **REQ-3**: agregar el borde aceptado (el motivo viejo puede reaparecer solo si el trabajo vuelve a quedar quieto
  dentro del margen desde que avisó), o el escenario «Retoma o no avisa» promete más de lo que el diseño da.
- **Definición de «Quieto»**: decir que es el estado del agente del orquestador, no el de la carpeta de trabajo.
- **Concerns**: sumar el formato de fecha y las dos comprobaciones pendientes de `stateStartedAt`.
REQ-2 y REQ-5 ya coinciden con la decisión de 2 (solo la pregunta abierta se deduce).

## Reenvío (2026-12-24): esperar con algo corriendo de fondo
- **Opción a.** b muestra un motivo viejo mientras el agente trabaja, contra «cuando retoma, el motivo viejo deja de
  verse»; c vuelve a depender de que el orquestador se acuerde. El caso que a no cubre no le pide nada a Denis.
- **Corrijo mi respuesta:** quieto es `mainAgent.state` distinto de `working` (sin `mainAgent`, el `state` de arriba).
- **La hora sale del mismo lado**: medí hoy que las dos difieren. `sup-trading-engine_v3`, `done` en las dos: arriba
  `1797997733457`, `mainAgent` `1798080273343` (23 h después). Con la de arriba, un motivo de esas 23 h valdría sin
  serlo. Comparar contra la más reciente de las dos (en otra fila la de arriba es 60 s posterior).
- **Spec:** «Quieto» pasa a esa definición. Agregar el límite: en una pestaña aislada, quien espera con un comando o
  monitor de fondo figura trabajando y su motivo no se ve hasta que termina. Recorta «dormido o no» del intent:
  que Denis lo vea al presentarle el spec. Concerns: si lo de fondo no termina nunca, la fila queda trabajando.
- **Sin verificar:** no repetí tu medición del `sleep`, ni sé por qué la hora de arriba quedó vieja en esa fila.
