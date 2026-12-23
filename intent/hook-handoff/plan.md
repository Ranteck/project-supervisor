# Hook de handoff: plan de implementación (desde spec.md e intent.md, 2026-12-23)
Estado: aceptado
Aprobación: Denis, `msg_82083315fd83` a la pregunta `msg_54e00c03be71` (a), commit 0861522.

> **Para los workers:** una tarea por worker, con TDD. Marcá cada paso con `- [ ]` → `- [x]`.

**Objetivo:** supervisores y orquestadores traspasan solos al 30 % del contexto, sin que Denis mire.

**Arquitectura:** `handoff-clear` mide (módulo nuevo `medida.py`, que también usa `contexto`). `supervisar`
decide: un script nuevo, `traspaso`, atiende los eventos de Claude Code, reconoce el rol, da la orden,
rechaza lanzamientos y avisa. Se registra en el `plugin.json` de la raíz, junto a los hooks que ya hay.

**Tecnología:** Python 3 de biblioteca estándar y el CLI de Orca. Sin dependencias nuevas.

**Spec:** `intent/hook-handoff/spec.md` · **Datos y pruebas previas:** `intent/hook-handoff/relevamiento.md`

## Restricciones globales
- Umbral: `tokens * 100 >= 30 * ventana`, sin redondear. Margen: turnos 1 a 5; el bloqueo empieza en el 6.
- Un turno es un `message.id` del agente principal. El primero que llega al 30 % es el turno 1.
- El hook nunca traba por un error propio: atrapa todo, lo registra y sale 0. Nada de `onFailure: "block"`.
- Con menos de 30 % no llama a Orca, salvo para retirar un aviso propio todavía abierto. Tope por llamada: 0,3 s sobre un transcript de 19 MB.
- No tocar `aislado`, `probar-frenos` ni sus tests (los cambia `run_173bb565bfbd`).
- Estado en `~/.local/state/supervisar/traspaso/<session_id>.json` (escribible dentro de `aislado`) y
  registro en `~/.local/state/supervisar/traspaso.log`: una línea JSON por orden, rechazo, aviso o error,
  con sesión, rol, run, turno y código; sin comandos ni textos de la conversación.

## Foco de revisión
1. Un commit, un heredoc o un mensaje que **nombra** `orca terminal create` no es un lanzamiento: pasa. (Tarea 2)
2. Un `claude -p` lanzado desde la pestaña de un orquestador hereda su `ORCA_TERMINAL_HANDLE`: queda afuera. (Tarea 2)
3. El supervisor que abre un orquestador usa `-n orq-…`, que no es su nombre: no es su traspaso y se rechaza. (Tarea 2)
4. La sesión vieja no puede cerrarse mientras su run siga tomado por ella. (Tarea 3)
5. Una segunda pestaña de traspaso se rechaza mientras exista la primera, también con dos llamadas a la vez. (Tarea 3)
6. Un proceso de fondo no se pierde ni corre dos veces durante el traspaso. (Tareas 4 y 5)

## Tareas
Orden: 1 → 2 → 3 → 5. La 4 va en paralelo con la 3: no comparten archivos.

### Tarea 1: medir con turnos
**Archivos:** crear `handoff-clear/skills/handoff-clear/scripts/medida.py`; cambiar `contexto` (misma carpeta) y
`handoff-clear/tests/test_contexto.sh`; crear `handoff-clear/tests/test_medida.py` y sumarlo a `tests/plugin.sh`.

