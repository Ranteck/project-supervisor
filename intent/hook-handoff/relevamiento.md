# Relevamiento: hook de handoff
Fecha: 2026-12-23 · Orquestador, run `run_960d823c5c65`

## Mediciones
Transcripts del perfil personal, del 2026-12-12 al 2026-12-22. Un turno es una respuesta del modelo
(`message.id` sin repetir, sin subagentes), la misma unidad del intent. El rol sale del `alta:` con ese
id de sesión o del título `sup-…` / `orq-…`; sin ninguno, «otra».

| Rol | Sesiones pasadas de 300 mil | Parte del gasto pasado del umbral | Mediana de turnos de más | Lanzamientos ya pasadas |
| --- | --- | --- | --- | --- |
| Supervisor | 9 | 37 % | 22 | 57 |
| Orquestador | 42 | 50 % | 7,5 | 250 |
| Otra | 19 | 13 % | 10 | 20 |

- En total, 70 sesiones y 27,4 % de los tokens de entrada; mediana 10,5 turnos y percentil 90 de 87.
- «Lanzamientos» cuenta `worker-start`, pestañas, worktrees, subagentes y workflows. Incluye el propio
  traspaso, así que es un techo.
- Un traspaso, desde que carga `handoff-clear` hasta que cierra la pestaña vieja, en las 55 sesiones que
  lo empezaron con 280 mil tokens o más: mediana 6 turnos, percentil 90 de 13. Hasta abrir la nueva (35
  con dato): mediana 3, percentil 90 de 7. Estas 55 no están limitadas a los 10 días.
- Las 261 ventanas registradas en `context-window/` del perfil personal son de 1 millón; el tope de
  resumen (500 mil) no las cambia. El 30 % son 300 mil.

## Qué hay hoy
- `handoff-clear/skills/handoff-clear/scripts/contexto` ya calcula el porcentaje desde el transcript.
- `.claude-plugin/plugin.json` trae los hooks del plugin (hoy, dos de `SessionStart`). Ninguno mide contexto.
- La regla está en `supervisar/skills/supervisar/SKILL.md`, sección «Contexto»; el supervisor «propone».
  La repiten `supervisar/README.md` y los escenarios E6, E7 y E43, entre otros.
- `orca orchestration run-current` tarda 0,03 s y dice si la pestaña coordina un run.

## Hooks de Claude Code
Fuente: `code.claude.com/docs/en/hooks`, leída en parte por un subagente; falta releerla para el plan.
- `additionalContext` le llega al modelo a mitad de la tarea (`PostToolUse`, `PostToolBatch`, `Stop`…).
- `PreToolUse` puede rechazar una llamada con motivo. Si el hook falla o vence, la llamada pasa.
- `Stop` con `decision: "block"` hace seguir al agente.
- Dentro de un subagente, la entrada trae `agent_id`.
- El transcript se escribe con demora y puede no incluir el último mensaje: la medida puede atrasarse.

Sin verificar: el rechazo con `--permission-mode auto`, el tope de bloqueos seguidos de `Stop` y si una
sesión abierta toma los hooks nuevos al actualizar el plugin.
