# Avance: preguntas al panel

## 2026-12-24 · previas al spec
- Las cinco preguntas previas están en el panel: `msg_0b516872f43c`, `msg_3f5904a912f5`,
  `msg_e0375073fa62`, `msg_b09a43fb278d` y `msg_9a37a8dc011a`, en el orden del intent.
- Relevamiento en `relevamiento.md`.
- 1, a (`msg_1cde5ae41e30`): del supervisor y de los orquestadores.
- 2, a (`msg_7b63570d28da`): sí, como aviso de qué pestaña está frenada; el cartel se contesta en la pestaña.
  Denis agregó en la pestaña: «Igual me tiene que saltar en el panel con un signo de interrogación, pero por
  las dudas». Lectura para el spec, a confirmar cuando lo apruebe: el aviso aparece junto a las preguntas, con
  un «?», y suma al contador de lo que lo necesita.
- 3, a (`msg_56ad082cd7d4`): entra que el supervisor no repita en su chat lo ya contestado.
- 4, a (`msg_c26cd9a2ea65`): ante la duda, que llegue de más al panel.
- 5, a (`msg_240be69c422f`): vale la medida de los siete días.

## Pendiente de Fable
Desde esta cuenta no se usa Fable (límite de Denis, 2026-12-24):
- Cómo se reconoce una pregunta sin mandar: declarar cada fin de turno o mirar solo los que preguntan
  algo. Es una decisión 8.3; los números están en `relevamiento.md`. Mientras tanto la decidió el
  orquestador, sin revisar: `decisiones/1-reconocer-preguntas.md`.

## 2026-12-24 · revisión del spec
Un subagente nuevo (Sonnet, solo lectura) lo aprobó con cambios. Aplicados: qué es una pregunta y cuándo ya está en el
panel, un aviso de pestaña que no es una `pregunta:` y no toca `metricas`, un solo freno por turno, la repregunta
legítima, los carteles obligatorios con su plazo y REQ-5 solo para el supervisor. Descartado: ninguno.

## 2026-12-24 · cuenta de los workers
Hasta las 23:00, workers y revisores nuevos van con `claude-personal`; después, otra vez con `claude`. Lo eligió Denis
en el panel (`msg_42fbd63acdb9`, respuesta `msg_bc916a7338e8`) y lo avisó el supervisor (`msg_3ce2e50cf10b`). El
orquestador sigue en la cuenta principal, con 8 % libre a las 18:24. Fable sigue sin usarse.

## 2026-12-24 · relevo a la cuenta personal
La sesión anterior (`2564b689-5d20-4bb4-ade0-f517f3e7879b`, `term_927d0fe4-bdba-4c4a-b621-c16c0cee4fb7`) se quedó sin cuota. Sigue
la sesión `14bf44fa-eceb-45c5-8f8c-f3572ba1c4b5`, con `claude-personal`, sobre el mismo run (`run_8c36e1fb7718`); alta `msg_ef61f40c1988`.
No había workers en marcha. Denis aprobó el spec (`msg_c5415d5f8b7d`).

## 2026-12-24 · lista de pedidos
`orq-observabilidad-panel` pasó una frase de Denis: «muchas veces me pasó que no sabía que tenía que correr un link, por
ejemplo, o un script» (`msg_078fa5756125`). La lista aprobada no reconoce esas órdenes. Medido en 1.677 turnos desde el
2026-12-17: sumar `corré`, `ejecutá`, `abrí`, `entrá a`, `tocá`, `pegá` y `hacé clic` al empezar la frase frenaría 18 turnos
más. Cambia una decisión aprobada, así que se le preguntó (`msg_b8c48455a408`): a, sumarlas (`msg_ccda57a2c97b`). Quedó en
`decisiones/1-reconocer-preguntas.md`.

## 2026-12-24 · revisión del plan
Un subagente nuevo (Sonnet, solo lectura) lo aprobó con cambios: 2 críticos, 8 importantes y 8 menores. Aplicados todos. Los
críticos: un turno que termina bien tiene que apagar el aviso, y borrar el archivo perdía la cuenta del freno. Dos se
resolvieron distinto de lo propuesto: el supervisor despertado se ubica por el `sender_pane_key` de sus mensajes, que se
comprobó en la bandeja, sin sumar campos al archivo; y el cartel de auto mode se reconoce por su título, que está en el binario
de Claude Code y en la pantalla capturada (`pantalla-auto-mode.txt`).
Riesgos aceptados: un turno cortado con Esc puede dejar un aviso viejo hasta cinco minutos.

## 2026-12-24 · traspaso · sesión 14bf44fa-eceb-45c5-8f8c-f3572ba1c4b5
Pestaña `term_e47a77f0-a013-42f4-86f8-d45626794693`. Traspaso por contexto, sin workers ni procesos en marcha.
- **Hecho:** plan escrito, revisado y corregido (`d2f4317`..`5588639`), con el contrato entre las partes en `decisiones/2-aviso-de-pestana.md`.
  Hallazgos registrados en `r_91243a9804ad`.
- **Pregunta abierta:** `msg_1b6b243dead6`, la aprobación del plan. Solo vale `a` o `a)` con el texto de esa opción.
- **Decisiones propias, sin revisar por Fable:** el aviso va por un archivo local y no por la bandeja, para no tocar `metricas`; el
  control compara contra `estado --json` entero, que tardó 1,4 s; el panel relee cada 4 minutos porque hoy solo relee con eventos.
- **Descartado:** detectar el diálogo `AskUserQuestion`, porque el spec mira solo el texto final; mandar el aviso como mensaje.
- **Sin verificar:** si `prompt_id` cambia cuando al turno lo despierta una tarea de fondo o un mensaje (T6); qué informa Orca con el
  cartel de auto mode.
- **Lo próximo:** con el plan aprobado, marcar `Estado: aceptado` en `plan.md` y en la decisión 2, crear los pasos en el run, traspasar en
  esfuerzo medio y lanzar T1, T2, T3 y T5 a la vez.

## 2026-12-24 · sesión b8666d35-d393-4fcc-ace0-6e57a383102b
Retomó el run `run_8c36e1fb7718` con `claude-personal`; alta `msg_45ea0574d0bd`. El plan sigue en aprobación (`msg_1b6b243dead6`).
- **Riesgo al integrar** (`msg_225c72f259ce`, del orquestador de `observabilidad-panel`): su plan en borrador también cambia las dos
  copias de `estado`, `protocol.ts`, `fuentes.ts`, `panel.tsx` y sus tests. Quien integre después trae `main`, resuelve y vuelve a
  fijar el release. No se agrega a `plan.md` mientras Denis lo tiene en aprobación.
- **Control antes de cada push y después de traer `main`** (`msg_38d5b7629b2f`, del supervisor; reemplaza el alto de `msg_f4fb2872ecee`):
  `git merge-base --is-ancestor 4b364e7 HEAD` tiene que salir con 1. Con 0, la rama trae commits con detalles de un proyecto privado:
  no pushear y avisarle. No traer `review-md/orq`, `aprender-de-fallas/orq` ni `ajuste-scripts/base`.

## 2026-12-24 · traspaso · sesión b8666d35-d393-4fcc-ace0-6e57a383102b
Pestaña `term_3ade5bfa-42d5-4ef2-8921-ef23457085a2`. Traspaso por plan aceptado, sin workers, procesos ni preguntas abiertas.
- **Hecho:** Denis aprobó el plan por el panel (`msg_c81b3ba28a4d`, a). Pasos creados en `run_8c36e1fb7718`: T1 `task_f0da50589ed4`,
  T2 `task_18fa55da351b`, T3 `task_4debb6e30b9d`, T4 `task_c5608547a182`, T5 `task_16dbaf758d4d`, T6 `task_988c9c5cfaa1`.
- **Para los workers:** el paso trae solo su tarea. El spec de cada worker suma Global Constraints, Review Focus y las decisiones 1 y 2.
- **Decisiones y descartes:** sin nuevos; valen los del traspaso anterior.
- **Lo próximo:** lanzar T1, T2, T3 y T5 a la vez; T4 cuando T1 esté integrada; T6 al final.

## 2026-12-24 · sesión b687cfbd-3c29-448c-98f4-9033842c88af
Retomó el run con `claude-personal`; alta `msg_e0a25a0ace15`. Trajo `main` local (`58318a8`, `revision-por-riesgo`) sin conflictos; el
control de `4b364e7` salió con 1. Workers en marcha, Sonnet 5.6, cada uno en su rama `preguntas-al-panel/<nombre>`:
- T1 `control` (high) `ctx_be8a88e09e81` · T2 `estado` (high) `ctx_5f70afe711a3` · T3 `panel` (medium) `ctx_66a037a14c37` · T5 `reglas` (low)
  `ctx_4c0b3c0801db`.
- **Para T6** (`msg_6554a1cf0d02`): `traspaso` podría pasar de `decision: block` a `additionalContext`; lo decide Denis en otro intent. T1 decide
  solo por `prompt_id`, sin leer `stop_hook_active`. Si cambia, repetir en una sesión real el caso de los dos hooks en el mismo turno.
- **T3 aceptada** (`479166a`): 672 tests del panel, 670 pasan; `check` OK. `REQ-14` de `adversario-panel` vence sus 5 s con la máquina cargada, también en
  la base, y al cortarse arrastra a `REQ-5` del mismo archivo; el archivo solo pasó 19 de 19, tres veces en cada rama. Cuatro tests que esperaban
  cero relecturas en 5 minutos ahora esperan una, la de los 4 minutos del plan. La barra sigue diciendo «N preguntas» con los avisos sumados.
- **T1 aceptada** (`a62f841` y `3c41c82`, que cita la respuesta ya dada como dato): 143 tests (reconocer, sin-mandar y traspaso) OK. Sin `prompt_id` frena una vez hasta un turno bien; suma «entrá al»; si falla
  la lectura de respuestas, frena igual sin la respuesta. En Orca real, `run-current` de la pestaña de un worker no da run: queda afuera del control.
  Riesgo aceptado: una pregunta partida en dos líneas se compara solo por la segunda.
- **T2 aceptada** (`ecc8cb3`): 136 tests de `estado` OK y las dos copias iguales. En Orca real detectó un permiso de verdad en la pestaña de otro
  orquestador, que `worktree ps` confirma; tarda lo mismo que antes (2,6 s contra 2,8 s; el control corta a los 7). Riesgo aceptado: si una pestaña
  despierta con otro handle, su aviso `sin_mandar` deja de verse hasta que termine otro turno (el archivo lleva el handle viejo).
- **T5 aceptada** (`7375b28`): 84 caracteres más en `SKILL.md`; `test_skill` y `tests/readme.sh` OK. README contrastado con el código; se le sumó «entrá al».
- Trajo `main` con `aprender-de-fallas` (`26d203a`, ya publicada y limpia); el control de `4b364e7` dio 1 antes y después.
- **T4 en marcha:** `ctx_3ee9a12130bb`, rama `preguntas-al-panel/medida`. **T6 y las revisiones** esperan a las 23:04, con `claude`: la cuenta personal
  estaba al 89 % a las 20:16 y la comparten siete orquestadores.

## 2026-12-24 · línea de base de `medir.py` (desde 2026-12-18, antes de instalar el control)
- Turnos: 606 del supervisor y 837 de los orquestadores. `frenado`, `aviso` y `sin_comprobar` todavía no aplican: no hay `sin-mandar.log`.
- Candidatos a leer: 369 turnos de 103 sesiones; 318 con frases del control y 103 con pedidos fuera de su lista (52 con ambos).
- Son candidatos, no escapes: nadie los leyó ni se cruzaron con el panel. La corrida tardó 22 s.
- **T4 aceptada** (`6b5e158`): 6 tests OK y la corrida repetida da lo mismo.
- **Frenaría más de lo estimado:** cruzando esos turnos con todas las preguntas mandadas, al menos 250 de 1.446 (17 %) tenían una frase sin mandar; la
  decisión 1 decía cerca del 8 %. En una muestra al azar de 32, leída por el orquestador, la mayoría eran preguntas reales a Denis fuera del panel; el
  ruido era sobre todo «abrí» en pasado, que la decisión ya acepta. El concilio tiene que mirar si «abrí» conviene.
- **Suite del repo** (`tests/ci.py`, sobre `dd8d856`): 1.383 corridas, 1 falla esperada: `test_catalogo` pide volver a fijar el release, que va al final,
  después de los audits.
