# Avance: preguntas al panel

## 2026-12-24 · previas al spec
- Las cinco preguntas previas están en el panel: `msg_0b516872f43c`, `msg_3f5904a912f5`,
  `msg_e0375073fa62`, `msg_b09a43fb278d` y `msg_9a37a8dc011a`, en el orden del intent.
- Relevamiento en `relevamiento.md`.
- 1, a (`msg_1cde5ae41e30`): del supervisor y de los orquestadores.
- 2, a (`msg_7b63570d28da`): sí, como aviso de qué pestaña está frenada; el cartel se contesta en la pestaña.
  Denis agregó en la pestaña: «Igual me tiene que saltar en el panel con un signo de interrogación, pero por
  las dudas». Lectura para el spec, a confirmar cuando lo apruebe: el aviso aparece junto a las preguntas, con
  un «?», y suma al contador de lo que lo necesita.
- 3, a (`msg_56ad082cd7d4`): entra que el supervisor no repita en su chat lo ya contestado.
- 4, a (`msg_c26cd9a2ea65`): ante la duda, que llegue de más al panel.
- 5, a (`msg_240be69c422f`): vale la medida de los siete días.

## Pendiente de Fable
Desde esta cuenta no se usa Fable (límite de Denis, 2026-12-24):
- Cómo se reconoce una pregunta sin mandar: declarar cada fin de turno o mirar solo los que preguntan
  algo. Es una decisión 8.3; los números están en `relevamiento.md`. Mientras tanto la decidió el
  orquestador, sin revisar: `decisiones/1-reconocer-preguntas.md`.

## 2026-12-24 · revisión del spec
Un subagente nuevo (Sonnet, solo lectura) lo aprobó con cambios. Aplicados: qué es una pregunta y cuándo ya está en el
panel, un aviso de pestaña que no es una `pregunta:` y no toca `metricas`, un solo freno por turno, la repregunta
legítima, los carteles obligatorios con su plazo y REQ-5 solo para el supervisor. Descartado: ninguno.

## 2026-12-24 · cuenta de los workers
Hasta las 23:00, workers y revisores nuevos van con `claude-personal`; después, otra vez con `claude`. Lo eligió Denis
en el panel (`msg_42fbd63acdb9`, respuesta `msg_bc916a7338e8`) y lo avisó el supervisor (`msg_3ce2e50cf10b`). El
orquestador sigue en la cuenta principal, con 8 % libre a las 18:24. Fable sigue sin usarse.
