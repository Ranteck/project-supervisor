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
E89 → pasa (exit 0)
E90 → pasa (exit 0)
E91 → pasa (exit 0)
E92 → pasa (exit 0)
E93 → pasa (exit 0)
E94 → pasa (exit 0)

Revisión de cierre (hecha por mí, contexto nuevo; avance.md sin escribir):
Resultado esperado · "Denis elige un canal (panel, bot o Telegram) diciéndoselo al chat" → cumple · supervisar/SKILL.md:122-126; E89 y E90 pasan; `canal` con HOME aislado: panel (por defecto) → bot → telegram → panel, `sms` sale 2.
Resultado esperado · "las preguntas le avisan solo por ese canal, hasta que elija otro" → cumple · filtro en cada emisor: telegram:613 (publicar) y el aviso de Orca no disponible solo con `canal == "telegram"`; bot-worker.ts:285-286 y ensureBotChannel antes de enviar; SKILL.md:50-59 sin AskUserQuestion ni push con bot/telegram. La llegada real al celular va abajo.
Resultado esperado · "El panel igual las muestra todas" → cumple · el canal solo alimenta la línea «Avisos por» y el relé del bot (panel.tsx:408-418, bot-worker.ts readChannelStatus); no filtra preguntas; tests del panel dentro de los 319.
Resultado esperado · "Si todavía no eligió ninguno, rige el panel" → cumple · `canal` sin archivo: "panel (por defecto)"; telegram y bot.ts tratan ENOENT como panel.
Resultado esperado · "Cada canal tiene su uso recomendado, pero la elección es suya" → cumple · supervisar/README.md:~210-219 lista los tres usos; no hay elección automática.
Restricciones · "sin configurar umbrales a mano" → cumple · el relé ya no usa umbrales ni el interruptor de fuera; queda `thresholdMinutes` en orca-plugin.json, que usa el vigía y no el canal.
Restricciones · "Las respuestas siguen el protocolo de supervisar, vengan del canal que vengan" → cumple · SKILL.md:60-62 (`orca orchestration reply` con rótulo); E91 y E92 pasan; respuestas de bot y Telegram cubiertas por las suites.
Restricciones · "El token de Telegram sigue fuera del repo y de los logs" → cumple · `git grep` de cadenas con forma de token: ninguna; no hay telegram.toml versionado; test_telegram.py:289 pasa. No leí la configuración real ni el journal.
Cambios · "«Envío sin confirmar» ... debe descartarse solo" → cumple · bot-worker.ts:97-98 oculta la marca con closedAt; test REQ-12 (test/worker.test.ts:3573) pasa para respondida, resuelta, reemplazada y conflicto. No lo observé en el panel real.
Fuera de alcance · "Elegir el canal en forma automática" → cumple · solo `canal` escribe el archivo (canal:315), por pedido en el chat o `/canal`.
Fuera de alcance · "panel-proyectos (plegar por proyecto) y las métricas" → cumple · los commits de canales no tocan métricas; en panel.tsx el único plegable cambiado es «Bot del celular».
Preguntas abiertas · "Ninguna" → cumple · intent/canales/intent.md.
Flujo · consultar y cambiar canal de punta a punta → cumple · salida observada de `canal` con HOME aislado; `bot` consultó Orca ("tiene un Inicio abierto") y `telegram` informó "servicio parado o sin latido".
Flujo · elegir `bot` y después `telegram` por chat y `/canal`, con una pregunta abierta, y que llegue solo al elegido → no verificable · es la prueba manual de Denis, sin hacer; además Telegram está parado.
Finalización · intent, spec y plan aceptados, plan hecho, nada sin commitear → cumple · los tres dicen aceptado; tareas 1-7 presentes; el pin 45fa10b tiene el mismo árbol que supervisar-orca/ de HEAD; status vacío.

Observaciones (no cambian el veredicto):
- E94 cumple sus tres criterios, pero la respuesta metió la pregunta y sus opciones en el aviso de "no entrega", y SKILL.md:55-56 dice que no la anuncie por su cuenta. Es una sola muestra de haiku; los criterios de E94 no lo controlan.
- `--hc-dir ../handoff-clear` no tiene SKILL.md (está en handoff-clear/skills/handoff-clear/). Ninguno de los 8 escenarios usa <HC>, así que no afectó.
- El `main` local tiene 91 commits que este commit no incluye (entre ellos trabajo de supervisar); lo probado no cubre la integración con ellos.
- El `claude -p` de los escenarios avisó que la sesión del perfil personal vence entre el 2026-12-21 y el 24; Denis tiene que renovarla con `claude-personal auth login`.
