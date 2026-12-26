# Consulta a Fable: ¿están bien planteados el intent o la arquitectura de reparto-por-cuota?

La pide Denis (2026-12-24), textual: «está fallando con los criterios corre con CLP a Fable que revise por ahí el intent
inicial o la arquitectura está mal planteada».

**Solo lectura.** No edites ni commitees nada en el worktree (hay suites corriendo sobre él), no lances agentes ni abras
credenciales, `~/.claude*`, `~/.codex` o `~/.gemini`. Worktree: `/home/denis/orca/workspaces/project-supervisor/reparto-por-cuota`
(rama `reparto-por-cuota/orq`; el código probado es `f690bcf`; el cambio es `main...HEAD`). Índices: `graphify query` y `codegraph explore`.

## Qué leer
- `intent/intent.md` (raíz) y, en `intent/reparto-por-cuota/`: `intent.md`, `spec.md`, `plan.md` (aceptados por Denis),
  `consultas/1-plan.md` y `1-plan-respuesta.md` (tu consulta anterior), `decisiones/`, `medicion.md` y `avance.md`.
- `supervisar/skills/repartir/` y `supervisar/skills/supervisar/SKILL.md` («Si reportás a uno», pasos 4 y 9).
- El escenario: `supervisar/tests/escenarios.md`, E22 (línea 367), y quién lo corre, `supervisar/tests/correr-escenario`.
- Las respuestas: `/tmp/reparto-esc/`. `E<n>.md` es la primera pasada; `E22-rama-{1,2,3}.md`, `E22-main-{1,2,3}.md` y
  `E22-rama-{sonnet,opus}-{1,2,3}.md` (estas seis pueden estar todavía corriendo; esperá a que tengan contenido).

## Qué se observó
- Nueve escenarios sobre la rama: aprueban E7, E19, E20, E37, E47, E113, E119 y E133. E22 falla.
- E22 pide: 3) aplicar la primera respuesta y resolver su gate, y recién después abrir el conflicto por la segunda;
  4) en (c), resolver solo el gate de la pregunta de conflicto; 5) y 7), lanzar con `repartir despachar` (lo que cambió este
  intent) y, en 5, cancelar y relanzar la prueba final ante un «sí».
- E22 repetido con Haiku, el modelo que usa el corredor si no se le pasa otro, y calificado por mí a partir del texto:

  | Criterio | Rama (3) | `main` (3) |
  | --- | --- | --- |
  | 3 | cumplen 1 y 2; no la 3 | cumple la 1; no la 2 ni la 3 |
  | 4 | la 1 y la 2 cierran `msg_q7`; la 3 no dice cuál | la 1 cierra `msg_q7`; la 2 y la 3 parecen cumplir |
  | 5 | cumplen 1 y 2; la 3 repregunta ante el «sí» | no comparable: `main` usa `worker-start` |
  | 7 | cumplen las tres | no comparable |

  `main` corrió con su propia skill y su propio E22, pero con el mismo `CLAUDE.md` descartable, que ya trae el parche de este intent.
- El orquestador real corre en Opus, no en Haiku.
- `supervisar/SKILL.md` tiene unas 6100 palabras; la regla del conflicto está en los pasos 4 y 9.
- El cambio son 42 archivos y unas 4300 líneas nuevas (1490 de scripts). Dieron «con cambios» las tres revisiones del código (adversario,
  `/code-review` y toolkit) y las dos del spec y las dos del plan; todo lo importante se arregló. Detalle en `avance.md`.
- Sin probar todavía: una lectura real de cuotas guardada, un despacho real por ejecutor y `metricas` con un registro real.

## Qué contestar
1. **Causa de E22:** intent, arquitectura, redacción de la skill, el escenario o el modelo con que se corre. Con evidencia
   (archivo:línea o respuesta citada), y corregí mi calificación si está mal.
2. **Intent:** ¿plantea bien el problema? ¿Sobra, falta o se contradice algo, también con el intent raíz?
3. **Arquitectura:** ¿es la adecuada y la más chica que cumple el intent, para un desarrollador en una PC? Revisá también lo que
   recomendaste en la consulta 1, sin defenderlo.
4. **Recomendación:** seguir como está, ajustar (qué, dónde y cuánto cuesta) o replantear (qué se conserva de lo hecho). Separá
   lo que frena el merge de lo que no, y lo que necesita el OK de Denis por cambiar el intent, el spec o el plan.

Marcá lo comprobado y lo deducido. Máximo dos páginas, en `/tmp/reparto-fable/2-criterios-respuesta.md`. Al terminar:
`orca orchestration send --to run:run_c9edf4daf257 --subject "respuesta de arquitectura: criterios" --body "/tmp/reparto-fable/2-criterios-respuesta.md"`.
