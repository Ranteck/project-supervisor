# Alcance: contraste con las investigaciones de Denis
2026-12-30 · Estado: espera la respuesta de Denis. Con ella, pasa a `intent.md` y este archivo se borra.

**Qué dicen.** «Usá Codex como segundo revisor solo en riesgo alto. No lo pongas en todos los PRs, por el problema de no
convergencia» («Anthropic larga más código…», punto 4). «Revisor de otra familia, contexto fresco, solo para riesgo
medio/alto» («Cómo evitar que un agente se autosabotee», paso 3). Riesgo alto incluye hooks, CI, prompts y reglas de Project
Supervisor, secretos, dinero real y borrado de datos.

**Qué dice el intent.** Todo cierre, toque o no algo de riesgo alto, y los arreglos sueltos en rutas protegidas.

**Cuánto cambia.** De 23 entregas con prueba final de la semana del 21 al 27 de diciembre, 22 tocaban rutas protegidas. En este
repo casi no cambia; en otro con pocas rutas protegidas, sí.

**No convergencia.** El spec ya limita las pasadas siguientes a lo nuevo y a los críticos abiertos, y suma un tope de tres.

**Lo demás que piden, y ya está:** el revisor no aprueba lo que frenó otro control, no recibe como cierto lo que dice quien
implementó, y si no puede revisar, frena.
