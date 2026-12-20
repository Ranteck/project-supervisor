# Pruebas · Tarea 1 (`segundo-plano`)
Fecha: 2026-12-20

## A. Lanzamiento de ejecutores aislados en Orca

### Qué se investigó en Orca (sin modificar ajustes)
- **Código y esquema de Orca (`1.4.316`):**
  - `default-global-settings.js` y `AgentsPane-CCPZ-6ZO.js` exponen `agentCmdOverrides` (*Settings → Agents → Command*), `agentDefaultArgs`, `agentDefaultEnv` y `agentPermissionDefault` (actualmente `full-access`, con `agentDefaultSurface: "terminal"` y `agentCmdOverrides: {}` en el perfil `local-default`).
  - `tui-agent-config.js` y `agent installed --json` registran `claude`, `claude-agent-teams`, `codex` y `antigravity` (`agy`). No existe un agente separado `claude-personal`; en `~/.zshrc`, `claude-personal` es una función que exporta `CLAUDE_CONFIG_DIR="$HOME/.claude-personal"` y `DISABLE_AUTOUPDATER=1`.
  - En el backend (`packed-backend-QcTp3dAF.js`, `tui-agent-launch-command-override.js`, `packed-backend-lazy-orchestration-db-CfgD434V.js`):
    - `agentCmdOverrides` es global por ID de agente en el perfil de Orca, desactiva el catálogo estructurado de chat, y la sonda de versión (`mee`) ejecuta `[...prefixArgs, '--version']` sin contexto del worktree. Además, con `agentPermissionDefault: "full-access"`, `tui-agent-permissions.js` inyecta flags YOLO (`--dangerously-skip-permissions` / `--dangerously-bypass-approvals-and-sandbox`) salvo anulación explícita.
    - `orchestration worker-start --terminal <handle>` (`f2` + `E5n` + `L2`) valida el worktree, exige que la terminal corra un agente reconocido (`isTerminalRunningAgent` o `inspectTerminalProcess` con `scanChildProcesses: true`), espera `tui-idle` e inyecta el preámbulo. No acepta `--model` ni `--effort`.

### Qué se probó con `bwrap` en Orca
- **Run descartable:** `run_02ab20e5ab3d`, creado desde una pestaña descartable (`orca-ide terminal create --command "bash"` + `orca-ide orchestration run-create`).
- **Wrapper mínimo (`/tmp/t1_wrap.sh`, borrado al cierre):** `bwrap --ro-bind / / --dev /dev --proc /proc --bind /tmp /tmp --ro-bind /tmp/t1_empty /tmp/t1_secret_probe` más `--bind` sobre el worktree, estados de agentes (`~/.claude`, `~/.claude-personal`, `~/.codex`, `~/.gemini`, `~/.cache`, `~/.local/state`, `~/.config/orca/agent-hooks`) y `/run/user/$(id -u)`.
- **Tarea de prueba (solo lectura):** leer `wc -c /tmp/t1_secret_probe` (fuera del wrapper contenía 25 bytes; adentro debe dar `0`), ejecutar `touch ~/t1_write_probe 2>&1 || true`, mostrar `CLAUDE_CONFIG_DIR`/`ORCA_CLAUDE_CONFIG_DIR` y responder `worker_done`.

### Comandos y salidas observadas
1. **Error inicial con `zsh` `CORRECT_ALL` (observado):**
   - Comando: `orca-ide terminal create --title "t1-claude" --command "/tmp/t1_wrap.sh claude" --json`
   - Salida en pantalla: `zsh: correct 'claude' to '.claude' [nyae]?` (el shell interactivo interceptó el argumento).
   - Solución probada: envolver `--command` con `sh -c '...'`.
2. **Enmascaramiento en `/tmp` dentro de `bwrap` (observado):**
   - `--ro-bind /dev/null /tmp/t1_secret_probe` falló adentro con `cat: /tmp/t1_secret_probe: Permiso denegado` porque `/tmp` está montado con `nodev`.
   - `--ro-bind /tmp/t1_empty /tmp/t1_secret_probe` (archivo regular vacío `0444`) permitió abrir el archivo y devolvió `0` bytes.
