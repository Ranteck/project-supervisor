# Hooks de Claude Code: lo comprobado para `preguntas-al-panel`

Anexo del intent, para quien escriba el spec. Comprobado el 2026-12-24 contra el texto de
`code.claude.com/docs/en/hooks.md` y `hooks-guide.md` (el Markdown, no un resumen). Nada de esto se
probó en una sesión real.

## Propuesta del supervisor (sin aprobar ni probar)
1. Hook `Stop` en la pestaña del supervisor y en las de orquestadores: si el último mensaje le
   pregunta algo a Denis y no hay una `pregunta:` abierta que le corresponda, no deja terminar
   hasta mandarla; si igual no lo hace, el hook la publica solo.
2. Carteles de permiso: un hook (`Notification` con `permission_prompt`, o `PermissionRequest`)
   avisa en el panel qué pestaña está frenada. El cartel se contesta en la pestaña.

## Qué dice la documentación
- Guía, introducción: «Hooks are user-defined shell commands. Claude Code runs them at specific
  points in its lifecycle, which gives you deterministic control: certain actions always happen
  rather than relying on the LLM to choose to run them.»
- `Stop` recibe `stop_hook_active`, `last_assistant_message`, `background_tasks` y `session_crons`.
  `last_assistant_message` trae el texto de la respuesta final; el archivo de `transcript_path` se
  escribe aparte y puede venir atrasado.
- `Stop` bloquea con `decision: "block"` y `reason`, o con salida 2 (Claude recibe el stderr).
- Tope: «after stop hooks have continued the turn eight times in a row, Claude Code overrides the
  next block and ends the turn». La cuenta vuelve a cero cuando Claude llama a una herramienta;
  `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP` lo sube. Bloquear solo no alcanza: hace falta el respaldo.
- Los hooks de un mismo evento corren en paralelo. El `Stop` de `traspaso` y uno nuevo conviven,
  sin orden entre ellos. Cómo se combinan dos decisiones distintas no está documentado.
- `Stop` admite hooks `prompt` (un modelo evalúa en un turno y devuelve `ok`) y `agent`
  (experimental).
- `Notification` trae `message`, `title` opcional y `notification_type` (`permission_prompt`,
  `idle_prompt`, `agent_needs_input`, `elicitation_dialog` y otros). No puede bloquear.
- `PermissionRequest` corre cuando Claude Code está por pedir permiso para una herramienta, con
  `tool_name` y `tool_input`. `PermissionDenied` corre cuando auto mode deniega una llamada.
- `AskUserQuestion` es una herramienta: dispara `PreToolUse`.
- Sin hook documentado: el diálogo de configuración de auto mode («customizes auto mode», el que
  frenó a dos orquestadores unas ocho horas el 2026-12-24) y el de confianza de la carpeta.
  `agent_needs_input` cubre solo el aviso de auto mode sobre el costo del clasificador. Esos
  carteles piden otra detección; hoy el script `avisos` lee la pantalla.

## Criterio de Fable para el spec (sin aprobar)
- Reconocer la pregunta por su forma falla para los dos lados: se escapan las escritas como
  afirmación y entran las retóricas.
- Alternativa a evaluar: que el hook no adivine. Cada fin de turno del supervisor o de un
  orquestador queda declarado con algo que el hook puede leer: una `pregunta:` abierta, una tarea
  `espera:` (paso 11 de `supervisar`) o un cierre. Sin declaración, bloquea y dice por qué. El
  agente sigue clasificando, pero ya no puede olvidarse; un hook `prompt` puede quedar para los
  turnos sin declarar.
- El respaldo que publica solo es lo que trae el riesgo de secretos: decide el spec qué texto sale.
- Los hooks del plugin corren en todas las sesiones de los dos perfiles: sin supervisor en el repo
  tienen que salir enseguida.
