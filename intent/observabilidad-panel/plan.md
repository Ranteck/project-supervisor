# Plan: por qué está cerrada cada pestaña y si te toca algo (desde spec.md 2026-12-24 e intent.md 2026-12-24)
Estado: aceptado · Firmó: Denis (`msg_a1b7b1e8ceb3`, a)

**Contrato.** Campos nuevos y opcionales en el JSON de `estado`; sin ellos, el panel queda como hoy; uno inválido se descarta. Con
`--pregunta` no van.
- En `caidos`, `suspendidos` y `dormidas`: `waiting`, el texto; `te_toca: true`, solo si le toca a Denis; `waiting_msg`, el `msg_…` que nombra;
  `waiting_at`, la hora ISO del motivo, solo con la regla 3b.
- En `en_espera`: `te_toca` y, con él, `waiting_msg`. En dos listas, mismo texto y marca.

**`waiting`**, lo primero que valga, con los largos de hoy:
1. Lo más viejo entre las preguntas del run sin contestar o en conflicto (textos de hoy) y, cerrada o dormida, las que tienen un `Re:` con
   `read` 0: «Nadie leyó tu respuesta, hay que reabrir el trabajo: <pregunta>». Lleva `te_toca` y « (y N más)». Cada pregunta cuenta una vez; no
   cuentan las `decisión:`, ni las reemplazadas, anuladas o resueltas. Sin `read`, se da por leída.
2. Otra contestada con otro texto: como hoy, sin marca.
3. «Espera <motivo>»: a) si se sabe desde cuándo está quieta la pestaña, la regla de hoy; b) cerrada, o dormida sin ese dato o que figura
   trabajando, la última `espera:` sin completar, si el orquestador no mandó después mensajes ni tareas. El orquestador son los
   handles de sus altas y el pane de la última; una tarea sin autor cuenta como suya.
4. «No avisó qué espera».

## Archivos que cambian (existen)
- `estado`, en `supervisar/skills/supervisar/scripts/` y `supervisar-orca/scripts/` (iguales).
- `supervisar-orca/`: `src/protocol.ts`, `src/fuentes.ts`, `src/panel.tsx`, `src/panel.check.ts`, `README.md`.
- `supervisar/skills/supervisar/`: `SKILL.md`, `assets/resumen.md`; `supervisar/tests/escenarios.md`; `supervisar/orca-catalog.json`.
- Tests: `test_estado.py`, `test_skill.py`, `worker.test.ts`, `panel.test.tsx`.

## Tests a escribir
| Test | REQ que cubre |
| --- | --- |
| Cerrada, suspendida (también despertada) y dormida, con motivo y sin él; mismo texto en dos listas. Dormida sin agente: dice el motivo (cambia un test de hoy) | REQ-1 |
| Opción válida y texto libre, `read` 0 y 1, cerrada, dormida y abierta; conflicto sin leer, cuenta 1; anulada o reemplazada, sin marca | REQ-2 |
| Respuesta sin leer y pregunta, en ambos órdenes: la más vieja y «1 más», sin repetirla; en un caído, la contestada con otro texto sale como contestada | REQ-3 |
| Títulos con marcas, plegados y abiertos; sin marcas | REQ-4 |
| Después del motivo: mensaje, tarea o alta del orquestador, no vale; `worker_done` o tarea de un worker, vale; otra `espera:`, gana la nueva; hora correcta | REQ-5 |
| `SKILL.md` trae las dos reglas; escenario con los dos casos | REQ-6, REQ-7 |
| Mismos datos en texto y JSON, con sección «Orquestadores suspendidos» | REQ-8 |
| Mismos grupos, contador, `blocked`, vigía y guardia | REQ-9 |
| `estado` sin los campos, o con uno inválido: el panel queda igual | REQ-10 |
| Con algún grupo, un solo título «Trabajos quietos» y los grupos adentro del recuadro; sin ninguno, ni título ni recuadro; las preguntas, afuera | REQ-11 |
| Títulos y descripciones exactos, con cantidad y «te toca N» | REQ-12 |

## Orden de trabajo
En paralelo, un worktree cada uno, test primero.
1. `estado` y `resumen.md` (REQ-1 a REQ-3, REQ-5, REQ-8, REQ-9). Los caídos conservan `free_text`; el texto muestra esa respuesta.
2. Panel (REQ-1 a REQ-4, REQ-9, REQ-10): `fuentes.ts` pasa los campos (dos listas en su Python) y los valida. La fila: insignia «Te toca»,
   texto y hace cuánto; su lista omite `waiting_msg` y rotula «contestada» la que trae `free_text`. Títulos: « · te toca N».
3. Regla en `SKILL.md`, «Si reportás a uno», y su escenario (REQ-6, REQ-7). Antes de cerrar sin terminar, salvo traspaso, el último aviso es
   `espera:`, o una pregunta si depende de Denis. Un link o comando para Denis va como `pregunta:`, con qué hacer y
   opciones «a) Hecho · b) No pude», sin secretos.
4. Recuadro y nombres (REQ-11, REQ-12), después de los tres: `panel.tsx`, sus tests y el README. Encargo: `notas/arreglo-grupos.md`.

## Riesgos
- `intents-sin-arrancar` y `preguntas-al-panel` tocan estos archivos, no su lógica: quien integra después resuelve y refija el release.

## Entrega y vuelta atrás
Antes de la prueba final: `main` integrado; adversario; `/code-review medium`; `/pr-review-toolkit:review-pr tests errors comments types`;
concilio de la regla; audits `impeccable`, `unslop` y `unslop-anything`; release en el catálogo. Al integrar: `freno`, con OK de Denis.
Después del merge: `orca plugin update` y `restart` (`CLAUDE.md`, «Entrega»); `claude plugin update` en los dos perfiles y `freno instalar`.
Comprobación: `contentHash` del catálogo; una cerrada muestra su motivo y otra, la marca.
Señal para volver atrás: `estado` falla, o algo no se reabre o deja de verse.
Cómo deshacer: `git diff --binary <previo> <nuevo> | git apply -R --index`, commit `revert: observabilidad-panel`, push, esos pasos.

## Prueba
`supervisar/tests`, `tests/*.sh`, `orca plugin test` y `check` en `supervisar-orca/`: exit 0. `correr-escenario`. Capturas a 320 px.
