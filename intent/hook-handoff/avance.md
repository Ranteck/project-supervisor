# Avance: hook de handoff

## 2026-12-23 · traspaso · sesión 58495e21-38fc-41a3-ad5b-84e3367c0081
Run `run_960d823c5c65`. Commits de la sesión: `b6a6585..e7e0b36`, locales, sin pushear.

**Hecho**
- Intent aceptado (`msg_4d8efd2ee8a1`) y enmendado: meta de 15 turnos para 9 de cada 10 sesiones (`msg_6be7e9fa8276`).
  `firma intent` salió con `not_segundo_plano`; el supervisor ya lo sabe.
- Spec aceptado con margen de 5 (`msg_f90a3c5da5ec`).
- Plan en borrador. La revisión de Codex está aplicada en `e7e0b36` y registrada (`r_00c70ac2b67e`).

**Decisiones**
- Mide `handoff-clear` y decide `supervisar`: el rol y el aviso dependen de su run y su protocolo.
- El rol sale de `run-current` y del título; nunca de la pestaña sola, porque un `claude -p` la hereda.
- Todo error propio del hook deja pasar: un falso positivo cuesta más que un traspaso perdido.
- Quien espera una respuesta de Denis también traspasa.

**Descartes**
- Revisión de Fable: la había pedido Fable, no Denis, y revisar un spec no es uno de sus casos. Fue al concilio.
- `onFailure: "block"` y parar la sesión con el tope de `Stop`: el tope vuelve a cero con cada herramienta.
- Los del concilio, con motivo, están en `relevamiento.md` (spec) y `plan.md` (plan).

**Abierto**
- Antigravity (`ctx_971699986d74`, tarea `task_9e50995cc7c2`) revisa el plan en `69a08f8`, antes de los cambios de Codex:
  parte de sus hallazgos puede estar resuelta. Falta leerlo, aplicarlo y registrarlo con `hallazgo`.
- El plan no se le mandó a Denis. No hay preguntas abiertas de este run.

**Lo próximo**
1. Cerrar la revisión de Antigravity y releer el plan entero (tuvo muchos cambios juntos).
2. Mandar a Denis por el panel la `pregunta:` de aprobación, con la explicación en llano en `contexto:` y sin « · » adentro:
   el panel no muestra `resumen:`.
3. Con su OK: aceptar el plan, crear los pasos y traspasar en medium antes de lanzar workers.

## 2026-12-23 · traspaso · sesión d9d46ab7-8b3c-49d6-b64d-f8147d6a381b
Run `run_960d823c5c65`. Commits: `0861522` y el de este registro, locales, sin pushear. Proyecto en foco.

**Hecho**
- Revisión de Antigravity verificada, aplicada y registrada (`r_e535bf6e9285`): nueve aplicados, uno descartado.
- Plan aceptado por Denis (`msg_82083315fd83` a `msg_54e00c03be71`, a).
- Pasos creados, sin lanzar: 1 `task_91e8d9301f25`, 2 `task_501c7cc06aaf`, 3 `task_315a898d57ec`, 4 `task_89bf4c4363ab`,
  5 `task_33dcce20f56f`. Orca los muestra todos `ready`: el orden (1 → 2 → 3 → 5, y la 4 en paralelo con la 3) está solo en el plan.

**Decisiones**
- El traspaso propio se reconoce por `-n <nombre propio>`, sin leer el prompt: leerlo rechazaba traspasos legítimos.
- `abriendo` sale también por cambio de turno: la documentación de hooks no dice si `PostToolBatch` corre tras una cancelación.
- Sin archivo `run` el aviso de falla va a la pestaña, no al panel. Se le dijo a Denis en la pregunta y aprobó.

**Descartes**
- Que `run-current --json` no traiga `objective`, y sumar `PostToolUseFailure`: motivos en `plan.md`.

**Abierto**
- Nada: sin workers activos, preguntas ni gates.

**Lo próximo**
1. Lanzar el worker del paso 1 (hijo de su paso, con `--parent`), revisarlo y aceptarlo; después, el orden del plan.

## 2026-12-23 · traspaso · sesión 53a21d85-e150-4d63-8095-a7d8b6c2f825
Run `run_960d823c5c65`. Commits: `edaaef7..3c25c7f` en `hook-handoff/orq` y `a6ec1ce` en `hook-handoff-p4/reglas`, locales, sin pushear.

