# Avance: dormidas-motivo

## 2026-12-24 · traspaso · sesión 2b661e35-fd20-4eec-8ddb-5f89e1198fa6

**Hecho:** intent firmado por Denis (`msg_1ca40d7e5bff`, versión `4da151f13268`). Diseño decidido por Fable en dos vueltas
(`decisiones/1-canal-del-motivo.md`; el reenvío de 8.3 ya se usó). Spec en borrador con la ronda 1 de revisión aplicada
(`ctx_9e99de74197a`, con-cambios, registrada con `firma spec` y en `hallazgo`: `r_52b2db0026fe`).

**Lo próximo:** ronda 2 del spec con un revisor nuevo. Si da otra vez sin aprobar, `firma` pide preguntarle a Denis.

**Cómo lanzar al revisor (anduvo así):** worktree propio con `orca worktree create --name dormidas-motivo-p2 --branch
dormidas-motivo-p2/revision-spec --base-branch <sha>`; pestaña con `aislado -- claude-personal --model claude-sonnet-5-6
--effort high`; `orca terminal wait --for tui-idle`; `worker-start --terminal … --task-title "revisión
intent/dormidas-motivo/spec.md" --spec-file <brief>`. El worker_done necesita `--files-modified ""` y el primer renglón exacto de
`segundo-plano.md`. El brief: solo lectura, qué leer, qué buscar y los descartes de abajo.

**Descartes, con motivo:**
- Avisar por mensaje al supervisor: le gasta un turno. Por comentario del worktree: no trae fecha. Por hook: en `aislado`
  `settings.json` queda vacío y no corren plugins ni hooks.
- Deducir «espera que termine <tarea>»: una tarea despachada no prueba que el orquestador espere eso.
- Mostrar el motivo de un `working`: se vería viejo al retomar.
- Preguntarle a Denis por los pausados: el intent ya excluye solo a los que no tienen pestaña.

**Para el plan:**
- Los tres audits (Impeccable, Unslop, Unslop Anything) antes del merge, el pin de `supervisar/orca-catalog.json` y el resto de
  «Entrega» del `CLAUDE.md` del repo.
- Test: `created_at` de la tarea es UTC sin zona; los dos bordes de los 5 minutos; las tareas `espera:` no cambian avance, cierre
  ni métricas (`medidas.py:1054`); `estado` viejo con plugin nuevo y al revés.
- Sin verificar: si despertar una dormida cambia la hora de quietud sin un turno.
- La regla nueva va en `supervisar/SKILL.md`: un solo comando, como último paso del turno. Lleva `freno` y OK de Denis.

**Entorno:**
- `codex` no está certificado: hoy solo se lanza `claude-personal`. Si Claude Code se actualiza, `aislado` da
  `stale_executor`: lo renueva el supervisor afuera, con `probar-frenos`.
- Las skills no cargan por nombre en `aislado`: leelas del repo. Tampoco corre el hook de contexto: corré a mano
  `handoff-clear/skills/handoff-clear/scripts/contexto`.
- El diálogo «Teach auto mode about your environment?» puede tapar una pestaña y tragarse el texto: se cancela con Esc.

**Pendiente:** la rama local `dormidas-motivo-p1/revision-spec` (integrada, worktree ya borrado): `freno limpiar` la denegó, sin
decir por qué. Reintentar en la limpieza del cierre. En el cierre, mostrarle a Denis el límite de las aisladas con un comando de
fondo: recorta el intent.

## 2026-12-24 · revisión del plan · run run_1f7ed11f4ff3

Spec firmado (`ctx_d271b038b578`). El plan lleva cuatro rondas con cambios (`ctx_7aee39304fe7`, `ctx_4b570c5a2f09`,
`ctx_b70d5c7287ae`, `ctx_1b449893866c`); Denis autorizó la tercera (`msg_592811a4c03c`) y la cuarta (`msg_0c57920d1322`), con el
compromiso de no pedir otra igual y proponerle achicar.

causa: cuatro de los seis hallazgos importantes salen de mezclar el motivo con las filas que se tocan: el recorte de campos en `fuentes.ts`,
los bloqueos de segundo plano y despertar una dormida. · cambio: se le propone a Denis una lista de solo lectura, aparte, que no
toca «Dormida» ni sus botones.

**Vale para cualquier versión:** el motivo va en el `spec` de la tarea `espera:`, porque Orca corta el título a 80 (medido); el comando,
con comillas simples; la lista usa los filtros de `dormidas` (un cerrado con pestaña viva no es quieto); una dormida con `blocked` sigue
sin despertarse. La regla se probó en solo lectura con los trabajos abiertos el 2026-12-24 y clasificó bien los cuatro; ninguno dormido.

**Pregunta abierta:** `msg_d8f8794bd1d0` (a: lista de solo lectura; b: completo; c: dejarlo), con gate sobre `task_7d7fe6a8d7e5`, provisoria: al contestar se
cancela y se rehace con su brief.