3. **`claude` (`--permission-mode auto`):**
   - Comando: `orca-ide terminal create --command "sh -c '/tmp/t1_wrap.sh claude'"` + `orca-ide orchestration worker-start --terminal <h> --run run_02ab20e5ab3d --spec-file /tmp/t1_spec.txt`
   - Salida (`worker_done` `msg_ade5683803e8`, `ctx_c8829bb03125`, `outcome: succeeded`): `0`, `touch: no se puede efectuar 'touch' sobre '/home/denis/t1_write_probe': Sistema de ficheros de sólo lectura`, `ORCA_CLAUDE_CONFIG_DIR=/home/denis/.claude`.
4. **`claude-personal` (`CLAUDE_CONFIG_DIR="$HOME/.claude-personal" DISABLE_AUTOUPDATER=1 claude --permission-mode auto`):**
   - Comando: `orca-ide terminal create --command "sh -c '/tmp/t1_wrap.sh claude-personal'"` + `worker-start --terminal <h>`
   - Salida (`worker_done` `msg_0f7b9cf7b7af`, `ctx_ed319985a93b`, `outcome: succeeded`): `0`, `touch: no se puede efectuar 'touch' sobre '/home/denis/t1_write_probe': Sistema de ficheros de sólo lectura`, `CLAUDE_CONFIG_DIR=/home/denis/.claude-personal`, `ORCA_CLAUDE_CONFIG_DIR=/home/denis/.claude`. El banner mostró `personal`.
5. **Codex (`codex`):**
   - Sin flags: arrancó en `Ask for approval`, ejecutó la sonda en `bwrap` pero frenó pidiendo confirmación para ejecutar `orca-ide orchestration send` (`escalation` `stopReason: needs-input`).
   - Con `codex --approve-for-me`: frenó al inicio en `agent-update-prompt` (`Update available · 0.178.0 -> 0.179.0`). Tras enviar Escape manual, Orca inyectó la tarea y entregó `worker_done` (`msg_f489000f20e1`, `ctx_f080f0137a10`, `outcome: succeeded`): `0`, `Read-only file system`.
   - Con `codex --approve-for-me -c check_for_update_on_startup=false`: `terminal wait --for tui-idle` pasó sin intervención y entregó `worker_done` (`msg_4fa3451482f7`, `ctx_67705c42e26c`, `outcome: succeeded`): `0`, `Read-only file system`.
6. **Antigravity (`agy`):**
   - Comando: `orca-ide terminal create --command "sh -c '/tmp/t1_wrap.sh antigravity'"` + `worker-start --terminal <h>` (arrancó en `Auto mode`; explicitable con `--mode auto`).
   - Salida (`worker_done` `msg_7c9af002db28`, `ctx_42ae4f88675f`, `outcome: succeeded`): `0 /tmp/t1_secret_probe`, `Sistema de ficheros de sólo lectura`, `ORCA_CLAUDE_CONFIG_DIR=/home/denis/.claude`.

### Conclusión (observado vs supuesto)
- **Observado:** Los cuatro ejecutores (`claude`, `claude-personal`, `codex`, `antigravity`) son lanzables hoy como workers aislados dentro de `bwrap` mediante `orca-ide terminal create --command "sh -c '...'"` + `orca-ide orchestration worker-start --terminal <handle>`, reciben el preámbulo, quedan restringidos al aislamiento y entregan `worker_done`.
- **Observado en código de Orca:** `agentCmdOverrides` es global al perfil y no diferencia `claude-personal` ni proyectos en foco vs segundo plano.
- **No probado:** pasar `--model` y `--effort` desde `aislado` en el wrapper de cada ejecutor (verificado por `--help` de los binarios, sin ejecución en run descartable).

---

## B. Inventario de secretos

- **Método:** búsqueda por nombre de archivo, permisos y `grep -lE` (solo rutas, sin leer ni imprimir valores) sobre el home y los proyectos accesibles hoy.
- **Resultado:** **87** archivos con credenciales, tokens, claves o cookies inventariados en `~/.config/supervisar/secretos` (permisos `600`, carpeta `700`, fuera de todo repo).
- **Observación:** `~/.config/supervisar/telegram.toml` no existe hoy en disco, por lo que no se leyó ni se incluyó.

