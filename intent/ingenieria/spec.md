# Spec: ingenieria (desde intent.md 2026-12-16)
Estado: borrador

## Enfoques
Elegido (`msg_4af0ff7f5b7e`, a): sumarlo a las skills existentes, donde cada paso ya ocurre.
Descartados: tres skills nuevas y plantillas a mano. Revisión de código y depuración no entran (`msg_caa8b15abb9a`, b).

## Requisitos
- REQ-1 MUST: el plan de cada feature trae «Entrega y vuelta atrás»: pasos para que el cambio
  llegue a uso, antes de la prueba final y después del merge; cómo comprobar que llegó; la señal
  que obliga a volver atrás, fijada antes de entregar, y cómo deshacer. Si no aplica, dice por
  qué. Origen: Resultado esperado, «checklist de entrega … Con rollback».
- REQ-2 MUST: la prueba final falla si esa sección falta o si un paso previo no está hecho. Los
  previos son estado del repo, comprobable en el commit; lo que cambia la máquina va después del
  merge. Origen: ídem, «antes de la prueba final».
- REQ-3 MUST: con la prueba final aprobada, el orquestador mergea y, antes de la limpieza, hace
  los pasos posteriores y su comprobación, y lo anota en `avance.md`. Si aparece la señal,
  deshace según el plan, lo anota y pregunta antes de cerrar. Origen: ídem, «después del merge».
- REQ-4 MUST: el `CLAUDE.md` del repo describe su entrega: fijar el release, `orca plugin update`
  y `restart`, comprobar el `contentHash` y cómo deshacer. Origen: ídem.
- REQ-5 MUST: cada decisión cara de revertir (límites entre componentes, contratos, modelos de
  datos, tecnología nueva) que el spec o el repo no resuelven queda en un registro (ADR) en la
  carpeta del intent: contexto, opciones con pros y contras, elegida y por qué, consecuencias,
  quién decidió y estado. Origen: «Un formato fijo para registrar las decisiones (ADR)».
- REQ-6 MUST: la revisión de cierre lista la deuda técnica que el intent dejó o encontró, con
  tipo, impacto, riesgo y esfuerzo (1 a 5); el orquestador la suma a `intent/deuda.md` sin
  repetir, ordenada por (impacto + riesgo) × (6 − esfuerzo). Origen: «revisión periódica de
  deuda técnica … al cerrar cada intent»; destino, `msg_2e018a3086c7`, a.
- REQ-7 MUST: un ítem de deuda se vuelve intent solo cuando Denis lo elige, y entonces apunta a
  ese intent. Origen: ídem.
- REQ-8 SHOULD: `estado` muestra cuántos ítems de deuda sin intent hay y los tres de mayor
  prioridad. Origen: ídem.
- REQ-9 MUST: nada depende del plugin `engineering`. Origen: Restricciones.

## Capacidades y escenarios
### Entrega (REQ-1 a REQ-4)
- GIVEN un plan sin «Entrega y vuelta atrás» WHEN corre la prueba final THEN falla y lo dice.
- GIVEN una feature que toca `supervisar-orca/` sin volver a fijar el pin WHEN corre la prueba
  final THEN falla por ese paso.
- GIVEN merge, `update` y `restart` hechos WHEN el `contentHash` instalado no coincide THEN el
  orquestador deshace, lo anota y pregunta antes de cerrar.
- GIVEN «no aplica: solo docs» WHEN corre la prueba final THEN no falla por eso.

### Decisiones (REQ-5)
- GIVEN una decisión sobre un contrato WHEN se toma THEN existe su registro completo y
  «Enfoques» remite a él.

### Deuda (REQ-6 a REQ-8)
- GIVEN dos ítems hallados, uno ya listado WHEN el orquestador los suma THEN la lista gana uno y
  queda ordenada.
- GIVEN cinco ítems, uno con intent WHEN corre `estado` THEN muestra «4» y los tres primeros.

## A cargo del constructor
Nombres de plantillas, el paso exacto de cada skill y el formato de las líneas de deuda.
Decisión del orquestador: el merge entra en el cierre de `supervisar`; los registros previos
no se migran.

## Concerns
- Volver atrás es un `revert` en `main`: dispara los espejos, sin borrar historia.
- `estado` lee la carpeta principal: la deuda de una rama se ve recién tras el merge.
- La lista no se poda sola; dos ramas que la cambian chocan en el merge.
- Esta feature cambia `estado`, copiado en `supervisar-orca/`: estrena su propio checklist.
