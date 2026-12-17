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
