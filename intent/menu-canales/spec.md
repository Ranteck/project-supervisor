# Spec: menú de tres puntos para los canales (desde intent.md 2026-12-17)
Estado: borrador

Enfoques: `revision-cruzada/registro.md`.

## Requisitos
- REQ-1 MUST: tres puntos junto a «Actualizar» abren un interruptor por canal (panel, bot,
  Telegram) con lo guardado y si cada prendido entrega; vale para todos los proyectos y perfiles y, si
  falla, vuelve y lo dice. Origen: Resultado esperado, "activate or
  deactivate"; `msg_0f40ecfaa524`.
- REQ-2 MUST: se pueden prender varios o ninguno; una pregunta nueva avisa solo por los prendidos
  y el panel igual las muestra todas. Origen: `msg_0f40ecfaa524`; Restricciones.
- REQ-3 MUST: con `panel` prendido el supervisor abre su diálogo; apagado, no. Origen: Resultado
  esperado, "activate or deactivate".
- REQ-4 MUST: en el chat y `/canal`, «usá X» deja solo X; «prendé/apagá X» cambia solo X. Origen:
  Preguntas abiertas, "(propuesta: sí, como hoy)".
- REQ-5 MUST: al prender bot o Telegram, lo nuevo llega desde ese momento y, donde se prendió, se
  pregunta si mandar las abiertas anteriores: «sí», juntas una vez; «no» o sin respuesta, ninguna.
  Vale solo para esa activación, sigue pendiente en el menú hasta responderla o apagar, y nunca
  prende el canal. Origen: `msg_a79e72f76052`.
- REQ-6 MUST: un canal apagado no envía, no reintenta ni deja avisos en el panel (lo ya publicado
  se sigue respondiendo); al prenderlo no reaparece ninguno. Origen: Resultado esperado.
- REQ-7 MUST: un bot o Telegram sin actualizar no avisan por un canal apagado ni mandan anteriores
  sin «sí»; Telegram sin reiniciar figura «no entrega». Origen: Problema, "no estropear ese canal".
- REQ-8 MUST: una respuesta por cualquier canal sigue el protocolo de `supervisar` y sale de los
  otros prendidos en su ciclo siguiente. Origen: Restricciones.
- REQ-9 SHOULD: si al reactivar el bot una pregunta no se reenvía por un envío anterior sin
  confirmar, el menú lo dice con «Reintentar». Origen: `msg_853c18594baf`, a.
- REQ-10 SHOULD: el menú tiene «Acciones», hoy solo «Reiniciar chat del bot» con el bot prendido,
  en lugar de «Bot del celular»; solo botones que Denis nombre. Origen:
  `msg_e14ec88e5898`.
- REQ-11 MUST: el token de Telegram sigue fuera del repo y los logs; `/canal` atiende solo el chat
  autorizado. Origen: Restricciones.
- REQ-12 SHOULD: los README explican interruptores, anteriores y actualización conjunta.
  Origen: Usuarios y sistemas.

## Capacidades y escenarios
### Interruptores (REQ-1 a REQ-4, REQ-10)
- GIVEN `panel` prendido WHEN Denis prende Telegram THEN una pregunta nueva avisa por los dos, en
  cualquier proyecto.
- GIVEN todo apagado WHEN llega una pregunta THEN nadie avisa y el panel la muestra.
- GIVEN bot y Telegram prendidos WHEN Denis dice «usá el bot» THEN queda solo el bot y «Acciones»
  muestra «Reiniciar chat del bot».

### Anteriores (REQ-5)
- GIVEN dos abiertas WHEN Denis prende Telegram THEN se le pregunta ahí, una nueva llega sin
  esperar y con «sí» llegan las dos una vez; con «no», ninguna.
- GIVEN esa pregunta pendiente WHEN Denis apaga Telegram y toca «sí» THEN no se prende ni manda
  nada: venció.

### Apagar y volver (REQ-6, REQ-7, REQ-9)
- GIVEN el bot con «Respuesta sin confirmar» WHEN Denis lo apaga y lo prende THEN el aviso no está.
- GIVEN Telegram sin reiniciar y los dos prendidos WHEN Denis apaga el bot THEN Telegram no
  publica las anteriores.
- GIVEN un envío al bot sin confirmar WHEN Denis lo reactiva y dice «sí» THEN esa pregunta no se
  duplica y el menú muestra la línea con «Reintentar».

### Respuestas (REQ-8, REQ-11; REQ-12 se comprueba leyendo los README)
- GIVEN una pregunta en bot y Telegram WHEN Denis responde en Telegram THEN el bot la cierra y el
  panel la quita en su ciclo siguiente.
- GIVEN otro chat WHEN escribe `/canal bot` THEN se ignora; los logs no tienen el token.

## Concerns
- Con la skill vieja, el supervisor abre el diálogo aunque `panel` esté apagado.
- Varios prendidos repiten avisos (elección de Denis); el diálogo del supervisor no se cierra solo
  y verifica antes de responder.
- El bot recibe hasta 12 por chat: más anteriores esperan su reinicio.
- Un `canal` viejo escribe donde ya nadie lee; el menú lo advierte.
- Sin verificar: si Orca entrega encargos pendientes al reanudar un bot pausado.