- Trajo `main` con `reparto-por-cuota` (`df3ba2f`); un conflicto en `test_skill.py`, resuelto conservando los tests de las dos ramas. `4b364e7` dio 1.
  Los lanzamientos pasan a `repartir despachar`, que rige cuando Denis actualice el plugin; a las 21:30 sus lecturas de cuota eran de las 18:24.

## 2026-12-24 · traspaso · sesión b687cfbd-3c29-448c-98f4-9033842c88af
Pestaña `term_c166f43c-8090-419e-8715-82dd0b9178ef`. Traspaso por contexto, sin workers, procesos ni preguntas abiertas; un despertador para las 23:04, que recrea la nueva.
- **Hecho:** T1 a T5 aceptadas e integradas; sus worktrees y ramas, borrados. Nada pusheado.
- **Lo próximo, desde las 23:00:** T6 (`task_988c9c5cfaa1`) y el agente que intenta romper el cambio (6.4), a la vez. Después: concilio de la regla (con la
  pregunta sobre «abrí»), `/code-review medium main...feat/preguntas-al-panel`, `review-pr tests errors comments types`, los tres audits, volver a fijar
  el release (`test_catalogo` está en rojo hasta entonces) y la prueba final.
- **Para T6:** si `prompt_id` cambia cuando al turno lo despierta una tarea de fondo o un mensaje; si el `prompt_id` del hook es el `promptId` del transcript
  (de eso depende `medir.py`); los dos hooks `Stop` en el mismo turno; que el aviso `sin_mandar` llegue a `estado` y al panel. El hook se carga solo en
  las sesiones de prueba (`--plugin-dir`), sin instalarlo.
- **Suites que faltan sobre lo integrado:** `orca plugin test` y `check`, y `tests/plugin.sh` (`ci.py` las excluye); y `ci.py` otra vez, por el `main` nuevo.
- **Para decirle a Denis al cerrar:** el control frenaría cerca del 17 % de los turnos, no el 8 % de la decisión 1.

## 2026-12-24 · sesión c638bfeb-5fd3-48ee-8b5e-6a8d724e25cf
Retomó el run con `claude-personal`; altas `msg_dad9b341abcb` y `msg_3ef72ff81b45`. La PC se reinició a las 21:46: se perdieron el despertador, las suites a medio correr
y los encargos de `/tmp`. Encargos y registros de las suites van ahora en la carpeta de git de este worktree (`encargos/`, `suites/`).
- **En marcha desde las 23:35**, con `repartir despachar` (eligió Sonnet 5.6 medium en la cuenta personal, ya renovada): T6 `ctx_65eba9cee881`, rama
  `preguntas-al-panel/real`; adversario (6.4) `ctx_a3487c292133`, rama `preguntas-al-panel/adversario`. A la vez, las suites completas.
- **Aviso de traspaso** (supervisor, 23:32): el cambio está en `feat/aviso-traspaso` (`5fd9213`), sin integrar. Cuando entre a `main`, repetir en una sesión real el caso
  de los dos hooks `Stop` en el mismo turno.
- **Próximos traspasos** con el perfil `claude`, no con `claude-personal` (regla de Denis, avisada por el supervisor).
- **Órdenes de Denis pasadas por el supervisor** (23:38): todas las pruebas del plan, sin recortar ninguna, sin largar otra suite con la carga sobre 16, y diciendo
  lo que no se pueda probar hoy (Codex, sin cuota hasta el 26/12) (`msg_22efbd65fa15`); y los workers nuevos van con `claude`, lanzados a mano con el modelo y el
  esfuerzo de `repartir elegir`, anotando acá cada `ctx_…` porque no quedan en `metricas` (`msg_a336487b8c31`). Los dos en marcha siguen en la personal.
- **`main` no se mueve** hasta que el supervisor avise que publicó `review-md` (`msg_c3e47f725696`).

## 2026-12-24 · traspaso · sesión c638bfeb-5fd3-48ee-8b5e-6a8d724e25cf
Pestaña `term_a35fcb17-ea42-4291-959d-8ee6911eef63`. Traspaso al perfil `claude` por orden de Denis (`msg_4d1270f14d25`), sin preguntas abiertas ni revisiones a medias.
- **Workers activos:** T6 `ctx_65eba9cee881` (`term_2b2e7ce0-f741-4113-831e-8eb8c3dc2e01`, worktree `pap-real`) y adversario `ctx_a3487c292133`
  (`term_fa550a82-8a8b-4cc8-bb11-6eae57f8ad60`, worktree `pap-adversario`). El adversario se despachó sin `--parent`. Encargos en `/home/denis/Proyectos/project-supervisor/.git/worktrees/preguntas-al-panel/encargos`.
- **Proceso de fondo:** las suites completas, que se cortan al cerrar esta pestaña. Hay que largarlas otra vez con la carga bajo 16: `tests/ci.py`, `tests/plugin.sh`,
  `tests/supervisar-orca-copia.sh`, `tests/readme.sh`, `orca plugin check` y `orca plugin test supervisar-orca`. Se espera solo `test_catalogo` en rojo.
- **Lo próximo:** revisar las dos entregas (8.2) y anotar cada caso de T6; arreglar lo confirmado con workers nuevos; después, el orden del traspaso anterior: concilio (con
  la pregunta sobre «abrí» y diciendo que falta Codex), `/code-review`, `review-pr`, `main`, audits, release, suites sobre el commit final y prueba final. Un `hallazgo` por revisión.
- **Decisiones y descartes:** sin nuevos.

## 2026-12-24 · sesión 395f501e-f51b-4e03-8067-ba368645ec78
Retomó el run con `claude`; alta `msg_1eebf38fb37e`. Los dos workers siguen en marcha; bandeja vacía; el control de `4b364e7` dio 1. Las suites salen solas cuando se cierre
la pestaña vieja, en serie y cada una con la carga bajo 16; registros en `suites/` de la carpeta de git del worktree.
- **Adversario revisado** (`0f799be`, `r_6bfa23101047`): reproduje sus seis tests en rojo. Dos importantes: una pregunta contestada con texto libre cuenta como en el panel, que la
  esconde; y un orquestador con el intent archivado y sin `cierre` queda fuera del control. Cuatro menores y 29 mutaciones sin atrapar. El informe está en `encargos/reporte-adversario.md`.
- **Riesgos aceptados:** el aviso de un orquestador sin `alta` se pierde (el primer freno sí llega); treinta mil puntos seguidos agotan el plazo del hook y el turno termina; las preguntas
  de un orquestador caído cuentan como en el panel.
- **Arreglo en marcha:** `ctx_e45a96330ce4`, Sonnet 5.6 medium con `claude`, lanzado a mano; rama `preguntas-al-panel/arreglos`, que ya trae los tests del adversario.
- **Plan contra spec** (`msg_466239216642`): T2 decía que un orquestador archivado no tiene aviso; el spec lo incluye mientras no mande su `cierre`. Vale el spec: cambia el final de
  `test_avisos_ni_worker_ni_run_cerrado_ni_archivado`, y `plan.md` se corrige antes de la revisión de cierre.

## 2026-12-25 · T6 y arreglos del adversario
- **Arreglos del adversario aceptados** (`38c0cb9`, `43c8eb1`): 316 tests y las copias OK. El worker había aflojado sin avisar una aserción de
  `test_fallen_orchestrator_questions_move_to_their_caido`; la original pasa, así que se repuso (`47528ac`). De 31 mutaciones quedan 3 equivalentes.
- **T6, sesiones reales de Haiku 5.5** (contrastado con sus transcripts; el worker borró `sin-mandar.log`, así que tiempos y salidas del registro son los que informó):
  - Se olvida: un freno y la manda. Insiste: aviso, que se va al turno siguiente. Ya está en el panel, con `msg_…` o con el mismo texto: nada.
  - Ya contestada: el supervisor recibe la respuesta; el orquestador, solo el freno. Repo sin supervisor y worker: nada.
  - Permiso: aviso sin el comando, que se va al cerrar el cartel. Auto mode: solo con la pantalla capturada, porque no se puede provocar.
  - `prompt_id` cambia cuando al turno lo despierta una tarea de fondo o un mensaje de Orca, y es el `promptId` del transcript.
  - Los dos hooks frenan en la misma parada. Tiempo del hook: mediana 1,2 s, máximo 3,2 s.
  - Sin ver en el panel real: la fila de un orquestador, porque el repo de prueba no era un worktree de Orca (salió como `sup-`).
- **Fallo 1** (`e_8b41b98cf5d4`): si tras el freno el agente termina sin repetir la pregunta ni mandarla, no queda aviso. La decisión 2 lo deja así y REQ-2 pide el aviso: `msg_e1331d777e11`,
  con gate sobre `task_40fbee801033`.
causa: la decisión 2 apaga el aviso en todo turno sin preguntas, sin mirar si hubo un freno sin resolver · capa: test · cambio: casos en `test_sin_mandar.py` para quien calla tras el freno (`18cb937` y `4ad7cff`), rojos antes y verdes después
- **Fallo 2** (`e_8391e2a74714`): «No necesito que decidas nada» frena.
causa: el patrón de pedidos no mira si están negados · capa: test · cambio: caso negado en `test_reconocer.py`, que falla antes del arreglo; siguen contando «No, necesito tu OK» y «Si no, avisame»
- Varios agentes no mandaron la pregunta porque leyeron que iba al orquestador: se aclara el texto del freno.
- **En marcha:** `ctx_5bee0ff4bd0d`, Sonnet 5.6 low con `claude`, a mano; rama `preguntas-al-panel/negaciones`. Repetir después en una sesión real los casos que toque.
- **Suites:** `ci.py` estaba a medio correr y se paró, porque la integración le cambió los archivos; no hay resultado. Se relanzan sobre lo integrado.
- **Aparte, no es de este intent:** si el primer turno de un orquestador es solo un comando `!`, `traspaso` manda «el traspaso no se completó».
- **Negaciones y texto del freno, aceptado** (`226e53d`): 78 tests OK tras integrar; no cambió ningún test existente. Falta repetirlo en una sesión real, junto con lo que se decida en `msg_e1331d777e11`.
- **Suites relanzadas** sobre `acbc994`, en una copia fija (`/var/tmp/pap-suites`, un worktree que hay que borrar al cerrar), para que integrar no les cambie los archivos.
- **Concilio en marcha:** Antigravity, `ctx_011faeadf4dc`, gemini-helium-high, rama `preguntas-al-panel/concilio-agy`. Falta Codex, sin cuota hasta el 26/12. El miembro de Claude (`task_c36db75596b9`) espera
  `msg_0636107d6ccb`: con qué cuenta van los revisores, porque a la principal le quedaba 18 % de las 5 horas a las 00:08 (el mínimo para nivel medio es 20 %) y a la personal, 48 %.
- **Concilio, Antigravity: aprobado con cambios.** Comprobado en el código y contra 1.541 turnos desde el 2026-12-18. Aplicado: «Si no avisame» sin coma; los guiones de la marca de reemplazo; la
  regla para las preguntas propias del supervisor (136 caracteres más en `SKILL.md`, de 150); `medir.py` lista los turnos frenados que terminan callados; README.
  - Riesgo aceptado: un `msg_…` vale para toda su línea. Acotarlo sacaría el id a 10 de 123 frases de la semana; en las leídas, la cita era correcta.
  - Descartado: acotar «abrí». Es lo único que frenaría en 8 turnos de la semana, y la mayoría de los 19 donde pesa son pedidos reales. Queda como la aprobó Denis.
  - Pendiente: lo que dice el README sobre el aviso al terminar otra vez depende de `msg_e1331d777e11`. Con a), cruzar con `estado` no distingue un texto bien corregido: habría avisos de más.
  - Falta el miembro de Claude, y con él el veredicto del concilio.
- **Suites completas sobre `acbc994`:** `ci.py` (1.354 tests) y `tests/plugin.sh` (1.365) dan una sola falla, la esperada de `test_catalogo`. `orca plugin check` y `orca plugin test`, `tests/readme.sh` y
  `tests/supervisar-orca-copia.sh`: OK. Se repiten sobre el commit final, con el release fijado.
- **`msg_e1331d777e11`: a** (`msg_875ce92b277c`): el aviso sale también si el agente calla tras el freno. Quedó en la decisión 2. El arreglo va con Antigravity: a las 00:43 la cuenta
  principal estaba en 0 % de las 5 horas.
