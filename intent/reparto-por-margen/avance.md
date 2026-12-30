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
