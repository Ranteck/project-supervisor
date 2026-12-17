# Plan: métricas de project-supervisor (desde spec.md 2026-12-17 e intent.md 2026-12-15)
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

## Enmienda 2026-12-17: REQ-9 a REQ-14
Desde `intent/spec.md` con REQ-9 a REQ-14. Diseño revisado por Fable 5.2 (8.3), «aprobado con
cambios», ya aplicados: `intent/respuesta-fable-plan-valor-tokens.md` (R). Los pasos 1 a 6 son los
de arriba, ya hechos.

### Archivos que cambian
Existentes: `scripts/medidas.py`, `scripts/metricas`, `scripts/genai.py` (agente, origen, turno,
effort y tarifas de Gemini), `SKILL.md`, `supervisar/README.md`, `supervisar/tests/escenarios.md`,
`supervisar/tests/test_medidas.py`, `test_metricas.py`, `test_genai.py`.
Nuevos: `scripts/hallazgo`, `scripts/agy_uso.py`, `supervisar/tests/test_hallazgo.py`,
`test_agy_uso.py`.
No cambian `supervisar-orca/` ni `traza`: no hay que fijar otro release del plugin.

### Diseño
- **Registro (REQ-9, R §1).** Eventos solo agregados en `<git-common-dir>/supervisar/hallazgos.jsonl`,
  escritos solo por `hallazgo`: `revision` (con 0 o más hallazgos), `cambio` y `escape`. Se
  registra la revisión aunque no encuentre nada. Listas cerradas de paso, severidad y desenlace;
  clave de consumo `dispatch:`, `terminal:`, `agente:` o `workflow:`; base y commit con el SHA
  completo. Todo o nada, en una sola escritura.
- **Quién y cuándo.** El orquestador, después de verificar en el código: una sola llamada por
  verificación, con el desenlace ya decidido (unos US$ 1 por run, contra unos US$ 14 con tres
  llamadas por hallazgo). Él decide al anotar que dos revisores encontraron el mismo defecto.
  Confirmado = `aplicado` o `riesgo`, anotado por alguien que no es el revisor.
- **Arreglos.** Se enlazan en el título de su tarea (`arreglo paso 2: h_… …`); un id desconocido
  se avisa y no cuenta.
- **Únicos.** Entre todos los revisores del mismo commit; con uno solo, "sin comparación".
- **Antigravity (REQ-14, R §3).** `agy_uso.py` abre las bases con `mode=ro`, decodifica el campo
  `data` de `gen_metadata` y une con el dispatch por el preámbulo de Orca (`step_type = 14`),
  extrayendo en SQL solo el id, sin que el texto llegue a Python. Cada pedido va al último dispatch
  cuyo paso es menor o igual al primero que cubre. Si la salida no cierra con razonamiento +
  respuesta, "sin datos: formato de agy desconocido". El effort sale del `worker_done`.
- **Subagentes y turnos (REQ-12, REQ-14, R §4).** Subagentes por `query_source` `agent:` y
  `agent_id`; los de workflow, por `workflow.run_id`. El turno es `session.id` + `prompt.id` del
  hilo principal. El tamaño de contexto es la entrada total del primer pedido del turno, con la
  marca "frío" si más de la mitad es entrada nueva.
- **REQ-11.** Por paso aceptado: el total del run dividido por los pasos aceptados, con el costo
  directo de cada paso al lado; por intent, la suma de sus runs. La salida dice que el orquestador
  no se reparte por paso.