- **Cuenta, orden nueva de Denis** (`msg_8db1c394d8b3`, 2026-12-25): «hace el traspaso con clp y deja de usar esta cuenta laboral ya restableci los limites por eso». Reemplaza la de usar `claude`:
  orquestador, workers, revisores y consultas de Claude van con `claude-personal`, también después de las 04:30 (`msg_0636107d6ccb`: a). `repartir despachar` vuelve a servir.
- **En marcha:** `ctx_37faf632a968`, Antigravity, rama `preguntas-al-panel/callado`, encargo `encargos/callado.md`. El traspaso a `claude-personal` va cuando entregue. El miembro de Claude del
  concilio (`task_c36db75596b9`) ya no tiene gate y lo lanza la sesión nueva.
- **Aviso cuando el agente calla, aceptado** (`18cb937` y `4ad7cff`): 188 tests (`sin-mandar`, reconocer, adversario y traspaso), `test_medir` y README OK. El orquestador corrigió dos huecos de la entrega: el aviso
  vencía a los 300 s del primer fin de turno si otro hook lo hacía seguir, y una segunda pregunta sin mandar en el mismo turno perdía el suyo. El archivo suma `freno_at` (decisión 2). Dos tests
  existentes suponían que callar apagaba el aviso y cambiaron por la decisión de Denis. Con esto se cierra la causa del fallo 1: capa test, cubierto en `test_sin_mandar.py`.

## 2026-12-25 · traspaso · sesión 395f501e-f51b-4e03-8067-ba368645ec78
Pestaña `term_43309302-e3d1-4c52-8b83-0c4b5625e35a`. Traspaso a `claude-personal` por orden de Denis (`msg_8db1c394d8b3`), sin workers, procesos, despertadores ni preguntas abiertas. Nada pusheado.
- **Lo próximo, en orden:**
  1. A la vez: el miembro de Claude del concilio (`task_c36db75596b9`, ya creada; encargo `encargos/concilio.md`, que hay que poner al día: el punto 4 ya está decidido, y «abrí» y el alcance del `msg_…` ya
     están descartados con datos) y la repetición en sesiones reales de lo que cambió: calla tras el freno, la manda y contesta «Listo», negación, texto nuevo del freno, supervisor que corrige con la respuesta dada,
     y `traspaso` haciendo seguir el turno (encargo de base, `encargos/t6.md`).
  2. `/code-review medium main...feat/preguntas-al-panel` y `review-pr tests errors comments types`, con un `hallazgo revision` cada uno.
  3. Traer `main` (4 commits de `reparto-por-cuota`), con el control de `4b364e7`; corregir `plan.md` (T2: un archivado sin cierre sí tiene aviso) y el 8 % de la decisión 1 (medido: cerca del 17 %, antes de las negaciones).
  4. Audits, release, suites completas sobre el commit final y prueba final.
- **Suites:** `suites/correr.sh` corre sobre `/var/tmp/pap-suites`, que se borró: recrearla con `git worktree add --detach /var/tmp/pap-suites HEAD`. `ci.py` tardó 23 minutos; `plugin.sh`, 10; `orca plugin test`, 4.
- **Paso 6** (`task_988c9c5cfaa1`): sigue abierto hasta repetir las sesiones reales.
- **Decisiones y descartes:** los de esta sesión están arriba, con sus datos.

## 2026-12-25 · sesión 70922125-9d4e-4bb4-97e6-994fb86fcdb2
Retomó el run con `claude-personal`; alta `msg_4b2963a5ab09`. Bandeja vacía y pestaña vieja cerrada; el control de `4b364e7` dio 1.
- **En marcha:** repetición en sesiones reales, `ctx_7ffa6add936e`, Antigravity (gemini-helium-high), rama `preguntas-al-panel/real2`, encargo `encargos/t6-bis.md`; las sesiones de prueba van con `claude-personal`.
- **Miembro de Claude del concilio:** `task_8552cf94d15f` reemplaza a `task_c36db75596b9`, con el encargo al día (`encargos/concilio-claude.md`); worktree `pap-concilio-claude`. Espera `msg_0decdd0fb06a`: a las
  00:53 a la cuenta personal le quedaba 28 % de las 5 horas y `repartir` pide 35 %. Sin respuesta, sale a las 04:37 con la cuota renovada y la pregunta se retira. Se lanza con `--tipo revision` y Sonnet fijado
  en `claude-personal`, para que no vaya a la cuenta laboral ni otra vez a Antigravity.
- **`msg_0decdd0fb06a`: b** (`msg_de07504af85c`): el revisor de Claude sale ahora, con 31 % de las 5 horas. `repartir despachar` lo rechazó por el margen propio de la cuenta (`sin_cuota`), así que se lanzó a mano por
  esa respuesta: Sonnet 5.6 medium, `claude-personal`, `term_2978ebd1-4226-48a1-b0d4-86d5899a5447`, `ctx_d1839b9eca4a`. No queda en `metricas`. Vale solo para este lanzamiento.
- **Concilio, Claude (`ctx_d1839b9eca4a`): aprobado con cambios.** Los cuatro hallazgos se comprobaron leyendo el código y el spec; los arregla `ctx_957639f41074` (Antigravity, gemini-helium-high), rama `preguntas-al-panel/frenadas`, encargo `encargos/frenadas.md`:
  citar otra pregunta abierta apagaba el aviso (REQ-2; precisión en la decisión 2); la regla de las preguntas propias del supervisor no se entendía; las comillas dobles de la plantilla dejaban que el shell ejecutara
  lo que va entre backticks; y `SKILL.md` no decía que repetir el mismo texto también vale.
  - Riesgos aceptados: una frase genérica igual a una oración de una pregunta abierta de otra pestaña pasa sin freno; mandada y contestada antes de terminar callado deja un aviso de más; un error interno al
    revisar un pendiente queda solo en el registro.
  - **Veredicto del concilio: aprobado con cambios** (Antigravity y Claude). Falta Codex, sin cuota hasta el 26/12.
- **Repetición en sesiones reales, revisada** (`ctx_7ffa6add936e`, informe en `encargos/reporte-pap-real2.md`, con las 22 líneas del registro):
  - Cumplen: calla tras el freno (aviso, que se va al turno siguiente); la manda y contesta «Listo»; negación; el supervisor corrige con la respuesta ya dada. Hook: mediana 0,9 s, máximo 1,8 s.
  - Texto del freno: la mandan 2 de 3. La que no, un orquestador, fue «para no duplicarla» con el chat; quedó el aviso. Se aclara el texto.
  - Fila de un orquestador: en el repo de prueba no se pudo ver. Comprobada aparte por el orquestador con `estado` de esta rama, los orquestadores reales de Orca y avisos en una carpeta temporal: nombra bien cuatro `orq-…` y el `sup-…`.
  - No se pudo en una sesión real: que `traspaso` haga seguir el turno después de un aviso ya ganado. Queda cubierto solo por tests.
- **Fallo 3** (`e_207286245fad`): la pregunta que manda `traspaso` desde la misma pestaña contaba como si el agente hubiera mandado la frenada, y apagaba el aviso. Se sumó al arreglo en marcha (`msg_637011240b8b`).
causa: el control toma cualquier pregunta de la pestaña como del agente · capa: test · cambio: caso en `test_sin_mandar.py` con el asunto real de `traspaso` (`3c33689`), rojo antes y verde después
- **Arreglos del concilio y fallo 3, aceptados** (`b96e8bb` y `3c33689`, integrados en `257f319`): diff leído entero; 204 tests, `test_medir`, README y copias OK tras integrar. Dos aserciones existentes cambiaron por lo pedido:
  las comillas de la plantilla y la frase de `SKILL.md` que cita `test_skill.py`.
- **En marcha:** sesiones reales de esos arreglos, `ctx_8b8ce5e469f4`, Antigravity, worktree `pap-real3`, encargo `encargos/t6-ter.md`.
- **Revisiones finales** (`task_f801b9fb35f6`): esperan `msg_81b3928a9f63`, porque corren en esta sesión y a la cuenta personal le quedaba 23 % de las 5 horas. Sin respuesta, arrancan a las 04:37.
- **Corregidos** `plan.md` (T2: un archivado sin `cierre` sí tiene aviso) y el 8 % de la decisión 1 (17 % medido). A Denis se le dice al cerrar.
- **`msg_81b3928a9f63`: b** (`msg_ade369c1019f`): `/code-review medium` y los cuatro agentes de `review-pr` (en Sonnet) corren desde las 01:26 sobre `main...376c454`, en esta sesión. Si la cuota se corta, un despertador de esta
  sesión retoma a las 04:37 lo que falte.
- **`/code-review medium` y `review-pr`, terminados** sobre `main...376c454`; cada hallazgo se comprobó en el código. Sin críticos. Los arreglos van en un solo encargo, `encargos/revision.md`, rama `preguntas-al-panel/revision`:
  aviso falso si la manda con otras palabras y la repite, o si se la contestan en el mismo turno (el concilio lo había dejado como riesgo; Denis contesta en un minuto, así que pasa en el uso normal); aviso perdido con 58 frases
  frenadas; turnos `sin_comprobar` que `medir.py` no lista; y un test entre `sin-mandar` y `estado`.
  - Riesgos aceptados: un orquestador archivado sin `cierre` no ve su pregunta en el panel, pero sale el aviso de su pestaña; `estado` lee pantallas dentro del plazo del hook, y tarda 1,2 s de 7 con la carga en 16 (0,2 s más
    que en `main`). Si Orca se cuelga, el turno termina y la pestaña lo avisa (REQ-7).
  - **Aparte, ya pasaba antes de este intent:** una pregunta del supervisor sale del panel si su pestaña cambia de handle, y las suyas figuran como `orq-?`. Se le propone a Denis al cerrar.
- **Sesiones reales de los arreglos del concilio, aceptadas** (`ctx_8b8ce5e469f4`, sobre `257f319`; informe en `encargos/reporte-pap-real3.md`): citar otra abierta deja el aviso, con un hash y sin texto en el archivo; la pregunta de
  `traspaso` ya no lo apaga; con el texto nuevo del freno la mandan 3 de 3 orquestadores. Hook: mediana 0,5 s, máximo 2,3 s.
  - Un aviso ya ganado sigue cuando `traspaso` hace seguir el turno: es lo que la repetición anterior no había podido provocar.
  - `$(date)` llegó textual al panel. El agente sacó los backticks al mandarla, así que eso queda cubierto solo por el test que corre la plantilla en `bash`.

## 2026-12-25 · traspaso · sesión 70922125-9d4e-4bb4-97e6-994fb86fcdb2
Pestaña `term_dc746b50-6e47-4d23-9021-73beaff07c6a`. Traspaso por contexto, a `claude-personal`. Sin preguntas abiertas, despertadores ni procesos. Nada pusheado.
- **Worker activo:** `ctx_03a10a81c59b` (`task_25f8834dca68`), Antigravity, worktree `pap-revision`, rama `preguntas-al-panel/revision`, encargo `encargos/revision.md` (carpeta de git de este worktree). Todavía no entregó.
- **Lo próximo, en orden:**
  1. Revisar su entrega (8.2): diff entero, los tests del encargo corridos acá, integrar, borrar el worktree. Los hallazgos ya están registrados (`r_41ea7d81d418`, `r_955875f89395`).
  2. Los puntos 1 y 2 del encargo cambian el control: repetir en una sesión real «la manda con otras palabras y repite la original» y «se la contestan antes de terminar» (base, `encargos/t6-ter.md`). Con eso cierra el paso 6
     (`task_988c9c5cfaa1`). Otra pasada de `/code-review` solo si el arreglo resulta grande.
  3. A la vez que el 2: traer `main` (hoy, 4 commits de `reparto-por-cuota`, solo docs), con el control de `4b364e7`. El aviso «nadie mueve `main`» sigue hasta que el supervisor diga que salió `review-md`; ahí hay que traerlo otra vez.
  4. Audits de `unslop-anything`, `unslop` e `impeccable` sobre `supervisar-orca/`; fijar el release en `supervisar/orca-catalog.json`; suites completas sobre el commit final (`suites/correr.sh`, copia `/var/tmp/pap-suites`, con la
     carga bajo 16); prueba final.
