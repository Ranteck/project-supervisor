# Diseño: observabilidad (revisión cruzada, regla 8.4)

Fecha: 2026-12-14. Arquitecto principal: Claude Fable 5.2 (`claude-fable-5-2`), effort max.
Segundo arquitecto: GPT-6.3 Astra en Codex (`gpt-6.3-astra`), effort max, solo lectura. Los dos
recibieron el mismo intent (`87e71b7`) y el mismo relevamiento, y diseñaron sin ver al otro.

## Decisión (diseño de Fable con su respuesta a las objeciones)
1. **Componentes:** `colector` (Python stdlib, servicio de usuario, `127.0.0.1:4318`) recibe
   OTLP/HTTP JSON de Claude Code y Codex y guarda solo atributos permitidos en
   `~/.local/state/supervisar/otel/`. `traza` (Python stdlib, junto a `estado`, importando sus
   lectores) arma a pedido el trace de un intent desde los registros de Orca y la telemetría,
   imprime la línea de tiempo y exporta OTLP. `genai.py` concentra los nombres `gen_ai.*`. El vigía
   de `supervisar-orca` cambia de forma acotada e independiente del colector.
2. **Modelo:** `trace_id = sha256("orca-run:"+run)[:16]`, `span_id` de cada registro de Orca
   (idempotente). Spans de intent, fase, sesión (por handle, con `chat` por request), tarea,
   pregunta, espera de agente y gate; links de espera a reacción y de traspaso a sesión anterior.
   Las sesiones interactivas se vinculan con `OTEL_RESOURCE_ATTRIBUTES` (`ORCA_TERMINAL_HANDLE`,
   `ORCA_WORKTREE_ID`), porque ignoran `TRACEPARENT`.
3. **Tiempo bloqueado:** partición por precedencia; pregunta abierta exacta por ids de Orca,
   atribuida a Denis solo con evidencia de procedencia; agente quieto en dos tramos
   (`created_at`→`delivered_at` retenido, luego hasta el primer evento del destinatario).
4. **Exportación:** sin dependencias nuevas en v1; Langfuse por compose a demanda vía
   `/api/public/otel` con credenciales fuera del repo.
5. **Vigía:** quieto = `done` o `waiting` con `read=0` a su run; latido cada umbral; despertar con
   el mensaje a `run:` de hoy; un aviso por episodio al supervisor con el resultado; `dryRun: false`
   solo tras la prueba de REQ-5.

## Alternativas descartadas
- Astra: auxiliar Python con barrido cada minuto y SQLite privado; Fable lo descarta porque cada
  lectura abre una terminal temporal (60 por hora contra 4 para el mismo plazo).
- Astra: `otelcol-contrib` para filtrar; Fable lo descarta (no está en pacman, el filtro en OTTL no
  tiene tests). Fable verificó que Codex exporta argumentos y salida de herramientas sin opción de
  omitirlos, así que el filtro es obligatorio en cualquier caso.
- `traceparent` en `--payload` de los mensajes: depende de que cada modelo lo copie.
- Marcas de inicio escritas por los agentes: mismo motivo.
- Trace dentro del plugin: sin red ni archivos, y salida de PTY limitada.

## Objeciones de Astra y respuesta
1. **Correo sin cambio de estado** (el vigía no se entera): cambia, se agrega el latido; se
   mantiene sin barrido por minuto.
2. **Espera humana confundida con actividad ajena:** cambia, la espera de Denis se mide de pregunta a
   respuesta por ids y solo se le atribuye con evidencia; se mantiene la espera de agente quieto en
   sesiones de un solo intent.
3. **Cobertura y costo** (la consulta a Fable sin tarea, el costo de Codex): cambia, las sesiones
   entran por vínculo en Orca o por worktree, con cobertura explícita, y el costo de Codex como
   estimación; se mantiene sin marcas escritas por agentes.

## Desacuerdos abiertos y decisiones de Denis
- Vista en el panel (Astra) o solo `traza` y Langfuse (Fable).
- Latido del vigía frente al REQ-5 aprobado de `supervisar-orca` ("sin revisión periódica").
- Marca de procedencia en el protocolo de `supervisar` (fuera de alcance del intent).
- Antigravity sin tokens ni costo en v1.
- Dónde se activa la telemetría fuera del repo.

Preguntas: `msg_9cc0fe6e40e1`, `msg_272c3c5f0073`, `msg_83c29cef71fa`, `msg_926159ad61f5`,
`msg_937dcce6df76`. Respuestas (Denis vía supervisor, 2026-12-14): 1 latido sí, 2 sin marca en
v1, 3 Antigravity "sin datos", 4 `traza` y Langfuse sin panel, 5 activación en
`umbriel-dotfiles-desktop`.
