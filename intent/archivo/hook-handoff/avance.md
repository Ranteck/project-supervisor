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

## 2026-12-23 · revisiones antes de la prueba final · sesión 0d89a5f3-5b7e-4a23-b30b-b24bc95112e3
Cortada por límite de uso. Paso 5 aceptado (`2a3c7fb`). Sobre `2a3c7fb` corrieron `/code-review high main...hook-handoff/orq`, `pr-review-toolkit`
(tests, errores, comentarios, tipos) y el adversario (`task_5e7c2fa763a6`, `ctx_19c660afa1fe`: aprobado con cambios). **El arreglo no está lanzado.**
Informe y tests del adversario: `/tmp/claude-hook-handoff-p5/adversario/` (se pierde al reiniciar): `test_hallazgos.py`, 20 tests en rojo.

**A arreglar en `traspaso`** (líneas de `2a3c7fb`; leí el código de todos, sin correr yo los tests del adversario)
1. Handle (`:1586`): con texto antes del JSON toma el primer `term_…`, que puede ser el propio o uno recién cerrado. Leer `result.terminal.handle` del JSON
   incrustado o `Created terminal term_…`; nunca el propio. Sin eso, la sesión queda sin salida o abre dos pestañas.
2. Cuota (`:1640`, `:2030`): si el plazo vence en un `Stop` con el `prompt_id` ya visto, da `falla` y aviso. Vaciar `stop_prompt_ids` y no fallar en esa llamada;
   en `pendiente` con `cuota_handle_vivo`, rechazar el cierre propio.
3. `<<<` (`:554`) se lee como heredoc y el comando entero pasa sin control.
4. `create` abierto pero con `Exit code` de otro comando de la misma llamada (`:1755`): se descarta el handle y se permite otra pestaña. Conservarlo.
5. `hecho` definitivo (`:1336`): un `run-current` sin run antes de `run-use`, al retomar, apaga el hook. Salir de `hecho` si la sesión vuelve a tener el mismo run.
6. `nacio_sobre` (`:2246`): sale antes de las guardas. Aplicar las de apertura y cierre propios, y anular el aviso al cerrar, sin bloquear lanzamientos.
7. Reintento fallido tras `falla` (`:1930`): vuelve a `pendiente` y levanta el bloqueo. Mirar `motivo_falla == "traspaso"` en cualquier estado.
8. Resumen automático con una apertura en curso (`:2149`): borra el handle. Conservarlo.
9. `Stop` en `abriendo` tras un Escape: pasar a `pendiente` con `aviso_cancelada`; y que el aviso diga si lo que falló fue el `create`.
10. Avisos: `UnicodeDecodeError` en fichas e informe pierde el aviso (`:1103`, `:1125`, `:1136`); si falla el envío de la anulación, no olvidar el id (`:1201`).
11. Registro: `error_interno` sin sesión, evento ni `archivo:línea` (`:2273`, `:2211`); `medida is None` en `Stop` no avisa ni registra (`:2224`).
12. Nombre (`:63`): `intent/x/intent.md.` y `intent/x/plan.md` dan un nombre malo o ninguno.
13. Cierre propio sin `--terminal` (`:721`), f-strings que piden Python 3.12 (`:1148`, `:1150`), salida temprana sin `ORCA_TERMINAL_HANDLE`, y código
    muerto (`_analizar_lanzamientos`, `ultimo_stop_ts`).

**Reglas:** `supervisar/SKILL.md:413` y su README: sin el plugin `project-supervisor` no hay hook, así que se mide con `contexto`; y si el hook avisa que nació
sobre el umbral o no pudo medir, se sigue trabajando. `handoff-clear/SKILL.md:24`: si la pestaña vieja sigue abierta, no pasar sus pendientes.

**Tests que faltan:** bloqueo en `abriendo`/`esperando` en los turnos 1 a 5; correr desde un worktree; ficha de ayer y por `Ruta`; argv de `terminal list` y su
falla; mutantes M1, M14, M16, M17, M19 y M20 del adversario.

**Sin decidir:** una apertura hecha bajo el 30 % no se recuerda y, si la espera cruza el umbral, se abre otra. Arreglarlo pide consultar a Orca bajo el 30 % en
cada `terminal create`, y el plan lo prohíbe.

**Riesgo aceptado (criterio mío):** 503 y 307 ms al abrir el traspaso; `terminal split`; salida del `create` capturada en una variable o archivo; los de «Riesgos aceptados» del informe.