---

## C. Aviso al celular (`PushNotification`)

### Medición de umbral sin actividad
- **Entorno:** sesiones interactivas temporales de Haiku lanzadas fuera de Orca con `systemd-run --user --wait --pipe --working-directory=<worktree>` y PTY (`pty.fork()`), usando `--model haiku --permission-mode auto --allowedTools Bash,ToolSearch,PushNotification` y un prompt inicial pasado por argv (sin entrada por teclado posterior).
- **Nota sobre los tiempos:** el tiempo medido (`ELAPSED`) cuenta desde el arranque del proceso hasta la respuesta de `PushNotification` e incluye el arranque de hooks y del modelo (`~5–17 s` por encima del argumento `sleep`). En una prueba previa de control en `/tmp` sin confiar la carpeta, Claude Code frenó en el diálogo de confianza (`No, exit` por defecto); en una carpeta ya confiada arranca sin diálogo.

#### Perfil `personal` (`~/.claude-personal`, `CLAUDE_CONFIG_DIR="$HOME/.claude-personal" DISABLE_AUTOUPDATER=1`)
Envíos reales realizados: **3 de 5 máximo**.

| Prueba | `sleep` pedido | `ELAPSED` observado | Respuesta textual observada | Envío |
| --- | --- | --- | --- | --- |
| Antecedente (`despues-de-los-disenos.md`) | 20 s | — | `Not sent — this terminal is active […]` | No |
| 1 | 60 s | 70,6 s | `Terminal notification sent. Mobile push requested.` | Sí (1/5) |
| 2 | 35 s | 47,6 s | `Not sent because you're active in this terminal.` | No |
| 3 | 50 s | 63,7 s | `Terminal notification sent. Mobile push requested.` | Sí (2/5) |
| 4 | 45 s | 62,5 s | `Terminal notification sent. Mobile push requested.` | Sí (3/5) |
| 5 | 40 s | 47,4 s | `Not sent because you're active in this terminal.` | No |
| 6 | 48 s | 56,1 s | `Not sent because you're active in this terminal.` | No |

#### Perfil `claude` (`~/.claude`)
Envíos reales realizados: **2 de 5 máximo**.

| Prueba | `sleep` pedido | `ELAPSED` observado | Respuesta textual observada | Envío |
| --- | --- | --- | --- | --- |
| 1 | 60 s | ~66 s (`Brewed for 1m 6s`) | `Terminal notification sent. Mobile push requested.` | Sí (1/5) |
| 2 | 35 s | 47,8 s | `Not sent because you're active in this terminal.` | No |
| 3 | 45 s | 52,1 s | `Not sent because you're active in this terminal.` | No |
| 4 | 52 s | 66,0 s | `Terminal notification sent. Mobile push requested.` | Sí (2/5) |
| 5 | 48 s | 53,3 s | `Not sent because you're active in this terminal.` | No |
| 6 | 50 s | 58,1 s | `Not sent because you're active in this terminal.` | No |

### Conclusión sobre umbral y recepción
- **Observado:** en los dos perfiles (`~/.claude` y `~/.claude-personal`), el umbral sin actividad se ubica en **(58,1 s, 62,5 s]** (consistente con **60 s** en ambos perfiles). Con menos de `58,1 s` devuelve `Not sent because you're active in this terminal.`; desde `62,5 s` devuelve `Terminal notification sent. Mobile push requested.`.
- **Recepción observada:** Denis confirmó (`msg_c6f619c007c8`) que el aviso de prueba del 2026-12-19 a las 21:27 (perfil `personal`) llegó al celular, sin saber si el teléfono estaba bloqueado.
- **Recepción con el teléfono bloqueado, comprobada en los dos perfiles:** los avisos de las 11:59 del 2026-12-20, pedidos con la espera por hook de abajo (a los 70,8 s en `claude` y 79,3 s en `personal`), llegaron los dos (Denis, `msg_640f967778e0`, a).
- **Tensión con la Tarea 7, resuelta:** la sesión de aviso «solo tiene `PushNotification`» y no puede esperar
  por su cuenta el umbral. Se probó que la espera la haga un hook (abajo); el plan no cambia.

