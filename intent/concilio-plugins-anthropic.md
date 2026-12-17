# Concilio: plugins `product-management` y `engineering` en el proceso

Pedido de Denis (textual, 2026-12-17, sobre la respuesta de Fable): «Me gusta. Pásalo por el concilio igual por las dudas».

## Qué se revisa
`intent/respuesta-fable-plugins-anthropic.md`, que responde a `intent/consulta-fable-plugins-anthropic.md`. Son cuatro textos a aplicar: la house rule 1.4, la sección nueva del `CLAUDE.md` global, la línea de `ai-native-sdlc/skills/ai-native-sdlc/SKILL.md:45` y la enmienda de `ai-native-sdlc/intent/intent.md:28-29`. No se aplica ninguno hasta tener el veredicto.

## Cuándo y con quién
Cuota comprobada el 2026-12-17 a las 14:18:
- Codex: sin cuota hasta el 19/12 a las 9:41. `--model gpt-6.2-sol --effort medium`.
- Antigravity: Gemini al 0 % hasta el 20/12 a las 10:19 (`--model gemini-4-hydrogen-high`); Claude y GPT al 0 % hasta el 19/12 a las 17:30.

Conviene esperar a Gemini: la respuesta la escribió un modelo de Claude. Una revisión hecha por otros agentes no cuenta como concilio.

## Para cada revisor
Solo lectura, sin ver el veredicto del otro. Contexto de uso: la house rule es pública y se carga en todas las sesiones de Claude Code, Codex y Antigravity; el `CLAUDE.md` global lo leen los dos perfiles de Claude Code de Denis; `SKILL.md` lo instalan terceros.

Comprobá, con archivo:línea:
1. Que cada cita de la tabla diga lo que la respuesta afirma.
2. Las seis skills que no entran y `write-spec`: ¿alguna aporta algo que el flujo no tiene y la respuesta pasó por alto?
3. La house rule 1.4: ¿un agente puede leerla como obligación de sumar una segunda revisión o depuración? ¿Es cierto que en Codex y Antigravity no hace nada, o activa otras skills que sí tienen instaladas?
4. La sección del `CLAUDE.md`: ¿se contradice con las de superpowers, `/code-review`, `turno-noche` o la revisión cruzada 8.4? ¿Las condiciones se pueden decidir sin preguntarle a Denis?
5. La enmienda: ¿alcanza, o choca con otra línea de los intents o con REQ-9 de `intent/archivo/ingenieria/spec.md`?

Puntos que la respuesta declara sin probar: no se invocó ninguna skill dentro del flujo, no se sabe si un agente confunde `/code-review` con `engineering:code-review`, y del playbook se leyó textual menos de la mitad.

Un hallazgo pide cambio si falla en el uso normal o si pierde datos o expone secretos. Cerrá con un veredicto: aprobado, aprobado con cambios o rechazado.

## Después
Quien orqueste arma el veredicto del concilio (qué pide cambio, qué es riesgo aceptado y qué se descarta, con motivo) y se lo lleva a Denis junto con dos decisiones: los siete descartes respecto de su propuesta y la enmienda. «Me gusta» va citado como su opinión sobre la respuesta; la enmienda necesita su OK explícito. Si el concilio contradice un punto de diseño, me lo reenviás una vez (8.3).