**Produce:**
```python
@dataclass(frozen=True)
class Medida:
    tokens: int; ventana: int; turnos: int; nacio_sobre: bool; lanzada_por_sdk: bool; titulo: str
    @property
    def porcentaje(self) -> int: ...      # redondeado, como hoy
def medir(config: str, transcript: str, sesion: str, tool_use_id: str | None = None,
          umbral: int = 30) -> Medida | None   # None: el transcript todavía no tiene turnos
class SinMedida(Exception): ...           # código: sin_transcript | sin_ventana
```
- `turnos`: ids distintos desde el primero sobre el umbral después del último `compact_boundary`; 0 si el
  último está por debajo. Solo si ya da 1 o más y `tool_use_id` no figura en el transcript, suma 1, una vez por turno.
  Si el transcript atrasado todavía no cruzó el umbral, da 0 y el turno cuenta en la llamada siguiente (atraso máximo: uno).
- `nacio_sobre`: el primer turno del transcript ya está sobre el umbral.
- Se conservan el filtro de `<synthetic>` y el cálculo de ventana de hoy.
- `lanzada_por_sdk`: `entrypoint` empieza con `sdk`. `titulo`: último `customTitle` o `agentName`.

- [x] Tests en rojo: 299.999 de 1 millón da `turnos == 0` y 300.000 da 1; dos líneas con el mismo id cuentan 1;
  un `isSidechain` no cuenta; seis ids dan 6; tras `compact_boundary` y un turno al 10 % da 0;
  `tool_use_id` ausente suma 1 sobre el umbral y da 0 al 10 %; dos herramientas del mismo turno dan el mismo número;
  transcript vacío da `None`; primer turno al 35 % da `nacio_sobre`; ventana desconocida da `SinMedida("sin_ventana")`.
- [x] Mover la lógica de `contexto` a `medida.py`. Los casos actuales de `test_contexto.sh` pasan sin editarlos.
- [x] Commit: `feat(handoff-clear): count turns past the context threshold`.

### Tarea 2: orden y bloqueo
**Archivos:** crear `supervisar/skills/supervisar/scripts/traspaso` y `supervisar/tests/test_traspaso.py`; cambiar
`.claude-plugin/plugin.json`.
**Usa:** `medir` de la tarea 1, importado desde `../../../../handoff-clear/skills/handoff-clear/scripts`.

**Produce:** `traspaso` lee el JSON del hook por stdin y despacha por `hook_event_name`. En `plugin.json`, con
`timeout: 10`: `PostToolBatch`; `PreToolUse` con matcher `Bash|Agent|Task|Workflow`; `Stop`; `StopFailure` con matcher `rate_limit`.

Rol, en este orden: con `agent_id` o `lanzada_por_sdk`, ninguno; run de `orca orchestration run-current --json`
igual al archivo `<git-common-dir>/supervisar/run`, supervisor; con otro run y un `objective` que contenga
`intent/`, o título `orq-…`, orquestador; si no, ninguno. Una sesión que tuvo run y ya no lo tiene traspasó: queda libre.

Se rechazan `Agent`, `Task`, `Workflow` y, en Bash, solo en posición de comando: se sacan los heredocs, se separa por
`;`, `&&`, `||`, `|`, `&` y saltos de línea fuera de comillas, y cada parte se lee con `shlex` sin expandir nada, salteando
asignaciones y los prefijos `rtk`, `rtk bypass`, `timeout <n>`, `env` y `command`. Cuentan `orca` u `orca-ide` (solos, con ruta o
como `$ORCA…`) con `orchestration worker-start`, `terminal create`, `worktree create` o `agent launch`, y `git worktree add`, también
con opciones globales de git antes (`-C <dir>`, `-c`, `--git-dir`, `--work-tree`).

Pasa el traspaso propio: un `terminal create` cuyo `--command` lleva `-n <nombre propio>`. El nombre propio es `sup-<repo>` para el
supervisor; para el orquestador, `orq-<slug>` según el `objective` del run (`orq-<repo>` en el intent raíz) o el título `orq-…` de la
sesión, que es el único que hay sin run o si el `objective` no nombra el intent. No se lee el prompt: si le falta `run-use`, la nueva no toma el run y eso ya es una falla de la tarea 3. El motivo del rechazo
trae el nombre esperado y pide escribirlo literal en `--command`.

