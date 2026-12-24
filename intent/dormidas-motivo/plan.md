# Plan: qué espera cada trabajo (desde spec.md 2026-12-24 e intent.md 2026-12-23)
Estado: aceptado · Firmó: orquestador · Revisión: ctx_bdf4c19ef5be

**Contrato** (diseño en `decisiones/`). Un campo nuevo y opcional en el JSON de `estado`: `en_espera`, lista de
`{run, intent, waiting}`, con el texto ya armado. No cambian `dormidas`, `FallenRow` ni `reabrir.ts`.

**Aviso.** `orca orchestration task-create --run <run> --task-title 'espera: <motivo>' --spec '<motivo>'`. `estado` la reconoce por el
título y lee el motivo del `spec`: Orca corta el título a 80.

**Quién entra.** Los filtros de `dormidas` (run abierto, última alta, sin reemplazo, pestaña viva por handle o
`sender_pane_key`), dormida o no. Su agente es el de `agents[]` de `worktree ps` con ese `paneKey`. Si `mainAgent.state` (o
`state`, si falta) es `working`, no entra; despierta y sin agente a la vista, tampoco.

**`waiting`**, lo primero que valga, en una línea, pregunta o motivo hasta 200 caracteres:
1. Sin contestar o en conflicto, la más vieja: «Espera tu respuesta: <pregunta>» o «Espera que elijas cuál de tus
   respuestas vale: <pregunta>». Si hay más, « (y N más)».
2. Solo contestadas con otro texto: «Espera que el orquestador lea tu respuesta a: <pregunta>».
3. «Espera <motivo>», de la tarea `espera:` más nueva sin completar, creada como mucho 5 minutos antes de quedar
   quieto (la más reciente de las dos `stateStartedAt`).
4. «No avisó qué espera».

## Archivos que cambian (existen)
- `estado`, en `supervisar/skills/supervisar/scripts/` y `supervisar-orca/scripts/` (copias iguales); `medidas.py`.
- `supervisar-orca/`: `src/protocol.ts`, `src/fuentes.ts`, `src/panel.tsx`, `src/panel.check.ts`, `README.md`.
- `supervisar/skills/supervisar/`: `SKILL.md`, `assets/resumen.md`; `supervisar/tests/escenarios.md`, `supervisar/orca-catalog.json`.
- Tests: `test_estado.py`, `test_medidas.py`, `test_skill.py`, `worker.test.ts`, `panel.test.tsx`.

## Tests a escribir
| Test | REQ que cubre |
| --- | --- |
| Quieto con motivo, despierto y dormido: mismo `waiting` en texto y JSON | REQ-1, REQ-6 |
| `en_espera` llega de un `estado` falso al panel: nombre y texto, nada para tocar | REQ-1 |
| Pregunta y motivo; una contestada con otro texto y dos sin contestar; conflicto; solo la contestada | REQ-2 |
| Trabajando, no sale; `mainAgent` `done` con `state` `working`, sale; otro agente no lo tapa | REQ-1, REQ-3 |
| Motivo 5 min anterior a la quietud, vale; 5 min y 1 s, no; `created_at` sin zona es UTC, con otra zona local; completada, no vale; título cortado, motivo entero | REQ-3 |
| En ambos órdenes: con dos `stateStartedAt` distintas, decide la mayor; con dos `espera:` sin completar, la más nueva | REQ-3 |
| Sin motivo, o dormido sin agente a la vista: «No avisó qué espera» | REQ-4 |
| `SKILL.md` trae el comando, en los dos niveles; escenario: lanza workers y avisa al final | REQ-5 |
| «Dormida» queda igual, también con `blocked`; sin `en_espera`, todo como hoy | REQ-7 |
| Cerrado o sin pestaña, no entra; pausado con pestaña, sí | REQ-8 |
| Mismo contador y mismo «Nadie te necesita» | REQ-9 |
| `espera:` no cambia avance, cierre ni métricas | REQ-6 |

## Orden de trabajo
En paralelo, test primero.
1. `estado` y `medidas.py` (REQ-1 a REQ-4, REQ-6 a REQ-8). Se arma después de las preguntas; en el texto y en
   `resumen.md`, sección «En espera»; el evento final la cuenta.
2. Panel (REQ-1, REQ-7, REQ-9): `fuentes.ts` valida y pasa el campo; grupo plegable «En espera · N», antes de «Pestaña
   cerrada».
3. Regla en `SKILL.md`, «Si reportás a uno», y su escenario (REQ-5). Si el orquestador (no sus workers) termina el turno esperando
   algo ajeno a Denis, el último comando es el aviso, p. ej. «hasta que finalice la revisión», sin secretos ni datos personales.
   Lo de Denis va como `pregunta:`.

## Riesgos
- Despertar o cerrar un diálogo puede renovar la hora: «No avisó qué espera».
- Las `espera:` se acumulan: la prueba final crea 30.

## Entrega y vuelta atrás
Antes de la prueba final: `main` integrado; adversario; `/code-review medium`;
`/pr-review-toolkit:review-pr tests errors comments types`; audits `impeccable`, `unslop` y `unslop-anything`; release en el catálogo.
Al integrar: `freno`, con OK de Denis.
Después del merge: en la principal, `orca plugin update` y `restart` de `local.supervisar-orca`; `claude plugin update` en los dos
perfiles y `freno instalar`.
Comprobación: `contentHash` del catálogo; un orquestador avisa, se ve y, al retomar, sale.
Señal para volver atrás: `estado` falla, una dormida no despierta o una pregunta deja de verse.
Cómo deshacer: `git diff --binary <previo> <nuevo> | git apply -R --index`, `git commit -m "revert: dormidas-motivo"`, push,
esos pasos y hash previo.

## Prueba
`supervisar/tests`, `tests/*.sh`, `orca plugin test` y `check` en `supervisar-orca/`: exit 0. `correr-escenario`. Captura del grupo a 320 px.
