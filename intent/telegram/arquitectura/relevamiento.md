# Relevamiento para la revisión cruzada: preguntas por Telegram

Material común para los dos arquitectos (house rules 8.4). Es de solo lectura: no edites el repo
fuera del archivo de respuesta que te indica tu consulta.

## Fuentes aprobadas por Denis
- `intent/telegram/intent.md` (aceptado, `e45e271`): el intent de esta feature.
- `intent/intent.md`: intent raíz del monorepo `project-supervisor`.
- `supervisar/skills/supervisar/SKILL.md`: protocolo supervisor ↔ orquestador (asuntos `alta:`,
  `pregunta:`, `decisión:`, `cierre:`; respuestas con `orca orchestration reply`).
- `intent/archivo/bot-supervisor/`: antecedente, el bot de Orca que Denis deja como está.

## Hechos verificados (2026-12-15)

### Orca
- El CLI `orca` habla con el runtime de Orca. `orca status --json` muestra `app.running` y
  `runtime.reachable`. `orca serve` levanta un runtime sin ventana.
- Con el entorno limpio (`env -i HOME=… PATH=/usr/bin:~/.config/orca/linux-orca-cli-shim`, como
  un servicio de systemd), `orca orchestration inbox --run <id> --json` y `orca repo list --json`
  funcionan mientras el runtime corre. No hace falta estar en una terminal de Orca.
- Los orquestadores y el supervisor corren en terminales de Orca: sin el runtime de Orca no hay
  preguntas nuevas ni quien aplique una respuesta.
- `orca repo list --json` da los repos registrados; un proyecto tiene supervisor si existe
  `<git-common-dir>/supervisar/run`.

### `estado` (`supervisar/skills/supervisar/scripts/estado`)
- `estado --json` (corrido dentro del repo) devuelve `project`, `as_of`, `orchestrators`,
  `sessions`, `caidos`, `questions`, `conflicts`, `closed_questions`, entre otros.
- Parsea el cuerpo de la `pregunta:` como campos `clave: valor` separados por ` · `
  (`question_fields`, líneas ~204-240). Hoy usa `opciones` y `contexto`; una clave nueva
  (p. ej. `resumen:`) no rompe el parseo actual.
- Marca como recomendada la opción con `(recomendada)` o `[recomendada]` y la muestra con ★.
- `answer_label` valida una respuesta contra las opciones con las mismas reglas del paso 4 de
  `supervisar` (rótulo solo, `a)`, `a) …`, separadores, texto exacto).
- `closed_questions` lista las preguntas ya cerradas con su motivo (`answered`, …) y respuestas.

### Plugin `supervisar-orca` (panel, vigía y bot de Orca)
- Corre dentro de Orca como `trusted-worker` (`supervisar-orca/orca-plugin.json`); su manifiesto
  no declara acceso a red. Vive mientras la app de Orca está abierta.
- Descubrimiento (`fuentes.ts:24-97`): por cada raíz de proyecto corre
  `git rev-parse --path-format=absolute --git-common-dir`, exige `<common>/supervisar/run` y corre
  `estado --json` con cwd en la raíz (timeout 18 s), desde una terminal temporal del plugin.
- Campos de una pregunta (`fuentes.ts:402-422`, `estado:354-360`): `msg_id`, `run`, `intent`,
  `orchestrator`, `created_at`, `question`, `options`, `options_text`, `recommended`, `context`,
  `terminal`, `number`; los conflictos suman `answers[{text, origin}]`. No hay campo de resumen.
- Envío de una respuesta (`worker.ts:264` → `fuentes.ts:880-899`):
  `orca orchestration reply --id <msg_id> --body <texto>` (`--body=<texto>` si empieza con `-`).
  El bot de Orca manda el rótulo exacto de la opción o el texto libre (`bot.ts:100-131`).
- Doble respuesta (`worker.ts:274-294`): candado en memoria por `msg_id`, relee `estado` y
  comprueba que la pregunta siga abierta antes del `reply`; si ya cerró, el ítem del bot queda
  marcado con el motivo (`respondida`, `reemplazada`, `conflicto`, `caida`,
  `bot-worker.ts:351-400`). No hay transacción en el servidor: la carrera entre canales se cubre
  con la relectura.
- `estado` decide qué está cerrado (`estado:298-350`): respuesta `definitiva:`, run cerrado o
  reemplazado, pregunta reemplazada, pestaña ausente, resuelta en el panel.

### Telegram Bot API
- Long polling con `getUpdates` (sin puerto entrante ni IP pública; sirve en la PC).
- Botones inline con `callback_data` de 1 a 64 bytes; el toque llega como `callback_query` y se
  confirma con `answerCallbackQuery`.
- `editMessageText` / `editMessageReplyMarkup` cambian un mensaje enviado (p. ej. sacar los
  botones y marcar «respondida en el panel»).
- Una respuesta de texto a un mensaje del bot trae `reply_to_message`, que identifica a qué
  pregunta responde; `ForceReply` abre esa respuesta en el cliente.

## Trabajo en paralelo
- `feat/panel-claridad` (intent `intent/panel-claridad/`, sin mergear) toca
  `supervisar-orca/src/{bot-worker,fuentes,panel,protocol,worker}.ts` y sus tests: `botRelay`,
  la lectura de `estado` en `fuentes.ts` (`read_project`, `snapshot`, `ClosedReason`),
  `respond` y `controlBot` del panel y los tipos de `protocol.ts`. Su intent dice que el bot y
  `estado` no cambian.
- `intent/observabilidad-panel/` (borrador) piensa sumar la línea de tiempo al panel.

## Restricciones de la casa que pesan en el diseño
- House rules: validar datos externos en la entrada (3.1), un solo lugar de configuración y
  secretos fuera del código (5.1, 5.2), logs estructurados sin secretos (4.x), no agregar
  dependencias si la biblioteca estándar alcanza (1.3), reusar lo existente (1.1).
- `supervisar` es una skill en Markdown más scripts de Python 3 sin dependencias; el plugin es
  TypeScript sobre la API de plugins de Orca (`orca-plugin.json`, ejecución `trusted-worker`,
  capacidades sin red declarada).