**Lo próximo**
1. Un worker con el arreglo, partiendo de `test_hallazgos.py`. El título de la tarea lleva los ids de `hallazgo revision`, que falta correr para las tres revisiones.
2. Revisarlo, otra pasada de revisión si es grande y las suites completas.
3. Pasar a `plan.md` los cambios de comportamiento; pedir a Denis por el panel `claude plugin validate`; revisión de cierre, freno y OK para integrar.

## 2026-12-23 · traspaso · sesión de run_960d823c5c65, 29 % de contexto
**Hecho**
- Arreglo de las revisiones (13 puntos) en `186874c`; `main` (`b436913`) integrado en `5572a55`; reglas en `980fdb8` y `10b8c8a`.
- E8 y E131, 2 de 2 sobre `980fdb8`. Denis aprobó `claude plugin validate` para esta rama (`msg_5ed90b5a4a44`).
- Segunda `/code-review high 980fdb8...186874c`, registrada: tres importantes y dos menores a aplicar, dos menores como riesgo.

**A arreglar en `traspaso`** (líneas de `186874c`), un worker Sonnet con TDD
1. `:1398`, `:2321` `avisado` sobrevive a bajar del umbral y al cambio de run: un aviso `sin_medida`/`nacio_sobre` ya anulado deja mudo un traspaso
   fallido posterior, con los lanzamientos bloqueados. Reiniciarlo al anular un aviso que no era de traspaso y al empezar otro ciclo de run.
2. `:1828` en `nacio_sobre` sin nombre propio, cualquier `terminal create` cuenta como traspaso y el segundo worker se rechaza. Exigir nombre.
3. `:1698` una apertura hecha mucho antes, al cruzar el umbral, da `falla` en el acto. Contar el plazo desde el cruce.
4. `:65` `intent/plan.md` o `spec.md` de la raíz gana sobre la ruta de la feature. `:1516` en `pendiente` tras una falla, la orden debe decir que ya está bloqueado.

**Lo próximo**
1. Ese arreglo, su revisión (tercera ronda: si no converge, regla 8.6) y la suite (`bash tests/plugin.sh`).
2. Pasar a `plan.md` los cambios de comportamiento (handle, cuota, apertura bajo el 30 %, respuesta de `create` sin handle).
3. Revisión de cierre con un agente fresco, `freno comprobar/pedir --operacion integrar --destino main`, OK de Denis, merge y «Después del merge» del plan.
- Suite completa (`bash tests/plugin.sh`) sobre `10b8c8a`: rc=0, 1047 tests de `supervisar` OK (10 fallos esperados), validación del plugin incluida.

## 2026-12-23 · segundo arreglo aceptado · run_960d823c5c65
- `2afe75c` (`task_680a753bfa58`, Sonnet): los cinco puntos de la sección anterior, con 9 tests nuevos; 8 fallaban antes y el noveno es una guarda.
- Revisión en contexto nuevo sobre `daa6a91..2afe75c` (`r_e9ffe0f72b3c`): aprobado. Tres menores como riesgo aceptado: un `objective` con `plan.md` o
  `spec.md` de la raíz y otro `.md` de `intent/` toma el nombre de ese archivo (el rechazo dice cuál espera); `nacio_sobre` sin nombre puede cerrarse
  antes de la toma; si falla la anulación previa, la pregunta vieja queda abierta en el panel.
- Peor caso de tiempo, con Orca y git al borde de sus topes: 8,4 s; 9,4 s con un aviso anterior abierto (tope del hook: 10 s).
- `bash tests/plugin.sh` sobre `2afe75c`: rc=0, 1056 tests de `supervisar` OK (10 fallos esperados), validación del plugin incluida.
- `plan.md` tiene los cambios de comportamiento («Cambios al implementar»).

**Lo próximo:** prueba final con la revisión de cierre; después `freno pedir --operacion integrar --destino main` y OK de Denis.

## 2026-12-23 · prueba final · run run_960d823c5c65 · task_68b4ff8ba4ed
prueba final: aprueba · commit 78b0e7b09070296ef9811c43e35f8204a257b48e

