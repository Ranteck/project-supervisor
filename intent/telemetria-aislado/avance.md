# Avance: telemetria-aislado

## 2026-12-24 · origen
Sale de `intent/observabilidad-panel/`: Denis eligió partirlo (`msg_e168ea45d6a3`, a; respuesta `msg_3c5a0c4a9f25`) y con eso aprobó este intent
tal como estaba escrito en `notas/enmienda-propuesta.md` (commit `2aa8f7e`). Lo medido hasta hoy está en
`intent/observabilidad-panel/relevamiento.md`. El spec lo lleva `orq-observabilidad-panel` hasta el OK de Denis.

**Ya decidido, para el plan:**
- `aislado` pone valores fijos y no copia ninguna variable `OTEL_*`: una puede llevar credenciales (Fable, `msg_6398eac51223`).
- Codex aislado ya llega al colector por su `config.toml`, pero sin terminal ni worktree, así que no se atribuye.
- Se integra junto con `cuenta-principal/orq` en un solo `freno`; antes de pedirlo, avisarle al supervisor el SHA revisado (`msg_1b4626a06a8c`).
