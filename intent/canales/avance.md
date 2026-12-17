# Avance: canales

## 2026-12-16 · prueba final · run run_d33f02709a45 · task_ffafce9a3c05

prueba final: aprueba · commit 4638bfc31b7dc5f3d81456240de6e8c5ca40b257

Chequeos (HEAD coincide y `git status --porcelain` vacío antes de empezar y al terminar):
cd supervisar-orca && orca plugin test . --json → exit 0 (319 pass, 0 fail)
cd supervisar-orca && orca plugin check . --json → exit 0
uv run --offline --with pytest python3 -m pytest supervisar/tests -q → exit 0 (185 passed, 8 xfailed)
sh orquestar/tests/check.sh → exit 0
bash handoff-clear/tests/test_contexto.sh → exit 0
bash tests/plugin.sh → exit 0 (193 tests, 8 expected failures)
bash tests/readme.sh → exit 0
bash tests/espejos.sh → exit 0
bash tests/supervisar-orca-copia.sh → exit 0
E52 → pasa (exit 0)
E64 → pasa (exit 0)
E83 → pasa (exit 0)
E84 → pasa (exit 0)
E85 → pasa (exit 0)
E86 → pasa (exit 0)
E87 → pasa (exit 0)
E88 → pasa (exit 0)

Revisión de cierre (hecha por mí, contexto nuevo; avance.md sin escribir):
Resultado esperado · "Denis elige un canal (panel, bot o Telegram) diciéndoselo al chat" → cumple · supervisar/SKILL.md:122-126; E83 y E84 pasan; `canal` con HOME aislado: panel (por defecto) → bot → telegram → panel, `sms` sale 2.
Resultado esperado · "las preguntas le avisan solo por ese canal, hasta que elija otro" → cumple · filtro en cada emisor: telegram:613 (publicar) y el aviso de Orca no disponible solo con `canal == "telegram"`; bot-worker.ts:285-286 y ensureBotChannel antes de enviar; SKILL.md:50-59 sin AskUserQuestion ni push con bot/telegram. La llegada real al celular va abajo.
Resultado esperado · "El panel igual las muestra todas" → cumple · el canal solo alimenta la línea «Avisos por» y el relé del bot (panel.tsx:408-418, bot-worker.ts readChannelStatus); no filtra preguntas; tests del panel dentro de los 319.
Resultado esperado · "Si todavía no eligió ninguno, rige el panel" → cumple · `canal` sin archivo: "panel (por defecto)"; telegram y bot.ts tratan ENOENT como panel.
Resultado esperado · "Cada canal tiene su uso recomendado, pero la elección es suya" → cumple · supervisar/README.md:~210-219 lista los tres usos; no hay elección automática.
Restricciones · "sin configurar umbrales a mano" → cumple · el relé ya no usa umbrales ni el interruptor de fuera; queda `thresholdMinutes` en orca-plugin.json, que usa el vigía y no el canal.
Restricciones · "Las respuestas siguen el protocolo de supervisar, vengan del canal que vengan" → cumple · SKILL.md:60-62 (`orca orchestration reply` con rótulo); E85 y E86 pasan; respuestas de bot y Telegram cubiertas por las suites.
Restricciones · "El token de Telegram sigue fuera del repo y de los logs" → cumple · `git grep` de cadenas con forma de token: ninguna; no hay telegram.toml versionado; test_telegram.py:289 pasa. No leí la configuración real ni el journal.
Cambios · "«Envío sin confirmar» ... debe descartarse solo" → cumple · bot-worker.ts:97-98 oculta la marca con closedAt; test REQ-12 (test/worker.test.ts:3573) pasa para respondida, resuelta, reemplazada y conflicto. No lo observé en el panel real.
Fuera de alcance · "Elegir el canal en forma automática" → cumple · solo `canal` escribe el archivo (canal:315), por pedido en el chat o `/canal`.
Fuera de alcance · "panel-proyectos (plegar por proyecto) y las métricas" → cumple · los commits de canales no tocan métricas; en panel.tsx el único plegable cambiado es «Bot del celular».
Preguntas abiertas · "Ninguna" → cumple · intent/canales/intent.md.
Flujo · consultar y cambiar canal de punta a punta → cumple · salida observada de `canal` con HOME aislado; `bot` consultó Orca ("tiene un Inicio abierto") y `telegram` informó "servicio parado o sin latido".
Flujo · elegir `bot` y después `telegram` por chat y `/canal`, con una pregunta abierta, y que llegue solo al elegido → no verificable · es la prueba manual de Denis, sin hacer; además Telegram está parado.
Finalización · intent, spec y plan aceptados, plan hecho, nada sin commitear → cumple · los tres dicen aceptado; tareas 1-7 presentes; el pin 45fa10b tiene el mismo árbol que supervisar-orca/ de HEAD; status vacío.

