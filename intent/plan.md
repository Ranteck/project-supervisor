# Plan: métricas de project-supervisor (desde spec.md 2026-12-15 e intent.md 2026-12-15)
Estado: aceptado

Diseño de Fable 5.2 (8.3) en `intent/avance.md`. Rutas sin prefijo: `supervisar/skills/supervisar/`.

## Archivos que cambian
Existentes: `scripts/traza`, `scripts/genai.py`, `scripts/telegram` (comentario), `SKILL.md`,
`supervisar/README.md`, `supervisar/tests/escenarios.md`, `supervisar/orca-catalog.json` (pin),
`supervisar-orca/README.md`,
`supervisar/tests/test_traza.py`, `test_genai.py`, `test_telegram.py`,
`supervisar-orca/src/fuentes.ts`, `worker.ts`,
`supervisar-orca/test/worker.test.ts`, `adversario.test.ts`, `tests/supervisar-orca-copia.sh`.
Nuevos: `scripts/medidas.py`, `scripts/metricas`, `scripts/responder`,
`supervisar-orca/scripts/responder` (copia), `supervisar/tests/test_medidas.py`,
`test_metricas.py`, `test_responder.py`.

## Tests a escribir
| Test (comportamiento observable) | REQ |
| --- | --- |
| Espera hasta la primera válida; abierta (en un run cerrado, hasta su cierre), anulada (hasta `anulada:`, ignora una `definitiva:` posterior) y reemplazada; mayor y mediana | REQ-1 |
| Fecha ilegible: "sin datos", fuera de la mediana | REQ-1, REQ-6 |
| `medidas` y `estado` coinciden en qué preguntas no anuladas están respondidas | REQ-1 |
| Canal: Telegram por `from_handle`, pestaña por `decisión:`, panel/bot/supervisor por registro, "ya resuelta (panel)" rotulada aparte, resto "canal sin datos" | REQ-2 |
| `reglas` y mensajes libres no cuentan como respuestas de Denis y la salida lo avisa; `definitiva:` con repregunta y cadena `reemplaza a` cuentan una | REQ-2 |
| `responder`: dos replies a una pregunta con su canal; registro sin permiso → reply sale, código 0; línea corrupta → se salta y cuenta "sin datos"; `orca` sin respuesta en 30 s → código 3 | REQ-2, REQ-6 |
| `telegram`: el `--from run:<supervisor>` es la marca del canal | REQ-2 |
| Panel y bot llaman a `responder` con su canal y la ruta del proyecto | REQ-2 |
| Tokens por agente y tarea (entrada nueva, caché, salida); "sin tarea" por rol; sin telemetría "sin datos", total parcial | REQ-3, REQ-6 |
| Partición contra un total conocido con logs y métricas del mismo consumo: tareas + sin tarea + supervisor + ajenos = total, sin duplicar | REQ-3 |
| Vueltas por estructura: arreglos de un paso; paso aceptado no es vuelta; worker parado o relanzado de paso no aceptado; tokens de todos sus dispatches una vez; prueba final fallida por su `body`; arreglos sin padre aparte | REQ-4 |
| Resumen: fila por run por su primera alta válida, con estado, mayor espera, respuestas desde la pestaña, tokens, vueltas y cobertura; `run_not_found` con motivo | REQ-5, REQ-6 |
| Línea "supervisor": suma del rango, sus sesiones fuera de los runs, sesión sin respuestas "sin atribuir" | REQ-5 |
| Export: tokens solo en `chat`, con caché y costo aparte, tarea y vuelta, incluidos intentos anteriores | REQ-7 |
| Costo rotulado como estimación, y parcial si un modelo no tiene tarifa | REQ-8 |
| `--json` no incluye cuerpos ni `payload` de mensajes | REQ-2 |

## Orden de trabajo
1. `medidas.py`: preguntas, espera y canal; telemetría en streaming con un dueño por evento y
   sin duplicar señales; tareas y vueltas por estructura; sesiones del supervisor (archivo
   `terminal` y quién respondió su buzón). `genai.uso` suma la caché de Claude (REQ-1 a REQ-6).
2. `traza` usa `medidas` para las preguntas (corrige `traza:1190`); si un test fija la respuesta
   inválida, se explica (6.2).
3. `metricas <slug|--desde --hasta>`: vista por run, resumen y línea "supervisor" (REQ-1 a
   REQ-6, REQ-8).
4. `responder --id --canal --proyecto (--body|--body-file)`: reply y línea `{reply_id, canal}`
   en una sola escritura a `<git-common-dir>/supervisar/respuestas.jsonl`. `SKILL.md` lo usa
   con `supervisor` o `reglas` y nombra `metricas`. Comentario y test en `telegram` (REQ-2).
5. Export a Langfuse: tokens solo en `chat`, tarea y vuelta en `ATRIBUTOS_ORCA_TRAZA` (REQ-7).
6. Plugin: `sendPanelResponse` llama a `responder` con `panel` o `bot` y la ruta del proyecto;
   copia en `supervisar-orca-copia.sh`; adaptar `worker.test.ts` y `adversario.test.ts` (REQ-2).

Dependencias: 2 tras 1; 3, 4 y 5 en paralelo tras 2 (no comparten archivos); 6 tras 4 y tras
integrar `feat/panel-claridad`. Workers de nivel medio, revisión 8.2 y prueba final.

## Riesgos
- Antigravity no emite telemetría: la cobertura por fila lo muestra.
- Un `reply` directo del supervisor queda "canal sin datos".
- `estado` y `medidas` pueden divergir: lo cubre la paridad. `estado` hoy acepta una
  `definitiva:` tras una anulada, contra `supervisar`: se informa aparte.
- Escrituras simultáneas al registro: una línea por append; una corrupta se salta.
- Reexportar puede no pisar spans viejos en Langfuse: se verifica.
- `medidas` hereda el tope de `estado`: 30.000 mensajes.

## Prueba
`python3 -m pytest supervisar/tests`; en `supervisar-orca`, `orca plugin test . --json`; desde la
raíz, `bash tests/supervisar-orca-copia.sh`. Manual con Orca real: `metricas telegram` contra
`traza telegram` y Langfuse; `metricas --desde 2026-12-14` con filas, cobertura y "supervisor";
una respuesta del panel con su canal.