- [x] Guardar como fixtures las salidas reales de `run-current` (con run: `result.runId` y `result.objective`; sin run: `runId: null`; terminal
  sin panel: error `stable_pane_required`) y de `terminal create --json`.
- [x] Tests en rojo, con un `orca` falso en el `PATH` que devuelve esas fixtures:
  - `PostToolBatch` en los turnos 1 y 5: `additionalContext` con «Quedan 5 turnos» y «Queda 1 turno»; en el 6, «sin margen».
  - `PreToolUse` de `worker-start`: turno 5 pasa; turno 6, `permissionDecision == "deny"` y el motivo nombra `handoff-clear`.
  - En el turno 6 pasan `git commit`, `git push`, `orca orchestration send`, `task-create`, `worker-stop` y el traspaso propio
    (en foco y envuelto en `aislado`); se rechazan `Agent`, `Workflow`, `orca worktree create` y los puntos 1 y 3 del foco como se indica ahí.
  - Worker, subagente, sesión suelta con un run sin `intent/` y `claude -p` al 40 %: salida vacía.
  - Traspaso propio con `$(cat <archivo>)`, `$(cat "$VAR")` y `$(< <archivo>)`: pasa. Con el `-n` de otro intent: se rechaza.
  - Corpus de comandos sacados de las dos skills y de `segundo-plano.md`, más `git -C <dir> worktree add` y `<ruta>/orca-ide`, cada uno con y sin `rtk`: lanzamiento o permitido.
  - `Stop` al 30 %: `decision == "block"` una vez por `prompt_id`, y el motivo lista `session_crons` y `background_tasks`.
  - JSON inválido, Orca caído o transcript ausente: salida 0, sin rechazo y con línea de error en el registro.
- [x] Implementar hasta que pasen. `bash tests/plugin.sh` en verde.
- [x] Commit: `feat(supervisar): order the handoff at 30 % and block new launches`.

### Tarea 3: toma, fallas y cuota
**Archivos:** `traspaso` y `test_traspaso.py`.

El estado se lee y escribe bajo `flock` de la sesión. Transiciones desde el 30 %:

| Estado | Qué lo causa | Orden | Fin de turno | Pasa a |
| --- | --- | --- | --- | --- |
| `pendiente` | llegó al 30 % | traspasar | frena una vez por `prompt_id` | `abriendo`; `falla` si vuelve a terminar sin abrir |
| `abriendo` | `PreToolUse` dejó pasar el traspaso propio | ninguna | frena | `esperando` con el handle que trae `PostToolBatch`; `pendiente` si `terminal create` falló o si llega otro turno sin resultado |
| `esperando` | hay handle | «esperá la toma y cerrá» | frena hasta 5 minutos desde la apertura | `hecho` si el run ya no es suyo; `falla` al vencer |
| `falla` | lo anterior, `SinMedida` o `nacio_sobre` | ninguna | deja terminar | `hecho`; inicio si baja del 30 %; `abriendo` si Denis pidió reintentar y la sesión abre otra |
| `hecho` | la nueva tomó el run | ninguna | deja terminar | final |

- Sin run no hay toma que consultar: en `esperando`, la orden pide verificar las tres líneas de la nueva
  (`handoff-clear`, paso 3) y el cierre propio queda permitido.
- El handle es el primer `term_…` del resultado, con `--json` o sin él. Si no aparece, `esperando` sigue sin handle hasta el plazo.
- Si `abriendo` vuelve a `pendiente` sin resultado (llamada cancelada), la orden pide mirar antes en `orca terminal list` si la pestaña
  quedó abierta: la documentación no dice si `PostToolBatch` corre tras una cancelación.
