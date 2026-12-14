# Avance: observabilidad

## 2026-12-14 · prueba final · run run_cc64f37cd842 · task_0d1d516f7ea3

prueba final: aprueba · commit 245f966a877d93faf477b326187d61834e9bdc75
repo /home/denis/Proyectos/Linux/umbriel-dotfiles-desktop · commit a1c570982d7a7bbc6199a484b3bfb50bc26c6df7
git rev-parse HEAD → exit 0
git status --porcelain → exit 0 · vacío
git -C /home/denis/Proyectos/Linux/umbriel-dotfiles-desktop rev-parse HEAD → exit 0
git -C /home/denis/Proyectos/Linux/umbriel-dotfiles-desktop status --porcelain -- zsh/.zshenv scripts/.config/systemd/user/supervisar-colector.service → exit 0 · vacío
python3 -m unittest discover -s supervisar/tests → exit 0 · 125 pruebas, 8 fallos esperados declarados
timeout 300 orca plugin test supervisar-orca → exit 0 · 221/221
orca plugin check supervisar-orca → exit 0
./supervisar/skills/supervisar/scripts/traza observabilidad → exit 0
bash handoff-clear/tests/test_contexto.sh → exit 0
bash orquestar/tests/check.sh → exit 0
bash jam-noctura/skills/apagado-seguro/scripts/quien-trabaja.test.sh → exit 0
bash jam-noctura/skills/despertador-limite/scripts/cron-despertar.test.sh → exit 0
bash tests/espejos.sh → exit 0
bash tests/plugin.sh → exit 0
bash tests/readme.sh → exit 0
bash tests/supervisar-orca-copia.sh → exit 0
(cd /home/denis/Proyectos/Linux/umbriel-dotfiles-desktop/agent-sync && python3 -m unittest discover -s tests && python3 sync-agents --help) → exit 0 · 53/53
REQ-1/REQ-3 → pasa · un Trace ID, fases intent/spec/plan, tabla de preguntas y reparto de 3.370 + 11.665 + 12.521 + 3.164 = 30.720 s.
REQ-2 → pasa · dos corridas consecutivas con cbf64a9b665a7ff7f171d1a55fdda4af.
REQ-6 → pasa · el worker Codex gpt-6.2-sol «arreglo concilio: vigía» registró 1.688.117 tokens de entrada, 7.445 de salida y USD 0,5337 (estimado). Cobertura listó las 16 filas sin telemetría, marcadas «sin datos».
REQ-7/REQ-10 → pasa · servicio active, único listener 127.0.0.1:4318, OTLP HTTP 200, registro sintético guardado sin PF-SECRETO-123 en ningún JSONL, permisos 700/600.
REQ-5 → pasa · /tmp/claude-1000/s/054496562196/scratchpad/prueba-req5.md: el correo pendiente se leyó a los 5 s y el caso con borrador quedó retenido; evidencia previa, sin repetir.
REQ-9 → pasa · la última línea de stderr es JSON válido con el Trace ID del informe, outcome=success y code=ok.
REQ-11 → no verificable · docker compose no está disponible; las siete imágenes de supervisar/langfuse/compose.yaml tienen versión o digest y todos los puertos publicados usan 127.0.0.1.
Resultado esperado · «línea de tiempo de punta a punta» → cumple · la corrida mostró fases aceptadas, consultas a arquitectos, concilio, workers, preguntas, respuestas y duraciones; las respuestas cuya procedencia no consta quedaron sin atribuir.
Resultado esperado · «tiempo bloqueado… esperando a Denis y… un agente quieto» → cumple · traza:1192-1224,1521-1522 separa atribución y espera por agente; en la corrida se informaron 3h 14m 25s de pregunta sin atribuir y 3h 28m 41s de agente quieto. test_traza.py:311 cubre la atribución directa a Denis.
Resultado esperado · «el vigía… lo despierta… y avisa al supervisor» → cumple · prueba registrada a los 5 s y vigia-worker.test.ts:329,360,394 verifican despertar por latido, aviso y motivos de retención.
Resultado esperado · «Tokens y costo por agente, latencia y reintentos» → cumple · salieron costo medido y estimado, latencias en ms, reintentos por intentos anteriores y cobertura.
Resultado esperado · «Traces en Langfuse» → no verificable · falta Docker Compose; configuración revisada en supervisar/langfuse/compose.yaml.
Restricciones · «OpenTelemetry… un único trace_id… y links para lo asíncrono» → cumple · traza:76,769,1683 y enmienda aprobada de reconstrucción desde Orca; los 550 spans exportados al colector se guardaron con el mismo ID.
Restricciones · «Logs estructurados con trace_id y pocas métricas útiles» → cumple · stderr JSON con traza y resultado; tabla de tokens, costo, latencia y reintentos, y reparto de tiempo.
Restricciones · «Nombres gen_ai.* encapsulados» → cumple · genai.py concentra las constantes; búsqueda en los otros scripts sin ocurrencias.
Restricciones · «Sin prompts ni respuestas completos… ni secretos o datos personales» → cumple · colector:183,224 y genai.py:334 filtran por lista permitida; traza:1748-1774 exporta IDs y atribución de preguntas, sin sus textos; el valor sintético se descartó.
Fuera de alcance · «Cambiar el proceso de revisión con Fable y Astra» → cumple · se muestran las consultas y el concilio en la traza; el cambio de observabilidad no modifica el proceso de revisión.
Fuera de alcance · «Cambiar qué hacen los agentes o el flujo de supervisión» → cumple · los cambios del vigía para este intent son de latido, envío y aviso de estado (vigia-worker.ts:218-248,270-333).
Preguntas abiertas · «Ninguna» → cumple · intent.md:38-39; las decisiones de Langfuse, despertar y correlación constan en intent.md:41-53.
Cambios · «exporta OTLP a un colector local… y… compose» → cumple · traza observabilidad --exportar terminó con HTTP 200, destino colector y 550 spans persistidos; traza:1849-1892 configura el destino alternativo y el Compose está versionado.
Cambios · «lo despierta y avisa al supervisor, extendiendo el vigía» → cumple · vigia-worker.ts:218-248,270-333 y prueba de aviso tras despertar en vigia-worker.test.ts:329.
Cambios · «el trace por intent se arma desde los registros de Orca… atributos de recurso» → cumple · traza:769,875,1209,1255 y zsh/.zshenv:5-9; atribución observada de sesiones Codex y Claude en Consumo por agente.
Flujo · «de punta a punta» → cumple · traza del intent en vivo, exportación OTLP HTTP 200, 550 spans en JSONL y evidencia registrada del despertar.
Finalización · «intent, spec y plan… aceptado, el plan hecho y nada sin commitear» → cumple · los tres artefactos aceptados, tareas con evidencia de implementación y pruebas, estados exigidos vacíos antes y después; queda el humo de Langfuse que el plan permite dejar pendiente.

