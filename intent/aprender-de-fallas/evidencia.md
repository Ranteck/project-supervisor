# Evidencia de cada requisito (anexo de `spec.md`)

I1 e I2: los dos informes, por línea de `pdftotext -layout` (rutas en `avance.md`). Filas H, M y S:
`intent/revision-por-riesgo/mapa.md`. «Criterio propio»: no sale de los informes.

| REQ | Falla que lo motiva y dónde está | En qué se apoya |
| --- | --- | --- |
| 1 | `intent/archivo/segundo-plano/avance.md:656` y `:715`: dos arreglos fallaron por exigir un dato sin mirar los reales; el segundo dice «el mismo error que E5», y los dos `cambio:` son frases. Ninguna de las 40 líneas `causa:` de los `avance.md` dice la capa | M13; I2 L418; F6 |
| 1, 2 (causa confirmada) | `intent/archivo/pestana-en-blanco/prueba.md:35`: «la hipótesis 1 es falsa» | Fable, sección 4; criterio propio |
| 2 | `HOUSE-RULES.md` pasó de 156 líneas (`e7713e8`, 2026-11-12) a 236 (`3d10da7`, 2026-12-22) | H8, H12; I1 L429; I2 L864 y L921; F1, F2, F5 |
| 3 | ídem | Denis, 2026-12-24: «podés ponerlo en algún lado ya establecido»; F1 a F4 |
| 4 | la hipótesis falsa de arriba | I2 L1009 y la regla 6.3 para el test; el resto, Fable, sección 2, criterio propio |
| 5, 7 | los 11 escapes de `hallazgos.jsonl` (2026-12-19 a 2026-12-23) no guardan capa ni gravedad | S8 para la capa; la gravedad la pide el intent |
| 6 | ídem | criterio propio: sin esto, la medida del intent no se cumple con los viejos |
| 8 | `~/Documentos/turno-noche/2026-12-13-project-supervisor.md:14` (llavero bloqueado) y `2026-11-26-trading-engine_v3.md:14` (el MCP de Bybit pide confirmación a mano): quedaron en el texto general | S12; I2 L890 |
| 9 | 312 `fix` en 180 días que nadie miró en conjunto | M27; F5 |

**Casos distintos:** Fable sumaba «sesión» a lo que no pueden compartir. No va: una sesión lleva muchas tareas, y el intent
pide solo «dos tareas distintas». Con ese criterio, `segundo-plano:656` y `:715` contarían como uno.

## Cómo lo hace Anthropic (abierto y comprobado el 2026-12-24)

- **F1**, https://claude.dev/blog/rethinking-claude-code-best-practices/: «if it really can't be broken, it should be a deny
  rule, a hook or a CI check»; «propose a test or a lint rule, or one line for REVIEW.md if those can't catch it».
- **F2**, https://claude.com/resources/articles/the-ai-native-sdlc-playbook: «When Claude makes a mistake twice, the
  correction goes into CLAUDE.md»; «Keep it under a page».
- **F3**, https://code.claude.com/docs/en/memory: «If an entry is a multi-step procedure […] move it to a skill».
- **F4**, https://claude.com/blog/steering-claude-code-skills-hooks-rules-subagents-and-more: «CLAUDE.md is for facts Claude
  should hold all the time».
- **F5**, https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/: «must occur in at least two PRs and be
  identifiable from a diff»; con un incidente que el revisor no ve en un diff chico, alcanza uno para una regla en `REVIEW.md`.
- **F6**, https://claude.dev/blog/solving-code-review-at-anthropic/: «incident reviews ask which layer should have caught the
  issue».

No se encontró ningún archivo publicado que traiga el criterio completo; no se pudo buscar en todos los repos de Anthropic.
Diferencia: la documentación de memoria también admite sumar una línea la primera vez, si una revisión encuentra algo que
Claude debía saber. El intent es más estricto (dos casos) y manda.
Inferencia propia: el principio va en las instrucciones, que lee quien está por escribir una regla, y el procedimiento, en la skill.
Coincide con la respuesta de Denis a la pregunta 2.