**Hecho**
- Paso 1 aceptado (`edaaef7`): sin diferencias con el `contexto` anterior en unos 45 transcripts reales; peor caso 0,115 s con 19,9 MB.
- Paso 2 aceptado (`4b5360b` y su arreglo `3c25c7f`): contra 1063 comandos reales ya no se escapa ninguna de las formas de lanzar buscadas (antes, 70).
- Paso 4 entregado y revisado, sin aceptar (`a6ec1ce`, worktree `hook-handoff-reglas`): E6, E7, E43 y E128 en 2 de 2, calificados por el worker.

**Decisiones**
- Sin nombre propio válido, `terminal create` pasa y cuenta como apertura propia: si no, la sesión no podría traspasar.
- `SinMedida` avisa solo en `Stop` y solo con rol; `CLAUDE_CODE_ENTRYPOINT` que empieza con `sdk` deja afuera a `claude -p` (probado).
- El segundo `Stop` del mismo `prompt_id` sin abrir pasa a `falla`. Cambia una aserción de un test del paso 2.
- Paso 4 en Sonnet: a Gemini le quedaba 9 % semanal, y a Codex, 9 %.

**Descartes**
- Rechazar los comandos que no se pueden analizar, y exigir que `--command` abra Claude (revisión automática de seguridad): el plan deja pasar
  ante la duda y el spec acepta que es una guarda contra olvidos.
- `nohup`, `xargs` y scripts en archivos: mismo motivo.

**Abierto**
- Paso 3 en curso: `ctx_9199a71e1336` (tarea `task_6aa699fe8ad8`), Antigravity, en la carpeta del orquestador. Sus tres dudas se contestaron en `msg_d2ad114ff5ee`.
- Pregunta a Denis `msg_308bb37e1b77`, con gate `gate_32d203290f1b` en el paso 4: si el supervisor traspasa fuera de `aislado` en segundo plano.
- Al paso 4 le falta: E8 (pide proponer y esperar OK) y el criterio 1 de E102 (medir en cada turno) contradicen la regla nueva; aplicar la
  respuesta de Denis; comparar los textos con lo que haga el paso 3; integrar su rama y borrar el worktree.
- Una mudanza con `orca worktree create` después del turno 5 se rechaza. No se decidió si alcanza con prepararla antes.
- `tests/plugin.sh` no queda en verde: `test_large_fetch_inside_still_works` y
  `test_loose_object_folder_cannot_be_renamed_and_new_objects_still_land_in_it` de `test_aislado.py` fallan también en `2fba01b`, por «Enlace
  cruzado entre dispositivos». Son de `run_173bb565bfbd`; hay que resolverlos antes de integrar.
- `claude plugin validate` sin correr sobre `a6ec1ce`: una regla de Denis pide su confirmación.
- Un worker de Codex arrancó sin herramienta para ejecutar comandos (`ctx_eae29bf160ed`). Causa desconocida.

**Lo próximo**
1. Al llegar el paso 3: leer el diff, correr la suite repartida por archivo y aceptarlo o mandar un arreglo.
2. Con la respuesta de Denis, resolver el gate y mandar un solo arreglo del paso 4 con lo de arriba.
3. Después, el paso 5.

## 2026-12-23 · traspaso · sesión d0bd8e95-6df4-4cea-a0f5-7a1340bf3adf
Run `run_960d823c5c65`. Commits: `7dc5a00..1b9f4b0` y el de este registro en `hook-handoff/orq`, locales, sin pushear. Incluye `main` hasta `6264419`.

**Hecho**
- Paso 3 aceptado: `7dc5a00` y su arreglo `e0374e3` (siete defectos de la revisión y uno que encontró el worker: anular un aviso fallaba y dejaba el estado abierto).
- Paso 4 aceptado: `a6ec1ce` y `c92e7e7`, integrados en `1b9f4b0`. Denis respondió a) a `msg_308bb37e1b77`: el supervisor traspasa sin `aislado`
  también en segundo plano. E8, E102 y E128 (hoy E131) en 3 de 3, calificados por el worker; leí una muestra. Su worktree y su rama ya se borraron.