COMANDOS
git rev-parse HEAD + git status --porcelain (al empezar) → exit 0, SHA correcto y árbol limpio
nivel --proyecto → exit 0, foco (no corre firma verificar)
grafos → exit 0, al_dia
PYTHONDONTWRITEBYTECODE=1 bash tests/plugin.sh → exit 0 (supervisar: 1056 tests OK, 10 fallos esperados; plugin validate incluido, con advertencias en dos de sus corridas)
medir.py <inbox> 2026-12-12 2026-12-23 → exit 0, reproduce la tabla exacta (personal 27,4 %; supervisor 9, 22/352; orquestador 42, 7,5/78; ambos 51, 11/88; otra 19, 10/38; traspaso 5/8 y 3/7; principal 18,8 %). El inbox se leyó con orca-ide (--limit 3000) y la copia se borró. Los lanzamientos 57/250 del relevamiento no salen de medir.py y no los comprobé.
Árbol al final: la suite dejó supervisar/skills/supervisar/scripts/__pycache__/ sin seguimiento (módulos ajenos a esta rama); lo borré y git status --porcelain quedó vacío.

ESCENARIOS (driver propio sobre el script traspaso, HOME temporal y orca falso)
Orquestador cruza 30 %: orden y margen en turnos 1-5, worker-start rechazado en el 6; git commit, git push, send y su traspaso pasan (también el supervisor) → pasa
Stop sin traspasar: frena una vez; con apertura y run perdido queda libre; el segundo Stop sin abrir no vuelve a frenar y avisa una vez → pasa
La nueva no toma en 5 min: un solo aviso, sigue bloqueado para lanzar y para cerrarse, puede terminar turnos → pasa
sin_medida y después traspaso fallido: salen el primer aviso, su anulación y el del traspaso → pasa
Worker, agent_id, claude -p (transcript sdk-cli y variable de entorno), suelta y run sin intent/ al 40 %: salida vacía → pasa
Reglas (supervisar/SKILL.md, segundo-plano.md, handoff-clear) sin contradicción hallada con el hook; sus comandos documentados se comportan como dicen en el turno 6; plugin.json registra PostToolBatch, PreToolUse, Stop y StopFailure → pasa
Orca real: no repetida; evidencia en avance.md «paso 5, prueba real» (#1-#7 y #9 pasan o medidos; #8 aislado no probado; umbral de prueba 10).

ENTREGA
Los cinco campos de «Entrega y vuelta atrás» están completos. Antes de la prueba final, según avance.md: adversario (task_5e7c2fa763a6), /code-review high (dos pasadas y revisión fresca de 2afe75c), pr-review-toolkit y suite, hechos. PENDIENTE (no es falla): freno comprobar y OK de Denis antes del merge. main no tiene commits que falten en HEAD.

REVISIÓN DE CIERRE (la hice yo, no un agente aparte, y ya había leído spec y plan; no escribí avance.md)
Resultado esperado · "mida el contexto en cada turno y le inyecte la orden al 30 %" → cumple · escenario 1 y avance #1
Resultado esperado · "El traspaso ocurre sin que Denis mire la pestaña" → cumple · avance #2 y #3 (umbral 10)
Resultado esperado · "bajan el gasto sobre 300 mil y los turnos pasados del umbral" → no verificable · se mide a 10 días de instalado
Restricciones · "umbral de 30 %, solo entre pasos, resumen automático solo si falla" → cumple · UMBRAL_DEFAULT=30, la orden dice no empezar pasos, el diff no cambia el resumen automático
Restricciones · "No depende de que Denis mire ni de que el agente decida medir" → cumple · hooks en .claude-plugin/plugin.json (sesiones abiertas: recién al reiniciar o traspasar)
Restricciones · "Pasado el margen no lanza; sí cierra y guarda" → cumple · escenario 1
Restricciones · "El supervisor traspasa sin OK y lo dice en una línea" → cumple · supervisar/SKILL.md «Contexto» y avance #3
Restricciones · "supervisores y orquestadores, en foco" → cumple · escenarios y avance #1-#3
Restricciones · "y en segundo plano" → no verificable · el hook no mira el nivel y aislado deja escribir su estado, pero no se probó dentro de aislado (avance #8)
Restricciones · "Margen de 5 turnos" → cumple · TURNOS_MARGEN=5, rechazo desde el 6
Fuera de alcance · "no mover el resumen, no bajar el arranque, workers y sueltas fuera" → cumple · git diff main...HEAD y escenario 5
Preguntas abiertas · "Ninguna" → cumple · intent.md
Cambios · "meta 15 turnos, margen 5 no cambia" → cumple en el margen; la meta, no verificable hasta medir
Finalización · "intent, spec y plan aceptados, plan hecho, nada sin commitear" → cumple · cabeceras, sin casillas pendientes, árbol limpio
Flujo de punta a punta → cumple · escenarios sobre el script real y avance #1-#5

deuda · pruebas · impacto 3 · riesgo 3 · esfuerzo 2 · probar el hook de traspaso dentro de aislado con un ejecutor certificado
deuda · pruebas · impacto 2 · riesgo 2 · esfuerzo 2 · la suite deja __pycache__ sin seguimiento en supervisar/scripts aun con PYTHONDONTWRITEBYTECODE=1
deuda · código · impacto 2 · riesgo 2 · esfuerzo 2 · tres riesgos menores de la última revisión de traspaso (nombre tomado de otro .md de intent/, nacio_sobre sin nombre se cierra antes de la toma, pregunta vieja abierta si falla su anulación)

## 2026-12-23 · prueba dentro de `aislado` · run_960d823c5c65 · task_6adc1491f617
Cierra el #8 del paso 5 y el `no verificable` de segundo plano de la prueba final. Código de `78b0e7b`, `claude-personal` 2.1.357 certificado, Orca real, umbral 10.
- **Pasa:** corre el hook de la carpeta probada; orden en cada turno y estado visible afuera; `git worktree add` rechazado (turno 9); la sucesora, también en
  `aislado`, tomó el run y la vieja quedó en `hecho` (`run_cedido`, 19:07:32) y se cerró. Sin eventos `error`; máximo 166 ms.
- **`SUPERVISAR_TRASPASO_UMBRAL` no llega adentro de `aislado`:** para probar se pasa por `--settings`. En uso real no hace falta.
- **`--command "$(cat <archivo>)"` entero se rechaza**, porque el hook no puede leer el `-n`; el motivo pide escribirlo literal y así pasó.

**Queda sin verificar** solo la medida a los 10 días de instalado (REQ-11), que ya está en el plan.
**Permiso:** se pide con `freno pedir --operacion integrar --destino main` sobre el commit que trae esta línea. No commitear en la rama ni mover `main` hasta el merge.
Con el OK: `freno habilitar`, `freno comprobar`, merge y «Después del merge» del plan. Commit probado, para el `cierre:`: `78b0e7b09070296ef9811c43e35f8204a257b48e`.

## 2026-12-23 · merge a `main` · run_960d823c5c65
- **OK de Denis:** «a) Autorizar» por el panel (`msg_2666fa9999eb`, sobre `msg_ae275f98ef48`); permiso habilitado y gate resuelto.
- **SHA:** `<previo>` `b436913c3c2e488c189980d64afb6e757e39f616`, `<nuevo>` `f9f97a8101a58db145f7d991350d0f2cdc1f0aa1`. Commit probado: `78b0e7b09070296ef9811c43e35f8204a257b48e`.
  Pusheado; antes, revisado lo que se publicaba: sin claves ni proyectos ajenos.
- **Instalado el 2026-12-23:** `f9f97a8101a5` en `claude` y `claude-personal`, en los alcances user y project. Los archivos instalados son iguales a los de `main` y el
  hook instalado sale 0.
- **Falta observar:** que la sesión nueva del supervisor deje líneas en `traspaso.log` al pasar el 30 %. Las sesiones abiertas toman el hook al reiniciarse o traspasar.
- **Medición del REQ-11:** en `intent/deuda.md`, desde el 2027-01-03, con el comando para los dos perfiles.

**Límite conocido que faltó informar antes del OK:** si un traspaso falla, el resumen automático baja del 30 % (se retira el aviso y se desbloquea) y en el mismo run
falla otro traspaso, la sesión se bloquea de nuevo sin aviso. Lo reprodujo la revisión `r_e9ffe0f72b3c`; sigue la regla «un aviso por sesión» (REQ-9) y
`test_p8_un_solo_aviso_tras_resumen` lo fija. Se le pregunta a Denis si se cambia; el intent no se archiva hasta su respuesta.

## 2026-12-23 · traspaso · sesión 4a19eec3-9531-4053-8ec9-dba47d38be52
Motivo: 31 % de contexto. Foco. Sin workers activos, despertadores ni procesos de fondo. El hook está mergeado, pusheado e instalado; falta decidir y cerrar.
- **Abierta:** `msg_d8639383a92a` (¿avisar también en la segunda falla de la misma sesión?), con gate `gate_c56c77c78ea5` en `task_7eb06e9ca616`. No archivar antes de su respuesta.

**Lo próximo, con la respuesta (resolver antes el gate):**
- **a) Avisar en cada falla nueva:** enmendar REQ-9 en `spec.md` y «Avisos» en `plan.md` citando la respuesta. Un worker Sonnet nuevo con TDD, hijo de `task_7eb06e9ca616`:
  cuando el aviso de traspaso se anula al bajar del umbral, `avisado` deja de tapar la falla siguiente, sin repetir avisos de una misma falla ni de
  `sin_medida`. `test_p8_un_solo_aviso_tras_resumen` pasa a esperar dos preguntas: cambia porque cambió el requisito (6.2). Después revisión fresca, suite, prueba
  final nueva, `freno pedir`, OK de Denis y otra vez «Después del merge».
