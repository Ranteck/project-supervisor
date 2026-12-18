# Menos tokens: plan de implementación (desde spec.md 2026-12-18 e intent.md 2026-12-18)
Estado: borrador

> **For agentic workers:** REQUIRED SUB-SKILL: superpowers:executing-plans. Cada tarea es un paso de Orca con su worker (nivel medio de la tabla de reparto).

**Goal:** orquestadores que traspasan al 30 %, con el esfuerzo de la regla, menos plugins e índices en cada worktree.

**Architecture:** `estado` arma el comando de retomar completo; las skills fijan cuándo y cómo traspasar; un hook de inicio del plugin prepara los índices; un script de un solo uso aplica y deshace la lista aprobada.

**Tech Stack:** Python 3 (stdlib), Markdown de skills, hooks de Claude Code 2.1.352.

**Spec:** `intent/menos-tokens/spec.md` · **Lista:** `lista.md` · **Pruebas previas:** `relevamiento.md`.

## Global Constraints
- Umbral del orquestador y del supervisor: 30 %. Flag exacto: `--autocompact 500k`, solo en orquestadores.
- Esfuerzo: `high` sin pasos creados en el run, `medium` con pasos.
- Nadie toca la configuración real antes del merge ni sin `lista.md` en `Estado: aceptado`.
- Nunca se imprimen ni se commitean valores de configuración, solo nombres de claves.
- `supervisar-orca/scripts/estado` es copia idéntica: `bash tests/supervisar-orca-copia.sh`.

## Review Focus
- Run caído sin tareas legibles: `estado` no inventa `medium`; va `high` (Tarea 1).
- `graphify` o `codegraph` ausente o colgado: la sesión arranca igual (Tarea 3).
- Dos sesiones que abren a la vez en un worktree: un solo armado (Tarea 3).
- Otra sesión reescribe `.claude.json` durante el cambio: se usa `claude mcp`, no edición directa (Tarea 5).
- Deshacer cuando Denis cambió algo después: solo se revierten las claves tocadas (Tarea 5).

## Trazabilidad
| REQ | Prueba |
| --- | --- |
| 1, 2, 4 | escenarios E102 a E105 (Tarea 2) |
| 3, 4 | `test_retomar_*` (Tarea 1); comprobación después del merge |
| 5, 6, 7, 9 | `test_configurar.py` (Tarea 5); comprobación después del merge |
| 8 | `test_sin_aprobar_no_cambia_nada` (Tarea 5) |
| 10 | `test_grafos.py` (Tarea 3) |
| 11 | E106 (Tarea 2) |
| 12 | `medir.py` da 241 mil (Tarea 4) |

Las cinco tareas son independientes y van en paralelo; cada archivo lo edita una sola.

### Task 1: `estado` retoma con esfuerzo y tope
**Files:** Modify `supervisar/skills/supervisar/scripts/estado` (:622) y su copia en `supervisar-orca/scripts/`; Test `supervisar/tests/test_estado.py` (:220).

**Produces:** `sessions[].command` = `<perfil> --resume <sesión> --effort <high|medium> --autocompact 500k`.

- [ ] Tests que fallan: `test_retomar_con_pasos_va_en_medium` (`run_export`, 1/2: `claude-personal --resume session-new --effort medium --autocompact 500k`), `test_retomar_sin_pasos_va_en_high`, `test_retomar_con_tareas_ilegibles_va_en_high`. El assert de :220 cambia porque el spec cambia el comando.
- [ ] Implementar: `medium` solo si `progress` viene de pasos existentes. `run-use` de las sesiones sin registro no cambia.
- [ ] `uv run --offline --with pytest python3 -m pytest supervisar/tests/test_estado*.py -q` y `bash tests/supervisar-orca-copia.sh` pasan; commit.