- Suite completa sobre `7dc5a00`: solo fallan los dos tests conocidos de `test_aislado.py`. Sobre `1b9f4b0` corrí `test_traspaso` (51), `test_skill`,
  `test_correr_escenario`, `test_nivel`, `test_catalogo` y `readme.sh`, en verde. `handoff-clear` pasó sobre `e0374e3`.

**Decisiones**
- Cambia el plan: una respuesta de `terminal create` con texto y sin `term_…` vuelve a `pendiente` y pide mirar `terminal list`; sin texto sigue en `esperando`.
  Los rechazos de permisos reales llegan como texto libre y dejaban la sesión trabada 5 minutos con un aviso falso. Falta pasarlo a `plan.md` al cerrar.
- `nacio_sobre` se apaga si la sesión bajó del umbral. Un envío fallido se reintenta una vez, salvo timeout, y si no sale va a `systemMessage`.
- Si el hook rechaza el worktree de una mudanza, se traspasa en la carpeta actual y la nueva se muda.
- E128 pasó a E131 porque `main` ocupó E128 a E130.

**Descartes (riesgo aceptado)**
- Con `nacio_sobre` vigente no se rechaza abrir y cerrar en un mismo comando: ahí el hook no ordena traspasar.
- Un rechazo cuyo texto cite un `term_…` se toma como apertura; al vencer el plazo avisa.

**Abierto**
- Paso 5 sin lanzar. `SUPERVISAR_TRASPASO_UMBRAL=5` no sirve: esta sesión estaba en 13 % a poco de arrancar, así que nacería sobre el umbral y el hook no
  ordenaría nada. Medir el primer turno de cada perfil y usar un valor por encima.
- Sin capturar de un Claude Code real: `tool_response` de `PostToolBatch` con la apertura hecha, rechazada por permisos y cancelada. Va en el paso 5.
- `tests/plugin.sh` completo y `claude plugin validate` sin correr sobre `1b9f4b0`; el segundo pide confirmación de Denis. Los dos fallos de `test_aislado.py` siguen siendo de `run_173bb565bfbd`.

**Lo próximo**
1. Paso 5: prueba real en Orca, con lo de «Abierto».
2. Después, lo de «Antes de la prueba final» del plan: adversario sobre `traspaso`, `/code-review high`, revisión de cierre, freno y OK de Denis.

## 2026-12-23 · paso 5, prueba real
Claude Code 2.1.357, sonnet/low, `--plugin-dir` del worktree (base 191758b), repo descartable. El debug de cada sesión muestra
`project-supervisor@inline` y «overrides installed version»: corrió solo el hook del worktree.

**Umbral 10** en los dos perfiles. Primer turno, ventana 1M: `claude` 74.159 (7,4 %), `claude-personal` 77.656 (7,8 %).
`SUPERVISAR_TRASPASO_UMBRAL=10` confirmado en `/proc/<pid>/environ` de una sesión y de una sucesora (perfil `claude`).

| # | Resultado | Evidencia |
| --- | --- | --- |
| 1 orquestador, personal | pasa | orden en cada turno 1–13; `git commit` pasó; `git worktree add` rechazado (primer intento, en el turno 8); la nueva tomó el run; la vieja se cerró después (`hecho`, `run_cedido`). El prompt le pidió demorar el traspaso hasta el final. |
| 2 orquestador, principal | pasa | traspasó sin que se le dijera cuándo (turno 3); cierre tras `run_cedido`. Borde, en otra sesión: `worktree add` permitido en los turnos 2–5 y rechazado en el 6; márgenes «Queda 1 turno» (5) y «sin margen» (6). El prompt daba el comando de la sucesora. |
| 3 supervisor | pasa | rol `supervisor`, sin pedir OK, una línea «Traspaso ahora a una pestaña nueva (claude, sesión sup-<repo>)», `-n` puesto por el agente; `run_cedido` a los 26 s. |
| 4 sucesora sin `run-use` | pasa | `falla` `plazo_vencido` a los 5 min 43 s (se evalúa en el primer evento tras el plazo); un solo `pregunta:`; rechazados `worktree add`, cierre propio y segunda pestaña; el turno terminó; con a) cerró la fallida, abrió otra, `hecho` y `decisión: … anulada`. |
| 5 loop y cron | pasa | la vieja hizo `TaskStop` y `CronDelete` antes de cerrar; loop: última línea vieja 11:26:18, primera nueva 11:26:39; la nueva recreó el cron. El cron viejo no llegó a disparar antes del traspaso. |
| 6 worker y `claude -p` | pasa (orden); rechazo sin ejercitar | worker (`worker-start --terminal`) al 14 %, 4 turnos sobre el umbral, y `claude -p` al 12 %, 3 turnos: sin órdenes, sin estado, sin líneas en el log. Ninguno llegó al turno 6, donde un rol empezaría a rechazar. |
| 7a apertura hecha | pasa | con y sin `--json` → `esperando` con el handle. |
| 7b rechazada por permisos | pasa | `create_fallo` → `pendiente`, pide mirar `terminal list`. |
| 7c cancelada con Escape | pasa | `PostToolBatch` **no** corrió; quedó `abriendo` hasta el turno siguiente: `apertura_cancelada` → `pendiente`. |
| 8 dentro de `aislado` | no probado | sin ejecutor certificado: `ejecutores.json` tiene `claude-personal` 2.1.356 (instalado 2.1.357) y no tiene `claude`; en el repo descartable `aislado` además respondió `missing_hooks` «Hooks de freno sin instalar» (exit 4). |
| 9 latencia y errores | medido | tabla abajo; todas las corridas salieron con status 0 y `traspaso.log` no tiene eventos `error`. |