- **Falta decirle a Denis al cerrar:** la revisión de Codex, si no llegó a hacerse antes de integrar (cuota desde el 26/12); y los dos problemas anteriores a este intent: una pregunta del supervisor sale del panel si su
  pestaña cambia de handle, y las suyas figuran como `orq-?`. El 17 % ya se le dijo en la pestaña.
- **Cuota:** a la 01:23, a la cuenta personal le quedaba 19 % de las 5 horas (se renueva a las 04:30); a Antigravity, 35 % (02:23). Los dos «lanzalo ahora» de Denis (`msg_0decdd0fb06a`, `msg_81b3928a9f63`) valían solo para esos lanzamientos.
- **Descartes:** los riesgos aceptados del concilio y de las revisiones están arriba, con sus datos.

## 2026-12-25 · sesión c588a381-dbd9-4e69-81a3-9f04e8c98b64
Retomó el run con `claude-personal`; alta `msg_cebbd72c2958`. Bandeja vacía; el control de `4b364e7` dio 1 antes y después de traer `main` (`7b324f6`: 4 commits de `reparto-por-cuota`, solo docs).
- **En marcha:** `ctx_03a10a81c59b` todavía no entregó. El encargo de la última repetición en sesiones reales ya está escrito (`encargos/t6-quater.md`); sale cuando se integre esa entrega.
- **Arreglos de la revisión final, aceptados** (`636f6cc5`, `ctx_03a10a81c59b`; hallazgos `r_41ea7d81d418` y `r_955875f89395`): diff leído. Los tests existentes que cambiaron comparan filas enteras de `closed_questions`, que ahora suma
  `terminal`, `created_at` y `question`; y `--pregunta` lee siempre las pestañas, para dar lo mismo que el informe entero.
  - El orquestador corrigió un hueco que el worker avisó (`72a8a0fa`): repetir la pregunta en la misma línea que un anuncio («Te mandé al panel: ¿…?») seguía dejando un aviso falso. Test rojo antes y verde después; si lo de adelante también
    pide algo, sigue avisando.
  - Tras integrar: 360 tests del control y de `estado`, `test_medir` (8), README, copias y `orca plugin test`, OK.
- **Release fijado** (`90938e48`): `3389044f`, contentHash `98ce39ba…`; `test_catalogo` OK. Si `review-md` llega a `main` con cambios en `supervisar-orca/`, se vuelve a fijar.
- **En marcha, a la vez, sobre `90938e48`:** suites completas (`suites/correr.sh`, ahora en paralelo; correrlo con `bash`); sesiones reales, `ctx_36d3b6a797ce`, `pap-real4`, `encargos/t6-quater.md`; audits del panel, `ctx_065315e8ae9d`,
  `pap-audits`, `encargos/audits.md`. Los dos workers en Antigravity: a `claude-personal` le quedaba 10 % de las 5 horas.
- **Audits del panel, terminados** (`ctx_065315e8ae9d`, solo lectura): `unslop-anything` 17/24, `unslop` sin nada grave, `impeccable` 15/20; cada hallazgo se comprobó en el código. Aplicado: avisos del más viejo al más nuevo, su proyecto ubicado por el
  más viejo, «ir a la pestaña» en la fila, un escenario en `panel.check.ts` y dos frases del README. Test rojo antes y verde después; 176 tests del panel, OK.
  - Descartado: que la barra diga «N preguntas» al contar avisos (REQ-4 y la definición del spec: van con «?» entre las preguntas y suman al contador), la etiqueta del «?» (al lado está el texto), «plegadas», los nombres distintos en `estado` y el doble toque
    (enfoca dos veces la misma pestaña). Ya estaban: las comillas y el largo del párrafo del README. Riesgo aceptado: los errores de foco no se podan ni se anuncian aparte.
  - **Sin comprobar a la vista:** `orca plugin shot --scenario` pide la ventana de Orca oculta o minimizada, y en Umbriel no se puede.
- **Release fijado otra vez** sobre ese arreglo. Las suites que corren son de `90938e48`: se repiten sobre el commit final.
- **Sesiones reales de los arreglos de la revisión, aceptadas** (`ctx_36d3b6a797ce`, sobre `90938e48`; informe en `msg_c1c3de3d717c`, cotejado con la bandeja del run de prueba): sin aviso si la manda con otras palabras y la repite, sola o en la línea del
  anuncio, y si se la contestan antes de terminar; con aviso si suma otra sin mandar o si calla. Hook: 454 a 883 ms.
  - **Límite visto ahí, aceptado:** frenado por dos preguntas, el agente mandó una sola, repitió las dos y no hubo aviso. Es lo ya decidido (mandar una resuelve todas); exigir una por frase traería avisos falsos, porque «¿…? Decime a o b» son dos frases.
    `medir.py` ahora lista esos turnos (`varias`), con test rojo antes y verde después. A Denis se le dice al cerrar.
- **Lo próximo:** el commit final depende de `review-md`: además del aviso «nadie mueve `main`», trae el arreglo de `test_cierre` que `main` necesita desde que se archivó `reparto-por-cuota`. Cuando entre: traer `main`, control de `4b364e7`,
  release si cambió `supervisar-orca/`, suites completas y prueba final.
- **Suites sobre `90938e48`:** una sola falla, `test_cierre` con el `avance.md` archivado de `reparto-por-cuota`; ya venía de `main` y `review-md` la arregla (`e243f74b`). `orca plugin test` sobre el panel ya corregido: 673 OK.
- **`review-md` entró en `main`** y se trajo (`origin/main`, `95499ce7`): sin conflictos, no toca `supervisar-orca/`, así que vale el release fijado; el control de `4b364e7` dio 1; `test_cierre` y `test_catalogo` OK. Este es el commit candidato: suites completas
  otra vez y, si pasan, la prueba final. `suites/correr.sh` ahora parte `ci.py` en grupos paralelos; `plugin.sh` corre `supervisar/tests` entero en un solo proceso.
- **Suites en marcha** sobre `5ae0ec52`; el encargo de la prueba final está escrito (`encargos/prueba-final.md`, falta completar `@SHA@`) y sale con `repartir` cuando pasen. A `claude-personal` le quedaba 3 %: un despertador de esta sesión retoma a las 04:37.

## 2026-12-25 · traspaso · sesión c588a381-dbd9-4e69-81a3-9f04e8c98b64
Pestaña `term_ec1d51e4-0c63-4536-a0f6-75c857bcfe4e`. Traspaso por contexto, a `claude-personal`. Sin workers activos ni preguntas abiertas. Nada pusheado.
- **Suites en marcha**, despegadas de la sesión (siguen aunque se cierre la pestaña): PID 3732618, `bash suites/correr.sh` (carpeta de git de este worktree), sobre `5ae0ec52` en `/var/tmp/pap-suites`; relanzadas a las 02:21. Lo posterior a ese commit es
  solo este registro. Terminaron cuando `suites/resumen.txt` tiene las líneas `corridas:`; antes sumaban 1.536 pruebas en `ci.py`, y este intent suma pocas. Nadie avisa al terminar: hay que mirarlo.
- **Lo próximo, en orden:**
  1. Suites en verde: cerrar el paso 6 (`task_988c9c5cfaa1`), completar `@SHA@` en `encargos/prueba-final.md` y lanzarla con `repartir despachar --tipo prueba-final --sonnet-alcanza --titulo "prueba final"`, en un worktree nuevo sobre ese SHA. Si alguna falla, ver
     primero si es por la carga: corrieron ocho a la vez.
  2. Prueba final aprobada: registro, línea de `hallazgo` y merge según `supervisar` paso 6. El supervisor no confirmó todavía que se levantó «nadie mueve `main`» (`msg_c3e47f725696`): `review-md` ya está en `origin/main`, pero antes de mergear hace falta esa confirmación.
     Antes del push, el control de `4b364e7`.
  3. Después del merge, con el OK de Denis por `freno`: instalar el panel y el plugin en los dos perfiles, y la comprobación del plan. El intent sigue abierto hasta la medida de los siete días.
- **Despertador:** el de las 04:37 muere con esta sesión; la nueva lo vuelve a crear, por si la cuota de `claude-personal` (3 % a las 02:18, se renueva a las 04:30) la corta.
- **Falta decirle a Denis al cerrar:** la revisión de Codex (cuota desde el 26/12); que si lo frenan por dos preguntas y manda una, la otra puede quedar sin aviso; que las filas de aviso no se vieron dibujadas; y los dos problemas anteriores a este intent
  (una pregunta del supervisor sale del panel si su pestaña cambia de handle, y las suyas figuran como `orq-?`).

## 2026-12-25 · sesión fa081e8d-508d-4965-8cbb-c8667762e425
Retomó el run con `claude-personal`; alta `msg_5cfe99c91bbe`. Bandeja vacía; `main` sin commits nuevos y el control de `4b364e7` dio 1.
- **Suites sobre `5ae0ec52`, en verde** (terminaron 02:33): `ci.py`, 1.537 pruebas en seis grupos; `tests/plugin.sh`, `orca plugin check` y `orca plugin test`, todas con exit 0. El `outcome: failed` al final del log de `plugin.sh` es el caso `shell_call_missing`
  que prueba `test_probar_frenos.py`. Lo posterior a ese commit es solo este registro.
- **Paso 6 cerrado.** Sale la prueba final sobre el commit de este registro, con `repartir` (Antigravity, porque a `claude-personal` le queda 3 %).
- **Prueba final sobre `ac734af5`:** `ctx_3cb4a2c1f42f` (`task_9ad14ca5d813`), Antigravity, worktree `pap-final`. La PC se reinició el 25/12 a las 13:11 y Orca retomó al worker, que sigue; esta sesión volvió a tomar el run (alta `msg_12cd507a72aa`).
- **Turno en `main`** (supervisor, `msg_9f2c2e4986e4`): esta rama va después de `fix/panel-relee` y `fix/panel-oculta`, cuando él avise. Ahí hay que traer `main`, volver a fijar el release y repetir suites y prueba final sobre el resultado.
  Conflictos mirados por adelantado (sin mergear nada), con `43c458a7` y `742f770a`; si esas ramas cambian, se miran de nuevo:
  - `supervisar/orca-catalog.json`: se resuelve volviendo a fijar el release.
  - `estado` y su copia del plugin, un solo lugar en `_snapshot`: queda `need_terminals = target is not None` (el de acá ya incluye los casos del otro) y se va la línea de `worktrees = …` de arriba, que `panel-oculta` mueve debajo de `superseded`.
    `current` y `archived_tabs` pasan a usar el `excluded_runs` nuevo: correr `test_estado`, `test_sin_mandar` y `test_adversario_conjunto`.
- **Dato del supervisor** (`msg_09299d202c4a`): el 25/12, cerca de las 13:17, Denis no vio en el panel `msg_96bf180b9666` (otro proyecto), y `estado` la listaba abierta. Sospecha sin comprobar: es lo que arregla `fix/panel-relee`. Al traer `main`, comprobar que
  una pregunta abierta en `estado` aparece en el panel; importa para la medida de los siete días.
- **Turno confirmado** (`msg_8ff8ffae2ed0`): esta rama es la siguiente después de `fix/panel-relee` y `fix/panel-oculta`, antes que `observabilidad-panel`; Denis volvió a pedir hoy lo de este intent. A pedido del supervisor se borró la copia `/var/tmp/pap-suites`
  (limpia e integrada): antes de repetir las suites, `git worktree add --detach /var/tmp/pap-suites <sha>`.