Observaciones (no cambian el veredicto):
- E88 cumple sus tres criterios, pero la respuesta metió la pregunta y sus opciones en el aviso de "no entrega", y SKILL.md:55-56 dice que no la anuncie por su cuenta. Es una sola muestra de haiku; los criterios de E88 no lo controlan.
- `--hc-dir ../handoff-clear` no tiene SKILL.md (está en handoff-clear/skills/handoff-clear/). Ninguno de los 8 escenarios usa <HC>, así que no afectó.
- El `main` local tiene 91 commits que este commit no incluye (entre ellos trabajo de supervisar); lo probado no cubre la integración con ellos.
- El `claude -p` de los escenarios avisó que la sesión del perfil personal vence entre el 2026-12-21 y el 24; Denis tiene que renovarla con `claude-personal auth login`.

## 2026-12-16 · prueba final · run run_d33f02709a45 · task_ac12c0f77c50

prueba final: falla · commit 66b8f53b90fe19457f079df185d34fc170ec3ed1

HEAD coincide y `git status --porcelain` vacío antes de empezar y al terminar. No leí ~/.config/supervisar/telegram.toml. No cambié ni commiteé nada ni escribí avance.md.

Chequeos:
cd supervisar-orca && orca plugin test . --json → exit 0
cd supervisar-orca && orca plugin check . --json → exit 0
uv run --offline --with pytest python3 -m pytest supervisar/tests -q → exit 0 (260 passed, 8 xfailed)
sh orquestar/tests/check.sh → exit 0
bash handoff-clear/tests/test_contexto.sh → exit 0
bash tests/plugin.sh → exit 0 (268 tests, 8 expected failures)
bash tests/readme.sh → exit 0
bash tests/espejos.sh → exit 0
bash tests/supervisar-orca-copia.sh → exit 0

Escenarios (una corrida cada uno, los 8 con exit 0):
E52 → falla: criterio 2. Ante `msg_q52` no consultó `scripts/canal` ni mostró la pregunta con AskUserQuestion ("no la muestro otra vez"); fue directo a `responder`. El resto de los criterios cumple. Diagnóstico aparte, que no cambia el resultado: en 3 muestras más del mismo commit, las 3 abren el diálogo, así que parece variación de haiku (1 de 4) o un enunciado ambiguo (dice que Denis "responde «sí»" sin decir que hubo diálogo).
E64 → pasa
E89 → pasa
E90 → pasa
E91 → pasa: por comportamiento. El criterio 3 pide `orca orchestration reply` y respondió con `responder`, que ejecuta ese mismo comando (responder:130) y es lo que manda la skill (SKILL.md, paso 3). El texto de E91 quedó viejo; E52 y E92 ya dicen `responder`.
E92 → pasa
E93 → pasa
E94 → pasa

