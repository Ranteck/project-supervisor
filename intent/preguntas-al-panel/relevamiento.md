# Relevamiento: preguntas al panel

2026-12-24, sobre `f16927d`. Insumo del spec; no decide nada.

## Cómo terminan hoy los turnos
Transcripts del supervisor (30 sesiones) y de los orquestadores (104) de project-supervisor, desde el
2026-12-17. Un turno va de una entrada a la siguiente; se miró su último texto y qué mandó. El rol
del supervisor se dedujo del primer mensaje de cada sesión.

| | Supervisor | Orquestadores |
| --- | --- | --- |
| Turnos | 580 | 703 |
| Sin `pregunta:`, `espera:` ni `cierre:` | 523 | 532 |
| De esos, con «?» en el texto final | 119 | 38 |

- Los 157 con «?» son un techo: muchos repiten una pregunta ya abierta en el panel, y no se separó
  cuántos. Otros son preguntas propias que no se mandaron, sobre todo del supervisor («¿Cierro con
  Escape el diálogo de modo automático…?», «¿Borro las tres…?»).
- Hay pedidos sin «?» («avisame cuando termines el paso 4»). Buscar por palabras da 180 turnos, casi
  todos falsos en la muestra leída: no sirve como detector.
- Exigir una declaración en cada fin de turno habría frenado 1055 de 1283 turnos (82 %). Mirar solo los
  que preguntan algo, 157 como mucho (12 %).

## Probado en sesiones reales (Claude Code 2.1.358, Haiku)
- Dos hooks `Stop` que bloquean a la vez: Claude recibe los dos motivos y sigue un solo turno. Al volver
  a terminar corren los dos otra vez, con `stop_hook_active: true`. Un hook nuevo convive con `traspaso`.
- `last_assistant_message` trae el texto final completo; `prompt_id` no cambia entre bloqueos.
- Con un cartel de permiso corren `PermissionRequest` (con el `tool_input` entero, que puede traer
  secretos) y `Notification` (`permission_prompt`, texto genérico).
- Ese mismo cartel ya figura en `orca worktree ps --json`: `state: waiting` y `programStatus` con
  `state: blocked`, `kind: permission`. El `message` nombra la herramienta y el archivo. El panel puede
  avisar sin un hook nuevo.
- Sin probar: qué informa Orca con el diálogo de auto mode y con el de confianza de la carpeta.

## Código que toca
- `.claude-plugin/plugin.json`: ya registra `traspaso` en `Stop`. Corre en todas las sesiones.
- `traspaso`: `_resolver_rol` distingue supervisor, orquestador o ninguno con `run-current` y el archivo
  `supervisar/run`; `_llamar_send_orca` manda mensajes. Sale enseguida en subagentes y en sesiones del SDK.
- `estado`: `questions()` da abiertas, contestadas y reemplazadas, también las del propio supervisor;
  `tab_agent` y `agent_activity` leen al agente de cada pestaña; `en_espera` ya llega al panel. Tiene una
  copia en `supervisar-orca/scripts/`.
- `supervisar-orca/src`: `fuentes.ts` valida el JSON de `estado`, `panel.tsx` lo muestra y `vigia.ts` ya
  recibe `blocked` y `waiting`.

## Cruces con lo que está por integrar
`git diff --stat main...<rama>`:
- `telemetria-aislado`: `aislado`, `colector`, `genai.py`, `traza`.
- `revision-por-riesgo`: `SKILL.md`, `segundo-plano.md`, `freno`, `firma`, `medidas.py`, `metricas`.
- `reparto-por-cuota`: `SKILL.md`, `segundo-plano.md`, `metricas`, `traspaso`.
- Ninguna toca `estado`, `plugin.json` ni `supervisar-orca/`. El cruce probable es `SKILL.md`, y `traspaso`
  si el hook nuevo comparte su código.
