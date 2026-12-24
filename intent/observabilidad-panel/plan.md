# Plan: por qué está cerrada cada pestaña y si te toca algo (desde spec.md 2026-12-24 e intent.md 2026-12-24)
Estado: borrador

**Contrato.** Campos nuevos y opcionales en el JSON de `estado`; sin ellos, el panel queda como hoy. Con `--pregunta` no van.
- En `caidos`, `suspendidos` y `dormidas`: `waiting`, el texto; `te_toca: true`, solo si le toca a Denis; `waiting_at`, la hora ISO
  del motivo, solo sin pestaña; `waiting_msg`, el `msg_…` que nombra el texto.
- En `en_espera`: `te_toca`. Una fila que está en dos listas lleva el mismo texto y la misma marca.

**`waiting`**, lo primero que valga, con los límites de largo de hoy:
1. Lo más viejo entre las preguntas sin contestar o en conflicto (textos de hoy) y, con la pestaña cerrada o dormida, las respuestas de Denis
   con `read` 0: «Nadie leyó tu respuesta, hay que reabrirla: <pregunta>». Lleva `te_toca` y « (y N más)». Sin `read`, cuenta como leída.
2. Contestada con otro texto y ya leída: como hoy, sin marca.
3. «Espera <motivo>». Con pestaña, la regla de hoy. Sin pestaña, la última `espera:` sin completar, si después el orquestador no mandó mensajes ni
   creó tareas. El orquestador son los handles de sus altas y el pane de la última; una tarea sin autor cuenta como suya.
4. «No avisó qué espera».

## Archivos que cambian (existen)
- `estado`, en `supervisar/skills/supervisar/scripts/` y `supervisar-orca/scripts/` (copias iguales).
- `supervisar-orca/`: `src/protocol.ts`, `src/fuentes.ts`, `src/panel.tsx`, `src/panel.check.ts`, `README.md`.
- `supervisar/skills/supervisar/`: `SKILL.md`, `assets/resumen.md`; `supervisar/tests/escenarios.md`; `supervisar/orca-catalog.json`.
- Tests: `test_estado.py`, `test_skill.py`, `worker.test.ts`, `panel.test.tsx`.

## Tests a escribir
| Test | REQ que cubre |
| --- | --- |
| Cerrada, suspendida y dormida con motivo, y sin él; una dormida dice lo mismo en sus dos listas | REQ-1 |
| Opción válida y texto libre con `read` 0 y 1, con pestaña cerrada, dormida y abierta; conflicto; solo motivo, sin marca | REQ-2 |
| Respuesta sin leer más vieja que una pregunta, y al revés: nombra la más vieja y «1 más»; el panel no la repite; en un caído, la contestada con otro texto no figura como sin contestar | REQ-3 |
| Títulos con marcas, plegados y abiertos; sin marcas, como hoy | REQ-4 |
| Después del motivo: mensaje, tarea o alta del orquestador, no vale; `worker_done` o tarea de un worker, vale; otra `espera:`, gana la nueva; hora correcta | REQ-5 |
| `SKILL.md` manda avisar antes de cerrar y pedir links y comandos como pregunta; escenario con los dos casos | REQ-6, REQ-7 |
| Mismos datos en texto y JSON, con sección «Orquestadores suspendidos» | REQ-8 |
| Con y sin motivo: mismos grupos, contador, `blocked`, vigía y guardia | REQ-9 |
| `estado` sin los campos: el panel queda igual | REQ-10 |

## Orden de trabajo
En paralelo, cada uno en su worktree, test primero.
1. `estado` y `resumen.md` (REQ-1 a REQ-3, REQ-5, REQ-8, REQ-9). Los caídos conservan `free_text`.
2. Panel (REQ-1 a REQ-4, REQ-9, REQ-10): `fuentes.ts` pasa y valida los campos; la fila muestra insignia «Te toca», texto y hace cuánto; el
   título suma « · te toca N» en los cuatro grupos.
3. Regla en `SKILL.md`, «Si reportás a uno», y su escenario (REQ-6, REQ-7). Antes de cerrar sin terminar, salvo traspaso, el último aviso es
   `espera:`, o una pregunta si depende de Denis. Un link o comando para Denis va como `pregunta:`, con qué hacer en el contexto y
   opciones «a) Hecho · b) No pude», sin secretos.

## Riesgos
- `intents-sin-arrancar` y `preguntas-al-panel` tocan los mismos archivos, sin choque de lógica: quien integra después resuelve el
  texto y refija el release.
- Si Orca cambia qué significa `read`, se pierde solo esa marca.

## Entrega y vuelta atrás
Antes de la prueba final: `main` integrado; adversario; `/code-review medium`; `/pr-review-toolkit:review-pr tests errors comments types`;
concilio de la regla; audits `impeccable`, `unslop` y `unslop-anything`; release en el catálogo. Al integrar: `freno`, con OK de Denis.
Después del merge: en la principal, `orca plugin update` y `restart` de `local.supervisar-orca`; `claude plugin update` en los dos perfiles y
`freno instalar`.
Comprobación: `contentHash` del catálogo; una pestaña cerrada muestra su motivo y otra, la marca.
Señal para volver atrás: `estado` falla, una pestaña no se reabre o una pregunta deja de verse.
Cómo deshacer: `git diff --binary <previo> <nuevo> | git apply -R --index`, `git commit -m "revert: observabilidad-panel"`, push, esos pasos y
hash previo.

## Prueba
`supervisar/tests`, `tests/*.sh`, `orca plugin test` y `check` en `supervisar-orca/`: exit 0. `correr-escenario`. Capturas de los grupos a 320 px.