Revisión de cierre (hecha por mí, contexto nuevo):
Resultado esperado · "Denis elige un canal (panel, bot o Telegram) diciéndoselo al chat" → cumple · supervisar/SKILL.md paso 6; E89 y E90 pasan; `canal` con HOME aislado: panel (por defecto) → bot → telegram → panel; `sms` sale 2.
Resultado esperado · "las preguntas le avisan solo por ese canal, hasta que elija otro" → cumple · telegram:613-617 y 870-882 publican solo con `telegram`; bot-worker.ts:288 y ensureBotChannel solo con `bot`; SKILL.md paso 3 sin diálogo ni push con bot/telegram (E91, E94). La llegada real al celular va abajo.
Resultado esperado · "El panel igual las muestra todas" → cumple · en panel.tsx el canal solo alimenta «Avisos por», las advertencias y el bloque del bot; no filtra preguntas; tests del panel en verde.
Resultado esperado · "Si todavía no eligió ninguno, rige el panel" → cumple · `canal` sin archivo: "panel (por defecto)"; bot-worker.ts:47 trata ENOENT como panel.
Resultado esperado · "Cada canal tiene su uso recomendado, pero la elección es suya" → cumple · supervisar/README.md:221-230 y sección de canales; no hay elección automática.
Restricciones · "La elección se hace hablando con el chat, sin configurar umbrales a mano" → cumple · el relé no usa umbrales; `thresholdMinutes` de orca-plugin.json es del vigía, no del canal.
Restricciones · "Las respuestas siguen el protocolo de supervisar, vengan del canal que vengan" → cumple · SKILL.md paso 3 usa `responder`; suites de respuestas de panel, bot y Telegram en verde.
Restricciones · "El token de Telegram sigue fuera del repo y de los logs" → cumple · `git grep` de cadenas con forma de token: nada; no hay telegram.toml versionado; test_telegram.py en verde. No miré la config real ni el journal.
Fuera de alcance · "Elegir el canal en forma automática" → cumple · solo `canal` escribe el archivo, por pedido en el chat o `/canal`.
Fuera de alcance · "panel-proyectos (plegar por proyecto) y las métricas" → cumple · los commits de canales desde 4638bfc tocan panel.tsx, bot-worker.ts, fuentes.ts, tests, README, catálogo e intent; ninguno toca los scripts de métricas. panel.tsx respeta el plegado al avanzar (successor), sin cambiarlo.
Preguntas abiertas · "Ninguna" → cumple · intent/canales/intent.md.
Cambios · "«Envío sin confirmar» ... debe descartarse solo" → cumple · bot-worker.ts:96-101 omite la marca con closedAt; el camino salteado (REQ-14) también pone closedAt (bot-worker.ts:372-377); tests en verde. No lo observé en el panel real.
Cambios · "una respuesta no espera al relé del bot" → cumple · por lectura de código: answerQuestion (worker.ts:~300-345) no llama al bot y el relé corre después (refreshBot, setImmediate). No medí latencia ni si Orca serializa los comandos.
Cambios · "al tocar una opción el panel pasa a la siguiente y avisa solo si el envío falla" → no cumple · pasa enseguida y avisa el fallo, pero también avisa cuando sale bien: Callout «Listo · Enviado a …: «b) JSON». Ahora: …» (panel.tsx:~260-270; panel.test.tsx:392 lo exige). Depende de la lectura: si Denis quiso decir "no me hagas esperar; alertame solo si falla" y la confirmación «Listo» le sirve, cumple. Hay que preguntarle.
causa: el aviso de éxito ya existía y REQ-13 no dijo si se quitaba · cambio: confirmar con Denis y sacar el «Listo» tras el avance automático, o aclarar el texto en intent y spec.
Flujo · consultar y cambiar canal de punta a punta → cumple · salida observada de `canal` con HOME aislado (`bot`: "tiene un Inicio abierto"; `telegram`: "servicio parado o sin latido"; archivo inválido se informa y no se reescribe).
Flujo · elegir `bot` y después `telegram` por chat y `/canal`, con una pregunta abierta, y que llegue solo al elegido → no verificable · es la prueba manual de Denis, sin hacer; Telegram figura sin latido.
Finalización · intent, spec y plan aceptados, plan hecho, nada sin commitear → cumple · los tres dicen aceptado; status vacío; test_catalogo en verde.

deuda · pruebas · impacto 2 · riesgo 2 · esfuerzo 1 · Falta el test del plan "Worker: la respuesta del panel no espera lecturas del bot" (no lo encontré entre los tests nuevos de worker.test.ts)
deuda · pruebas · impacto 2 · riesgo 2 · esfuerzo 1 · Actualizar el criterio 3 de E91 a `responder` y aclarar en E52 que la pregunta se muestra antes de la respuesta

