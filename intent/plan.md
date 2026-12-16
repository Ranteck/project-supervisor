# Plan: métricas de project-supervisor (desde spec.md 2026-12-15 e intent.md 2026-12-15)
Estado: borrador

Decisiones de diseño: Fable 5.2 como arquitecto (8.3), sin revisión cruzada 8.4 (registro
interno, sin migración, `estado` no cambia). Respuesta completa en `intent/avance.md`.
Rutas relativas a `supervisar/skills/supervisar/` salvo indicación.

## Archivos que cambian
Existentes: `scripts/traza`, `scripts/genai.py`, `scripts/telegram` (un comentario),
`SKILL.md`, `supervisar/tests/test_traza.py`, `test_genai.py`, `test_telegram.py`,
`supervisar-orca/src/fuentes.ts`, `worker.ts`, `bot-worker.ts`, `tests/supervisar-orca-copia.sh`.
Nuevos: `scripts/medidas.py` (cálculo común), `scripts/metricas` (CLI), `scripts/responder`
(reply + registro), `supervisar/tests/test_medidas.py`, `test_metricas.py`, `test_responder.py`.
`scripts/estado` no cambia: se reusan `question_fields` y `answer_label`.

## Tests a escribir
| Test (comportamiento observable) | REQ |
| --- | --- |
| Espera hasta la primera respuesta válida; abierta, anulada y reemplazada; mayor y mediana | REQ-1 |
| Fecha ilegible: "sin datos", fuera de la mediana, el resto se muestra | REQ-1, REQ-6 |
| `medidas` y `estado` coinciden en qué preguntas están respondidas | REQ-1 |
| Canal por pregunta: Telegram por `from_handle`, pestaña por `decisión:`, panel/bot/supervisor/reglas por registro, resto "canal sin datos" | REQ-2 |
| `definitiva:` con repregunta: una respuesta; cadena `reemplaza a`: una | REQ-2 |
| `responder`: dos replies a una pregunta quedan con su canal; registro sin permiso: reply sale y código 0 | REQ-2 |
| Tokens por tarea: entrada nueva, caché y salida; "sin tarea" por rol; agente sin telemetría "sin datos" y total parcial | REQ-3, REQ-6 |
| Partición: tareas + sin tarea + ajenos = total de la ventana | REQ-3 |
| Vueltas por estructura (paso raíz, hijas, `aceptado:`); relanzado no duplica; prueba final fallida por su `body`; arreglos sin padre aparte | REQ-4 |
| Resumen: una fila por run según su primera alta válida, con estado y cobertura ("6 de 11 agentes") | REQ-5, REQ-6 |
| Línea "supervisor": sus sesiones salen de los runs; una sesión sin respuestas queda "sin atribuir" | REQ-5 |
| Export: tokens solo en `chat`, con tarea y marca de vuelta; total de Langfuse igual al de `metricas` | REQ-7 |
| Costo estimado rotulado como estimación | REQ-8 |

## Orden de trabajo
1. `medidas.py`: preguntas, espera y canal (REQ-1, REQ-2); lectura de telemetría en streaming
   con un dueño por evento; clasificación de tareas y vueltas por estructura (REQ-3, REQ-4,
   REQ-6); sesiones del supervisor por su archivo `terminal` y por quién respondió preguntas de
   su buzón, excluidas de los runs (REQ-5). `genai.uso` suma la caché de Claude.
2. `traza` usa `medidas` para las preguntas (corrige `traza:1190`). Los tests actuales siguen
   pasando; si alguno fija la respuesta inválida, se explica (6.2).
3. `metricas <slug|--desde --hasta>`: vista por run y resumen por rango (REQ-1 a REQ-6, REQ-8).
4. `responder --id --canal --body-file`: hace el reply, registra `{reply_id, canal}` en
   `<git-common-dir>/supervisar/respuestas.jsonl` y `SKILL.md` lo usa con canal `supervisor` o
   `reglas`. Comentario y test del `--from` en `telegram` (REQ-2).
5. Export a Langfuse: tokens solo en `chat`, atributos de tarea y vuelta en
   `ATRIBUTOS_ORCA_TRAZA`, `chat` de intentos anteriores incluidos (REQ-7).
6. Plugin: `sendPanelResponse` llama a `responder` con `panel` o `bot`; copia en
   `supervisar-orca-copia.sh` (REQ-2). Recién después de integrar `feat/panel-claridad`.

Los pasos 4 y 5 van en paralelo después del 1. Cada paso lo construye un worker (Codex o
Antigravity, nivel medio) con revisión 8.2; prueba final al terminar.

## Riesgos
- Antigravity no emite telemetría: sus runs parecen más baratos. La cobertura por fila lo hace
  visible.
- El supervisor puede hacer un `reply` sin `responder`: esa respuesta queda "canal sin datos".
- El protocolo de respuestas vive en `estado` y en `medidas` y puede divergir; lo cubre el test
  de coincidencia.
- Reexportar a Langfuse puede no pisar los spans viejos (sin verificar).
- Hasta el paso 6, panel y bot salen "canal sin datos".

## Prueba
`python3 -m pytest supervisar/tests` y los tests del plugin (`npm test` en `supervisar-orca`).
Manual: `metricas telegram` contra Orca real, comparar sus tokens por tarea con `traza telegram`
por participante y su total con Langfuse tras reexportar; `metricas --desde 2026-12-14` muestra
una fila por run con cobertura; responder una pregunta desde el panel y verla con su canal.

## Fuera de este plan, para avisar a Denis
`estado` deja de funcionar a los 10.000 mensajes del buzón (`estado:99`). Hoy hay unos 4.000 y
entran unos 117 por día: rompe a principios de febrero.
