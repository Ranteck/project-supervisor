# Spec: un canal elegido para las preguntas (desde intent.md 2026-12-16)
Estado: borrador

Diseño: Fable (`revision-cruzada/diseno-fable.md`); registro de la revisión cruzada en
`revision-cruzada/registro.md`.

## Requisitos
- REQ-1 MUST: Denis elige `panel`, `bot` (el de Orca) o `telegram` nombrándolo en el chat de un
  supervisor; vale para todos los proyectos y perfiles, sobrevive a reinicios y el supervisor
  confirma el anterior y el nuevo. Origen: Resultado esperado, "eso simplemente se lo digo al chat".
- REQ-2 MUST: el supervisor cambia el canal solo si Denis nombra uno; ante algo ambiguo ("estoy
  afuera") pregunta. Origen: ídem, "quiero que uses el bot, o estoy usando el bot".
- REQ-3 MUST: una pregunta nueva avisa solo por el canal elegido: con `panel`, ni el bot ni
  Telegram mandan nada; con `bot` o `telegram`, solo ese, sin esperar. Origen: Problema, "para que
  no se esté mandando todo en todos lados"; "quiero usar este canal y punto".
- REQ-4 MUST: sin elección guardada rige `panel`. Origen: Resultado esperado (`msg_20bc929684f7`).
- REQ-5 MUST: el panel muestra y deja responder todas las preguntas abiertas con cualquier canal,
  y dice cuál rige. Origen: Resultado esperado (`msg_7f2eba4db2b2`).
- REQ-6 MUST: al cambiar de canal, en un minuto le llegan al nuevo, una vez, las abiertas que no
  tenía; el anterior no publica nada que empiece después del cambio (tampoco reintentos ni
  reposiciones), y lo que ya tenía se responde y se cierra ahí. Origen: "hasta que elija otro".
- REQ-7 MUST: no quedan el umbral del bot, «Fuera de la PC» ni «Volví»; al actualizar no se
  reenvía lo ya enviado. Origen: Problema, "Un umbral no lo resuelve" (`msg_39aab45872af`).
- REQ-8 MUST: con `bot` o `telegram`, el supervisor no abre diálogos ni manda push por preguntas
  de orquestadores; con `panel`, abre el diálogo como hoy. El push de `cierre:` sigue. Origen:
  Problema, "todo en todos lados" (`msg_37c98759a98e`).
- REQ-9 MUST: desde el chat de Denis en Telegram, `/canal` dice el vigente y `/canal <nombre>`
  lo cambia, aunque Telegram no sea el elegido; otro chat no puede. Origen: "se lo digo al chat"
  (`msg_e471d79267a7`) y restricción de `intent/telegram`.
- REQ-10 SHOULD: si la elección guardada es inválida o el canal elegido no entrega (servicio de
  Telegram parado, bot sin Inicio), el panel y el supervisor lo advierten; nunca se cambia de canal
  solo. Origen: Fuera de alcance, "Elegir el canal en forma automática".
- REQ-11 SHOULD: si llega una pregunta y el canal elegido no entrega, el supervisor manda un push
  de alarma (no la pregunta). Origen: diseño de Fable, para que REQ-3 no deje a Denis sin aviso.
- REQ-12 SHOULD: los README dicen el uso recomendado de cada canal y cómo elegirlo, y que skill,
  plugin y servicio se actualizan juntos (uno viejo sigue mandando todo). Origen: Resultado
  esperado, "por recomendaciones o porque gusto".

## Capacidades y escenarios
### Elegir (REQ-1, 2, 4, 9)
- GIVEN ninguna elección · WHEN llega una pregunta · THEN la muestra el panel y nada sale al bot
  ni a Telegram.
- GIVEN dos proyectos con supervisor · WHEN Denis dice "usá Telegram" en uno · THEN el otro también
  avisa solo por Telegram, y sigue así tras reiniciar la PC.
- WHEN Denis dice "estoy afuera" · THEN el supervisor pregunta qué canal, sin cambiarlo.
- WHEN otro chat manda `/canal bot` al bot de Telegram · THEN se rechaza y el canal no cambia.

### Avisar solo por el elegido (REQ-3, 5, 8)
- GIVEN `bot` · WHEN un orquestador pregunta · THEN llega al Inicio del bot al instante, el panel
  la muestra, Telegram calla y el supervisor no abre diálogo ni push.
- GIVEN `panel` · WHEN un orquestador pregunta · THEN el supervisor abre el diálogo.

### Cambiar (REQ-6, 7)
- GIVEN `bot` con una abierta ya enviada · WHEN Denis elige `telegram` · THEN en un minuto llega a
  Telegram, el ítem del bot sigue respondible y vale la primera respuesta válida.
- WHEN Denis vuelve a `bot` · THEN esa pregunta no se reenvía al bot y una ya resuelta no reaparece.

### Advertir (REQ-10, 11)
- GIVEN `telegram` con el servicio parado · WHEN Denis lo elige · THEN la confirmación avisa que no
  entrega; el panel lo muestra y, al llegar una pregunta, suena la alarma.

## Concerns
- `intent/telegram` promete que toda pregunta llega a Telegram: necesita enmienda
  (`msg_202b516a1c28`). Este spec reemplaza el umbral de `bot-supervisor` y «Fuera de la PC» de
  `panel-claridad` (archivadas).
- Con `panel`, el diálogo también puede sonar en el celular (`inputNeededNotifEnabled`); Denis lo
  aceptó al elegir `msg_37c98759a98e` a.
- REQ-11 es un aviso fuera del canal elegido: confirmalo o sacalo al aprobar.
- La revisión cruzada quedó sin fase 2 (Codex sin cuota); Denis aceptó seguir solo con Fable
  (`msg_da62a2e197f6`).
