# Concilio: plugins `product-management` y `engineering` en el proceso

Pedido de Denis (textual, 2026-12-17, sobre la respuesta de Fable): «Me gusta. Pásalo por el concilio igual por las dudas».

Actualizado el mismo día: la respuesta tiene un texto nuevo de la 1.4 y más skills. Denis aprobó ese texto y que el mapeo vaya en su `CLAUDE.md` global («Sí, apruebo las dos cosas, actualizá los dos archivos. Conversalo con astra 6.3»). Revisá la versión actual del archivo, no la del commit `ed34a3e`.

## Qué se revisa
`intent/respuesta-fable-plugins-anthropic.md`, que responde a `intent/consulta-fable-plugins-anthropic.md`. Son los textos a aplicar: la house rule 1.4, la sección nueva del `CLAUDE.md` global, las líneas 45 y 57 de `ai-native-sdlc/skills/ai-native-sdlc/SKILL.md` y la enmienda de `ai-native-sdlc/intent/intent.md:28-29`. No se aplica ninguno hasta tener el veredicto.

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
6. El punto abierto con Astra: ¿hace falta pedir un criterio de aceptación por REQ en el spec, o alcanza con lo que hay?

Puntos que la respuesta declara sin probar: no se invocó ninguna skill dentro del flujo, no se sabe si un agente confunde `/code-review` con `engineering:code-review`, y del playbook se leyó textual menos de la mitad.

Un hallazgo pide cambio si falla en el uso normal o si pierde datos o expone secretos. Cerrá con un veredicto: aprobado, aprobado con cambios o rechazado.

## Después
Quien orqueste arma el veredicto del concilio (qué pide cambio, qué es riesgo aceptado y qué se descarta, con motivo) y se lo lleva a Denis junto con la enmienda, que necesita su OK explícito. La 1.4 y la ubicación del mapeo ya están aprobadas: si un hallazgo las cambia, va a Denis con las dos versiones. Si el concilio contradice un punto de diseño, me lo reenviás una vez (8.3).