### Tests a escribir
| Test (comportamiento observable) | REQ |
| --- | --- |
| `hallazgo revision` guarda revisión y hallazgos con listas cerradas; una línea inválida rechaza todo; dos escrituras simultáneas dejan dos líneas | REQ-9 |
| `cambio` y `escape` desde otro worktree; un arreglo enlazado por título cuenta como fruto de la revisión; un id desconocido se avisa | REQ-9, REQ-4 |
| Revisión sin hallazgos: "0 hallazgos" con su costo, sin cociente | REQ-9, REQ-10 |
| Dos revisores del mismo commit: únicos, confirmados, costo en dólares de lista con tokens y cociente; uno solo: "sin comparación"; dos revisiones con la misma clave suman el costo una vez | REQ-10 |
| Escape contra su paso; paso sin registro detectado por estructura, incluido el adversario 6.4 | REQ-10, REQ-6 |
| Resumen por rango de REQ-10 y REQ-11 con un escape de otro worktree | REQ-10, REQ-11 |
| Costo por paso aceptado y por intent; run abierto: "sin datos: intent sin cerrar" | REQ-11 |
| Costo por turno con tamaño de contexto, marca "frío", modelo y effort | REQ-12 |
| Subagente que sigue en el turno siguiente: queda entero en su revisión; subagentes con modelo y effort, fuera de "orquestador" y de "sin tarea" | REQ-14 |
| `agy`: dos dispatches en una conversación se reparten por paso; formato desconocido o base ilegible: "sin datos" solo para su dispatch; la salida y el `--json` no tienen texto de la conversación | REQ-14, REQ-6 |
| Partición con subagentes y `agy`: la suma da el total | REQ-14, REQ-3 |
| Arreglo cuyo padre no es un paso cuenta como vuelta | REQ-4 |

REQ-13 no se construye: corrida a mano con el OK de Denis. El plan deja el registro que la alimenta.

### Orden de trabajo
7. `agy_uso.py`: ids de dispatch → modelo, pedidos, entrada total, caché, salida y motivo (REQ-14).
8. `genai.py` y `medidas.py`: subagentes, modelo, effort y turnos en la misma pasada, con la clave
   del acumulador como (dueño, agente) (REQ-12, REQ-14).
9. `hallazgo` y `SKILL.md`: registro y cuándo se anota (REQ-9).
10. `medidas.py` y `metricas`: une 7, 8 y 9; REQ-10, REQ-11, REQ-4 y la salida de REQ-12. Arregla
    los arreglos sin paso padre (deuda) y reconoce el adversario 6.4.
11. Adversario (6.4): partición, doble conteo y privacidad. Las revisiones de cierre se anotan
    con `hallazgo`: es su primer uso real.

Dependencias: 7, 8 y 9 en paralelo (no comparten archivos); 10 tras los tres; 11 tras 10. Workers
de nivel medio, revisión 8.2 y prueba final, según la cuota del momento.

### Riesgos
- El formato de `agy` no está documentado y Orca puede cambiar su preámbulo: los avisos de
  formato y de "ningún worker unido" lo cubren. El consumo es un piso.
- El registro vive en `.git` sin versionar: se pierde si se borra.
- Langfuse no muestra Antigravity: su total queda por debajo del de `metricas` (va en el README).
- `medidas` sigue con el tope de 30.000 mensajes de `estado`.

### Entrega y vuelta atrás
Antes de la prueba final: `python3 -m pytest supervisar/tests` en verde, y guardar
`metricas --desde 2026-12-14 --hasta 2026-12-16 --json` de antes del cambio.
Después del merge: ninguno; la skill se lee desde la carpeta principal.
Comprobación: `metricas panel-claridad` da 19 dispatches de `agy`, 653 pedidos, 7.103.406 de
entrada nueva, 94.182.465 de caché y 853.742 de salida (unos US$ 24,1). El mismo rango cerrado
mantiene los totales de los runs sin Antigravity, salvo el reparto con los subagentes.
Señal para volver atrás: `metricas` falla en un run que antes andaba, o cambia el total de un run
sin Antigravity.
Cómo deshacer: `git diff --binary <previo> <nuevo> | git apply -R --index`,
`git commit -m "revert: valor-tokens"` y push.

### Prueba
La suite, y a mano: la comprobación de arriba; `metricas` sobre `run_e692f911affd` muestra las dos
sesiones de orquestador en Fable `xhigh`; una revisión anotada con `hallazgo` aparece en su run.

## Cambios
- 2026-12-17: suma la enmienda de REQ-9 a REQ-14 (Denis, `a` en `msg_d5c065bb1217`); pasa el
  tope de 750 palabras, como el spec.