- **b) Dejarlo así:** sumar el límite a `intent/deuda.md`.
- **Cierre, en los dos casos:** mover la carpeta a `intent/archivo/hook-handoff/` (`docs: archive the hook-handoff intent`), integrar y pushear `main`, y mandar `cierre:`
  con el commit probado (`78b0e7b09070296ef9811c43e35f8204a257b48e` si no hay otra prueba final). La deuda del REQ-11 ya apunta a `intent/archivo/`.
- **Limpieza:** las pestañas `arreglo-traspaso` y `arreglo2-traspaso` siguen abiertas porque `avisos` no pudo leerlas: que las cierre Denis. Este worktree lo borra el supervisor.
- **Sin confirmar:** que el workflow «Sincronizar espejos» de `main` haya terminado bien; seguía corriendo.

## 2026-12-23 · aviso en cada falla nueva · run_960d823c5c65 · task_7eb06e9ca616
- **Respuesta de Denis:** «a) Avisar en cada falla nueva (★)» (`msg_d0040f084f3c`); gate resuelto. REQ-9 y «Avisos» enmendados en `c0abca3`.
- **`2eb1313`** (task_5ac422b22d58): tras bajar del 30 %, otra falla de traspaso avisa de nuevo; los avisos de los otros tipos no se repiten. El test que
  fijaba un solo aviso pasó a esperar dos, porque cambió el requisito.