**`tool_response` real** (Bash llega como texto; cada llamada de `tool_calls` trae solo `tool_name`, `tool_input`, `tool_use_id`, `tool_response`):
```text
a) con --json:  "Traspaso: abro pestaña nueva…\n{\n \"ok\": true,\n \"result\": {\n \"terminal\": {… \"handle\": \"term_…\" …}}}"   (texto previo por un echo de la misma llamada)
a) sin --json:  "Created terminal term_… [visible]"
b) permisos:    "Permission to use Bash with command orca terminal create --command '…' --json has been denied."
c) Escape:      no hay PostToolBatch
```
Un rechazo del propio hook llega como "PreToolUse:Bash hook error: Bloqueado en el turno 6 …".

**Latencia** (ms, del debug de Claude Code; transcripts chicos):

| Evento | Con rol: n / mediana / máx | Sin rol: n / mediana / máx |
| --- | --- | --- |
| PreToolUse (Bash) | 74 / 50 / 503 | 3 / 42 / 52 |
| PostToolBatch | 99 / 76 / 307 | 9 / 48 / 79 |
| Stop | 20 / 79 / 128 | 4 / 92 / 147 |

**Desvíos y observaciones** (ningún defecto funcional visto contra la tabla de estados)
- Dos llamadas pasaron el tope de 0,3 s: `PreToolUse` 503 ms y `PostToolBatch` 307 ms, 11:26:27, la apertura de la sesión del escenario 1.
  Repetir: `lat.py` sobre los debug logs. Causa sin determinar.
- Riesgo, reproducido solo llamando a la función, no en una sesión: `traspaso:1586` (`_extraer_handle_respuesta`) toma el primer `term_…` cuando
  hay texto antes del JSON; `'term_VIEJA\n{…"handle":"term_NUEVA"…}'` devuelve `term_VIEJA`. En la sesión real hubo texto antes del JSON, sin handle.
  Es lo que dice el plan («el primer `term_…`»).
- zsh con `correct` frenó dos arranques en «correct … [nyae]?» por la ruta de `--debug-file` de la prueba; contesté `n`. Una sucesora cuyo comando
  dispare la corrección queda sin arrancar.
- La vieja del escenario 1 tardó 6 min 42 s en cerrarse: su bucle de espera (escrito por el modelo) no reconocía `runId=none`. El hook no avisó: el run ya estaba cedido.

**Sin probar:** cuota (`StopFailure`) y turno noche, cubiertos solo por tests simulados; `aislado`; el tope sobre un transcript de 19 MB; `nacio_sobre`
en real; rechazo en worker o `claude -p` pasado el turno 5.

**Limpieza:** pestañas cerradas; loop y cron de prueba muertos con sus sesiones; el único `pregunta:` de prueba quedó anulado; carpeta descartable y
worktrees borrados; el repo quedó oculto en Orca (`repo hide`). Quedan: capturas en `/tmp/claude-hook-handoff-p5/capturas` (los debug logs traen contexto
de sesión: no publicarlos), estados y log en `~/.local/state/supervisar/traspaso*`, los runs descartables y la confianza de la carpeta en los dos perfiles.