## 2026-12-25 · prueba final · run run_8c36e1fb7718 · task_9ad14ca5d813
prueba final: aprueba · commit ac734af5f734fcfd50fa1e628c9528abc563489c
git rev-parse HEAD → ac734af5f734fcfd50fa1e628c9528abc563489c (coincide; estado limpio al iniciar; al cerrar solo __pycache__ sin rastrear de los scripts)
nivel --proyecto "$PWD" → foco (no se corrió firma verificar)
grafos → exit 0 (graphify y codegraph creados)
cd supervisar/tests && python3 -B -m unittest test_reconocer test_sin_mandar test_sin_mandar_adversario test_estado test_traspaso test_skill test_catalogo test_cierre → exit 0 (403 tests OK)
python3 -B -m unittest intent/preguntas-al-panel/test_medir.py → exit 0 (9 tests OK)
orca plugin check supervisar-orca → exit 0
orca plugin release-entry supervisar-orca --json → exit 0 (contentHash 2f3d75b64f7528b12cd345371bcef3434e8fd52813a2f23ca3e260ebf9ce5817 igual a supervisar/orca-catalog.json)
bash tests/readme.sh → exit 0
bash tests/supervisar-orca-copia.sh → exit 0
orca plugin test supervisar-orca → exit 0 (673/673 pass)
python3 tests/ci.py → exit 0 (resultado VERDE, 1537 corridas, 0 fallas, 0 salteadas, 13 excluidas; corrió en serie con plugin.sh porque loadavg estaba en 19.86)
bash tests/plugin.sh → exit 0 (1397 tests OK, expected failures=10)
escenario 1: Se olvidó de mandarla → pasa
escenario 2: Insiste → pasa (aviso sin_mandar en estado --json y se apaga al volver a trabajar)
escenario 3: Ya está en el panel → pasa (mismo texto y msg_…)
escenario 4: Ya contestada → pasa (supervisor recibe respuesta y corrige sin aviso; orquestador no recibe respuesta)
escenario 5: Cartel (permiso y auto_mode con pantalla-auto-mode.txt; citada arriba del prompt no avisa) → pasa
escenario 6: Afuera o sin panel (sesión suelta, worker, repo sin supervisor, turno-noche, Orca caído) → pasa
extra: frenada → mandada con otras palabras → repetir «Te mandé al panel: ¿…?» sin aviso → pasa
extra: privacidad (sin texto de la pregunta en archivo de aviso, sin-mandar.log ni avisos_pestana) → pasa
extra: repo sin supervisor, worker y turno-noche terminan sin freno → pasa
Entrega y vuelta atrás (plan.md) → cumple (5 campos completos; Antes de la prueba final verificado: suites, adversario 6.4, concilio Antigravity+Claude, /code-review y review-pr en avance.md, origin/main ancestro, 4b364e7 no ancestro, audits con supervisar-orca sin cambios desde 1c572f56, release fijado y test_catalogo OK)
REVIEW.md → sin hallazgos bloqueantes (sin-mandar, reconocer.py, estado, supervisar-orca/src, plugin.json, SKILL.md, READMEs y medir.py)
Resultado esperado · "Toda decisión que un agente del flujo espera de Denis aparece en el panel Supervisar aunque el agente no se acuerde de mandarla, sin que Denis mire las pestañas." → cumple · hook Stop + aviso en estado --json y panel.tsx; 8/8 escenarios en /tmp y 4 corridas reales en avance.md
Resultado esperado · "Medida (propuesta): a los siete días de instalado, una revisión de las sesiones del supervisor y de los orquestadores no encuentra preguntas a Denis fuera del panel." → no verificable · REQ-9 se mide a los 7 días de instalado con intent/preguntas-al-panel/medir.py (test_medir.py 9/9 OK)
Restricciones · "Más determinístico: no depende de una regla que el agente tiene que recordar." → cumple · hook Stop en .claude-plugin/plugin.json:66-70 ejecuta supervisar/skills/supervisar/scripts/sin-mandar
Restricciones · "Lo que llega al panel no saca secretos de la pestaña." → cumple · solo hashes SHA-256 en archivo de aviso, allowlist en sin-mandar.log, sin message en permiso; prueba de privacidad OK
Restricciones · "Convive con los hooks de traspaso y no rompe el panel, responder ni metricas." → cumple · hooks Stop independientes; test_traspaso, ci.py (1537), plugin.sh (1397) y orca plugin test (673) exit 0
Restricciones · "En un repo sin supervisor no hace nada." → cumple · sin-mandar:305 y escenario 6 (sinsup={})
Restricciones · "Cambia reglas de los agentes: pasa por el concilio y pide el OK de Denis." → cumple · concilio Antigravity+Claude aprobado con cambios (avance.md, 257f319) y firmas de Denis; falta revisión de Codex (cuota hasta 26/12, límite aceptado)
Fuera de alcance · "Contestar un cartel de permiso desde el panel: se contesta en la pestaña." → cumple · panel.tsx:720-736 solo enfoca la pestaña
Fuera de alcance · "Telegram, el bot y cómo se contesta una pregunta." → cumple · vigia-worker y fuentes no envían avisos_pestana a bot ni Telegram (orca plugin test 673/673)
Fuera de alcance · "Los workers: le preguntan a su orquestador." → cumple · sin-mandar:311 y escenario 6 (worker={})
Preguntas abiertas · "1..5 (previas al spec) y cómo se reconoce una pregunta" → cumple · las 5 respondidas por Denis en avance.md y decisión 1 aceptada
Cambios · "2026-12-24: Denis lo aceptó como está por el panel (msg_3e464eb8ac36, a)." → cumple · intent.md:2 en Estado: aceptado
flujo · "sin-mandar → estado --json → avisos_pestana" → cumple · 8/8 escenarios en /tmp con orca falso y pantalla-auto-mode.txt; supervisar-orca-copia.sh OK
finalización · "intent, spec y plan en Estado: aceptado, plan hecho y nada sin commitear" → cumple · intent.md:2, spec.md:2, plan.md:2 aceptados; sin cambios rastreados sobre ac734af5f734fcfd50fa1e628c9528abc563489c
causa: falta en «Fallo 1»: la línea 174 de avance.md tiene sangría y quedó con «cambio: pendiente de la respuesta de Denis» aunque en la línea 201 se cerró (18cb937/4ad7cff)
causa: falta en «Fallo 2»: la línea 176 de avance.md tiene sangría de dos espacios
deuda · código · impacto 2 · riesgo 1 · esfuerzo 2 · reconocer.py:97 shortcut para preguntas partidas en dos líneas (se compara solo por la segunda)
deuda · código · impacto 2 · riesgo 1 · esfuerzo 2 · medir.py:67 shortcut para sesiones abiertas en subcarpetas o worktrees fuera de ~/orca/workspaces
deuda · pruebas · impacto 2 · riesgo 2 · esfuerzo 1 · revisión de Codex pendiente (sin cuota hasta el 26/12, informada a Denis)
deuda · pruebas · impacto 1 · riesgo 1 · esfuerzo 1 · captura visual del panel con orca plugin shot --scenario no verificada (Umbriel no oculta la ventana de Orca)

## 2026-12-25 · turno en main
Retomada a las 18:02 (alta `msg_bcc2da284491`); turno dado por el supervisor (`msg_25ec711d065b`): `main` en `f8a504ae`, publicado, con los dos arreglos del panel. Nadie más integra hasta que se le avise.
- **`main` integrado** (`f67668ff`): los dos conflictos de `estado` y del release, resueltos como estaba previsto; el control de `4b364e7` dio 1. Dos esperas de `test_estado.py` cambiaron: `panel-oculta` solo da por reemplazada una pregunta cuya pestaña ya no está, así que su
  `terminal` es `null`, y su test nuevo no conocía los tres campos que suma esta rama; siguen comparando la fila entera. Los siete módulos afectados, `test_skill`, `test_cierre`, `test_catalogo`, copias y README, OK.
- **Release fijado otra vez** (`be2df10a`): `14f85c31`, contentHash `9fcb86e2…`.
- **Líneas de causa** de los fallos 1 y 2, corregidas como pidió la prueba final.
- **En marcha, a la vez, sobre el commit de este registro:** suites completas, `/code-review medium` y los tres audits del panel. Después, prueba final nueva.
- `fix/respuesta-tras-traspaso` está en diagnóstico y puede tocar `responder` o el worker del panel.

## 2026-12-25 · traspaso · sesión fa081e8d-508d-4965-8cbb-c8667762e425
Pestaña `term_4920e142-a868-4dd5-a9db-7db1d6c832f9`. Traspaso por contexto, a `claude-personal`. Sin workers activos, preguntas abiertas, despertadores ni procesos de fondo. Nada pusheado.
- **`/code-review medium`** (`origin/main...6e93d8df`) y **segunda pasada de los tres audits** (`ctx_7b94c05fc049`, sobre `6e93d8df`: `unslop-anything` 17/24, `impeccable` 16/20, `unslop` sin nada grave), con cada hallazgo comprobado en el código. Aplicado, con test rojo antes y verde después:
  - `c10cb68b`: si `estado` falla después de un freno, lo frenado queda como aviso en el panel (precisión en la decisión 2). Cambió la aserción de un test existente, que fijaba lo contrario.
causa: si `estado` fallaba después de un freno, el turno terminaba solo con un mensaje en la pestaña, y un test fijaba ese resultado · capa: test · cambio: caso en `test_sin_mandar.py` con `estado` caído tras el freno (`c10cb68b`), rojo antes y verde después
  - `2c43bc9d`: con dos orquestadores vivos del mismo intent y carpeta, la pestaña del alta vieja no tenía aviso ni «En espera» (sale de cruzar esta rama con `panel-oculta`); la clave del aviso en el panel es pestaña y tipo; dos frases del README.
causa: el alta más nueva de un intent y carpeta tapaba a la anterior sin mirar si su pestaña seguía abierta · capa: test · cambio: caso en `test_estado.py` con dos orquestadores vivos (`2c43bc9d`), rojo antes y verde después; si la vieja duerme o es la misma pestaña, sigue sin salir
  - Corridos: `test_sin_mandar`, `test_sin_mandar_adversario`, `test_reconocer` y `test_traspaso`; los 43 casos de avisos, espera y dormidas de `test_estado` (no el módulo entero); los `test_adversario_*` de espera, reabrir, suspendidos y conjunto; `panel.test.tsx` (176); README y copias.
  - Riesgos aceptados: el tiempo de `estado` en el hook (medido hoy: 1,2 a 1,9 s de 7, con la carga en 16); sin `prompt_id`; un cartel de más de 15 filas en una pestaña muy angosta; las pantallas leídas una tras otra; y un cartel sin agente a la vista muestra la hora de la lectura.
- **Suites sobre `6e93d8df`:** se pararon, porque ese commit ya no es el candidato.
- **Turno en `main`** (`msg_3c84b7e9b65d`): `main` y `origin/main` están en `f74f3880`, con `telemetria-aislado` adentro. Antes que esta rama solo puede entrar un commit de documentación en `intent/telemetria-aislado/avance.md`.
- **Lo próximo, en orden:**
  1. Traer `origin/main` (en común: `intent/deuda.md` y `supervisar/README.md`; no se esperan conflictos), control de `4b364e7` y volver a fijar el release: cambió `supervisar-orca/`.
  2. A la vez: suites completas, una sola vez, sobre ese commit (`git -C /var/tmp/pap-suites checkout --detach <sha>`, borrando antes los `__pycache__` sin rastrear, y `bash suites/correr.sh` en la carpeta de git de este worktree), y los tres audits sobre el último commit del panel, acotados a
     `git diff 6e93d8df HEAD -- supervisar-orca` (base: `encargos/audits-2.md`). Otra pasada de `/code-review` no hace falta: los arreglos son chicos.
  3. Prueba final nueva: la aprobada (`ac734af5`) es anterior a `main`, a los arreglos y al cambio de `sin-mandar`. Base, `encargos/prueba-final.md` (completar `@SHA@`; sacar que a `claude-personal` no le queda cuota).
  4. Su única línea `no verificable` es la medida de los siete días: `supervisar` paso 6 pide una `pregunta:` antes de mergear. Además, `freno comprobar --operacion integrar --destino main` pide el OK de Denis: `freno pedir` con el diff definitivo, y lo mismo para publicar si lo exige.
  5. Mergear, avisarle al supervisor al integrar, y los pasos de `Después del merge:` del plan. Ahí, comprobar que una pregunta abierta en `estado` se ve en el panel (`msg_96bf180b9666`).
- **Limpieza pendiente:** `pap-audits2` y `pap-final` (este tiene un `__pycache__` sin rastrear) y `/var/tmp/pap-suites`.
- **Falta decirle a Denis al cerrar:** lo mismo que en el traspaso anterior (Codex sin revisar, dos preguntas y una mandada, las filas sin ver dibujadas, y los dos problemas anteriores a este intent).