- **Revisiones:** `/code-review medium` (`r_c14188fd8978`) y adversario Codex (`r_8d59bb4cd5bf`, 12 secuencias al azar con 26 fallas y su resumen).
- **`cecf90d`** (task_5d6b10ed9518): no poder medir no pisa una falla de traspaso durante un reintento (`h_9e9bd33a3bed`), y un aviso reemplazado ya no se
  retira como «traspaso resuelto» (`h_65f9e62f0ab8`). Revisado por el orquestador, sin otra pasada por su tamaño.
- **Riesgos aceptados:** la pregunta vieja queda abierta si falla su anulación y el envío siguiente anda (`h_721735b3b341`, `h_fb5b8f05f716`; el adversario la
  calificó de importante, pero no pierde trabajo y ya estaba en la deuda); si el resumen automático deja sobre el 30 % a una sesión con un traspaso fallido,
  pasa a `nacio_sobre` y se desbloquea.
- **No se repitió:** la prueba en Orca real, la de dentro de `aislado` ni `pr-review-toolkit`; el cambio es solo de los avisos.

## 2026-12-23 · prueba final · run run_960d823c5c65 · task_e010ca26804e
prueba final: aprueba · commit 3c1db61464203a795332b88ee9a13fd8567d0540

git rev-parse HEAD + git status --porcelain (al empezar) → exit 0, SHA correcto y árbol limpio
nivel --proyecto . → exit 0, foco (no corrí firma verificar)
grafos → exit 0, al_dia
PYTHONDONTWRITEBYTECODE=1 bash tests/plugin.sh → exit 0 (supervisar: 1062 tests OK, 10 fallos esperados; claude plugin validate pasa, con advertencias; borré el __pycache__ conocido y el árbol quedó limpio)
Segunda falla tras bajar del 30 %: aviso anulado, segundo aviso y lanzamientos bloqueados → pasa
Misma falla con 8 turnos y 16 fines de turno más: un solo envío → pasa
sin_medida y nacio_sobre a lo sumo una vez, también tras un aviso de traspaso retirado (ahí, cero) → pasa
Stop sin medida (sin ventana y sin transcript) en falla, pendiente, abriendo y esperando: no cambia estado, no envía ni anula, sigue bloqueado → pasa
Orquestador: orden en turnos 1-5, worker-start rechazado en el 6; commit, push, send y su traspaso pasan → pasa
Worker, agent_id, claude -p, suelta sin run y con run sin intent/ al 40 %: salida vacía, sin estado ni avisos → pasa

