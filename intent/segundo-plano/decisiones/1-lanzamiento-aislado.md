# 1. Lanzamiento de ejecutores aislados desde Orca
Estado: aceptada · Fecha: 2026-12-20

## Contexto
En segundo plano (REQ-6), cada agente del flujo debe correr dentro de `aislado` (`bwrap`, sin acceso a secretos ni escritura fuera de su trabajo, y con `gh`/`git` reemplazados). Hay cuatro ejecutores objetivo: `claude` (`~/.claude`), `claude-personal` (`~/.claude-personal`), `codex` y `antigravity` (`agy`). Además, las skills (`supervisar`, `handoff-clear`, `orquestar`) tienen que lanzar workers y traspasos sin afectar proyectos en `foco` ni depender de cambios manuales en la configuración global de Orca que rompan el otro nivel.

## Opciones
- **Opción A: Ajuste global del agente en Orca (`agentCmdOverrides`) + `worker-start --agent`.**
  - *Pros:* permite pasar `--model` y `--effort` como flags directos de `worker-start`; no requiere crear la pestaña en dos pasos.
  - *Contras:* `agentCmdOverrides` es global al perfil de Orca (afectaría a proyectos en `foco` si no se condiciona por proyecto); no existe un agente separado `claude-personal` en Orca; desactiva el catálogo de chat estructurado (`tui-agent-launch-command-override.js`); la sonda de versión (`--version`) de Orca corre `[...prefixArgs, '--version']` sin conocer el worktree; y con `agentPermissionDefault: "full-access"`, Orca agrega `--dangerously-skip-permissions` / `--dangerously-bypass-approvals-and-sandbox` salvo que se reemplace `agentDefaultArgs`.
- **Opción B: `orca terminal create --command "sh -c '...'"` + `orca orchestration worker-start --terminal <handle>`.**
  - *Pros:* aísla por lanzamiento sin tocar ajustes globales de Orca ni proyectos en `foco`; soporta los cuatro ejecutores de manera uniforme (`claude`, `claude-personal` con `CLAUDE_CONFIG_DIR="$HOME/.claude-personal" DISABLE_AUTOUPDATER=1`, `codex --approve-for-me -c check_for_update_on_startup=false` y `agy --mode auto`); probado en vivo con éxito en los cuatro ejecutores dentro de `bwrap` (`pruebas.md`).
  - *Contras:* requiere dos pasos (`terminal create` y luego `worker-start --terminal`, con `terminal wait --for tui-idle` previo o dejando que `worker-start` espere); `worker-start --terminal` no admite `--model` ni `--effort`, por lo que esos flags deben pasarse al ejecutor a través de `aislado`; en shells interactivas con corrección ortográfica (`zsh` `CORRECT_ALL`), `--command` debe envolverse en `sh -c '...'` para evitar prompts como `correct 'claude' to '.claude'`.

## Elegida y por qué
**Opción B** (`orca terminal create --command "sh -c '...'"` seguido de `orca orchestration worker-start --terminal <handle>`).

Cumple REQ-2 (deja `foco` intacto sin tocar `agentCmdOverrides` ni permisos globales de Orca), cubre a `claude-personal` que no tiene ID propio en Orca, evita los flags YOLO que Orca inyectaría por su configuración `full-access` actual y quedó verificada de punta a punta para los cuatro ejecutores (`claude`, `claude-personal`, `codex`, `antigravity`).

Contrato de lanzamiento por ejecutor que implementará `aislado` (Tarea 6):
- **Envoltorio en `terminal create`:** siempre `sh -c '<ruta>/aislado ... -- <ejecutor> <args>'` para aislar de la autocorrección de `zsh`.
- **`claude`:** `claude --permission-mode auto` (+ `--model` / `--effort` si corresponden).
- **`claude-personal`:** `CLAUDE_CONFIG_DIR="$HOME/.claude-personal" DISABLE_AUTOUPDATER=1 claude --permission-mode auto` (+ `--model` / `--effort`).
- **`codex`:** `codex --approve-for-me -c check_for_update_on_startup=false` (+ `--model` / `-c model_reasoning_effort=...`). Sin `--dangerously-bypass-hook-trust` ni `--dangerously-bypass-approvals-and-sandbox`.
- **`antigravity`:** `agy --mode auto` (+ `--model` / `--effort`).
- **Enmascaramiento en `bwrap`:** para archivos regulares sobre montajes con `nodev` (como `/tmp`), montar un archivo vacío `0444` en vez de `/dev/null` para evitar `Permiso denegado`.

## Consecuencias
- **Para la Tarea 6 (`aislado` y `probar-frenos`):** `aislado` debe aceptar parámetros de modelo/esfuerzo del ejecutor (o pasar argumentos tras `--`) porque `worker-start --terminal` los rechaza, y debe fijar `CLAUDE_CONFIG_DIR` para `claude-personal` y `-c check_for_update_on_startup=false` para `codex`.
- **Para la Tarea 6 (inventario):** incluye credenciales propias de los agentes, que cada uno necesita para
  funcionar, y alguna ruta que puede no existir al lanzar. `aislado` deja a cada ejecutor solo las suyas, tapa
  las de los demás y no falla por una ruta ausente.
- **Para la Tarea 7 (`guardia`):** el aviso se pide recién tras unos 60 s sin actividad, en los dos perfiles.
  La espera la hace un hook `SessionStart` (`sleep 65`) pasado con `--settings`, así la sesión temporal tiene
  solo `PushNotification` (`--tools PushNotification`). Probado en `pruebas.md`. `guardia` la lanza separada
  de la pasada, que así tarda menos de 60 s, y lee el resultado después para reintentar una vez.
- **Para la Tarea 9 (skills):** los lanzamientos de workers y traspasos en segundo plano usarán el par `orca terminal create --command "sh -c '...'"` + `worker-start --terminal` (para workers) o `terminal create` directo (para traspasos del orquestador), sin modificar ajustes de Orca.
- **Cuándo revisar:** si Orca agrega en el futuro un `--command-wrapper` por lanzamiento en `worker-start --agent` o perfiles separados de Claude, se puede simplificar a un solo comando.

## Quién decidió
El orquestador, sobre la propuesta del worker `task_7377f1308dcf`, la investigación de Orca `1.4.316` y
`intent/segundo-plano/pruebas.md`. La espera con hook la probó el orquestador.
