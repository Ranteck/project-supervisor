# Reenvío a Fable (único, 8.3): esperar con algo corriendo de fondo

Es sobre tu respuesta `fable-canal-respuesta.md`, punto 3 («vale el `state` de arriba»). Solo lectura.

**Dato que no tenías**, medido el 2026-12-24 a las 10:33 en una pestaña aislada (Claude Code 2.1.358): el agente lanzó
`sleep 20` en segundo plano y terminó el turno a los 2 s. Orca dijo `working` en `state` y en `mainAgent.state` hasta que
terminó el `sleep` y el agente contestó; recién ahí pasó a `done`, con `stateStartedAt` nuevo. En una pestaña común
(el supervisor) `state` da `working` con `workingMode: monitoring`, pero `mainAgent.state` da `done`.

**Consecuencia:** un orquestador que espera con un comando o un monitor de fondo no figura quieto, y su motivo no se
ve. Esperar workers de Orca no usa nada de fondo, así que ese caso, el más común, anda.

**Opciones:**
- **a. Aceptar el límite** en las aisladas y usar `mainAgent` donde lo distingue. Al terminar lo de fondo, el agente
  retoma solo: Denis no tiene que hacer nada. Es lo más chico y es mi elección.
- **b. Mostrar también el motivo de uno `working`** si se avisó después de `stateStartedAt`. Cubre el caso, pero al
  retomar por lo de fondo la hora no cambia y el motivo viejo se ve mientras trabaja, contra el intent.
- **c. b, más exigir que el orquestador complete la tarea al retomar.** Vuelve a depender de que se acuerde.

**Respuesta:** agregala al final de `fable-canal-respuesta.md`, en diez líneas como máximo: cuál, por qué y si cambia el
spec. No commitees. Avisá con:
`orca orchestration send --to run:run_1f7ed11f4ff3 --type question --subject "reenvío canal: listo" --body "intent/dormidas-motivo/consultas/fable-canal-respuesta.md"`