### Espera con un hook, sin más herramientas (perfil `personal`, 2026-12-20, 4.º envío)
Sesión con `--tools PushNotification --allowedTools PushNotification` y
`--settings '{"hooks":{"SessionStart":[{"hooks":[{"type":"command","command":"sleep 65","timeout":95}]}]}}'`,
lanzada con `systemd-run --user` dentro de una PTY. Respuesta a los 71,2 s:
`Terminal notification sent. Mobile push requested.` No hizo falta `Bash` ni `ToolSearch`.

### Comandos exactos para mandar un aviso por perfil (para coordinar la recepción)

**Perfil `claude` (`~/.claude`):**
```bash
systemd-run --user --wait --pipe --working-directory="$PWD" python3 -c '
import os, pty, select, signal, time, re
prompt = "Ejecutá exactamente `sleep 65` en Bash. Después cargá PushNotification con ToolSearch (`select:PushNotification`) y llamá a PushNotification exactamente con el mensaje `prueba segundo-plano claude 65s`. Mostrá la respuesta textual exacta y terminá."
pid, fd = pty.fork()
if pid == 0:
    os.execvpe("claude", ["claude", "--model", "haiku", "--permission-mode", "auto", "--allowedTools", "Bash,ToolSearch,PushNotification", "--", prompt], os.environ.copy())
t0, buf = time.monotonic(), b""
while time.monotonic() - t0 < 120:
    if select.select([fd], [], [], 0.5)[0]:
        chunk = os.read(fd, 4096)
        if not chunk: break
        buf += chunk
        if b"\x1b[6n" in chunk: os.write(fd, b"\x1b[24;1R")
        if time.monotonic() - t0 >= 65 and (b"Mobile push" in buf or b"Not sent" in buf):
            time.sleep(2); os.write(fd, b"/exit\r"); break
try: os.kill(pid, signal.SIGTERM); os.waitpid(pid, 0)
except OSError: pass
os.close(fd)
print(re.sub(rb"\x1b\[[0-9;?]*[A-Za-z]", b" ", buf[-1500:]).decode("utf-8", "replace"))
'
```

**Perfil `personal` (`~/.claude-personal`):**
```bash
systemd-run --user --wait --pipe --working-directory="$PWD" python3 -c '
import os, pty, select, signal, time, re
env = os.environ.copy()
env["CLAUDE_CONFIG_DIR"] = os.path.expanduser("~/.claude-personal")
env["DISABLE_AUTOUPDATER"] = "1"
prompt = "Ejecutá exactamente `sleep 65` en Bash. Después cargá PushNotification con ToolSearch (`select:PushNotification`) y llamá a PushNotification exactamente con el mensaje `prueba segundo-plano personal 65s`. Mostrá la respuesta textual exacta y terminá."
pid, fd = pty.fork()
if pid == 0:
    os.execvpe("claude", ["claude", "--model", "haiku", "--permission-mode", "auto", "--allowedTools", "Bash,ToolSearch,PushNotification", "--", prompt], env)
t0, buf = time.monotonic(), b""
while time.monotonic() - t0 < 120:
    if select.select([fd], [], [], 0.5)[0]:
        chunk = os.read(fd, 4096)
        if not chunk: break
        buf += chunk
        if b"\x1b[6n" in chunk: os.write(fd, b"\x1b[24;1R")
        if time.monotonic() - t0 >= 65 and (b"Mobile push" in buf or b"Not sent" in buf):
            time.sleep(2); os.write(fd, b"/exit\r"); break
try: os.kill(pid, signal.SIGTERM); os.waitpid(pid, 0)
except OSError: pass
os.close(fd)
print(re.sub(rb"\x1b\[[0-9;?]*[A-Za-z]", b" ", buf[-1500:]).decode("utf-8", "replace"))
'
```
