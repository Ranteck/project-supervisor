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

## 2026-12-24 · relevo a la cuenta personal
La sesión anterior (`2564b689-5d20-4bb4-ade0-f517f3e7879b`, `term_927d0fe4-bdba-4c4a-b621-c16c0cee4fb7`) se quedó sin cuota. Sigue
la sesión `14bf44fa-eceb-45c5-8f8c-f3572ba1c4b5`, con `claude-personal`, sobre el mismo run (`run_8c36e1fb7718`); alta `msg_ef61f40c1988`.
No había workers en marcha. Denis aprobó el spec (`msg_c5415d5f8b7d`).

## 2026-12-24 · lista de pedidos
`orq-observabilidad-panel` pasó una frase de Denis: «muchas veces me pasó que no sabía que tenía que correr un link, por
ejemplo, o un script» (`msg_078fa5756125`). La lista aprobada no reconoce esas órdenes. Medido en 1.677 turnos desde el
2026-12-17: sumar `corré`, `ejecutá`, `abrí`, `entrá a`, `tocá`, `pegá` y `hacé clic` al empezar la frase frenaría 18 turnos
más. Cambia una decisión aprobada, así que se le preguntó (`msg_b8c48455a408`): a, sumarlas (`msg_ccda57a2c97b`). Quedó en
`decisiones/1-reconocer-preguntas.md`.

## 2026-12-24 · revisión del plan
Un subagente nuevo (Sonnet, solo lectura) lo aprobó con cambios: 2 críticos, 8 importantes y 8 menores. Aplicados todos. Los
críticos: un turno que termina bien tiene que apagar el aviso, y borrar el archivo perdía la cuenta del freno. Dos se
resolvieron distinto de lo propuesto: el supervisor despertado se ubica por el `sender_pane_key` de sus mensajes, que se
comprobó en la bandeja, sin sumar campos al archivo; y el cartel de auto mode se reconoce por su título, que está en el binario
de Claude Code y en la pantalla capturada (`pantalla-auto-mode.txt`).
Riesgos aceptados: un turno cortado con Esc puede dejar un aviso viejo hasta cinco minutos.
