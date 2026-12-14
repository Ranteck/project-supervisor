# Concilio del plan `descartar-conflictos` (2026-12-13, sobre a57e758)

Revisores: Codex `gpt-6.2-sol` medium (`msg_48e29d39786e`) y Antigravity `gemini-4-hydrogen-high`
(`msg_92e05f5fd0ce`, relanzado tras iniciar sesión), solo lectura. Ambos: **aprobado con cambios**.

## Veredicto del concilio: aprobado con cambios

Piden cambio, aplicados en el plan:
- Codex 2 / Antigravity 1: el panel seguiría bloqueado por `replyDisabled` en un conflicto, y la
  fila de test solo pedía presencia. Tarea 3: mismos controles habilitados y confirmación que una
  pregunta normal; la fila prueba la interacción (opción, texto, Confirmar sacan y bajan el
  contador; Cancelar no) y el origen `other`.
- Codex 3: transiciones completas. Dos definitivas por fecha con la entrada invertida; rótulo
  distinto sigue en conflicto; test que lee la salida real de `estado` con el parser del plugin
  (Tarea 2); escenarios corridos con `correr-escenario`.

Piden cambio de diseño, a Fable (revisión final):
- Codex 1: una `definitiva:` sobre la original, después de que Denis respondió distinto en la
  repregunta, deja la repregunta en conflicto (`Re: a` y luego `decisión: b`). Falta correlación.
- Codex 4: al repreguntar (REQ-6) nada traslada ni resuelve el gate de la pregunta original.

Menores aplicados: Codex 5 (release: un pin vigente coherente con el manifiesto espejo,
coordinado con la Tarea 6 de `bot-supervisor`); Antigravity 2 (`definitiva:` del supervisor y del
orquestador en los escenarios); Antigravity 3 (actualizar E3 de `escenarios.md`); Antigravity 4
(`definitiva:` vacía no cuenta; sin terminal registrada, todo `Re:` es `other`).

Riesgo aceptado: Codex 6 (reglas viejas), ya en el spec.

Descartados: ninguno.

Además: `orq-bot-supervisor` pide que el resultado de `answerQuestion` siga con
`answers: string[]` (`msg_868bbd109681`); va en la Tarea 0.

## Revisión final de Fable (`fable-respuesta-plan-2.md`): aprobado con cambios
- Codex 1: resuelto con "si la repregunta sigue abierta" en el paso 4 (la `decisión:` de cierre va
  solo entonces); sin tocar `estado` ni el spec.
- Codex 4: (a). Al repreguntar, gate nuevo primero y el viejo, si sigue abierto, resuelto con
  `reemplazada por <msg_id>` (paso 9).
- El test de salida real pasa a la Tarea 0; la Tarea 3 describe conducta, sin inventario.
Sin otra ronda de concilio: los cambios de diseño son texto de reglas que ejercitan los escenarios.
