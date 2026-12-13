# Intención: descartar conflictos desde el panel
Autor: Denis · Estado: aceptado · Fecha: 2026-12-13

## Problema
En el panel "Preguntas pendientes" de Supervisar, una pregunta en conflicto (el supervisor y la
pestaña del orquestador respondieron distinto) no se puede sacar. Denis: "la pregunta que entra
en conflicto no puedo hacer nada. Puedo ir a la pestaña solamente y resolver el conflicto desde
ahí, pero no puedo descartarlo, no puedo hacer nada. Porque encima creo que en esa pestaña ya lo
respondía esa pregunta." El conflicto sigue en la lista y en "Te necesitan N" aunque ya esté
resuelto, hasta que el orquestador lo reemplaza o cierra su trabajo.

Caso que lo mostró (2026-12-13, `msg_8af722a9c189`): las dos respuestas decían lo mismo (aprobar
la reinstalación), con textos distintos.

Además, Denis: "las preguntas que voy respondiendo en distintos chats deberían desaparecer del
plugin de Orca." Hoy una pregunta sale del panel solo si se responde desde el panel o el
supervisor, o si el orquestador manda `decisión:`; si la responde en otro chat y esa `decisión:`
no llega, la pregunta sigue en el panel.

## Resultado esperado
- Desde el detalle de un conflicto, Denis lo descarta cuando ya está resuelto y deja de verlo en
  la lista y en el contador.
- Una pregunta que Denis ya respondió en otro chat desaparece del panel.

## Usuarios y sistemas afectados
Denis, en el panel del plugin `supervisar-orca` (PC y celular); el worker del plugin y `estado`
de `supervisar`, que deciden qué es conflicto.

## Restricciones
- Descartar no le manda nada al orquestador.
- `orq-bot-supervisor` toca `supervisar-orca` en paralelo: coordinar líneas por Orca.

## Fuera de alcance
- Cambiar cómo se responde una pregunta normal (un toque en una opción, campo para otra
  respuesta).
- Elegir desde el panel cuál de las dos respuestas vale y mandársela al orquestador.

## Preguntas abiertas
- ¿Alcanza con un "Ya resuelta" en el conflicto, como en las preguntas normales, o además dos
  respuestas que dicen lo mismo con otro texto no deberían contar como conflicto?
- ¿Pide confirmación, como "Ya resuelta" hoy?
- ¿Cómo se sabe que una pregunta se respondió en otro chat (la `decisión:` del orquestador, leer
  su pestaña, otra señal) y en qué chats responde Denis (pestaña del orquestador, Remote Control,
  bot)?

## Cambios
- 2026-12-13: Denis aprobó el intent tal cual en el diálogo del supervisor ("Approve and launch"),
  tras decir: "In the conflict questions I already responded. but the conflict questions in the
  panel didn't disappear." y "this is a bug. You should resolve it in the case in the future appear
  any conflict questions". Las preguntas abiertas las decide Fable como arquitecto en el spec.
