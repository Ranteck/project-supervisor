# Concilio: plugins `product-management` y `engineering` en el proceso

Pedido de Denis (textual, 2026-12-17, sobre la respuesta de Fable): «Me gusta. Pásalo por el concilio igual por las dudas».

Actualizado el mismo día: la respuesta tiene un texto nuevo de la 1.4 y más skills. Denis aprobó ese texto y que el mapeo vaya en su `CLAUDE.md` global («Sí, apruebo las dos cosas, actualizá los dos archivos. Conversalo con astra 6.3»). Revisá la versión actual del archivo, no la del commit `ed34a3e`.

## Estado: cerrado (2026-12-22)
Denis, el 2026-12-17: «Revisá los cambios y pues ya, total, hasta el domingo falta un montón. Si hay algo malo, haces un rollback y chao.» Se aplicó con los ocho cambios de Codex (`concilio-plugins-anthropic-codex.md`). Gemini revisa lo aplicado, no la propuesta.

| Qué | Repo | Commit |
| --- | --- | --- |
| House rule 1.4 | `~/Proyectos/house-rules` | `5d2981f` |
| Sección del `CLAUDE.md` global | `~/Proyectos/Linux/umbriel-dotfiles-desktop` | `54028b6` |
| `SKILL.md`, sus tests y la enmienda del intent | este repo | `50df028` |

Para deshacer: `git revert <commit>` y push en cada repo. La 1.4 también está copiada en el bloque `house-rules` de `~/.codex/AGENTS.md` y `~/.gemini/GEMINI.md`, que no están en git: hay que sacarla a mano.

Restricción de Denis, del mismo día: el proceso sale de https://claude.com/resources/articles/the-ai-native-sdlc-playbook y «no lo puede contradecir en su mayoría. Puede tomarse ciertas atribuciones, pero no puede contradecirlo porque es la idea». Fable lo leyó entero antes de commitear y corrigió dos puntos:
- Preguntas abiertas: el playbook las quiere «answered or carried forward». Las que no bloquean el spec se responden en él o pasan a Concerns.
- Incidentes: lo detectado en producción vuelve como un `intent.md` nuevo si no entra en un arreglo chico, y el arreglo deja su test.

Queda una diferencia: el playbook pide un `CLAUDE.md` de menos de una página y el global de Denis ya la pasaba; la sección nueva suma 28 líneas. Denis, el mismo día: «no, dejalo así». Es riesgo aceptado, y la restricción del playbook no se agrega al intent.

## Qué se revisa
`intent/respuesta-fable-plugins-anthropic.md`, que responde a `intent/consulta-fable-plugins-anthropic.md`. Donde la respuesta y lo aplicado difieran, vale lo aplicado: son los commits de la tabla.

## Cuándo y con quién
Cuota comprobada el 2026-12-17 (Codex, a las 15:10; Antigravity, a las 14:18):
- Codex: ya tiene cuota (2 % de la semanal usado), puede correr hoy. `--model gpt-6.2-sol --effort medium`.
- Antigravity: Gemini al 0 % hasta el 20/12 a las 10:19 (`--model gemini-4-hydrogen-high`); Claude y GPT al 0 % hasta el 19/12 a las 17:30.

Conviene esperar a Gemini: la respuesta la escribió un modelo de Claude. Una revisión hecha por otros agentes no cuenta como concilio.

Fable ya la conversó con Astra (sección «Conversación con Astra» de la respuesta). Eso no reemplaza al concilio.

## Para cada revisor
Solo lectura, sin ver el veredicto del otro. Contexto de uso: la house rule es pública y se carga en todas las sesiones de Claude Code, Codex y Antigravity; el `CLAUDE.md` global lo leen los dos perfiles de Claude Code de Denis; `SKILL.md` lo instalan terceros.

Comprobá, con archivo:línea:
1. Que cada cita de la tabla diga lo que la respuesta afirma.
2. Las seis skills que no entran y `write-spec`: ¿alguna aporta algo que el flujo no tiene y la respuesta pasó por alto? Leé completas `synthesize-research`, `competitive-brief` y `roadmap-update`, que la respuesta leyó solo por encima: ¿su condición es la correcta?
3. La house rule 1.4: ¿un agente puede leerla como obligación de sumar una segunda revisión o depuración? ¿Qué skills instaladas en Codex y Antigravity activaría, y sería un problema?
4. La sección del `CLAUDE.md`: ¿se contradice con las de superpowers, `/code-review`, `turno-noche` o la revisión cruzada 8.4? ¿Las condiciones se pueden decidir sin preguntarle a Denis?
5. La enmienda: ¿alcanza, o choca con otra línea de los intents o con REQ-9 de `intent/archivo/ingenieria/spec.md`?
6. ¿Algo de lo aplicado contradice el playbook?

Puntos que la respuesta declara sin probar: no se invocó ninguna skill dentro del flujo, no se sabe si un agente confunde `/code-review` con `engineering:code-review`, y del playbook se había leído textual menos de la mitad (ya se leyó entero, ver «Estado»).

Un hallazgo pide cambio si falla en el uso normal o si pierde datos o expone secretos. Cerrá con un veredicto: aprobado, aprobado con cambios o rechazado.

## Después
Quien orqueste arma el veredicto del concilio (qué pide cambio, qué es riesgo aceptado y qué se descarta, con motivo) y se lo lleva a Denis. Si un hallazgo pide cambio, se corrige o se revierte ese commit y se le avisa; si cambia la 1.4 o la ubicación del mapeo, que Denis aprobó, va primero a Denis con las dos versiones. Si el concilio contradice un punto de diseño, me lo reenviás una vez (8.3).

## Veredicto del concilio (2026-12-22)
- Codex (`gpt-6.2-sol`, medium, 2026-12-17): aprobado con cambios; sus ocho cambios se aplicaron antes del commit (`concilio-plugins-anthropic-codex.md`).
- Gemini (`gemini-helium-high`, 2026-12-22, dispatch `ctx_bee7678966d9`, sobre lo aplicado y sin ver a Codex): aprobado, con hallazgos menores y ninguno que pida cambio. No vale contra Hydrogen: Helium reemplazó a Hydrogen en la tabla de reparto ese día.
- Concilio: **aprobado**. Nada se revierte; la 1.4 y la ubicación del mapeo quedan como Denis las aprobó.
- Pide cambio, aplicado: la revisión de cierre de `ai-native-sdlc` pedía «que no queden preguntas abiertas» y el spec deja pasar las no bloqueantes a Concerns; daba `no cumple` falsos en el uso normal. Ahora pide que cada una esté respondida o en Concerns.
- Riesgo aceptado: la 1.4 puede activar en Codex y Antigravity skills instaladas que nadie mapeó; es consultiva y las reglas ganan. La sección del `CLAUDE.md` copiada en `~/.codex/AGENTS.md` y `~/.gemini/GEMINI.md`, que no tienen esos plugins, queda como texto inocuo.
- Descartados, por menores y sin efecto en el uso normal: citas con números de línea previos a los commits, aportes de `write-spec`, `architecture` y `tech-debt` ya cubiertos, condiciones con margen de criterio, la plantilla de escenario en singular y dónde va la lección de un incidente suelto.
- Sigue sin probar, como estaba declarado: que un agente dispare cada skill en el flujo real y que no confunda `/code-review` con `engineering:code-review`.