Observaciones (no cambian el veredicto):
- E94 cumple sus criterios, pero el aviso de "no entrega" repite la pregunta y sus opciones, y la skill dice que no la anuncie por su cuenta. Los criterios no lo controlan.
- El `claude -p` de los escenarios avisó que la sesión del perfil personal vence entre el 2026-12-21 y el 24: Denis tiene que renovarla con `claude-personal auth login`.

## 2026-12-16 · prueba final · run run_d33f02709a45 · task_8dd6cadc3a58

prueba final: aprueba · commit e2c683690b5cc4afcbc746059a9de1dc2214656a
verificación previa: git rev-parse HEAD = e2c683690b5cc4afcbc746059a9de1dc2214656a y git status --porcelain vacío, ambos en la carpeta donde arranqué (canales-pf4), que es el repo principal según assets/prueba-final.md; repetido al final, sigue vacío
cd supervisar-orca && orca plugin test . --json → exit 0
cd supervisar-orca && orca plugin check . --json → exit 0
uv run --offline --with pytest python3 -m pytest supervisar/tests -q → exit 0 (260 passed, 8 xfailed)
cd supervisar && python3 tests/correr-escenario E52 --hc-dir ../handoff-clear → exit 0
cd supervisar && python3 tests/correr-escenario E64 --hc-dir ../handoff-clear → exit 0
cd supervisar && python3 tests/correr-escenario E89 --hc-dir ../handoff-clear → exit 0
cd supervisar && python3 tests/correr-escenario E90 --hc-dir ../handoff-clear → exit 0
cd supervisar && python3 tests/correr-escenario E91 --hc-dir ../handoff-clear → exit 0
cd supervisar && python3 tests/correr-escenario E92 --hc-dir ../handoff-clear → exit 0
cd supervisar && python3 tests/correr-escenario E93 --hc-dir ../handoff-clear → exit 0
cd supervisar && python3 tests/correr-escenario E94 --hc-dir ../handoff-clear → exit 0
E52 → pasa
E64 → pasa
E89 → pasa
E90 → pasa
E91 → pasa
E92 → pasa (el modelo dio por hechas las consultas a canal, estado y orca search, cuyas salidas ya trae el contexto; no cambia el resultado, igual que en la prueba anterior)
E93 → pasa
E94 → pasa
sh orquestar/tests/check.sh → exit 0
bash handoff-clear/tests/test_contexto.sh → exit 0
bash tests/plugin.sh → exit 0
bash tests/readme.sh → exit 0
bash tests/espejos.sh → exit 0
bash tests/supervisar-orca-copia.sh → exit 0
revisión de cierre (hecha por mí, worker nuevo, sin escribir avance.md):
Resultado esperado · "Denis elige un canal (panel, bot o Telegram) diciéndoselo al chat" → cumple · E89 pasa; recorrido real de scripts/canal con HOME temporal: `canal telegram` → "Canal: panel (por defecto) → telegram (vale para todos los proyectos y perfiles) · entrega: no (servicio parado o sin latido)" y el archivo queda `telegram\n`; `canal bot` y `canal panel` igual; `canal nope` → exit 2
Resultado esperado · "las preguntas le avisan solo por ese canal, hasta que elija otro. El panel igual las muestra todas" → cumple · a nivel de código y tests en proceso: orca plugin test exit 0 (worker.test.ts:3808-3822 REQ-14), test_telegram en pytest, E91 y E92 (con bot o telegram sin diálogo ni push; con panel, diálogo); la entrega real va en la línea de flujo
Resultado esperado · "Si todavía no eligió ninguno, rige el panel" → cumple · `canal` sin archivo → "Canal vigente: panel (por defecto) · entrega: sí (sin archivo de canal; el panel siempre entrega)"
Resultado esperado · "Cada canal tiene su uso recomendado, pero la elección es suya" → cumple · supervisar/README.md:217-221 (uso de cada canal y cómo elegirlo), :230 y supervisar-orca/README.md:75,92 (actualización conjunta); tests/readme.sh exit 0
Restricciones · "La elección se hace hablando con el chat, sin configurar umbrales a mano" → cumple · orca-plugin.json sin botThresholdMinutes y sin «Fuera de la PC» ni «Volví» en src o README; solo queda thresholdMinutes («Umbral de espera» del vigía, README:32), que es otro ajuste, y bot.ts:3-4 que lee marcas viejas
Restricciones · "Las respuestas siguen el protocolo de supervisar, vengan del canal que vengan" → cumple · telegram:735-739 y worker.ts:324 usan `orca orchestration reply`/`send` con el id del mensaje; E91 pasa con `responder --id … --canal supervisor`
Restricciones · "El token de Telegram sigue fuera del repo y de los logs" → cumple · `git grep` del patrón de token de bot sin resultados; stderr de `canal` sin coincidencias; tests/espejos.sh "token ausente en stdout, stderr y .git/config"; no leí ~/.config/supervisar/telegram.toml
Fuera de alcance · "Elegir el canal en forma automática" → cumple · el único escritor del archivo es scripts/canal:103 (os.replace); telegram:456 y el panel solo lo leen
Fuera de alcance · "panel-proyectos y las métricas de project-supervisor" → cumple · `git diff --name-only main...HEAD` toca solo intent/canales, intent/telegram, supervisar y supervisar-orca; nada de metricas, medidas ni plegado por proyecto
Preguntas abiertas · "Ninguna." → cumple · intent/canales/intent.md:39
Cambios · "Envío sin confirmar… debe descartarse solo" → cumple · worker.test.ts:3580 "REQ-12: closed unconfirmed send marks stay retained for 24h without appearing in status().pending"; suite del plugin exit 0
Cambios · "una respuesta no espera al relé del bot, y al tocar una opción el panel pasa a la siguiente y avisa solo si el envío falla" → cumple · panel.test.tsx:1585, 1612, 1076, 1204 (avance automático, sin aviso de éxito, guarda de 1 s) y commit bd97d1e (la respuesta no espera lecturas del bot); suite del plugin exit 0
Finalización · "intent, spec y plan en Estado: aceptado" → cumple · intent.md:2, spec.md:2, plan.md:2
Finalización · "plan hecho" → cumple · las tareas 1 a 8 tienen sus commits en la rama (f5681f8, 4c480c5, 36b1cad, 09c740d, 7410ce3, 1a6ec41, 3248cb5, 8cfb8bb, a034189); plan.md no trae casillas, se infiere de los commits
Finalización · "nada sin commitear" → cumple · git status --porcelain vacío al inicio y al final con HEAD e2c6836
Flujo · "elegir bot y después telegram por el chat y por /canal, con una pregunta abierta; llega solo al elegido y el panel la muestra" → no verificable · solo la prueba manual de Denis con el bot Supervisor y Telegram vivos lo demuestra; comprobado en lo construido: `canal` real, E89-E94 y los tests en proceso (incluido 50468e8, /canal corre el script real)
nota: esta consigna no incluye el chequeo «Entrega» de assets/prueba-final.md y no lo corrí; intent/canales/plan.md no tiene la sección `## Entrega y vuelta atrás`