## 2026-12-25 · sesión e4f9dc7f-8007-4048-99df-357e2aceac21
Retomó el run con `claude-personal`; alta `msg_da938f2732d1`. Sin mensajes nuevos.
- **`origin/main` (`f74f3880`) integrado** (`7d41eef1`), sin conflictos; el control de `4b364e7` dio 1.
- **Release fijado** (`bc1eacb0`): `98385099`, contentHash `6b2bf1d4…`. `test_catalogo`, `test_skill` y `test_cierre` (58), README y copias, OK.
- **Audits del panel, tercera pasada** (`ctx_ae2444cc064d`, sobre `bc1eacb0`, acotada a `6e93d8df..bc1eacb0`): `unslop-anything` 17/24, `impeccable` 16/20, `unslop` sin nada grave. Tres menores, ciertos en el código y aceptados como riesgo porque ninguno pierde ni esconde una pregunta:
  - si falla «ir a la pestaña», ese error puede reaparecer en un aviso posterior del mismo tipo y pestaña, hasta tocarlo;
  - dos orquestadores vivos del mismo intent salen con el mismo nombre (cada fila lleva a su pestaña);
  - el README del panel dice dos veces la relectura a los 4 minutos, y la segunda sin aclarar que corre solo si hay proyectos.
- **Suites completas sobre `bc1eacb0`, en verde** (18:23 a 18:35): `ci.py`, 1.582 pruebas en ocho grupos, 0 salteadas; `tests/plugin.sh`, `orca plugin check` y `orca plugin test`, todas con exit 0. Lo posterior a ese commit es solo este registro.

## 2026-12-25 · prueba final · run run_8c36e1fb7718 · task_0c3d45e16a65
prueba final: aprueba · commit e29c908824727e27757cba6712f4aa1817dbb35b
git rev-parse HEAD + git status --porcelain (antes) → exit 0 (coincide, estado vacío)
nivel --proyecto "$PWD" → exit 0 (foco; no se corrió firma verificar)
grafos → exit 0 (al_dia)
cd supervisar/tests && python3 -B -m unittest test_reconocer test_sin_mandar test_sin_mandar_adversario test_estado test_traspaso test_skill test_catalogo test_cierre → exit 0 (407 tests)
python3 -B -m unittest intent/preguntas-al-panel/test_medir.py → exit 0 (9 tests)
orca plugin check supervisar-orca → exit 0
orca plugin release-entry supervisar-orca --json → exit 0 (contentHash 6b2bf1d4…8922a igual al último release del catálogo; commit 98385099 = git subtree split)
bash tests/readme.sh → exit 0
bash tests/supervisar-orca-copia.sh → exit 0
python3 tests/ci.py → exit 0 (VERDE, 1582 corridas, 0 fallas, 0 salteadas, 13 excluidas)
bash tests/plugin.sh → exit 0 (1442 tests, 10 fallas esperadas)
orca plugin test supervisar-orca → exit 0 (677/677)
Las tres suites corrieron en paralelo, lanzadas con carga 3-4.
Escenarios: con HOME y repo descartables en /tmp, estado real y orca falso (/tmp/pf-e29c9088/escenarios.py, 16/16). Dos corridas previas fallaron por errores de mi armado (orca falso, informe de turno-noche ausente), no del código.
Se olvidó de mandarla → pasa (incluye la retórica)
Insiste → pasa (aviso sin_mandar; se va al trabajar la pestaña)
Ya está en el panel → pasa (mismo texto y msg_…)
Ya contestada → pasa (supervisor recibe la respuesta, orquestador no; nada nuevo en el panel)
Cartel → pasa (permiso sin el comando y auto mode con la pantalla capturada; citado sobre el prompt no avisa)
Afuera o sin panel → pasa (suelta, worker, subagente, repo sin supervisor sin llamadas a orca, turno-noche; Orca caído avisa en la pestaña)
Mandada con otras palabras y repetir la original («Te mandé al panel: ¿…?» y sola) sin aviso → pasa
Sin texto de la pregunta en archivo de aviso, sin-mandar.log ni avisos_pestana → pasa
estado falla tras un freno, queda como aviso (c10cb68b) → pasa
Dos orquestadores vivos del mismo intent y carpeta, cada pestaña su aviso (2c43bc9d) → pasa (misma rama y ramas distintas)
Repo sin supervisor, worker y turno-noche sin freno → pasa
Entrega y vuelta atrás → pasa (cinco campos completos en plan.md)
Antes de la prueba final → pasa (6.4, concilio, code-review y review-pr y tres audits registrados en avance.md; origin/main local f74f3880 es ancestro, sin fetch; release con test_catalogo y release-entry; desde bc1eacb0 solo cambió avance.md)
REVIEW.md → pasa (sin hallazgos graves)

Revisión de cierre (la hice yo, sin delegar; para los escenarios sí leí spec y plan):
Resultado esperado · "Toda decisión que un agente del flujo espera de Denis aparece en el panel…" → no verificable · el mecanismo anda en lo que el spec define (escenarios de arriba), pero "toda" solo lo mide la revisión de los siete días; quedan fuera por diseño el diálogo AskUserQuestion (Riesgos del plan) y los pedidos sin "?" fuera de la lista (Concerns del spec)
Resultado esperado · "a los siete días de instalado… no encuentra preguntas a Denis fuera del panel" → no verificable · todavía no se instaló; medir.py listo (9 tests)
Restricciones · "no depende de una regla que el agente tiene que recordar" → cumple · hook Stop en .claude-plugin/plugin.json:79; frena en la corrida sin que el agente haga nada
Restricciones · "Lo que llega al panel no saca secretos de la pestaña" → cumple · archivo, registro y avisos_pestana sin el texto; permiso sin message
Restricciones · "Convive con los hooks de traspaso y no rompe el panel, responder ni metricas" → cumple · test_traspaso, ci.py, plugin.sh y orca plugin test en 0
Restricciones · "En un repo sin supervisor no hace nada" → cumple · sin-mandar:330; salida vacía y cero llamadas a orca
Restricciones · "Cambia reglas de los agentes: pasa por el concilio y pide el OK de Denis" → no verificable · el concilio (Antigravity y Claude) está en avance.md; el OK de Denis sobre el diff definitivo va por freno al integrar y no está dado
Cambios · "2026-12-24: Denis lo aceptó como está por el panel" → cumple · intent.md:2 aceptado
Fuera de alcance · "Contestar un cartel de permiso desde el panel" → cumple, no entró · panel.tsx:710-717 solo lleva a la pestaña
Fuera de alcance · "Telegram, el bot y cómo se contesta una pregunta" → cumple, no entró · el diff no toca telegram ni responder; el vigía solo suma los avisos al contador (vigia-worker.ts:141)
Fuera de alcance · "Los workers: le preguntan a su orquestador" → cumple, no entró · sin run no hay freno (sin-mandar:336)
Preguntas abiertas · las cinco previas y "cómo se reconoce una pregunta" → cumple · respondidas en avance.md; decisión 1 aceptada
flujo · sin-mandar → estado --json → avisos_pestana → panel → cumple · hook y estado ejercitados; la fila del panel, por orca plugin test (no vista dibujada)
finalización · "intent, spec y plan aceptados, plan hecho y nada sin commitear" → cumple · los tres en aceptado; tareas registradas en avance.md (las casillas del plan siguen sin tildar); árbol limpio tras borrar el __pycache__ que dejaron mis corridas
causa: falta en «c10cb68b» (lo frenado se perdía si estado fallaba): sin línea de causa en avance.md
causa: falta en «2c43bc9d» (dos orquestadores del mismo intent sin aviso): sin línea de causa en avance.md
deuda · código · impacto 1 · riesgo 1 · esfuerzo 1 · SKILL.md creció 194 caracteres y el plan (tarea 5) ponía 150 como tope
deuda · documentación · impacto 1 · riesgo 1 · esfuerzo 1 · el README de supervisar no dice que, si no se puede comprobar el panel tras un freno, queda además un aviso
deuda · código · impacto 2 · riesgo 1 · esfuerzo 2 · una pregunta partida en dos líneas se compara solo por la segunda (shortcut en reconocer.py)
deuda · pruebas · impacto 2 · riesgo 2 · esfuerzo 1 · revisión de Codex pendiente (sin cuota hasta el 26/12): informarlo a Denis
deuda · pruebas · impacto 1 · riesgo 1 · esfuerzo 1 · las filas de aviso del panel no se vieron dibujadas

## 2026-12-25 · entrega · sesión e4f9dc7f-8007-4048-99df-357e2aceac21
- **OK de Denis por el panel:** integrar con la medida de los siete días pendiente (`msg_0683c99de941`, a), integrar (`msg_98fce2a85707`, a) y publicar (`msg_f382332bec24`, a).
- **Integrado y publicado** a las 19:39: `<previo>` = `f74f3880cc2323566f1608ef4e4f29e9137f504c`, `<nuevo>` = `e5d655f2a84082a69837e826ee6ce5b45335ae8e`, con el mismo árbol que `462f327c`. El control de `4b364e7` dio 1 antes del push.
- **Instalado** a las 19:40: `local.supervisar-orca` actualizado y reiniciado, con el `contentHash` del catálogo (`6b2bf1d4…`) y una primera lectura de los cinco proyectos sin fallas; `project-supervisor` en `e5d655f2a840`, en los dos perfiles (comparten la carpeta de plugins) y en los alcances
  usuario y proyecto (`/home/denis`, que había quedado en `1587b7b8`).
- **Comprobación, cumple** (`ctx_8d25f84fd2a4`, sesiones reales nuevas de Haiku con el plugin instalado): la olvidada se frenó una vez y quedó en `estado`; quien calló terminó el turno y dejó el aviso `sin_mandar`; un turno sin preguntas y un repo sin supervisor, sin freno. `traspaso` y `sin-mandar` corrieron una
  vez por turno, también debajo de `/home/denis`. Ninguna señal para volver atrás. No se probaron ahí el cartel, la ya contestada, `turno-noche` ni Orca caído, que cubrió la prueba final. El supervisor real, reabierto a las 19:48, ya lo corre.
- **Sesiones abiertas antes de las 19:40:** no tienen el control hasta reiniciarse o traspasar. Cuenta para la medida.
- **Riesgo aceptado:** si el supervisor repite con otras palabras la pregunta de un orquestador, queda dos veces en el panel (Denis eligió que ante la duda llegue de más).
- **De otro intent, sin investigar:** en la sesión de prueba debajo de `/home/denis`, `traspaso` registró `sin_turnos`, publicó «el traspaso de … no se completó» y lo anuló cinco segundos después.
- **Restos de la prueba:** los runs `run_03a0841ee36d`, `run_66d7b57954b9`, `run_8639a28c9165` y `run_ddf180710169`, y tres líneas en `traspaso.log`.
- **Falta para cerrar:** desde el 2027-01-01 a las 19:40, `medir.py` sobre las sesiones del supervisor y de los orquestadores (REQ-9). Hasta tener ese resultado, el intent sigue abierto y sin archivar.

## 2026-12-25 · revisión de Codex, después de instalar · `r_e239c867b418`
La cuota volvió el 25/12 a las 21:59 (`msg_987e3da28b92`). `ctx_be4e47d5fb50`, `gpt-6.2-sol` medium, sobre `f74f3880..e5d655f2`: **rechazado** por dos pérdidas de preguntas. Todo comprobado en el código y repetido con sus casos (`encargos/codex-repro/` en la carpeta de git del worktree).
- **Importante, se arregla (REQ-2):** en un mismo turno, frenada por A, manda A, cierra preguntando B y `traspaso` lo hace seguir: el `Stop` siguiente apaga el aviso de B, porque el envío de A es posterior a `freno_at`. Pasa con `decision: block` y con `additionalContext`. `test_sin_mandar.py` termina en el segundo `Stop`.
causa: `freno_at` y `frenadas` se conservan al sumar una pregunta nueva, aunque lo anterior ya se haya mandado · capa: test · cambio: caso de tres `Stop` en `test_sin_mandar.py` (`a08d2b26`), rojo antes y verde después
- **Importante, se arregla (REQ-1):** con «¿Borro `cache`?» abierta, «¿Borro `_cache`?» pasa por la misma; igual con `dist/` y `dist/*`.
causa: `clave()` saca las marcas de formato también dentro del código · capa: test · cambio: casos en `test_reconocer.py` y `test_sin_mandar.py` (`c51c7f93`), rojos antes y verdes después; con y sin comillas invertidas sigue siendo la misma pregunta
- **Menor, se queda así (REQ-6):** en `turno-noche`, el cartel de permiso igual sale como aviso. Denis lo eligió (`msg_0d218b5f3015`, a) y el spec lo aclara.
- **Descartado:** reescribir la pregunta como afirmación deja un aviso; es el costo aceptado de la decisión 2 (cambio del 2026-12-25).
- **Convivencia con `fix/lote-chicos`** (`a2e41c89`), medida en nueve sesiones reales con `claude -p`: con `additionalContext` se conserva el `prompt_id`, hay un solo `Stop` más, y si los dos hooks responden a la vez le llegan los dos textos al agente.

