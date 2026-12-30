# Avance: reparto-por-margen

## 2026-12-30 · traspaso · sesión e731bd18-2dd7-44e0-a158-078543990374
- **Hecho:** intent aceptado (`msg_7969e578f5a2`, a); medición, simulador y enmienda propuesta. Sin spec ni código.
- **Pregunta abierta:** `msg_89d2b54d7c1b` (acepta o no `enmienda-cuotas.md`). Reemplaza a `msg_8878c22e3549`: si Denis contesta la vieja,
  no se aplica y se le muestra el choque.
- **Decisiones para el spec** (criterio del orquestador, con la medición):
  - costos y mínimos por cuenta en `reparto.json`, no una tabla única por nivel medida en Codex;
  - mínimo de Codex para workers = reserva del Concilio + una revisión de integridad + lo que gasta el worker;
  - la reserva vale también para los concilios comunes: si Codex no llega, entra Claude personal;
  - modelos fijados: no se sustituyen, como hoy.
- **Interfaz con revision-integridad** (`run_4177a13af271`, respondida en `msg_ed3ae29bc207`): un comando que en un paso, con
  candado, comprueba y anota la reserva del tipo `integridad` (sale 0 con un id o 3 con motivo y renovación), y otro que cierra
  o anula con ese id. Provisorio: mandarle los nombres exactos cuando se acepte el spec. Su volumen esperado es de 23 a 26
  corridas por semana; mide puntos y tokens en su ensayo. Es un contrato entre componentes: evaluar si va a Fable (8.3) y
  registrarlo en `decisiones/`.
- **Descartado:** elegir solo por cuota (más esperas y no ayuda a Fable); reservar 50 % en Claude personal (13 a 53 esperas).
- **Riesgos abiertos:** los orquestadores vacían la cuenta de Fable y `repartir` no los controla; la semana de Codex se renovó
  cinco veces antes de su fecha, sin causa conocida; las revisiones cruzadas medidas son dos.
- **Sin correr:** las suites del repo, porque solo hay documentos y scripts de medición. Sin push.
- **Lo próximo:** con `a`, aplicar la enmienda al texto de `intent.md` (máximo 400 palabras), commitear y escribir el spec.

## 2026-12-30 · traspaso · sesión 2b3c9f2c-2cc6-430d-ad50-134811e036b2
- **Hecho:** enmienda aceptada (`msg_89d2b54d7c1b`, a) y pasada a `intent.md`; spec aceptado (`msg_4281d3563284`, a) con la interfaz en
  `decisiones/1-interfaz-integridad.md`, ya enviada a `run_4177a13af271` (`msg_4991dd4f48c3`). `plan.md` está en borrador, sin
  preguntar: 791 palabras, el tope es 750. Sin código, pasos ni workers. Sin push.
- **Comentarios de Denis, que no son respuestas:** está hablando de las cuotas en la pestaña de Antigravity (`msg_15dd3d274aa8`); y
  «tene en cuenta que no puede contradecir nada de las investigaciones que hice en /home/denis/Documentos/Investigaciones»
  (`msg_3a93cb3af25c`).
- **Supervisor (`msg_a437517c9deb`):** no pasar orquestadores a la cuenta principal; las otras precisiones de Antigravity
  (`msg_bb016fd2cd61`) se verifican en la fuente y, si cambian el spec aceptado, se le pregunta a Denis antes de seguir.
- **Verificado de esa nota:** la revisión de integridad del 29 de diciembre no se cortó: llegó al 100 % en sus dos últimas lecturas, así
  que 14 o 15 puntos es su gasto. El 14 / 2 sigue provisorio. El escenario sin renovaciones adelantadas ya está en `medicion.md`.
- **Hallazgos sin llevar a Denis** (`simular_integridad.py`; entre paréntesis, sin renovaciones adelantadas):
  1. Sumando 26 corridas de integridad por semana, 7 (8) de 18 no arrancan al primer intento, porque Codex está bajo 59 / 9. La
     simulación no las reintenta. Las esperas de workers pasan de 4 a 5 (de 6 a 7). El spec no lo dice y le importa a
     `run_4177a13af271`.
  2. Las investigaciones recomiendan un revisor de otra familia, sobre todo en riesgo alto, y lo marcan como juicio propio con
     evidencia mixta. Hoy `revision` y `adversario` van a Claude 59 (42) veces; con el spec, 62 (45). Mandarlas a otra familia cuando
     alcanza las baja a 28 (17), con 5 (11) esperas y la semana de Gemini en 43 % (0 %). Sería un cambio de REQ-3.
  Lo demás que miré coincide: fallar cerrado si el revisor no puede revisar (REQ-7 y 8) y Codex como revisor aparte.
- **Sin leer enteras:** las cinco investigaciones; busqué por palabras y leí las partes de revisión, costo y familia.
- **Descartado:** pasar orquestadores a la cuenta principal (supervisor); 28 puntos por revisión de integridad (estimación mía por
  tokens, desmentida por las lecturas).
- **Preguntas abiertas:** ninguna.
- **Lo próximo:** terminar de contrastar spec y plan con las investigaciones; llevarle a Denis los hallazgos 1 y 2 en una `pregunta:` antes
  del plan, porque tocan el spec aceptado; avisar el 1 a `run_4177a13af271`; ajustar `plan.md` a 750 palabras y pedir su aceptación.