- Con run, el `terminal close` propio (`"$ORCA_TERMINAL_HANDLE"` o su valor literal) se rechaza en `abriendo`, `esperando` y `falla`.
- Una segunda apertura se rechaza mientras el handle guardado siga en `orca terminal list --limit 10000`, en cualquier estado. El motivo y
  la orden dicen qué pestaña cerrar antes; cerrarla siempre se permite.
- Antes de cada decisión sobre un estado abierto se consulta el run: si ya no es suyo, pasa a `hecho`.
- El bloqueo de lanzamientos rige en `pendiente`, `abriendo`, `esperando` y en `falla` por traspaso, no en las otras dos.
- Cuota: `StopFailure` anota sesión, perfil y hora. Al vencer el plazo, si hay una marca de esta sesión o de otra del mismo
  perfil posterior a la última apertura, no pasa a `falla` ni avisa: vuelve a `pendiente` y conserva el handle, así que la orden es cerrar
  esa pestaña y abrir otra. Cada apertura es un intento nuevo y las marcas anteriores ya no cuentan: una falla real posterior avisa.
- Aviso, uno por sesión, mandado por el script: `orca orchestration send --to run:<id del archivo run>` con asunto
  `pregunta: el traspaso de <nombre propio> no se completó` (sin nombre, el id de sesión), también si la sesión es el supervisor, y `opciones: a) Reintentar · b) Dejarla así` y el motivo en llano en `contexto:`. Con turno noche activo
  (ficha de hoy o de ayer de este proyecto y el informe sin `## Cierre` completo), una línea en `## Para el usuario` de su informe;
  si no se puede escribir (dentro de `aislado` esa carpeta es de solo lectura), va al panel.
  Sin archivo `run` no hay panel: `systemMessage` en la pestaña. Es el único aviso que Denis solo ve si la mira.
- Respuesta a): el agente cierra la pestaña fallida y abre otra. Respuesta b): sigue bloqueado para lanzar.
- Si después traspasa o baja del 30 %, manda `decisión: <msg_id>` con `anulada: traspaso resuelto`. La última ocasión es el
  `PreToolUse` de su propio `terminal close`.

- [x] Tests en rojo: cada fila de la tabla y cada punto de arriba; dos `PreToolUse` simultáneos dejan pasar una sola apertura; reloj inyectado por variable de entorno; dos fallas en la misma
  sesión dan un solo `send`; tras una falla, `worker-start` se rechaza y el traspaso propio pasa; `nacio_sobre`
  avisa una vez y deja lanzar; una marca de cuota vieja no tapa una falla real; con cuota y la pestaña nueva viva, cerrarla y abrir otra
  termina en `hecho`; apertura cancelada sin resultado; informe de turno noche sin permiso de escritura.
- [x] Implementar. Commit: `feat(supervisar): confirm the handoff and report the ones that fail`.

### Tarea 4: reglas
**Archivos:** `supervisar/skills/supervisar/SKILL.md` («Contexto», paso 5 y paso 4 de «Si reportás a uno»),
`supervisar/skills/supervisar/assets/segundo-plano.md`, `handoff-clear/skills/handoff-clear/SKILL.md`, los README de las
dos y `supervisar/tests/escenarios.md` (E6, E7, E43 y uno nuevo).

- El hook mide y ordena; el agente no corre `contexto` en cada turno. Desde el 30 % no empieza pasos; el margen es para cerrar.
- El supervisor traspasa sin OK, lo dice en una línea y tiene su comando: `-n sup-<repo>`, `--effort medium`,
  `run-use --id <su run>`, espera de la toma y cierre. Sigue igual el traspaso al aceptar el plan.
- El registro y el prompt del traspaso llevan preguntas, avisos, workers activos, despertadores (`CronList`), procesos de fondo
  con su comando, y el handle de la pestaña vieja. La vieja los deja corriendo hasta la toma; después los frena y cierra. Al tomar el
  run, la nueva lanza en segundo plano una espera hasta que esa pestaña no figure en `orca terminal list --limit 10000` (si Orca no contesta,
  sigue esperando). Al terminar, la espera la despierta y recién ahí relanza procesos y despertadores. Si la toma falla, siguen en la vieja.
  Caso: la exportación horaria a Langfuse del supervisor.