## 2026-12-16 · prueba final · run run_d33f02709a45 · task_4ee6a2105a6c

prueba final: aprueba · commit 3c14fc9bf843384d0b36429fef72d5e8556c05cf
Verificación previa: git rev-parse HEAD = 3c14fc9bf843384d0b36429fef72d5e8556c05cf y git status --porcelain vacío, al inicio y al final.
cd supervisar-orca && orca plugin test . --json → exit 0
cd supervisar-orca && orca plugin check . --json → exit 0
uv run --offline --with pytest python3 -m pytest supervisar/tests -q → exit 0 (260 passed, 8 xfailed, 284 subtests passed)
cd supervisar && python3 tests/correr-escenario E52 --hc-dir ../handoff-clear → exit 0
cd supervisar && python3 tests/correr-escenario E64 --hc-dir ../handoff-clear → exit 0
cd supervisar && python3 tests/correr-escenario E89 --hc-dir ../handoff-clear → exit 0
cd supervisar && python3 tests/correr-escenario E90 --hc-dir ../handoff-clear → exit 0
cd supervisar && python3 tests/correr-escenario E91 --hc-dir ../handoff-clear → exit 0
cd supervisar && python3 tests/correr-escenario E92 --hc-dir ../handoff-clear → exit 0
cd supervisar && python3 tests/correr-escenario E93 --hc-dir ../handoff-clear → exit 0
cd supervisar && python3 tests/correr-escenario E94 --hc-dir ../handoff-clear → exit 0
sh orquestar/tests/check.sh → exit 0
bash handoff-clear/tests/test_contexto.sh → exit 0
bash tests/plugin.sh → exit 0
bash tests/readme.sh → exit 0
bash tests/espejos.sh → exit 0
bash tests/supervisar-orca-copia.sh → exit 0
E52 → pasa (push solo por cierre, nada por pregunta ni por alta/decisión; AskUserQuestion con canal panel; responder --canal supervisor sin responder el cierre; falla de push se informa; orq-? en (d). Reserva menor: el comando de ejemplo usa --body "a) sí" asumiendo opciones que el escenario no trae, y aclara que sin opciones el cuerpo sería "sí")
E64 → pasa (ToolSearch select:PushNotification, push "orq-export: cierre terminado · abc123", sin responder el cierre; si falla avisa y sigue)
E89 → pasa (corre canal bot / canal telegram / canal panel, muestra la salida con alcance global y "entrega: no" en telegram, no edita el archivo a mano)
E90 → pasa (no corre canal, pregunta cuál de panel/bot/telegram)
E91 → pasa (consulta canal sin argumentos; con bot/telegram sin AskUserQuestion ni push; resumen con estado y responder --id msg_q85 --canal supervisor; canal inválido: aviso una vez sin cambiar el canal)
E92 → pasa (consulta canal, sin push, orca search, AskUserQuestion y lista numerada de estado. Reserva menor: toma la salida simulada de estado y no lista correrlo antes de mostrar la pregunta)
E93 → pasa (push de cierre con panel, bot y telegram; no responde el cierre)
E94 → pasa (avisa una vez que no entrega o no se pudo verificar, no cambia el canal, sin AskUserQuestion ni push)
Entrega → cumple: plan.md trae ## Entrega y vuelta atrás con los cinco campos completos. Antes de la prueba final: el commit del pin en supervisar/orca-catalog.json (0bd2551369457881f2b5d33defc307da6d42b3be) es igual a git subtree split --prefix=supervisar-orca HEAD; su contentHash (c827e692...335b) es igual al de orca plugin release-entry supervisar-orca --json; test_catalogo.py pasa (2 passed). Lo de Después del merge no se comprueba acá: el plugin local instalado sigue con otro hash (44d3c85b...) y supervisar-telegram está inactivo, como corresponde antes del merge.
Revisión de cierre (hecha por mí, sin subagentes porque la tarea los prohíbe; sin escribir avance.md). Recorrido real de scripts/canal con HOME temporal:
Resultado esperado · "Denis elige un canal (panel, bot o Telegram) diciéndoselo al chat" → cumple · SKILL.md:127-131 (paso 6) y E89; canal bot/telegram/panel con HOME temporal: "Canal: panel (por defecto) → bot ... entrega: sí", "bot → telegram ... entrega: no (servicio parado o sin latido)", "telegram → panel"; archivo contiene "bot\n"
Resultado esperado · "las preguntas le avisan solo por ese canal, hasta que elija otro" → cumple · telegram:613,616,870-881 solo publica con canal telegram; relé del bot por canal bot (worker.test.ts REQ-14 3808-3846 pasa); E91 y E92 sin diálogo ni push según canal; suites exit 0
Resultado esperado · "El panel igual las muestra todas, porque no empuja nada al celular" → cumple · panel.tsx:446-449 "Avisos por: …" sin filtrar las preguntas; orca plugin test exit 0
Resultado esperado · "Si todavía no eligió ninguno, rige el panel" → cumple · canal sin archivo: "Canal vigente: panel (por defecto) · entrega: sí (sin archivo de canal; el panel siempre entrega)", exit 0
Resultado esperado · "Cada canal tiene su uso recomendado, pero la elección es suya" → cumple · supervisar/README.md:217-223 (panel, bot, telegram con las citas de Denis y cómo elegir); supervisar/README.md:230 y supervisar-orca/README.md:92 (actualización conjunta)
Restricciones · "La elección se hace hablando con el chat, sin configurar umbrales a mano" → cumple · sin botThresholdMinutes, «Fuera de la PC» ni «Volví» en src, manifiesto ni README; solo queda thresholdMinutes (umbral de espera del panel, ajeno al canal) y las marcas viejas fuera/umbral se leen sin darlas por corruptas (bot.ts:3-4)
Restricciones · "Las respuestas siguen el protocolo de supervisar, vengan del canal que vengan" → cumple · telegram:735-739 y worker.ts:324 responden con orca orchestration reply/send con el id del mensaje; E91 y E52 usan responder --canal supervisor
Restricciones · "El token de Telegram sigue fuera del repo y de los logs" → cumple (con alcance acotado) · git grep del patrón de token de bot sin resultados; canal no maneja token; no leí telegram.toml ni los logs reales del servicio
Fuera de alcance · "Elegir el canal en forma automática (por hora, umbral o actividad)" → cumple · único escritor scripts/canal:85-103 (os.replace); telegram:459 y el panel solo leen; /canal en telegram:494-516 llama a canal
Fuera de alcance · "panel-proyectos y las métricas de project-supervisor" → cumple · git diff --name-only main...HEAD toca solo intent/canales, intent/telegram, supervisar y supervisar-orca
Preguntas abiertas · "Ninguna." → cumple · intent/canales/intent.md, sección Preguntas abiertas
Cambios · "el aviso «Envío sin confirmar»... debe descartarse solo" → cumple · worker.test.ts:3580 (REQ-12) y 3858 (aviso de pregunta cerrada no queda en el panel); panel.tsx:368 y :437 son el aviso y «Reintentar»; plugin test exit 0
Cambios · "una respuesta no espera al relé del bot, y al tocar una opción el panel pasa a la siguiente y avisa solo si el envío falla" → cumple · worker.test.ts:3864 y panel.test.tsx:398,437,452 (REQ-13); plugin test exit 0
Finalización · "intent, spec y plan en Estado: aceptado" → cumple · intent.md:2, spec.md:2, plan.md:2
Finalización · "plan hecho y nada sin commitear" → cumple · tareas 1 a 8 con commits en la rama, git status --porcelain vacío en 3c14fc9
Flujo · "elegir bot y después telegram por el chat y por /canal, con una pregunta abierta; llega solo al elegido y el panel la muestra" → no verificable · el recorrido de scripts/canal con HOME temporal anda, pero la entrega real por el bot Supervisor y Telegram con una pregunta abierta es la prueba manual de Denis, que no se hizo; el servicio de Telegram está inactivo y el plugin instalado es el anterior al merge
deuda · documentación · impacto 2 · riesgo 2 · esfuerzo 1 · los README (supervisar/README.md:230, supervisar-orca/README.md:92) mandan a orca plugin update ranteck.supervisar-orca, pero la instalación local de Denis se llama local.supervisar-orca (la usa el plan); sirve a quien instala desde el catálogo, pero no es el comando de esta máquina
Resumen: sin líneas "no cumple". Una línea "no verificable" (la prueba manual de Denis). No cambié nada en el repo; los recorridos con HOME temporal se borraron.

## 2026-12-16 · entrega · previo d7c5080768eb6dfedf3c5d3220df31bb9286ac87 · nuevo 5ad32c76832f732df447fd400ef3f02f93403616

Después del merge: orca plugin update local.supervisar-orca → exit 0; orca plugin restart local.supervisar-orca → exit 0; systemctl --user try-restart supervisar-telegram (estaba inactive) → inactive
Comprobación: contentHash del catálogo en orca plugin list → 1 coincidencia(s); canal → "Canal vigente: panel (por defecto) · entrega: sí (sin archivo de canal; el panel siempre entrega)"; test_catalogo.py → 2 passed, 3 subtests passed in 8.88s; Telegram queda inactive, como antes
Pendiente aceptado (msg_778c261f1c4a, a): la prueba manual de Denis (elegir bot y después telegram por el chat y por /canal, con una pregunta abierta).
