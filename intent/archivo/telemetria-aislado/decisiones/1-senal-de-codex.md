# Decisión 1: Codex aislado informa por métricas, no por registro
Fecha: 2026-12-24 · Decidió: orquestador (reversible, sin consulta a Fable) · Datos: `../relevamiento.md`

**Se decide:** adentro de `aislado`, `exporter` y `trace_exporter` de Codex van en `none` y `metrics_exporter` va al colector local.
El colector junta los puntos de `codex.turn.token_usage` de un mismo modelo y origen en una línea con los nombres que ya usa el registro
(`input_token_count`, `cached_token_count`, `output_token_count`), y de las métricas de Codex guarda solo las que se usan.

**Por qué:** el registro manda los argumentos y la salida de las herramientas, y REQ-3 no acepta que solo el colector los descarte.
Con esos nombres, `genai.py`, `medidas.py` y `traza` leen los tokens sin cambios.

**Descartado:** registro con recorte (los argumentos no se pueden sacar); trazas (más datos afuera y sin modelo por pedido); un filtro
propio entre Codex y el colector (otro proceso que mantener).

**Consecuencia:** de Codex aislado no hay reintentos, y la latencia es la del turno entero (`codex.turn.e2e_duration_ms`), no la de cada pedido.
