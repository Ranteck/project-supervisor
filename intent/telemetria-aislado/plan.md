# Consumo de los trabajos en segundo plano: plan de implementación (desde spec.md e intent.md, 2026-12-24)
Estado: aceptado · Firmó: Denis (2026-12-24)

> **Para los workers:** una tarea por worker, con TDD. Marcá cada paso con `- [x]` → `- [x]`.

**Objetivo:** que cada trabajo aislado informe tokens y costo a `traza`, sin que salga contenido ni nada llegue a otro destino.

**Arquitectura:** `aislado` fija la telemetría al lanzar: a Claude por el `env` de su `--settings`, a Codex por `-c` y dos variables. Codex
informa por métricas, porque su registro manda la salida de las herramientas (`decisiones/1-senal-de-codex.md`). El colector junta esas métricas
en líneas que `traza` ya sabe leer.

**Tecnología:** Python 3 de biblioteca estándar. Sin dependencias nuevas.

**Spec:** `spec.md` · **Mediciones:** `relevamiento.md`

## Restricciones globales
- Destino único: `http://127.0.0.1:4318`. Ninguna variable `OTEL_*` del entorno se copia.
- Lo que `aislado` no pueda pisar, lo rechaza: `Denied` con código `otel_reservado`, nombrando la clave y nunca su valor.
- Lo oculto o prohibido hoy en `aislado` sigue igual. No se tocan `freno`, `medidas.py`, `metricas` ni `probar-frenos`.
- Nadie abre `settings.json`, credenciales ni lo que lista `~/.config/supervisar/secretos`. Las pruebas usan un HOME temporal y claves falsas.
- El repo es público: sin rutas personales, correos ni ids de sesión en código o tests.

## Foco de revisión
1. Un worktree con coma, espacio o `=` en la ruta no cambia a quién se atribuye el consumo: se omite ese dato y queda la terminal. (Tarea 1)
2. Un prompt que habla de `otel` después de `--` no es un argumento: se lanza. (Tarea 1)
3. Un `config.toml` de Codex ilegible, con claves de más en `[otel]`, o un `~/.codex/.env` con proxy, frena con un mensaje claro, no a mitad del lanzamiento. (Tarea 1)
4. Codex repite cada cifra en `codex.turn.v2.token_usage`: se cuenta una sola vez. (Tarea 2)
5. Una revisión automática al final del turno no cambia el modelo de la fila ni se cobra a la tarifa del modelo principal. (Tarea 2)

## Tareas
Orden: 1 y 2 a la vez, porque no comparten archivos; después la 3, que usa las dos; después la 4. Workers: Sonnet 5.6, effort medium, cuenta principal.

### Tarea 1: telemetría fija en `aislado` (REQ-1, REQ-2, REQ-3, REQ-5)
**Archivos:** cambiar `supervisar/skills/supervisar/scripts/aislado` y `supervisar/tests/test_aislado.py`.

**Produce:**
```python
COLECTOR = 'http://127.0.0.1:4318'                       # la tarea 3 lo reemplaza al probar
def _telemetry_resource(environ) -> str                  # 'orca.terminal.handle=…,orca.worktree.id=…'
def _claude_settings(profile, resource: str) -> str      # suma 'env' y 'otelHeadersHelper': ''
def _codex_telemetry(home, user_args) -> list[str]       # los -c fijos, o Denied('…', 'otel_reservado')
```
- `_telemetry_resource`: cada valor solo si cumple `[A-Za-z0-9_.:/@+~-]+`; si no, se omite con un aviso `degraded`, código `unusable_resource`.
- `env` de Claude: `CLAUDE_CODE_ENABLE_TELEMETRY=1`; `OTEL_LOGS_EXPORTER=otlp`; `OTEL_METRICS_EXPORTER` y `OTEL_TRACES_EXPORTER` en `none`;
  `OTEL_EXPORTER_OTLP_PROTOCOL` y `…_LOGS_PROTOCOL` en `http/json`; `OTEL_EXPORTER_OTLP_ENDPOINT=<COLECTOR>` y `…_LOGS_ENDPOINT=<COLECTOR>/v1/logs`;
  `OTEL_EXPORTER_OTLP_HEADERS`, `…_LOGS_HEADERS` y `BETA_TRACING_ENDPOINT` vacías; `OTEL_RESOURCE_ATTRIBUTES=<resource>`;
  `OTEL_SERVICE_NAME=claude-code`; en `0`: `OTEL_LOG_SYSTEM_PROMPTS`, `OTEL_LOG_TOOL_NAMES`, `OTEL_LOG_USER_PROMPTS`,
  `OTEL_LOG_ASSISTANT_RESPONSES`, `OTEL_LOG_TOOL_DETAILS`, `OTEL_LOG_TOOL_CONTENT`, `OTEL_LOG_RAW_API_BODIES`, `OTEL_LOG_MANAGED_SETTINGS`,
  `OTEL_RESOURCE_INCLUDE_HOST`, `ENABLE_BETA_TRACING_DETAILED`, `CLAUDE_CODE_ENHANCED_TELEMETRY_BETA`.
