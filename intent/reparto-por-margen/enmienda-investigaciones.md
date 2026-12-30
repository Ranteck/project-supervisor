# Enmienda: contraste con las investigaciones de Denis
2026-12-30 · Estado: aceptada por Denis (punto 1, `msg_7995e5ed7722`, a; punto 2, `msg_1811b7147041`, a) y pasada a `intent.md` y `spec.md`. Pedido de Denis: el cambio «no puede contradecir nada de las investigaciones que hice»
(`msg_3a93cb3af25c`). Son dos decisiones, una pregunta cada una.

## 1. La revisión de integridad va a esperar seguido
`simular_integridad.py`: 527 despachos reales más 26 corridas de integridad por semana, con el spec aceptado. Entre paréntesis,
sin las renovaciones adelantadas de Codex.
- 7 (8) de 18 corridas no arrancan cuando se piden, porque Codex está por debajo de 59 / 9.
- Esperan 3 horas de mediana; las dos peores, 9 y 12.

Es la consecuencia de poner primero al Concilio, no una falla. **Propuesta:** dejarlo así y sumar a «Concerns» del spec:
> **Integridad:** 2 de cada 5 corridas esperan cuota, 3 horas de mediana y hasta 12.

Alternativa: que integridad pueda usar la reserva del Concilio. Casi no esperaría, pero una cruzada pedida después podría no
entrar.

## 2. Quien intenta romper un cambio debería ser de otra familia
**Qué dicen.** «Cómo evitar que un agente se autosabotee», paso 3: «revisor de otra familia, contexto fresco, solo para riesgo
medio/alto»; lo marca como «juicio propio, con evidencia mixta». «autosabotaje»: «usar una familia distinta para juzgar es
correcto».

**Qué pasa** (`medir_familias.py` y `simular_integridad.py`). Familias: Claude, GPT y Gemini. Solo los adversarios cuyo autor se
conoce, porque los dos cuelgan del mismo paso:

| | Hoy | Spec aceptado | Con el cambio |
| --- | --- | --- | --- |
| Adversarios de la misma familia que el autor, de 29 | 18 | 21 | 3 |
| Tareas que esperan cuota, de 527 (de 450) | 2 (3) | 5 (7) | 6 (11) |
| Semana de Gemini, mínimo | 52 % (2) | 49 % (4) | 46 % (0) |

La primera fila de «Hoy» es lo que pasó. Las otras columnas suman integridad.

**Propuesta,** solo para `adversario`, el paso que House Rules 6.4 pide en cambios de comportamiento:
- `intent.md`, Restricciones: «No contradice las investigaciones de Denis sobre agentes».
- `spec.md`, REQ-12 MUST: `adversario` sale por una familia distinta de la que implementó, si alguna llega a su mínimo; si no,
  sale igual y lo avisa. Con autor desconocido, supone Claude.
- Escenario: GIVEN un paso que implementó Sonnet y Gemini con lugar · WHEN se pide `adversario` · THEN sale Gemini; si solo
  llega Claude personal, sale Claude y lo avisa.

**Descartado:** sumar también `revision`. Solo 10 tienen autor conocido, y sin las renovaciones adelantadas esperan 13, no 11.

## 3. Lo demás que se contrastó (las cinco, leídas enteras)
No cambia el spec:
- **Va al plan:** medir también calidad, no solo cuota. «Los reverts y los incidentes son el guardarraíl»
  («Anthropic larga más código…»). Y probar el texto nuevo de las reglas con y sin el cambio («Cómo aprendió Anthropic…»).
- **Ya se cumple:** probar sobre datos históricos antes de activar (`simular.py`), fallar cerrado si el revisor no puede revisar
  (REQ-7 y REQ-8), tope de tres rondas (House Rules 8.6) y deshacer con un comando.
- **No aplica:** el período en sombra y el corte automático; las investigaciones los piden para el clasificador de riesgo que
  decide qué cambio entra sin que Denis lo lea.
- **Es de la revisión de integridad, no de este cambio:** «Usá Codex como segundo revisor solo en riesgo alto. No lo pongas en
  todos los PRs». Se le avisa a `run_4177a13af271`.