ENTREGA: los cinco campos están completos. Antes de la prueba final (avance.md): adversario hecho (Codex, r_8d59bb4cd5bf); suite hecha (la repetí); /code-review high corrió sobre el código original y sobre el cambio de REQ-9 fue medium (r_c14188fd8978), no high como dice el plan; pr-review-toolkit no se repitió. Lo no repetido (Orca real, aislado, pr-review-toolkit) me parece justificado: el diff de producción es de pocas líneas y solo toca avisos y su estado, sin cambiar roles, bloqueo en el umbral ni plugin.json. Observación: cecf90d solo lo revisó el orquestador. freno comprobar y OK de Denis quedan para después.

REVISIÓN DE CIERRE (la hice yo, sin agente aparte y habiendo leído spec y plan; no escribí avance.md)
Resultado esperado · "mida el contexto en cada turno y le inyecte la orden al 30 %" → cumple · escenario del orquestador; .claude-plugin/plugin.json registra el hook
Resultado esperado · "El traspaso ocurre sin que Denis mire la pestaña" → cumple · avance.md paso 5 #2 y #3 y prueba en aislado, sobre código anterior a REQ-9
Resultado esperado · "bajan el gasto sobre 300 mil y los turnos pasados del umbral" → no verificable · se mide a 10 días de instalado
Restricciones · "umbral 30 %, solo entre pasos, resumen automático solo si falla" → cumple · traspaso:20 UMBRAL_DEFAULT=30; el diff no toca el resumen
Restricciones · "No depende de que Denis mire ni de que el agente decida medir" → cumple · hooks en plugin.json
Restricciones · "Pasado el margen no lanza; sí cierra y guarda" → cumple · escenario del orquestador; límite aceptado: resumen que deja sobre 30 % pasa a nacio_sobre (en deuda)
Restricciones · "El supervisor traspasa sin OK y lo dice en una línea" → cumple · avance.md paso 5 #3
Restricciones · "supervisores y orquestadores, foco y segundo plano" → cumple · avance.md paso 5 y prueba en aislado
Restricciones · "Margen de 5 turnos" → cumple · traspaso:21 TURNOS_MARGEN=5
Fuera de alcance · "resumen, arranque, workers y sueltas" → cumple · git diff main...HEAD y escenario sin efecto
Preguntas abiertas · "Ninguna" → cumple · intent.md
Cambios · "meta 15 turnos, margen 5 no cambia" → cumple en el margen; la meta, no verificable hasta medir
Finalización · "intent, spec y plan aceptados, nada sin commitear" → cumple · cabeceras y git status limpio
Flujo de punta a punta → cumple · escenarios sobre el script real con orca falso
Sin líneas de deuda nuevas.

**Suite del orquestador** sobre `cecf90d`: `tests/plugin.sh` rc=0, 1062 tests y 10 fallos esperados.
**Permiso:** se pide con `freno pedir --operacion integrar --destino main` sobre el commit que trae esta línea; no commitear ni mover `main` hasta el merge.
Con el OK: `freno habilitar`, `freno comprobar`, merge y «Después del merge» del plan. Commit probado, para el `cierre:`: `3c1db61464203a795332b88ee9a13fd8567d0540`.

## 2026-12-23 · segundo merge a `main` y cierre · run_960d823c5c65
- **OK de Denis:** «a) Autorizar» por el panel (`msg_2576c5b12d6e`, sobre `msg_9debbc08ad73`); permiso habilitado y gate resuelto.
- **SHA:** `<previo>` `5135267115ff7468f6f5ad0e70b092ab1fbcacdc`, `<nuevo>` `04631f3a78f9d67bad0951abb48a6752f290cf55`. Commit probado: `3c1db61464203a795332b88ee9a13fd8567d0540`. Pusheado, sin claves en el diff.
- **Instalado el 2026-12-23:** `04631f3a78f9` en los alcances user y project. Los dos perfiles comparten la carpeta (`~/.claude-personal/plugins` es un symlink a
  `~/.claude/plugins`). Los archivos instalados son iguales a los de `main` y el hook sale 0.
- **Falta observar:** líneas en `traspaso.log` de una sesión real al pasar el 30 % con esta versión; las abiertas la toman al reiniciarse o traspasar.
- **REQ-11:** la medición sigue en `intent/deuda.md`, desde el 2027-01-03. Es lo único `no verificable`.