- Codex, antes de los argumentos de quien lanza: `-c otel.exporter="none"`, `-c otel.trace_exporter="none"`, `-c otel.log_user_prompt=false`,
  `-c otel.metrics_exporter={otlp-http={endpoint="<COLECTOR>/v1/metrics",protocol="json"}}`. Por `--setenv`: `OTEL_RESOURCE_ATTRIBUTES=<resource>` y
  `OTEL_METRIC_EXPORT_INTERVAL=5000` (con los 60 s de fábrica, cerrar la pestaña pierde el último turno).
- Codex rechaza, antes de `--`: `-c`/`--config` (separado, pegado o con `=`) cuya clave, el texto antes del primer `=` sin espacios alrededor, sea `otel` u `otel.…`,
  y `-p`/`--profile`, que trae otro archivo.
- Codex rechaza si `/etc/codex/config.toml` o `~/.codex/config.toml` no se pueden leer como TOML, tienen en `[otel]` una clave fuera de `exporter`,
  `trace_exporter`, `log_user_prompt` y `metrics_exporter`, o un `metrics_exporter` que no sea texto. Si el archivo no existe, sigue.
- Codex rechaza si `~/.codex/.env` no se puede leer o su texto contiene `otel_` o `_proxy`, sin distinguir mayúsculas. Codex carga ese archivo al arrancar y le
  gana al entorno que fija `aislado`. El `.env` del proyecto no lo carga.

- [x] Tests en rojo, con ejecutores falsos que imprimen argumentos y entorno:
  `test_claude_executors_send_fixed_telemetry` (los dos perfiles, `env` exacto y `otelHeadersHelper == ''`);
  `test_codex_sends_only_metrics_to_the_collector` (argumentos exactos y antes de los de quien lanza; las dos variables);
  `test_caller_telemetry_variables_do_not_cross` (otro destino, cabeceras y textos en el entorno: adentro no aparece ninguno, con los tres ejecutores);
  `test_codex_telemetry_arguments_are_refused` (cada forma de `-c`, `--config`, `-p` y `--profile`, también `-c ' otel.x=…'`: salida 4, `otel_reservado`, sin lanzar);
  `test_telemetry_text_after_separator_is_part_of_the_prompt`; `test_codex_config_that_cannot_be_overridden_is_refused` (`headers`,
  `resource_attributes`, TOML roto; el valor no aparece en la salida); `test_codex_config_with_replaceable_exporters_launches`;
  `test_codex_env_file_that_changes_telemetry_is_refused` (cabeceras, recurso, `HTTP_PROXY`, `http_proxy`, ilegible; con otras claves, lanza);
  `test_unsafe_worktree_id_is_left_out` (coma, espacio, `=`: queda la terminal y sale el aviso).
- [x] Implementar hasta verde. Los tests que hoy comparan el `--settings` o los argumentos exactos se actualizan al valor nuevo, sin aflojarlos: el
  cambio pedido los deja viejos. Ningún otro test se edita.
- [x] `python3 -m unittest test_aislado` en `supervisar/tests`, repartido en procesos por grupos de tests: todo verde.
- [x] Commit: `feat(aislado): send token usage to the local collector`.

### Tarea 2: métricas de Codex y costo por modelo (REQ-1, REQ-4)
**Archivos:** cambiar `colector`, `genai.py` y `traza` en `supervisar/skills/supervisar/scripts/`, y `test_colector.py`, `test_genai.py` y `test_traza.py` en
`supervisar/tests/`.

