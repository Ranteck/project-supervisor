# Plan: qué espera cada trabajo (desde spec.md 2026-12-23 e intent.md 2026-12-23)
Estado: borrador · VENCIDO: es de la versión completa; se rehace sobre el spec nuevo y `decisiones/2-lista-de-solo-lectura.md`

Diseño: `decisiones/1-canal-del-motivo.md`.

**Contrato**, con campos opcionales; el texto lo arma `estado`:
- `dormidas` suma `waiting` (texto).
- Lista nueva `quietas`: los quietos despiertos, con los campos de `dormidas`.
- El Python embebido de `fuentes.ts` descarta lo que no nombra: suma los dos.
- Aviso: `task-create --run <run> --task-title "espera: <motivo>" --spec "<motivo>"`. `estado` la reconoce por el título
  (Orca lo corta a 80) y lee el motivo del `spec`.

**`waiting`**, lo primero que valga:
1. Sin contestar o en conflicto, la más vieja: «Espera tu respuesta: <pregunta>» o «Espera que elijas cuál
   de tus respuestas vale: <pregunta>». Si hay más, « (y N más)».
2. Solo contestadas con otro texto: «Espera que el orquestador lea tu respuesta a: <pregunta>».
3. Motivo vigente: «Espera <motivo>», en una línea, hasta 200 caracteres.
4. «No avisó qué espera».

## Archivos que cambian (existen)
- `estado`, en `supervisar/skills/supervisar/scripts/` y `supervisar-orca/scripts/` (copias iguales); `medidas.py`.
- `supervisar-orca/src/`: `protocol.ts`, `fuentes.ts`, `worker.ts`, `panel.tsx`, `panel.check.ts`; su `README.md`.
- `supervisar/skills/supervisar/SKILL.md`, `supervisar/tests/escenarios.md`, `supervisar/orca-catalog.json`.
- Tests: `test_estado.py`, `test_medidas.py`, `test_skill.py`, `worker.test.ts`, `panel.test.tsx`.

## Tests a escribir
| Test | REQ que cubre |
| --- | --- |
| Quieto con motivo, despierto o dormido: `waiting` igual en texto y JSON | REQ-1, REQ-6 |
| `worker.test.ts`, con un `estado` falso: `waiting` llega a `pendientes` en `quietas` y en `dormidas`; las dos filas lo muestran | REQ-1 |
| Orden: pregunta y motivo; vieja con otro texto y nueva sin contestar; conflicto; varias; solo otro texto | REQ-2 |
| `working` no sale; `mainAgent` `done` con `working` arriba, sí; otro agente no lo tapa | REQ-1, REQ-3 |
| Motivo 5 min anterior a la quietud, vale; 5 min y 1 s, no; `created_at` es UTC en otra zona; la hora más nueva; completada, no vale; título cortado, motivo entero | REQ-3 |
| Sin motivo, vencido o dormida sin agente a la vista: «No avisó qué espera» | REQ-4 |
| `SKILL.md` trae el comando, en los dos niveles; escenario: lanza workers y avisa al final | REQ-5 |
| Una dormida se despierta igual, también con `blocked`; tocar una quieta con `blocked` (segundo plano, sin conversación) pide `ir-a-pestana` | REQ-7 |
| Sin pestaña (cerrado, pausado, backlog): igual que hoy; pausado con pestaña despertada (otro handle, mismo pane), quieto y no «Suspendido» | REQ-8 |
| `quietas` no cambia el contador ni «Nadie te necesita» | REQ-9 |
| `estado` sin los campos: panel como hoy | REQ-7 |
| Tareas `espera:` no cambian avance, cierre ni métricas | REQ-6 |

## Orden de trabajo
En paralelo, con test primero.
1. `estado` y `medidas.py` (REQ-1 a REQ-4, REQ-6 a REQ-8). Busca al agente por el `sender_pane_key` del alta o
   terminal vigente, en el `worktree ps` que ya lee. Despierto y sin agente a
   la vista, no se lista. Va antes que «Suspendido». El evento final cuenta `quietas`.
2. Panel (REQ-1, REQ-7, REQ-9). Grupo plegado «En espera · N»; la fila muestra `waiting` y lleva a la
   pestaña aunque tenga `blocked`. En «Dormida», `waiting` va antes de la ayuda.
3. Regla en `SKILL.md`, «Si reportás a uno» (REQ-5), con cualquier nivel. Si el turno termina esperando algo ajeno a
   Denis (también sus workers), el último comando es el aviso, p. ej. «hasta que finalice la revisión». Sin secretos ni
   datos personales; no se completa. Lo de Denis va como `pregunta:`.

## Riesgos
- Cerrar un diálogo o despertar una dormida puede renovar la hora: pasa a «No avisó qué espera».
- Aislada con algo de fondo figura trabajando.
- Muchas `espera:`: la prueba final crea 30.

## Entrega y vuelta atrás
Antes de la prueba final: `main` integrado; adversario; `/code-review medium`;
`/pr-review-toolkit:review-pr tests errors comments types`; `impeccable`, `unslop`, `unslop-anything`; release en el
catálogo.
Al integrar: `freno`, con OK de Denis.
Después del merge: en la principal, `orca plugin update` y `restart` de `local.supervisar-orca`; `claude plugin update` en los
dos perfiles; recargar las sesiones abiertas.
Comprobación: `contentHash` igual al catálogo; un orquestador avisa, su fila lo dice y, retomando, sale.
Señal para volver atrás: `estado` falla, una dormida no despierta o una pregunta deja de verse.
Cómo deshacer: `git diff --binary <previo> <nuevo> | git apply -R --index`, `git commit -m "revert: dormidas-motivo"`, push,
los pasos de arriba y hash previo.

## Prueba
`supervisar/tests`, `tests/*.sh`, y `orca plugin test` y `check` en `supervisar-orca/`: exit 0. El escenario nuevo, con
`correr-escenario`.
Capturas a 320 px de las tres filas.
