# Relevamiento: hook de handoff
Fecha: 2026-12-23 · Orquestador, run `run_960d823c5c65`

## Mediciones
Del 2026-12-12 al 2026-12-22, con `medir.py` (uso en su cabecera). Un turno es una respuesta del modelo
(`message.id` sin repetir, sin subagentes), la misma unidad del intent. El rol sale del `alta:` con ese
id de sesión o del título `sup-…` / `orq-…`; sin ninguno, «otra».

Perfil personal:

| Rol | Sesiones pasadas de 300 mil | Parte del gasto pasado del umbral | Turnos de más: mediana / p90 |
| --- | --- | --- | --- |
| Supervisor | 9 | 37 % | 22 / 352 |
| Orquestador | 42 | 50 % | 7,5 / 78 |
| Supervisor + orquestador | 51 | 87 % | 11 / 88 |
| Otra | 19 | 13 % | 10 / 38 |

- En total, 70 sesiones y 27,4 % de los tokens de entrada. El intent dice 27,5 %; la diferencia no se
  investigó.
- Un traspaso, desde que carga `handoff-clear` hasta que cierra la pestaña vieja, en las 27 sesiones que lo
  empezaron con 280 mil tokens o más: mediana 5 turnos, p90 de 8. Hasta abrir la nueva (26 con dato):
  mediana 3, p90 de 7.
- Lanzamientos hechos ya pasadas del umbral, contados aparte: 57 de supervisores y 250 de orquestadores.
  Cuenta `worker-start`, pestañas, worktrees, subagentes y workflows, e incluye el propio traspaso: es
  un techo.
- Las 261 ventanas registradas en `context-window/` del perfil personal son de 1 millón; el tope de
  resumen (500 mil) no las cambia. El 30 % son 300 mil.

Perfil principal: 18,8 % del gasto pasado del umbral, con 4 sesiones de supervisor y ninguna de
orquestador; muy pocas para fijar una meta.

## Qué hay hoy
- `handoff-clear/skills/handoff-clear/scripts/contexto` ya calcula el porcentaje desde el transcript.
- `.claude-plugin/plugin.json` trae los hooks del plugin (hoy, dos de `SessionStart`). Ninguno mide contexto.
- La regla está en `supervisar/skills/supervisar/SKILL.md`, sección «Contexto»; el supervisor «propone».
  La repiten `supervisar/README.md` y los escenarios E6, E7 y E43, entre otros.
- `orca orchestration run-current` tarda 0,03 s y dice si la pestaña coordina un run.

## Hooks de Claude Code
Documentación: `code.claude.com/docs/en/hooks.md`, leída el 2026-12-23. Prueba propia: Claude Code 2.1.357,
perfil personal, `claude -p --permission-mode auto` en Sonnet, con hooks de prueba pasados por `--settings`.
- `PreToolUse` con `deny` rechaza la llamada en modo auto y el agente lee el motivo. Probado.
- `Stop` con `decision: "block"` hace seguir al agente una vez, y `stop_hook_active` avisa que ya viene de
  un bloqueo. Probado. Tope documentado: 8 continuaciones seguidas, y la cuenta vuelve a cero con cada
  herramienta que usa el agente, así que no alcanza para cortar un ciclo.
- `Stop` recibe `background_tasks` y `session_crons`: se puede saber qué se perdería al cerrar. Probado.
- `additionalContext` le llega al modelo a mitad de la tarea. Probado con `PostToolUse`.
- Si un hook falla o vence, la acción sigue, salvo con `onFailure: "block"`. Documentado.
- El transcript se escribe con demora y puede no incluir los últimos mensajes: la medida puede atrasarse.
- Dentro de un subagente, la entrada trae `agent_id`. Documentado.

Una sesión ya abierta no toma los hooks nuevos: `claude plugin update --help` dice «restart required to
apply». Sin verificar: lo anterior en una sesión interactiva y en el perfil principal. Va como prueba en el
plan.

## Revisión del spec
Codex (`ctx_a1b0af551ae0`) y Antigravity (`ctx_b340696a86a8`) revisaron el commit 829051e: aprobado con
cambios los dos. Descartes:
- **Eximir del traspaso a quien espera una respuesta de Denis** (Antigravity): esperar a Denis es lo que
  más hacen estas sesiones, y la excepción dejaría el problema como está. La regla vigente ya pasa las
  preguntas abiertas a la sesión nueva.

## Para el plan
- **Procesos de fondo de la sesión** (supervisor, `msg_c28f21f2e593`): mueren al cerrar la vieja, igual que los
  despertadores de REQ-8. Caso real: el supervisor exporta a Langfuse cada hora con un loop en segundo plano
  (log en `.git/supervisar/langfuse-export.log`). La vieja lo frena y la nueva lo relanza después de tomar
  el run, para que no corran dos. `background_tasks` de `Stop` permite detectarlos.