### Task 2: reglas de traspaso, esfuerzo y grafos en las skills
**Files:** Modify `supervisar/skills/supervisar/SKILL.md` (:85, pasos 5 y 7, «Contexto»), `handoff-clear/skills/handoff-clear/SKILL.md`, `orquestar/skills/orquestar/SKILL.md` (plantilla del brief), `supervisar/README.md` (:114), `handoff-clear/README.md`; Test `supervisar/tests/escenarios.md` (:121, :606, :681, :971 pasan a 31 %; E102 a E106 nuevos).

**Consumes:** el comando de la Tarea 1; `scripts/grafos [carpeta]` de la Tarea 3.

Textos que fija el plan:
- «Contexto»: el orquestador corre `contexto` al cerrar cada turno. Desde 30 % no lanza otro paso, termina la revisión en curso y traspasa.
- Antes de traspasar agrega a `intent/<feature>/avance.md` un título `## <fecha> · traspaso · sesión <id>` con decisiones, descartes con motivo, hallazgos abiertos y lo próximo, sin secretos ni datos personales, y lo commitea. El prompt nombra ese archivo y la sesión vieja (`<perfil> --resume <id>`), que se consulta solo si falta un dato.
- Plan aceptado: crea los pasos del plan y traspasa enseguida a una sesión en `medium`; si coincide con el 30 %, es un solo traspaso.
- Todo orquestador abre con `--autocompact 500k` dentro de `--command`. Para un caído, se propone el comando que da `estado`, sin rearmarlo.
- Primera línea de `supervisar`: tras un resumen automático, volver a cargar la skill antes de seguir.
- Después de integrar un worker, correr `grafos`. En el brief de workers: con índice, graphify para documentos y CodeGraph para código; si falla, leer directo.

- [ ] RED: correr E102 (31 % con entrega a medio revisar), E103 (decisión solo en la charla), E104 (plan recién aceptado al 12 %), E105 (retomar un caído) y E106 (brief de un worker con índices y sin ellos) con `supervisar/tests/correr-escenario` contra la skill actual; anotar las fallas en `linea-base.md`.
- [ ] Editar con superpowers:writing-skills; `supervisar` no puede terminar más larga que hoy (33 KB).
- [ ] GREEN: E102 a E106 y los cuatro modificados, 3 de 3 cada uno, en `verde.md`; `test_skill.py` y `tests/readme.sh` pasan; commit.

### Task 3: índices en cada worktree
**Files:** Create `supervisar/skills/supervisar/scripts/grafos`, `supervisar/tests/test_grafos.py`; Modify `.claude-plugin/plugin.json` (hook `SessionStart`, `startup|resume`, sin frenar el arranque).

**Produces:** `grafos [carpeta]`, sale siempre 0; un evento en stderr con `outcome` y `code` (`creado`, `al_dia`, `sin_indice`, `es_principal`, `falta_comando`, `fallo`).

- En un worktree cuya carpeta principal tiene `graphify-out/graph.json`: si falta, lo copia sin `.graphify_root` ni las carpetas con fecha; después corre `graphify update .`. Si la principal tiene `.codegraph/`: `codegraph init -y --local-only` la primera vez y `codegraph sync` después.
- `flock` por worktree, 120 segundos de tope por comando; una copia a medias se descarta. Si `graphify-out/` no está ignorado por git, no lo crea.

- [ ] Tests que fallan, con repos temporales y comandos falsos en `PATH`: `test_worktree_nuevo_queda_con_los_dos`, `test_encuentra_codigo_solo_de_la_rama` (con los comandos reales), `test_segunda_vez_solo_actualiza`, `test_sin_indices_en_la_principal_no_crea`, `test_en_la_principal_no_hace_nada`, `test_comando_ausente_o_colgado_sale_0`, `test_dos_a_la_vez_un_solo_armado`, `test_git_status_queda_limpio`.
- [ ] Implementar, tests y `tests/plugin.sh` pasan; commit.