- El comando de traspaso lleva `--json` en las dos skills y en `segundo-plano.md`.
- Una pregunta abierta a Denis no demora el traspaso. Sin cuota, `despertador-limite` programa la vuelta y después se traspasa.
- [x] Escenario nuevo en rojo con las reglas viejas: supervisor al 30 % con un loop de fondo y una pregunta abierta.
- [x] Cambiar las reglas; correr los cuatro escenarios con `supervisar/tests/correr-escenario` (2 de 3 muestras).
- [x] Commit: `docs(supervisar): make the 30 % handoff automatic`.

### Tarea 5: prueba real en Orca
**Archivos:** `intent/hook-handoff/avance.md`.
- [x] Con `claude --plugin-dir <worktree>`, un run descartable y `SUPERVISAR_TRASPASO_UMBRAL=5` (solo para pruebas; entero
  de 1 a 99, si no, 30), en pestañas interactivas en modo auto: un orquestador en cada perfil y un supervisor de un
  repo de prueba. Comprobar orden a mitad de tarea, rechazo, traspaso, toma y cierre; un traspaso que no toma el run
  deja un solo aviso y se recupera; un loop y un cron de prueba no se pierden ni se duplican; un worker de Claude
  y un `claude -p` no ven nada. Confirmar con `traspaso.log` que corrió el código del worktree. Repetir uno dentro de `aislado` si hay ejecutor certificado; si no, anotarlo.
- [x] Anotar salidas, latencia y lo que no se pudo probar. La cuota y el turno noche quedan con tests simulados: no se provocan en real.

## Cambios al implementar
Ajustes de las dos revisiones (`avance.md`, 2026-12-23). Donde contradicen la Tarea 3, vale esto.
- **Handle:** sale de `result.terminal.handle` o de `Created terminal term_…`; recién después, de otro `term_…` que no sea el propio ni esté en el
  comando. Uno confiable vale aunque la llamada tenga `Exit code`. Con error, o con texto pero sin handle, vuelve a
  `pendiente`; con la salida vacía queda en `esperando` sin handle.
- **Cuota:** el `Stop` en que vence el plazo no da `falla`, y el cierre propio se rechaza mientras siga la pestaña que quedó sin cuota.
- **Apertura bajo el 30 %:** se anota sin llamar a Orca si su `-n` es el título de la sesión. Al cruzar se adopta si sigue viva, y los
  5 minutos cuentan desde ahí. Una sesión sin título no la recuerda.
- **`abriendo` y `Stop`:** si el turno termina sin resultado, vuelve a `pendiente`; un resultado tardío de esa llamada se acepta.
- **`hecho`:** deja de ser final si la sesión vuelve a tener un run; empieza un ciclo nuevo.
- **`nacio_sobre`:** no bloquea lanzamientos, pero admite una sola apertura propia viva y no se cierra mientras exista.
- **Reintento fallido tras una falla:** el bloqueo sigue, también en los turnos 1 a 5.
- **Avisos:** uno de cada ciclo de run, más el de traspaso fallido si el anterior era de otro tipo: esa sesión queda bloqueada y Denis tiene que saberlo.
  Desde la enmienda de REQ-9 (`msg_d0040f084f3c`), si la sesión baja del 30 % y otro traspaso falla, sale un aviso nuevo; dentro de una misma
  falla sigue siendo uno, y los de `sin_medida` y `nacio_sobre` no se repiten. `test_p8_un_solo_aviso_tras_resumen` fijaba la regla vieja y
  pasa a esperar dos preguntas.

