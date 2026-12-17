# Revisión cruzada (8.4) · canales · relevamiento común

Repo: `~/orca/workspaces/project-supervisor/canales`, rama `feat/canales`. Solo lectura: no
edites nada salvo tu archivo de respuesta.

## Fuentes que Denis escribió o aprobó
- `intent/canales/intent.md` (aceptado, `msg_bbab56c1f029`). Leelo entero.
- `intent/intent.md` (intent raíz, aceptado).
- `intent/telegram/intent.md` (feature vigente del bot de Telegram).

## La pregunta
Diseñá, a nivel de contrato y comportamiento (no código), cómo Denis elige un canal (panel, bot
o Telegram) hablándole al chat del supervisor y cómo cada canal lo obedece. Decidí como mínimo:
1. Dónde vive la elección (alcance: global o por proyecto; formato; ruta) y su validación.
2. Quién la escribe y cómo (qué comando corre el supervisor cuando Denis dice "usá el bot").
3. Cómo la leen el relé del bot (plugin) y el servicio de Telegram, y cuándo (cada ciclo, evento).
4. Qué pasa con el **Umbral del bot** y el interruptor **Fuera de la PC** existentes.
5. Al cambiar de canal: qué pasa con preguntas ya enviadas al canal anterior.
6. Qué muestra el panel sobre el canal vigente, y el caso "canal elegido caído" (p. ej. servicio
   de Telegram parado o bot sin chat).
7. Si el `PushNotification` del supervisor cuenta como canal.
Para cada una: opciones, tu elección y por qué, y qué se puede romper.

## Relevamiento del código (verificado)
- Relé del bot: `supervisar-orca/src/bot.ts:32-44`. `forwardAt` = ahora si `away` o umbral 0;
  si no, `created_at + umbral`. `dueForward` omite lo ya enviado y lo vinculado a un ítem.
- Umbral: ajuste del plugin `botThresholdMinutes` (`supervisar-orca/orca-plugin.json`, default 0,
  0-1440); se lee en `bot-worker.ts:88-96`. Away: clave `bot:away` del storage del plugin
  (`bot-worker.ts:124,173`), escrita solo desde el panel (`panel.tsx:341-344`, switch `:419`)
  vía `worker.ts:435-450`. Ningún CLI ni archivo externo la escribe hoy.
- Orca no tiene comando para cambiar ajustes o storage de un plugin instalado (`orca plugin
  --help`: solo install/update/enable/logs/dev…).
- El plugin es `trusted-worker` y ya corre Python por terminal para leer `estado --json`
  (`supervisar-orca/src/fuentes.ts:76`, `:629` bootstrap); puede leer archivos por esa vía.
- Panel: solo muestra (resumen del umbral `panel.tsx:406-409`, aviso de away `:703-706`) y la
  barra de estado con el total de preguntas; no empuja nada al celular.
- Telegram: `supervisar/skills/supervisar/scripts/telegram`. Por cada repo de `orca repo list
  --json` (`:350`) lee `<git-common-dir>/supervisar/run` y corre `estado --json` (`:294-305`).
  Publica cada pregunta abierta sin filtro, umbral ni on/off (`_proyectar` `:447-540`). Config:
  `~/.config/supervisar/telegram.toml` con `token` y `chat_id` (secreto; Claude tiene denegado
  leerlo). Estado propio: `~/.local/state/supervisar/telegram/mensajes.json`. Corre como
  `systemctl --user` `supervisar-telegram.service` (unidad en los dotfiles, no en el repo).
- Supervisor: `supervisar/skills/supervisar/SKILL.md:43-46` manda `PushNotification` de una
  línea por cada `pregunta:` y `cierre:`.
- Estado compartido hoy: solo `<git-common-dir>/supervisar/run` (lo leen `estado`, Telegram y
  `fuentes.ts:62-65`). No hay nada compartido entre plugin y Telegram sobre envío.
- Tests: `supervisar-orca/test/bot.test.ts:24-45` (dueForward, away, umbral);
  `supervisar/tests/test_telegram.py`.
- Paralelo: `panel-proyectos` (plegar por proyecto en el panel) y métricas de
  `project-supervisor` están en curso en otras ramas; no los cambies.

## Respuestas de Denis ya tomadas
- El panel sigue mostrando todas las preguntas aunque el canal elegido sea otro (`msg_7f2eba4db2b2`, a).
- Sin elección, rige el panel (`msg_20bc929684f7`, a).
- "quiero usar este canal y punto": nada de umbrales.

