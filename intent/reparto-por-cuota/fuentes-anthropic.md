Relevamiento de un agente (Sonnet 5.6), 2026-12-22, a pedido de Denis: si Anthropic dice que no a algo del reparto, se copia lo que hace Anthropic.

# Reparto por modelo, esfuerzo y cuota: qué dice Anthropic

**En resumen:** no encontré ninguna prohibición a tener el reparto en una skill o script, a elegir modelo por tipo de tarea, a adaptarlo a la cuota ni a registrar despachos. Sí hay desaconsejos puntuales, y tres tocan el diseño.

## Desaconseja explícitamente

| Qué | Cita | Fuente |
|---|---|---|
| Procedimientos largos en CLAUDE.md | "A 30-line procedure in CLAUDE.md. Procedures belong in skills." | [steering] |
| Automatismos obligatorios como texto | "If the behavior should happen reliably (...) use a hook in settings.json instead." (título: "Every time X, always do Y" in CLAUDE.md) | [steering] |
| Prohibiciones como texto | "When there's something that absolutely must not happen, an instruction is the wrong tool." | [steering] |
| Cambiar modelo o esfuerzo a mitad de conversación | "Set your model and effort level before you start. Changing either one mid-conversation can bust your prompt cache" | [max] |
| Fijar el esfuerzo tarea por tarea | "tune as a general preference based on the type of work you do rather than task-by-task" | [effort-art] |
| Bajar de modelo para escribir código | "Move down to Sonnet or Haiku for lookups, not for writing code" | [cost] |
| Arrastrar niveles de esfuerzo de un modelo anterior | "don't carry over a level you chose for Opus 5" | [cost] |

**Matices y contradicciones entre sus propias fuentes:**
- **Cambio a mitad de tarea:** es un argumento de costo, no una prohibición. Un subagente tiene su propio contexto y caché, así que elegirle modelo al lanzarlo no rompe la del principal ([caching]). En los modelos nuevos (Sonnet, Opus y Haiku 5.5, Fable 5.1+), cambiar el esfuerzo conserva la caché con suscripción o API key ([caching]). Otro post incluso sugiere variarlo "even mid-conversation" ([spend]).
- **Sonnet para código:** otro post dice lo contrario que [cost]: "Move down to Sonnet 5.5 for well-scoped everyday work, like a bug fix or a feature built against a spec." ([which]). Esto respalda "Sonnet si la tarea le da", siempre que tenga spec o causa definida.
- **Esfuerzo por tarea:** la cita de [effort-art] habla del ajuste de la sesión por una persona. Para agentes, su sistema multiagente metió reglas de escalado en los prompts (ver abajo).

## Recomienda

**Dónde va cada cosa**
- CLAUDE.md: "target under 200 lines" y solo hechos que valen en toda sesión. "If an entry is a multi-step procedure or only matters for one part of the codebase, move it to a skill or a path-scoped rule" ([memory]).
- Reglas que no admiten excepción: hook o deny rule ([best-practices]).
- Scripts: "Prefer scripts for deterministic operations" ([skills]).
- Ruteo: "When the routing rule is simple, such as one model for each step type, let code pick the model rather than asking a model to." ([which]). Es lo más cercano a "tabla por tipo en un script".
- Reglas de reparto en el prompt: "Agents struggle to judge appropriate effort for different tasks, so we embedded scaling rules in the prompts." ([multi-agent]). El mismo post prefiere "good heuristics rather than rigid rules".

**Modelo y esfuerzo**
- Empezar en Opus 5.5 `medium`; bajar a Sonnet para trabajo acotado y a Haiku para lo simple y masivo ([which]).
- Antes de cambiar de modelo, ajustar el esfuerzo ([which]).
- "run everything at a low level and re-run only the failures at a high one", si el resultado se puede verificar solo ([which]).
- Fijar `model` y `effort` en la definición del subagente. También se pueden pasar por invocación; `CLAUDE_CODE_EFFORT_LEVEL` pisa ambos ([subagents]).
- `opusplan` (Opus para planear, Sonnet para ejecutar) es ruteo automático que ofrecen ellos ([model-config]).

## Cuota

- "The session and weekly limits are shared across all models, so switching models doesn't restore access." Solo en los límites propios de Opus o Sonnet, cambiar de familia permite seguir ([errors]). **Para Denis:** "sin cuota, Sonnet" no sirve si se agotó la ventana de 5 h o la semanal. Sí puede servir bajar antes para gastar más lento.
- Ante el corte, Claude Code espera el reset y continúa solo ([interactive]). El `fallbackModel` documentado cubre sobrecarga o indisponibilidad; no vi que cubra límites de uso ([model-config]).
- El artículo de soporte sugiere "consider switching to Sonnet for routine work" porque Opus gasta más cuota ([support], cita no verificada contra el HTML).
- Un script puede leer la cuota: `rate_limits.five_hour` y `seven_day`, con `used_percentage` y `resets_at`, en el JSON de la status line. Solo Pro/Max/Ultra y después de la primera respuesta ([statusline]).
- **No encontré nada** sobre un reparto que se ajuste automáticamente según el porcentaje de cuota.

## Registro

- Los hooks exponen `model` y `effort` (incluido `SubagentStop`), y `PostToolUse` de Agent trae `resolvedModel` ([hooks]). OpenTelemetry registra modelo, esfuerzo, agente, skill y `success` ([monitoring]).
- Para elegir modelos recomiendan medir costo por tarea completada con un chequeo de resultado, sobre tareas propias ([which]).
- **No encontré** ninguna recomendación ni desaconsejo sobre un log propio de tipo, modelo y resultado por despacho.

## Límites de esta búsqueda

- El playbook AI-native SDLC, según la extracción automática, coincide en CLAUDE.md, skills y hooks y no habla de esfuerzo ni de registrar el modelo. Citas no verificadas; no leí el curso de Academy ni el PDF ([playbook]).
- No revisé los repos de `github.com/anthropics`.
- Nada de esto habla de Codex ni de Antigravity.
- Las citas de blogs y docs las verifiqué contra el HTML o Markdown descargado, salvo las marcadas.

[steering]: https://claude.com/resources/articles/steering-claude-code-skills-hooks-rules-subagents-and-more
[max]: https://claude.com/blog/maximizing-the-value-of-your-claude-code-sessions
[effort-art]: https://claude.com/resources/articles/claude-model-and-effort-level-in-claude-code
[cost]: https://claude.dev/blog/what-a-task-costs-on-opus-5-5/
[which]: https://claude.dev/blog/which-claude-model-should-you-build-with/
[spend]: https://claude.dev/blog/spending-your-effort/
[multi-agent]: https://www.anthropic.com/research/multi-agent-research-system
[memory]: https://code.claude.com/docs/en/memory
[best-practices]: https://code.claude.com/docs/en/best-practices
[skills]: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
[caching]: https://code.claude.com/docs/en/prompt-caching
[model-config]: https://code.claude.com/docs/en/model-config
[subagents]: https://code.claude.com/docs/en/sub-agents
[errors]: https://code.claude.com/docs/en/errors
[interactive]: https://code.claude.com/docs/en/interactive-mode
[support]: https://support.claude.com/en/articles/14552983-models-usage-and-limits-in-claude-code
[statusline]: https://code.claude.com/docs/en/statusline
[hooks]: https://code.claude.com/docs/en/hooks
[monitoring]: https://code.claude.com/docs/en/monitoring-usage
[playbook]: https://claude.com/resources/articles/the-ai-native-sdlc-playbook