**Produce:** `genai.METRICAS_CODEX = frozenset({'codex.turn.token_usage', 'codex.turn.e2e_duration_ms', 'codex.turn.cost_microusd'})`.
- Colector: de las métricas `codex.*` guarda solo esas. Los puntos de `codex.turn.token_usage` con iguales atributos salvo `token_type` salen en una
  línea, con `valor: null` y `input_token_count`, `cached_token_count`, `cache_write_token_count`, `output_token_count`, `reasoning_token_count` y `total_tokens`
  según `input`, `cached_input`, `cache_write_input`, `output`, `reasoning_output` y `total`. Un `token_type` desconocido se ignora. Lo demás no cambia.
- `traza`, solo en agentes Codex sin costo medido: el costo es la suma por modelo, cada uno a su tarifa y con los tokens de la misma señal. Si algún
  modelo no tiene tarifa, la celda dice `(estimado, parcial)` y sigue la nota «sin tarifa para …». El modelo de la fila es el de más tokens de
  entrada entre los que tienen tarifa; si ninguno tiene, el de más tokens. «Parcial» va en un campo propio, `costo_parcial`: con reintentos se conserva si algún
  intento lo es, también cuando el tipo es `mixto`.

- [x] Tests en rojo. Colector: un pedido con las dos versiones y dos orígenes (`exec`, `subagent_guardian`) deja dos líneas de tokens, y ninguna de
  `codex.sqlite.init.count` ni de `codex.turn.v2.token_usage`; las métricas de Claude quedan igual. `genai.uso` de esa línea: 200 de entrada, 20 de caché, 40 de
  salida, `gpt-6.2-sol` y la terminal. `traza`: `gpt-6.2-sol` con 200/20/40 más `codex-auto-review` con 400/40/80, este último al final, da 600 y 120 tokens,
  `$0.0008 (estimado, parcial)` y modelo `gpt-6.2-sol`; dos modelos con tarifa se cobran cada uno a la suya; un reintento parcial más otro completo sigue «parcial»; dos terminales no se mezclan; sin eventos, «sin
  datos» en tokens y costo, nunca 0.
- [x] Implementar hasta verde, sin editar tests existentes.
- [x] `python3 -m unittest` de `test_colector`, `test_genai`, `test_traza`, `test_medidas`, `test_metricas` y `test_cierre`, en paralelo: todo verde.
- [x] Commit: `feat(traza): count and price Codex usage reported as metrics`.

### Tarea 3: prueba con los programas reales (REQ-1 a REQ-4)
**Archivos:** crear `supervisar/tests/probar-telemetria` (ejecutable); sumarlo al párrafo de certificación de `supervisar/README.md`; borrar
`intent/telemetria-aislado/notas/api-simulada.py`, su punto de partida.
**Parte de** las tareas 1 y 2 unidas. **Usa:** `COLECTOR`, reemplazado al cargar `aislado` como módulo, y el armado de repo temporal de `test_freno.FrenoTests`.

**Produce:** `probar-telemetria claude|claude-personal|codex` lanza el programa instalado dentro de `aislado`, con HOME temporal, contra una API simulada y un
receptor que guarda pedidos y cabeceras. No usa cuota ni credenciales: la dirección de la API y la clave falsa van en el HOME temporal, a Claude por el `env` de
su `settings.json` y a Codex por `model_providers` de su `config.toml`. Imprime `caso → pasa|falla · evidencia`; sale 0 solo si pasan todos y 1 si falta el
programa.

- [x] Casos: **normal** (dos a la vez, en terminales distintas; cada una con sus tokens tras pasar por el `colector` real); **entorno**, **configuración** y
  **argumentos** hostiles (otro destino, secreto en cabeceras y todo texto activado; señuelos en prompt, respuesta, argumento y salida de herramienta): 0 pedidos
  al otro destino y 0 señuelos o secretos en los pedidos crudos, o rechazo `otel_reservado`/`settings_reservado`; **colector apagado**: el turno sale 0.
  Con Codex, además, un turno con revisión automática y la configuración hostil también por `~/.codex/.env`.
- [x] Comprobar que detecta: sin las defensas de la tarea 1, los casos hostiles tienen que fallar. Se anota la salida.
- [x] Corre en menos de un minuto por ejecutor. Commit: `test(aislado): check real executors leak nothing through telemetry`.

### Tarea 4: integrar y verificar (orquestador)
- [x] Unir las tres ramas, traer `main` con `revision-por-riesgo` ya integrada, y correr las suites y `probar-telemetria` con los tres ejecutores.
- [x] A la vez, sobre el mismo commit: adversario en contexto nuevo (Opus 5.6), `/code-review high` y `/pr-review-toolkit:review-pr tests errors comments types`,
  en Opus por ser un cambio de seguridad. Arreglar lo confirmado.