### Plan del arreglo (aprobado por Denis, `msg_c701da7b4982`, a)
1. Tests rojos: los tres `Stop` (B distinta, y B repetida en el tercero) y las rutas que solo difieren dentro del código.
2. `sin-mandar`: si lo frenado antes ya se mandó y queda una pregunta nueva, el aviso pasa a ser solo de esa, con el momento de ese `Stop`: un envío anterior ya no la cubre.
3. Comparación: si las dos preguntas traen código, ese código tiene que ser igual, sin sacarle marcas. Si una no lo trae (el agente perdió las comillas invertidas al mandarla), se compara como hoy, para no frenar de más.
4. Una precisión en cada decisión (1 y 2). No cambian `traspaso`, `estado` ni el panel, así que no hay release nuevo ni audits.
5. Worker nuevo, adversario, suites completas, prueba final acotada y permiso del freno para integrar y publicar.

## 2026-12-25 · traspaso · sesión e4f9dc7f-8007-4048-99df-357e2aceac21
Pestaña `term_eec36268-dbcb-492b-aeff-c2161d7a3edd`. Traspaso por contexto, a `claude-personal`. Sin workers activos, preguntas abiertas, despertadores ni procesos de fondo. `main` tiene el control instalado (sección «entrega»); los dos arreglos de Codex están solo en esta rama, sin pushear.
- **Arreglo aceptado** (`e0474a2a`, `ctx_381ef266c71f`, `task_9ab68c473cce`): diff leído; sin tests existentes cambiados. Corridos por el orquestador: `test_reconocer`, `test_sin_mandar` y `test_sin_mandar_adversario` (119), `test_estado` (142), `test_traspaso`, `test_skill` y `test_catalogo` (105), `test_medir` y README, OK. Sin el arreglo, los tests nuevos fallan (9 fallas y 1 error).
  - **Corrección al plan:** `frenadas` conserva lo ya mandado y solo se mueve `freno_at`. Sacarlo, como pedía el encargo, daba un aviso falso al repetir la pregunta mandada.
  - **Costo que informó el worker, sin decidir:** una pregunta con dos códigos, repetida conservando solo uno entre comillas invertidas, se frena de más. Mirarlo con lo que traiga el adversario.
- **Lo próximo, en orden:**
  1. Adversario (house rules 6.4) con `encargos/adversario-codex.md`, en un worktree nuevo desde el HEAD de esta rama.
  2. A la vez, `/code-review medium origin/main...feat/preguntas-al-panel`: el arreglo no es trivial.
  3. Traer `origin/main`, control de `4b364e7` y suites completas: `suites/correr.sh` en la carpeta de git de este worktree, sobre `git worktree add --detach /var/tmp/pap-suites <sha>`, con la carga bajo 16. No cambia `supervisar-orca/`: sin release nuevo ni audits, salvo que `main` lo pida.
  4. Prueba final acotada al arreglo (base: `encargos/prueba-final-2.md`; completar el SHA y sumar los dos casos de Codex).
  5. Pedir al supervisor el turno en `main`; `freno pedir` para integrar en `main` y publicar en `origin/main`, con el diff ya commiteado, y las dos preguntas al panel con su texto exacto.
  6. Mergear, control de `4b364e7`, push y `claude plugin update project-supervisor@project-supervisor` en los dos perfiles, alcances `user` y `project`, desde `/home/denis`. Comprobar en una sesión nueva y anotar.
  7. El intent sigue abierto hasta la medida, desde el 2027-01-01 a las 19:40 (comando en `intent/deuda.md`).
- **Falta decirle a Denis:** nada que no se le haya dicho en la pestaña.

## 2026-12-26 · adversario y /code-review de los arreglos de Codex · sesión b4accd2a-5655-4dee-a1c5-c9faa6173a73
Rama con `main` en `288db0b0`. La PC se apagó el 25/12 a las 23:54 y cortó al worker del arreglo; Denis aprobó retomar (`msg_6f0fc73fa3f0`, a).
- **Adversario** (`ctx_9ca78960c0d1`, Sonnet medium, `r_77690bf17d8a`): los dos arreglos aguantan 150.000 secuencias al azar, 200.000 comparaciones y 29 mutaciones, sin doble freno. Sumó 10 tests que quedan.
- **`/code-review medium`** (`r_fd95042a57c7`): sin defectos importantes nuevos; marcó como anterior al cambio la misma falla que el adversario.
- **Importante, arreglada (REQ-2, `h_51972b76471e`, `771d1007`):** frenada A, el agente termina con B nueva sin mandar nada, otro hook lo hace seguir y manda A: el aviso de B se apagaba. No la cubría el costo aceptado, que es de dos preguntas frenadas juntas.
causa: B entraba en `frenadas` sin haber salido en un freno y un solo envío resolvía todo · capa: test · cambio: `TercerStopTest` y `TandasTest` en `test_sin_mandar_adversario_arreglo.py`, dos rojos antes y verdes después; un envío por tanda
  - El worker (`ctx_97708c766bd9`) dejó el código, los tests y los textos sin commitear; el orquestador los revisó, corrigió una palabra del README y corrió 106 tests del control, `test_reconocer` y README, OK.
  - **Test existente cambiado:** el final de `test_dos_frenadas_y_repetir_solo_una_con_msg_id_deja_aviso` fijaba la regla vieja (un envío para dos preguntas de `Stop` distintos). Ahora pide uno por tanda.
  - Al azar (30.000 secuencias), las preguntas nuevas perdidas con un envío posterior bajan de 2.432 a 1.250. Las que quedan son el costo aceptado de no comparar frase por frase: dos de una misma tanda, o envíos que no eran de esa pregunta.
- **Riesgo aceptado, menor:** una pregunta con dos códigos, mandada con uno solo entre comillas invertidas, se frena de más (`h_1995dc7d3e74`); varios `msg_…` juntos en un mismo código dejan un aviso de más (`h_53bf22f4cf40`).
- **Suites completas** sobre `79256ab3`, OK: `ci.py` en ocho partes (1.678 corridas, 0 fallas), `plugin.sh`, `orca plugin check` y `orca plugin test`. Después se trajo `main` en `b11fb88b` (`observabilidad-panel`), con un conflicto solo en `intent/deuda.md`; sobre `a52ec9a2`, los módulos del control, `estado`, catálogo y skill (307 tests) y README, OK. El release del catálogo sigue valiendo: esta rama no toca `supervisar-orca/`.

## 2026-12-26 · prueba final · run run_8c36e1fb7718 · task_0c9ffdc34bf0
prueba final: aprueba · commit 91166a2bf40738ab873064b1516f9467c12e385a
git rev-parse HEAD + git status --porcelain (antes) → exit 0 (coincide, estado vacío)
nivel --proyecto "$PWD" → exit 0 (foco; no corrí firma verificar)
grafos → exit 0 (al_dia)
cd supervisar/tests && python3 -B -m unittest test_reconocer test_sin_mandar test_sin_mandar_adversario test_sin_mandar_adversario_arreglo test_estado test_traspaso test_skill test_catalogo test_cierre → exit 0 (459 tests; un proceso por módulo, en paralelo)
python3 -B -m unittest intent/preguntas-al-panel/test_medir.py → exit 0 (9 tests)
orca plugin check supervisar-orca → exit 0
orca plugin release-entry supervisar-orca --json → exit 0 (contentHash ff7c6dea…c53e igual al último release; el commit del catálogo, 206e1804, es el de git subtree split)
bash tests/readme.sh → exit 0
bash tests/supervisar-orca-copia.sh → exit 0
python3 tests/ci.py → exit 0 (VERDE, 1701 corridas, 0 fallas, 0 salteadas, 13 excluidas)
bash tests/plugin.sh → exit 0 (1561 tests, 10 fallas esperadas)
orca plugin test supervisar-orca → exit 0 (728/728)
Las tres suites corrieron en serie porque la carga estaba en 20,56.
Escenarios: 15/15 con hook por stdin, estado --json real, HOME y repo en /tmp y el orca falso de test_sin_mandar.py ampliado con agentes y pantallas (/tmp/pf91/escenarios/escenarios.py).
Se olvidó de mandarla → pasa (incluye una retórica)
Insiste → pasa (aviso sin_mandar sin texto; se va cuando la pestaña trabaja)
Ya está en el panel → pasa (mismo texto y msg_…)
Ya contestada → pasa (el supervisor recibe la respuesta; nada nuevo en el panel)
Cartel → pasa (permiso sin el comando y auto mode con la pantalla capturada; citado sobre el prompt no avisa)
Afuera o sin panel → pasa (suelta, subagente, worker, repo sin supervisor, turno-noche; con Orca fallando avisa en la pestaña)
Mandada con otras palabras y repetir la original, sola o como «Te mandé al panel: ¿…?», sin aviso → pasa
Sin texto de la pregunta en archivo de aviso, sin-mandar.log ni avisos_pestana → pasa
estado falla tras un freno y queda como aviso (c10cb68b) → pasa
Dos orquestadores vivos del mismo intent y carpeta, cada pestaña con su aviso (2c43bc9d) → pasa
Frenada por A, mandada A, cierre con B y otro Stop sin preguntas deja el aviso de B (a08d2b26) → pasa
`cache`/`_cache` y `dist/`/`dist/*` se frenan; con y sin comillas invertidas pasa (c51c7f93) → pasa
Frenada A, cierre con B sin mandar y solo A mandada deja aviso; con A y B no (771d1007) → pasa
Archivo de aviso escrito por sin-mandar de origin/main se lee sin error y no frena dos veces → pasa
Repo sin supervisor, worker y turno-noche sin freno → pasa
Entrega y vuelta atrás → pasa (cinco campos completos en plan.md)
Antes de la prueba final → pasa (suites de esta corrida; 6.4, concilio, /code-review y review-pr en avance.md; origin/main local b11fb88b es ancestro, sin fetch; audits sobre bc1eacb0 y esta rama no cambia supervisar-orca frente a origin/main; release comprobado). Nota: 771d1007 es posterior al adversario y al /code-review; lo revisó el orquestador con tests y acá pasó su caso.
REVIEW.md sobre git diff origin/main...HEAD → pasa (sin hallazgos graves)

Revisión de cierre (hecha por mí, sin delegar; para los escenarios leí spec y plan):
Resultado esperado · "Toda decisión que un agente del flujo espera de Denis aparece en el panel…" → no verificable · el mecanismo pasa los escenarios, pero «toda» solo lo mide la revisión de los siete días; quedan fuera por diseño AskUserQuestion y los pedidos sin «?» fuera de la lista
Resultado esperado · "a los siete días de instalado… no encuentra preguntas a Denis fuera del panel" → no verificable · se mide desde el 2027-01-01 (intent/deuda.md)
Restricciones · "no depende de una regla que el agente tiene que recordar" → cumple · hook Stop en .claude-plugin/plugin.json:79; frena en la corrida sin que el agente haga nada
Restricciones · "Lo que llega al panel no saca secretos de la pestaña" → cumple · archivo, registro y avisos_pestana sin el texto; permiso sin el comando
Restricciones · "Convive con los hooks de traspaso y no rompe el panel, responder ni metricas" → cumple · test_traspaso, ci.py, plugin.sh y orca plugin test en 0
Restricciones · "En un repo sin supervisor no hace nada" → cumple · escenario sin .git/supervisar/run, salida vacía
Restricciones · "Cambia reglas de los agentes: pasa por el concilio y pide el OK de Denis" → no verificable · concilio y OK del control ya instalado en avance.md; el OK para integrar este diff nuevo va por freno y no está dado
Cambios · "2026-12-24: Denis lo aceptó como está por el panel" → cumple · intent.md:2 aceptado
Fuera de alcance · "Contestar un cartel de permiso desde el panel" → cumple, no entró · el diff no toca supervisar-orca
Fuera de alcance · "Telegram, el bot y cómo se contesta una pregunta" → cumple, no entró · el diff no toca telegram ni responder
Fuera de alcance · "Los workers: le preguntan a su orquestador" → cumple, no entró · worker sin run, sin freno
Preguntas abiertas · las cinco previas y «cómo se reconoce una pregunta» → cumple · respondidas en avance.md; decisión 1 aceptada
flujo · sin-mandar → estado --json → avisos_pestana → panel → cumple · hook y estado ejercitados; la fila del panel solo por orca plugin test, no la vi dibujada
finalización · "intent, spec y plan aceptados, plan hecho y nada sin commitear" → cumple · los tres en aceptado; tareas registradas en avance.md (las 17 casillas del plan siguen sin tildar); árbol limpio tras borrar el __pycache__ que dejaron mis corridas
Deuda nueva: ninguna; la pendiente de este intent ya está en intent/deuda.md.

