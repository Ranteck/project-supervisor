# Spec: un canal elegido para las preguntas (desde intent.md 2026-12-16)
Estado: aceptado

Diseño: Fable; revisión cruzada en `revision-cruzada/registro.md`.

## Requisitos
- REQ-1 MUST: Denis elige `panel`, `bot` (Orca) o `telegram` nombrándolo en el chat de un
  supervisor; vale para todos los proyectos y perfiles, sobrevive a reinicios y el supervisor
  confirma anterior y nuevo. Origen: Resultado esperado, "se lo digo al chat y listo".
- REQ-2 MUST: el supervisor cambia el canal solo si Denis nombra uno; si no ("estoy afuera"),
  pregunta. Origen: ídem.
- REQ-3 MUST: una pregunta nueva avisa solo por el canal elegido: con `panel`, ni el bot ni
  Telegram mandan nada; con `bot` o `telegram`, solo ese, sin esperar. Origen: Problema, "quiero
  usar este canal y punto".
- REQ-4 MUST: sin elección guardada rige `panel`. Origen: Resultado esperado.
- REQ-5 MUST: el panel muestra y deja responder todas las abiertas y dice qué canal rige.
  Origen: Resultado esperado.
- REQ-6 MUST: al cambiar, en un minuto el nuevo recibe una vez las abiertas que no tenía; el
  anterior no publica nada iniciado después (ni reintentos) y lo que ya tenía se responde ahí.
  Origen: Resultado esperado, "hasta que elija otro".
- REQ-7 MUST: no quedan el umbral del bot, «Fuera de la PC» ni «Volví»; al actualizar no se
  reenvía lo ya enviado. Origen: Problema (`msg_39aab45872af`).
- REQ-8 MUST: con `bot` o `telegram`, el supervisor no abre diálogos ni manda push por preguntas
  de orquestadores; con `panel`, abre el diálogo como hoy. El push de `cierre:` sigue. Origen:
  Problema (`msg_37c98759a98e`).
- REQ-9 MUST: desde el chat de Denis en Telegram, `/canal` dice el vigente y `/canal <nombre>`
  lo cambia, aunque Telegram no sea el elegido; otro chat no puede. Origen: Resultado esperado
  (`msg_e471d79267a7`).
- REQ-10 SHOULD: si la elección es inválida o el canal no entrega (servicio de Telegram parado,
  bot sin Inicio), el panel y el supervisor lo advierten; nunca cambia solo. Origen: Fuera de
  alcance, "Elegir el canal en forma automática".
- REQ-11 SHOULD: los README dicen el uso recomendado de cada canal, cómo elegirlo y que skill,
  plugin y servicio se actualizan juntos. Origen: Resultado esperado, "por recomendaciones".
- REQ-12 MUST: un aviso de envío sin confirmar de una pregunta ya cerrada (respondida, resuelta o
  reemplazada) desaparece solo del panel, sin «Reintentar». Origen: Cambios 2026-12-16.
- REQ-13 MUST: al tocar una opción, el panel pasa enseguida a la siguiente y avisa solo si el
  envío falla; la respuesta no espera lecturas del bot de otras preguntas. Origen: Cambios
  2026-12-16 (`msg_9644a61d6694`).
- REQ-14 MUST: con un canal distinto de `bot`, el relé solo relee los ítems del bot de preguntas
  abiertas (REQ-6), y ninguno con el bot pausado. Origen: Cambios 2026-12-16 (`msg_9644a61d6694`).

## Capacidades y escenarios
### Elegir (REQ-1, 2, 4, 9)
- GIVEN sin elección · WHEN llega una pregunta · THEN solo la muestra el panel.
- GIVEN dos proyectos · WHEN Denis dice "usá Telegram" en uno · THEN los dos avisan solo por
  Telegram, también tras reiniciar.
- WHEN Denis dice "estoy afuera" · THEN el supervisor pregunta qué canal, sin cambiarlo.
- WHEN otro chat manda `/canal bot` al bot de Telegram · THEN se rechaza y nada cambia.

### Avisar solo por el elegido (REQ-3, 5, 8)
- GIVEN `bot` · WHEN un orquestador pregunta · THEN llega al bot al instante, el panel la
  muestra, Telegram calla y el supervisor no abre diálogo ni push.
- GIVEN `panel` · WHEN un orquestador pregunta · THEN el supervisor abre el diálogo.

### Cambiar (REQ-6, 7)
- GIVEN `bot` con una abierta enviada · WHEN Denis elige `telegram` · THEN en un minuto llega a
  Telegram y el ítem del bot sigue respondible; vale la primera respuesta válida.
- WHEN vuelve a `bot` · THEN esa pregunta no se reenvía y una resuelta no reaparece.

### Responder rápido (REQ-13, 14)
- GIVEN `panel`, bot pausado y avisos viejos del bot · WHEN Denis toca una opción · THEN el
  panel pasa enseguida a la siguiente y el relé no lee ítems del bot.
- WHEN el envío falla · THEN el panel lo avisa en esa pregunta.

### Advertir (REQ-10)
- GIVEN Telegram parado · WHEN Denis lo elige · THEN la confirmación y el panel avisan que no
  entrega, y nada se manda por otro canal.

## Concerns
- `intent/telegram` quedó enmendado: REQ-1 y REQ-10 rigen con Telegram elegido
  (`msg_0b6ad6758e46`). Este spec reemplaza el umbral de `bot-supervisor` y «Fuera de la PC» de `panel-claridad` (archivadas).
- Con `panel`, el diálogo puede sonar en el celular (aceptado en `msg_37c98759a98e`).
- Sin alarma fuera del canal elegido: Denis descartó la propuesta de Fable (`msg_f731a28b6aa9`, b).
- Revisión cruzada sin fase 2 (Codex sin cuota), aceptado por Denis (`msg_da62a2e197f6`).