- [x] Prueba final en carpeta limpia, con revisión contra el intent.

### Lo que cambió al construir (revisiones de la tarea 4)
Donde difiere de las tareas de arriba, vale esto:
- Codex ve adentro una copia de su `config.toml` con el `[otel]` fijo, porque un Codex lanzado por el agente no recibe los `-c` (`decisiones/2-codex-anidado.md`).
  Si el archivo falta, está oculto a Codex o no se puede comprobar la copia, `aislado` no lanza (`otel_reservado`). Reemplaza «si el archivo no existe, sigue».
- `codex.turn.cost_microusd` ya no se guarda ni se lee: podía cubrir una parte y reemplazar toda la estimación.
- «Parcial» también marca un turno de Codex interrumpido y una terminal con tokens en más de una señal.
- El consumo que llega después del fin de una tarea va a la última tarea iniciada antes en esa terminal, no a la última de la lista.
- `probar-telemetria` suma el caso «codex anidado».
- `probar-frenos claude` usa Sonnet en vez de Haiku, que se negaba a correr su script (Denis, `msg_44268616ec66`, a). `claude-personal` sigue con Haiku.

## Tests por requisito
| Test | REQ |
| --- | --- |
| `probar-telemetria` normal; tests de colector, `genai` y `traza` de la tarea 2 | REQ-1 |
| `test_caller_telemetry_variables_do_not_cross`, `test_codex_telemetry_arguments_are_refused`, `probar-telemetria` hostiles | REQ-2, REQ-3 |
| `test_codex_config_that_cannot_be_overridden_is_refused`, `test_codex_env_file_that_changes_telemetry_is_refused` | REQ-2, REQ-3 |
| `probar-telemetria` con el colector apagado; «sin datos» en `test_traza` | REQ-4 |
| `test_aislado` completo, sin aflojar ninguno | REQ-5 |
| `test_stale_executor_never_launches` (existe) y el rechazo real después de instalar | REQ-6 |

## Qué se prueba ahora y qué espera
| Ahora | Espera |
| --- | --- |
| Todo el código, con Claude y Codex reales y API simulada | Un turno real de Codex aislado, con revisión automática: desde el 2026-12-26 19:06 |
| Dos turnos reales de `claude` aislados en foco, después del merge | `probar-frenos claude` con Sonnet: con cuota en la cuenta principal; sin comprobar que Sonnet acepte el script |
| El rechazo en segundo plano de un ejecutor sin repetir la prueba | `probar-frenos claude-personal` y `codex`: con cuota en cada cuenta; Codex además arrastra una falla propia (`intent/deuda.md`) |

Integrar no espera la segunda columna. El intent no se cierra ni se archiva hasta que esté.

## Riesgos
- Al instalarlo vencen los certificados: en segundo plano no se lanza nada hasta que pase `probar-frenos`. Hoy el proyecto está en foco.
- Una actualización de Codex puede renombrar la métrica: `traza` diría «sin datos», no un número falso.
- Quien tenga cabeceras o atributos propios en el `[otel]` de Codex, o un proxy en `~/.codex/.env`, no puede lanzar aislado hasta sacarlos.
- La configuración administrada de la máquina (`managed-settings`, `requirements.toml`) le gana a `aislado`; es del administrador, no de quien lanza.
- Claude incluye en el registro el correo y los ids de cuenta; llegan solo al colector local, que los descarta, igual que hoy sin aislar.

## Entrega y vuelta atrás
Antes de la prueba final: `main` integrada con `revision-por-riesgo`; tareas 1 a 4 en verde; revisiones cerradas. Para integrar, `freno pedir` con el permiso propio
de Denis: el anterior no vale.
Después del merge: `systemctl --user restart supervisar-colector`; `claude plugin update` del plugin `project-supervisor`; `probar-frenos` por ejecutor, afuera,
a medida que se pueda.
Comprobación: dos turnos reales de `claude` aislados a la vez aparecen en `traza`, cada uno con sus tokens y costo; en segundo plano, un ejecutor sin
repetir la prueba sale con `stale_executor`.
Señal para volver atrás: `aislado` no lanza en foco, un texto o secreto aparece en un pedido, algo oculto queda a la vista, o el colector deja de guardar.
Cómo deshacer: `git diff --binary <previo> <nuevo> | git apply -R --index`, `git commit -m "revert: telemetria-aislado"` (con su propio `freno`), push y los mismos
pasos posteriores.
