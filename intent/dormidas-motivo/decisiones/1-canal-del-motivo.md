# 1. Por dónde viaja el motivo de espera
Estado: aceptada · Fecha: 2026-12-24 · Firmó: orquestador

## Contexto
El panel tiene que decir qué espera cada trabajo quieto. Desde `aislado` no se puede escribir en el estado compartido ni
corren hooks, y un mensaje al supervisor le gasta un turno. El orquestador puede olvidarse de avisar o de borrar.

## Opciones
- **A. Mensaje `espera:` al supervisor.** Pros: sigue el protocolo y trae fecha. Contras: gasta un turno por espera.
- **B. Comentario del worktree.** Pros: no despierta a nadie y ya se lee. Contras: uno por carpeta, sin fecha.
- **C. Tarea `espera: <motivo>` en el run propio.** Pros: es por run, trae fecha, no despierta a nadie, sobrevive a un
  traspaso y `estado` ya la lee. Contras: quedan tareas pendientes en el run.
- **D. Archivo por el socket de `freno`.** Contras: agranda la parte más delicada.

## Elegida y por qué
**C**, con un solo comando como último paso del turno. Vale la última tarea `espera:` sin completar cuya fecha no sea
anterior al comienzo de la quietud menos un margen de 5 minutos, y solo mientras el agente no trabaja. Quieto es
`mainAgent.state` distinto de `working` (sin `mainAgent`, el `state` de arriba); la hora es la más reciente entre
`mainAgent.stateStartedAt` y la de arriba, que pueden diferir por horas. Así, un motivo viejo se
descarta solo. El estado sale del agente del orquestador, no de la carpeta, que mezcla todas sus pestañas.
Lo único que se deduce es la pregunta abierta, y gana sobre el motivo avisado. No se deduce «espera que termine
<tarea>»: una tarea despachada no prueba que el orquestador espere eso.
Sin verificar: si despertar una pestaña dormida cambia `stateStartedAt` sin que haya un turno; qué hace Orca con muchas
tareas `espera:` pendientes en un run; qué `state` da una pestaña frenada en un diálogo (si no es `working`, cuenta como
quieta y dice «No avisó qué espera»).

## Consecuencias
- Un motivo viejo puede reaparecer si el trabajo retoma y vuelve a quedar quieto dentro de los 5 minutos.
- Orca corta el título de la tarea a 80 caracteres (medido el 2026-12-24): el título solo la identifica y el motivo entero
  va en su `spec`, que `task-list --full` trae completo.
- `created_at` de la tarea viene sin zona y es UTC; `stateStartedAt` es epoch en milisegundos.
- Depende de que Orca renueve `stateStartedAt` en cada turno. Medido el 2026-12-24 en una pestaña aislada, con un turno
  de una palabra.
- Las tareas `espera:` no pueden cambiar avance, cierre ni métricas: `medidas.py:1054` cuenta como tarea toda la que no
  sea un paso. Va con test en el plan.
- Recorta el intent («dormido o no»): una aislada que espera con un comando o monitor de fondo figura `working` y su
  motivo no se ve hasta que termina. Se acepta porque al terminar retoma sola, y esperar workers de Orca no usa nada de
  fondo. Si lo de fondo no termina nunca, queda como trabajando. Mostrárselo a Denis en el cierre.

## Cómo revertirla
Revertir el cambio neto del intent. Las tareas `espera:` que queden en los runs no molestan: `estado` las ignora.

## Quién decidió
Fable 5.2, como arquitecto (`consultas/fable-canal-respuesta.md`, con su reenvío), sobre la propuesta del orquestador.
