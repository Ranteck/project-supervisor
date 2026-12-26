# Relevamiento para el plan (2026-12-24)

Medido con Claude Code 2.1.358 y Codex 0.180.0 reales contra una API simulada (`notas/api-simulada.py`) y receptores locales que guardan los
pedidos crudos. Perfiles vacíos, sin cuota ni credenciales, y fuera de `aislado`: adentro falta probarlo (tarea 3 del plan).

## Claude Code
- Con los valores fijos solo en el `env` de `--settings`, el registro trae tokens y costo (`cost_usd`), con la terminal.
- Un `settings.json` de usuario hostil manda todo a otro destino, con prompt, respuesta, comandos y cabeceras. Desde el proyecto,
  Claude ignora destino y textos, pero acepta `OTEL_RESOURCE_ATTRIBUTES` (cambia a quién se atribuye) y `otelHeadersHelper` (manda cabeceras).
- El `env` de `--settings` le gana a los dos. `otelHeadersHelper` no es una variable: hay que fijarlo aparte en `""`. Con las dos cosas,
  0 señuelos, 0 secretos y nada al otro destino. Precedencia: code.claude.com/docs/en/settings; por encima solo queda la configuración
  administrada de la máquina.
- Un proxy en ese `settings.json` no desvía la telemetría. Con el colector apagado el turno sale igual y sin demora.

## Codex
- **El registro (`exporter`) manda los argumentos y la salida de cada herramienta**, aun con `log_user_prompt=false`
  (`codex.tool_result`). No hay opción para apagarlo. Hoy pasa también sin `aislado`: llega solo al colector local, que lo descarta.
- **Las métricas (`metrics_exporter`) salen limpias**: 0 señuelos. `codex.turn.token_usage` trae un punto por `token_type` (`input`,
  `cached_input`, `cache_write_input`, `output`, `reasoning_output`, `total`), con `model` y `session_source` (`subagent_guardian` en la
  revisión automática). `input` incluye la caché, igual que `input_token_count`. `codex.turn.v2.token_usage` repite lo mismo.
- Las trazas también salen sin señuelos, pero llevan muchos más atributos y el uso por pedido no dice el modelo.
- Un turno simulado deja 220 líneas de métricas en el colector; sirven 3 métricas.
- Las métricas salen cada 60 s; `OTEL_METRIC_EXPORT_INTERVAL` lo acorta. `OTEL_RESOURCE_ATTRIBUTES` se respeta, pero Codex no decodifica `%3A`.
- `-c` se mezcla con `~/.codex/config.toml`, no lo reemplaza: `headers` de `metrics_exporter` y `resource_attributes` del archivo se cuelan, y no se
  pueden vaciar desde afuera. `exporter="none"` sí reemplaza la tabla. Entre dos `-c` iguales gana el último. El `[otel]` de un proyecto se ignora.
- `~/.codex/.env` le gana al entorno con que se lanza: puede sumar cabeceras, cambiar la atribución o poner un proxy (lo encontró la revisión del plan). El
  `.env` del proyecto no se carga. La clave de `-c` admite espacios alrededor.
- El `[otel]` de Denis solo tiene `exporter` y `log_user_prompt`: no choca.
- Con el colector apagado el turno sale igual.

## Precio de la revisión automática
OpenAI no publica un precio de API para `codex-auto-review` y dice que con cuenta de ChatGPT es gratis
(help.openai.com/en/articles/20001106-codex-rate-card). Sus tokens se cuentan; su costo queda «sin tarifa», como ya lo muestra `traza`.
