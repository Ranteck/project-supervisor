# Decisión 2: adentro de `aislado`, Codex ve un `config.toml` con el `[otel]` ya fijado
Fecha: 2026-12-24 · Decidió: orquestador (reversible, sin consulta a Fable) · Origen: `review-pr`, hallazgo 1

**Se decide:** con Codex, `aislado` monta sobre `~/.codex/config.toml` una copia en memoria igual a la original, salvo `[otel]`, que lleva los
valores fijos. Los `-c` siguen. Si no puede comprobar que lo demás quedó igual, no lanza.

**Por qué:** los `-c` solo alcanzan al primer proceso. Un `codex` que el agente lanza desde adentro relee el archivo y manda argumentos y salida de
herramientas (reproducido con Codex real): incumple REQ-3, y REQ-2 si el archivo apunta afuera. Es el mismo recurso que `aislado` ya usa con `.claude.json`.

**Descartado:** rechazar cualquier `exporter` del archivo (obliga a Denis a sacar el suyo y deja sin consumo al Codex sin aislar); aceptarlo como límite
(contradice el spec).

**Límite aceptado:** si la PC reemplaza el archivo con la sesión abierta, el montaje se cae y se ve el original, como ya pasa con los secretos
(Denis, `msg_ddbfe3532b9c`, b). Esa decisión era sobre rehacer cómo se tapan los secretos; esto agrega un solo archivo y no la cambia.
