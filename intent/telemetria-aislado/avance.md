# Avance: telemetria-aislado

## 2026-12-24 · origen
Sale de `intent/observabilidad-panel/`: Denis eligió partirlo (`msg_e168ea45d6a3`, a; respuesta `msg_3c5a0c4a9f25`) y con eso aprobó este intent
tal como estaba escrito en `notas/enmienda-propuesta.md` (commit `2aa8f7e`). Lo medido hasta hoy está en
`intent/observabilidad-panel/relevamiento.md`. El spec lo lleva `orq-observabilidad-panel` hasta el OK de Denis.

**Ya decidido, para el plan:**
- `aislado` pone valores fijos y no copia ninguna variable `OTEL_*`: una puede llevar credenciales (Fable, `msg_6398eac51223`).
- Codex aislado ya llega al colector por su `config.toml`, pero sin terminal ni worktree, así que no se atribuye.
- `cuenta-principal/orq` ya está en `main`: este trabajo parte de ahí y pide su propio permiso (`msg_df85c3f94772`).
- Con el spec aceptado por Denis, avisarle al supervisor el commit: él abre el orquestador para el plan y la implementación
  (`msg_df85c3f94772`).

**Para el plan, de la revisión del spec:** `aislado` agrega al final los argumentos de quien lanza, y con Codex un `-c otel…` pasa sin control
(a Claude sí le rechaza `--settings`); el escenario de textos se prueba con un receptor que guarda pedidos crudos, porque el colector
descarta lo que no está en su lista; `traza:498` le cobra todo Codex al último modelo, y la revisión automática no tiene tarifa: el
costo sale vacío o mal. Falta mirar si el `env` de un `settings.json` puede cambiar la telemetría.

## 2026-12-24 · revisión del spec
Una revisión nueva (`ctx_114201e2be96`, Opus 5.6, effort medium) sobre `1e61395`: `con-cambios`, 3 importantes y 7 menores. Comprobé en el código los tres
importantes y apliqué todos. La versión corregida no tuvo otra revisión. Va a Denis para su OK.

**Pregunta abierta:** `msg_f265b0bfe0a7`, aprobación del spec (huella `9e1b24d75313`), con gate sobre `task_98ae62b2901c`. Con a): cabecera a `Estado: aceptado`, commit, resolver el gate y
avisarle al supervisor el commit.

**Respuesta de Denis** (`msg_def0330261db`): a), spec aceptado. El plan y la implementación los lleva el orquestador que abre el supervisor.