## 2026-12-14 · revisiones y riesgos aceptados

Triage de la 6.4 (ctx_41fd45782640, 15 hallazgos) y del /code-review high d14091a...feat/observabilidad (10):
Piden cambio (arreglo Python ctx_2ed4646a8a2c): 6.4 #1-#7; review: tarifa Codex (REQ-6), spans chat duplicados, re-ingesta de traza --exportar, http no loopback a Langfuse (nit, barato).
Piden cambio (arreglo TS ctx_a715a48c48ce): review: is_worker con campo inexistente, run_not_found en worker-list, frame de correo > 45 kB, doble despertar a+g, terminal_close_failed tras markSent.
Riesgo aceptado: 6.4 #8-#12 (colector solo en loopback; requieren un proceso local que lo haga a propósito); 6.4 #13-#15 (requieren datos corruptos); review: temporalidad de métricas acumuladas (la activación no exporta métricas: OTEL_METRICS_EXPORTER=none y Codex sin metrics_exporter OTLP; si se activan, hay que arreglarlo antes).
Concilio Codex (ctx_d425eda28600, aprobado con cambios): piden cambio REQ-7 títulos exportados, REQ-3 'anulada:' atribuida a Denis, REQ-4 despertar de a retenido que saltea g, REQ-6 consumo de intentos previos descartado. Descartados: REQ-2 filas duplicadas en el JSONL del colector al exportar dos veces (el colector es un sumidero de solo agregado; traza ignora sus propias líneas y Langfuse hace upsert por spanId, que es donde rige REQ-2); REQ-9 el vigía usa 'id' y no 'trace_id' (convención existente del plugin, igual que panel.refresh; regla 1.2).

Prueba del despertar (REQ-5):
Prueba REQ-5 (2026-12-14 04:24Z), sesión Haiku descartable en run_7c8ce907ff8a:
- Sesión quieta (done) con msg_3fbc7eca8488 sin leer (read=0, el aviso visto e ignorado).
- Mensaje con el comando exacto del vigía (send --type handoff --to run:<run>, msg_fa4e1a2aa9f3): sin warnings, la sesión despertó y msg_3fbc7eca8488 quedó leído a los 5 s (límite 60 s).
- Con texto sin enviar en la pestaña, el mismo envío devolvió warnings=[{code: recipient_delivery_held, message: "...has typed text that is not sent yet..."}], que parseHeldReason mapea a 'borrador'; el vigía no escribe en la pestaña.
- Primer intento descartado: con la consigna de ignorar asuntos 'prueba:', Haiku corrió check para ver el asunto (el aviso no lo muestra) y lo marcó leído; fue un defecto de la consigna, no del vigía.

Concilio: Codex (ctx_d425eda28600) aprobado con cambios, arreglados y probados en la prueba final. Antigravity (ctx_aa8f252050c4) quedó pendiente: su CLI mostró la pantalla de inicio de sesión (sin sesión con el llavero bloqueado de noche).

## 2026-12-14 · concilio Antigravity (pendiente del cierre) · run run_1da32e39e141 · task_ebd207b16ddd

Antigravity (`gemini-4-hydrogen-high`, ctx_5d35fddc48ab): **aprobado con cambios** (msg_88550eab07b0). Triage del supervisor, con OK de Denis para arreglar 1, 2 y 5:

- 1 · `supervisar-orca/src/fuentes.ts` pedía `worker-list --limit 10000` y Orca acepta 1-100 (`invalid_argument`, reproducido): el vigía perdía todo el correo. **Arreglado** (paginación con cursor, `d0bccbe`).
- 2 · `traza` no paginaba `worker-list` (falla con 100+ workers). **Arreglado** (`862c66b`, `ff4f563`).
- 5 · prefijos de proveedor en `colector`, fuera de `genai.py` (REQ-8). **Arreglado** (`522c509`).
- 3 (span padre con tokens de intentos anteriores sin hijos `chat`), 4 (intent reabierto en el mismo run toma el cierre viejo), 6 (`complete` global bloquea avisos de otro proyecto) y 7 (segundo despertar a los 2 min): **riesgo aceptado**; no pierden datos ni fallan en el uso normal de un proyecto.

`/code-review medium`: pin del release (hecho en `8e77c3b`, subtree `daa813c`), cobertura de `resource.terminalHandle` (`432ef0b`) y `invalid_page` (`ff4f563`); el timeout acumulado por páginas queda como riesgo aceptado. Merge `fc2e788`; suites: Python 128 OK (8 xfail), plugin 221/221, `orca plugin check` válido. Plugin instalado actualizado (contentHash `a6cb0c2…`).