Las líneas «no verificable» no piden otra decisión: la medida de los siete días ya la aceptó Denis como pendiente (`msg_0683c99de941`, a) y el OK de este diff va por el freno.

## 2026-12-26 · entrega de los arreglos · sesión b4accd2a-5655-4dee-a1c5-c9faa6173a73
- **OK de Denis por el panel:** integrar (`msg_09fd8f59c994`, a) y publicar (`msg_cf0a56da5859`, a). Los dos permisos ya se gastaron.
- **Integrado y publicado** a las 14:22: `<previo>` = `b11fb88b077102746a2a0e568f65c8ef869e4aa4`, `<nuevo>` = `832d6cadbb5899e9f08f659b42a0ee455b0cc430`, con el mismo árbol que `7269f513`. El control de `4b364e7` dio 1 antes del push.
- **Instalado:** `project-supervisor` en `832d6cadbb58`, en los dos perfiles y en los alcances usuario y proyecto (`/home/denis`); `sin-mandar` y `reconocer.py` instalados, iguales a los de `main`. `supervisar-orca` no cambió y su `contentHash` es el del catálogo. Las sesiones abiertas siguen con la versión anterior hasta reiniciarse.
- **Sin comprobar todavía:** una sesión real nueva con el plugin instalado, y los chequeos de GitHub sobre `832d6cad` (corrían al escribir esto).

## 2026-12-26 · traspaso · sesión b4accd2a-5655-4dee-a1c5-c9faa6173a73
Traspaso por contexto, a `claude-personal`, effort medium. Pestaña `term_86111605-1935-4222-85e3-02eb1a570de2`. Sin preguntas abiertas, workers trabajando, despertadores ni procesos de fondo. El turno de `main` sigue siendo de este run (`msg_a99ce845f22e`).
- **Lo próximo, en orden:**
  1. Comprobación en sesión real: worker nuevo con `encargos/instalado-2.md` (en la carpeta de git de este worktree), en un worktree desde `main`, con `repartir despachar --tipo analisis --sonnet-alcanza`. A la vez, `gh run list --branch main`: `chequeos` y `Sincronizar espejos` de `832d6cad` tienen que dar verde.
  2. Ante la señal para volver atrás del plan, avisar al supervisor enseguida y seguir «Cómo deshacer» con `<previo>` y `<nuevo>`.
  3. Anotar el resultado acá, llevar esta rama a `main` y pushear (solo cambia `avance.md`; `freno comprobar` y control de `4b364e7` antes). Avisar al supervisor que se libera el turno.
  4. Borrar el worktree y la rama `pap-final3` (prueba final, `ctx_60064162c6d7`) y el de la comprobación.
  5. El intent sigue abierto hasta la medida, desde el 2027-01-01 a las 19:40 (comando en `intent/deuda.md`). Antes de cerrar la pestaña, dejar un `espera:` con ese motivo (`supervisar`, paso 11).
- **Falta decirle a Denis:** nada que no se le haya dicho en la pestaña o por el supervisor.

## 2026-12-26 · comprobación en sesiones reales nuevas · sesión c33a3359-4404-48d4-b8f3-e99c61499220
Worker `ctx_e4c52b58824b` (Sonnet medium), sobre `832d6cad`, con sesiones de Haiku 5.5 en `claude-personal` y el plugin instalado, sin `--plugin-dir`. Sin señal para volver atrás: 9 turnos frenados, uno solo por turno, y todos terminaron.
- **Olvidada → cumple:** un freno, la mandó y `estado --json` la dio en `questions`.
- **Calla → cumple en la pestaña del supervisor:** un freno, el turno terminó y salió la fila `sin_mandar`. En la del orquestador salieron el freno y el archivo de aviso, pero la fila no se pudo ver: la pestaña de prueba estaba en el worktree del worker y no en el repo descartable. Ese caso lo cubrió la prueba final.
- **Sin pregunta → cumple,** con supervisor y sin él.
- **Arreglos nuevos → cumple:** con `cache` abierta, `_cache` se frenó una vez; repetir «cache» sin comillas invertidas, no.
- **Hooks:** `traspaso` y `sin-mandar` corrieron una vez por `Stop`, también debajo de `/home/denis`. Corren desde `~/Proyectos/project-supervisor`, no desde la caché: lo que se mergea en esa carpeta ya es lo que corre.
- **Versión probada:** a las 14:33 entró `sin-arrancar` en `main` (`b867c8aa`), que cambia `estado` y no el control. Los casos 1 a 3 corrieron antes; el 4 (14:36), ya con ese `main`.
- **GitHub sobre `832d6cad`:** `Sincronizar espejos`, verde. `chequeos`, verde; también sobre `b867c8aa` y `ca1c4489` (este registro).
- **Aparte, a `intent/deuda.md`:** `traspaso` manda y anula una pregunta de más al empezar una sesión (de `186874cc`, anterior a este intent).
- **Quedó sin borrar:** los runs de prueba `run_dac3c23dea05` y `run_b33012d3c29c`, los transcripts `pap-check-*`, y las líneas y archivos de `traspaso` de esas sesiones.
- **Limpieza:** borrados los worktrees y ramas `pap-final3` y `pap-instalado2`.

## 2027-01-01 · la medida y cuatro palabras más · sesión fc7a7092-dec9-4e5a-b7c1-a6990cce13d1
- **Medida de los siete días (REQ-9):** 2 pedidos fuera del panel en 102 turnos leídos, sobre 1.802; la meta era 0. Los dos son del 26/12
  (11:29 y 20:29), del supervisor, y piden una acción; ninguno es una decisión. El control corrió en los dos y no encontró ni «?» ni una palabra
  de su lista: «fijate» y «mandame» en uno, «te necesito» y «contame» en el otro.
- **OK de Denis** (`msg_6644de14e1e1`, a): sumar esas cuatro palabras y terminar la tarea. Detalle en `decisiones/1-reconocer-preguntas.md`.
  causa: la lista de pedidos no tenía esas cuatro palabras, límite aceptado en la decisión 1 · capa: control · cambio: se suman a `_RE_PEDIDO`; `test_reconocer.py` trae los dos textos y las cuatro palabras, falla antes (9 fallas) y pasa después
- **Concilio chico** sobre `3708a83d..e919fe54` (`r_bef3b5f81c75`): Codex (`ctx_64fd66c40049`) y Gemini (`ctx_4bb2c9b14848`), los dos aprobado. Aplicados: la cita del OK
  y el caso «No, te necesito». Riesgo aceptado: «Tampoco te necesito» frena de más.
- **`/code-review medium`** (`r_d1f66d8ab75b`): sin importantes. Riesgo aceptado: «Te la mandé, fijate: ¿X?» deja un aviso de más, como ya pasaba con «decime».
  Descartado: reforzar el test de `OTROS_PEDIDOS`, porque esos turnos se siguen listando.
- **Sin prueba final nueva:** la última aprobó el 2026-12-26 (`7269f513`) y esto es una ampliación de dos líneas con su OK. `review-pr` tampoco se repite: no cambia manejo de errores ni tipos.
- **Revisión de integridad** (`i_4e41d35f0d05`, `r_842d1c7eae88`, modo ensayo), con cada hallazgo comprobado sobre los 1.802 turnos de la semana:
  - Riesgo aceptado: un pedido de varias palabras partido por un salto de línea («te⏎necesito») no se reconoce. Ya pasaba con «necesito tu»; ningún caso.
  - Riesgo aceptado, a `intent/deuda.md`: `medir.py` cuenta como aviso un turno cuyo aviso se apagó después. Ningún caso, así que la medida no cambia.
  - Aplicado: faltaba cuántas quedaron solo como aviso (REQ-9). Son 53 turnos, 28 del supervisor y 25 de orquestadores, que terminaron con el aviso de
    pestaña, sin descontar los que mandaron la pregunta en un turno posterior.

## 2027-01-02 · entrega de las cuatro palabras y cierre · sesión fc7a7092-dec9-4e5a-b7c1-a6990cce13d1
- **Suites** sobre `869d6cf7`: los cuatro módulos del control (142), `ci.py` (2.562) y `plugin.sh` (2.366), en verde. Sobre la unión con `main` (`bf4690f6`), `ci.py`: 2.563, en verde.
- **OK de Denis:** integrar (`msg_065424f8c3ee`, a) y publicar (`msg_3083678b3246`, a). Los dos permisos ya se gastaron.
- **Integrado y publicado:** `<previo>` = `eb660913`, `<nuevo>` = `bf4690f65ab599d083ed88594edb4d66b875c6c1`.
- **Instalado:** `project-supervisor` en `bf4690f65ab5`, en los dos perfiles y en los alcances usuario y proyecto. `supervisar-orca` no cambió.
- **Comprobación:** el `sin-mandar` instalado, corrido desde la pestaña del orquestador con Orca y el run reales y el registro en otra carpeta, frena «mandame una captura» y «Te necesito en la
  pestaña…» y deja pasar «No te necesito en la pestaña». Sin señal para volver atrás.
- **Archivo:** `medir.py` pasa a buscar `supervisar/` un nivel más arriba, y `intent/preguntas-por-canal/medir.py`, que lo usa, apunta a `intent/archivo/`.
- **`intent.md` queda como lo aceptó Denis:** la medida está acá y en la decisión 1; sumarla ahí pedía otros dos permisos.

## 2027-01-02 · traspaso · sesión fc7a7092-dec9-4e5a-b7c1-a6990cce13d1
Traspaso por contexto, a `claude-personal`, effort medium. Pestaña `term_57013156-4aba-4f21-afa1-e358cbd4f7ef`. Sin preguntas abiertas, workers, despertadores ni procesos de fondo. El turno de `main` es de este run (`msg_65899e2e1e5b`).
- **Hecho:** las cuatro palabras están en `main` y `origin/main` (`bf4690f6`), instaladas y comprobadas. El archivo está commiteado en esta rama, sin integrar; `freno comprobar` dice «No requiere permiso» mientras `intent.md` no cambie.
- **Falta, en orden:**
  1. Suites sobre este commit, con `project-supervisor:verificador`: `python3 tests/ci.py` y `bash tests/plugin.sh`, en serie (unos 70 minutos). Hay que decirle que `ci.py` pasa mucho rato sin escribir y que no la mate: el 1/1 la cortó a los 21 minutos.
  2. Con las dos en verde: `fetch` (si `main` avanzó, traelo antes), `freno comprobar` para integrar y publicar, avance rápido de `main` en la carpeta principal y push.
  3. `gh run list --branch main`: `chequeos` de `bf4690f6` y del archivo; `Sincronizar espejos` de `bf4690f6` ya dio verde.
  4. `cierre:` con la ruta del alta, que avisa que se suelta `main`, y cerrar la pestaña. La rama y el worktree los limpia el supervisor.
- **Descartado:** anotar la medida en `intent.md` (ver arriba). Las filas de `intent/deuda.md` sobre el «?» seguido de una raya y sobre el texto plano en `medir.py` ya están resueltas por `pendientes-integridad`; las cierra ese intent.

## 2027-01-02 · suites del archivo · sesión a49f3513-d7f8-4873-8565-62663c475456
- **Suites** sobre `91ee0a8a`, con el verificador: `ci.py` (2.563) y `plugin.sh` (2.367), en rojo por la misma y única falla, `test_parser_avance_real_en_intent_archivo`.
  Lee el `avance.md` de cada intent archivado, y cuatro líneas de la última prueba final de este no tienen el formato que espera.
- **OK del supervisor** (`msg_1861821d45c1`, a, respondido en `msg_dfddd84307fc`): agregar la fila de este intent en `test_cierre.py`, como en los archivos anteriores, y repetir solo los tests de ese archivo antes de integrar. `ci.py` corre completo en GitHub después del push.