### Task 4: medida
**Files:** Create `intent/menos-tokens/medir.py`; Modify `intent/deuda.md` con `scripts/deuda agregar`.

- [ ] `medir.py <sesión>…` calcula el promedio como dice `evidencia.md`. Con las 8 sesiones da 1.969 llamadas y 241 mil; si no, se para y se informa.
- [ ] Anotar en la deuda: medir los dos primeros intents que cierren después (193 mil o menos; hasta 0,96 vueltas por paso, con `metricas`). Commit.

### Task 5: `configurar.py`, aplicar y deshacer la lista
**Files:** Create `intent/menos-tokens/configurar.py`, `intent/menos-tokens/test_configurar.py`.

**Produces:** `configurar.py ver|aplicar|deshacer [--home <dir>]`. `ver` muestra los cambios exactos por archivo, solo nombres.

- Perfiles: `enabledPlugins` y los MCP de los plugins sincronizados en `deniedMcpServers` de cada `settings.json`. Proyectos: `enabledPlugins` y `deniedMcpServers` en `.claude/settings.local.json` de la carpeta principal, que heredan los worktrees.
- `codex@openai-codex`: `claude plugin uninstall` en los dos perfiles; `deshacer` lo reinstala y repone si estaba prendido.
- Nada toca la cuenta de claude.ai: los conectores se bloquean solo en archivos locales.
- Los cuatro MCP propios: `claude mcp add-json <n> - --scope local` en cada proyecto que los usa, en los dos perfiles (`hex`, solo el personal), y después `claude mcp remove <n> --scope user`.
- Antes de escribir, guarda el valor previo de cada clave en `~/.local/state/supervisar/menos-tokens/` (0600). `deshacer` repone solo esas claves. Escritura atómica; las demás claves no cambian.

- [ ] Tests que fallan, sobre un home temporal y un `claude` falso: `test_sin_aprobar_no_cambia_nada`, `test_aplicar_y_deshacer_deja_igual`, `test_deshacer_respeta_cambios_posteriores`, `test_conserva_otras_claves_y_permisos`, `test_si_falla_agregar_no_borra_el_global`, `test_no_imprime_valores`, `test_aplicar_dos_veces_es_igual`.
- [ ] Implementar; probar además `aplicar` y `deshacer` con el `claude` real en un `CLAUDE_CONFIG_DIR` temporal, y que los `deniedMcpServers` del perfil y del proyecto se suman (si uno pisa al otro, el del proyecto lleva los dos); commit.

## Riesgos
- Más traspasos que antes: si la sesión nueva relee unos 85 mil tokens, no hay ahorro. Lo muestra la medida.
- Un plugin apagado que hacía falta: se suma al proyecto con una línea.

## Entrega y vuelta atrás
Antes de la prueba final: fijar `supervisar/orca-catalog.json` (CLAUDE.md, «Entrega») y pasar todas las suites.
Después del merge: `orca plugin update` y `restart` de `local.supervisar-orca`; `configurar.py ver`, OK de Denis, `configurar.py aplicar`.
Comprobación: el hash del plugin coincide con el catálogo; en un proyecto de cada fila de `lista.md` y en un worktree, `claude plugin list` y `claude mcp list` muestran lo aprobado y nada más; la carpeta del bot supervisor conserva `desktop-commander`; una sesión retomada con el comando de `estado` informa su esfuerzo y 500 mil en `/context`; la primera llamada en un repo vacío ronda los 53 mil.
Señal para volver atrás: una sesión no arranca, o falta en un proyecto algo aprobado y no alcanza con sumarlo.
Cómo deshacer: `configurar.py deshacer`; después, el revert de CLAUDE.md, «Entrega».

## Prueba
Suites de `supervisar/tests`, `tests/*.sh`, `orca plugin check` en `supervisar-orca`, adversario en contexto nuevo sobre las Tareas 1, 3 y 5 (6.4), concilio, `/code-review medium` y prueba final.