## Tests por requisito
| Comportamiento | REQ | Tarea |
| --- | --- | --- |
| Turnos, borde exacto, demora y resumen | 1 | 1 |
| Orden en cada turno con el margen | 2 | 2, 5 |
| Rechazo desde el sexto, salvo el traspaso propio | 3 | 2, 5 |
| Commit, push, mensajes y pasos pasan | 4 | 2 |
| Fin de turno: sigue una vez | 5 | 2, 5 |
| El supervisor traspasa y avisa en una línea | 6 | 4, 5 |
| Worker, subagente, suelta y `claude -p`, sin efecto; dos perfiles | 7 | 2, 5 |
| No cierra sin la toma; pasa despertadores y procesos | 8 | 3, 4 |
| Un aviso por falla de traspaso y uno por sesión de los otros; cuota sin aviso | 9 | 3, 5 |
| Reglas y hook coinciden | 10 | 4 |
| `medir.py <inbox> 2026-12-12 2026-12-23` da la tabla de `relevamiento.md` (comprobado el 2026-12-23) | 11 | prueba final |

## Riesgos
- Un falso positivo frena a un orquestador sano: por eso todo error propio deja pasar.
- Las sesiones ya abiertas siguen sin el hook hasta reiniciarse o traspasar (`claude plugin update`: «restart required to apply»).
- `orca orchestration run-current` puede cambiar con una actualización de Orca: sin rol, el hook no actúa y lo registra.

## Entrega y vuelta atrás
Antes de la prueba final: adversario (6.4) sobre `traspaso`; `/code-review high main...hook-handoff/orq`; revisión de cierre con
  `pr-review-toolkit`; `bash tests/plugin.sh`; `freno comprobar --operacion integrar --destino main` y, como cambia reglas, el OK de Denis.
Después del merge: push; `claude plugin update project-supervisor@project-supervisor` en los dos perfiles; el supervisor traspasa una vez para tomar el hook.
Comprobación: los dos perfiles listan la versión del commit y la sesión nueva del supervisor deja líneas en `traspaso.log` al pasar el 30 %.
  Anotar en `avance.md` fecha y versión instalada en cada perfil y, en `intent/deuda.md`, la medición del REQ-11 a los 10 días de
  esa fecha, con el comando exacto de `medir.py` para los dos perfiles. Los orquestadores abiertos toman el hook en su próximo traspaso.
Señal para volver atrás: se le rechaza un lanzamiento a una sesión que no debía, se abren dos pestañas para un mismo traspaso o se pierde trabajo al cerrar.
Cómo deshacer: `git diff --binary <previo> <nuevo> | git apply -R --index`, `git commit -m "revert: hook-handoff"`, push y
  `claude plugin update` en los dos perfiles. Las sesiones que ya tomaron el hook lo dejan con un traspaso, no con `--resume`, que
  mata sus despertadores y procesos. Los archivos de `traspaso/` quedan sin efecto; las preguntas «el traspaso de…» abiertas se retiran con
  `decisión:` `anulada: hook revertido`.

## Prueba
`bash tests/plugin.sh` (incluye las dos suites nuevas), los cuatro escenarios de la tarea 4 y el registro de la tarea 5.

## Revisión del plan
Codex (`ctx_53e63651b599`) sobre 69a08f8: aprobado con cambios, aplicados. Descartes:
- **Que `sdk` no identifique a `claude -p`:** el transcript real de la prueba trae `entrypoint: sdk-cli` y los interactivos, `cli`.
- **Que perder el run sin haber traspasado deje libre a la sesión:** es lo correcto; el run ya lo coordina otra.

Antigravity (`ctx_971699986d74`) sobre 7a00a2b: aprobado con cambios, aplicados. Descartes:
- **Que `run-current --json` no traiga `objective`:** lo probó sin run. Con un run activo devuelve `result.runId` y `result.objective`.
- **Sumar `PostToolUseFailure`:** no corre cuando se cancela una herramienta, que es el caso que faltaba; lo cubre el cambio de turno.
