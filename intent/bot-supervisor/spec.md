# Spec: bot Supervisor de Orca para responder desde el celular (desde intent.md 2026-12-13)
Estado: borrador

Preguntas abiertas resueltas por Denis el 2026-12-13: msg_971268fff914 ("away mode but right
now, both so we can try it") y msg_b534bd5ff225 (reenvía el worker de `supervisar-orca`, sin IA;
el modo fuera es un botón del panel).

## Requisitos
- REQ-1 MUST: con el modo fuera prendido, cada `pregunta:` nueva de un orquestador de cualquier
  proyecto se reenvía al bot `Supervisor` en un chat nuevo y aparece en la app como ítem
  «Needs you» con su pregunta y opciones. Origen: Resultado esperado; msg_971268fff914.
- REQ-2 MUST: con el modo fuera apagado, una `pregunta:` que sigue sin responder al vencer el
  umbral del bot también se reenvía. Ese umbral es propio, no el de 15 min del vigía: por
  defecto 0 (al instante), y Denis lo cambia sin tocar código, en los settings de Orca del
  plugin, donde ya vive el umbral del vigía. Origen: Preguntas abiertas; msg_971268fff914;
  Cambios 2026-12-13.
- REQ-3 MUST: cuando Denis elige en la app, la respuesta vuelve textual al mensaje original y el
  orquestador la aplica igual que una respuesta del supervisor. Origen: Resultado esperado.
- REQ-4 MUST: cada pregunta se reenvía como mucho una vez, también tras reiniciar Orca o el
  plugin. Origen: Restricciones, "cuesta tokens cada vez que el bot despierta".
- REQ-5 MUST: antes de responder, el bot verifica que la pregunta siga abierta; si ya tiene
  respuesta, no responde y cierra el ítem diciendo dónde se respondió. Origen: Restricciones.
- REQ-6 MUST: el modo fuera se prende y apaga con un botón del panel, que muestra su estado;
  arranca apagado y sobrevive a reiniciar Orca. Origen: Preguntas abiertas; msg_b534bd5ff225.
- REQ-7 MUST: el bot solo publica y reenvía: no responde sin la elección de Denis ni lanza nada.
  Sus instrucciones viajan en cada mensaje, porque su perfil no carga las reglas de
  `claude-personal`. Origen: Fuera de alcance; Restricciones.
- REQ-8 MUST: el panel, el vigía y los despertares del supervisor siguen como hoy; responder en
  la pestaña, el panel o al supervisor sigue valiendo. Origen: Fuera de alcance.
- REQ-9 MUST: el reenvío no usa IA fuera del bot; si falla, queda registrado, el panel lo
  muestra y la pregunta sigue pendiente ahí. Origen: msg_b534bd5ff225.
- REQ-10 SHOULD: cada reenvío registra su disparador (`fuera` o `umbral`), y cada respuesta,
  dónde llegó primero, para elegir tras la prueba. Origen: msg_971268fff914.

## Capacidades y escenarios
### Reenvío con el modo fuera (REQ-1, REQ-4, REQ-6)
- GIVEN el modo fuera prendido WHEN un orquestador manda `pregunta: ¿A o B?` con `opciones: a, b`
  THEN aparece un ítem «Needs you» con esa pregunta y las opciones a y b, una sola vez.
### Reenvío por umbral (REQ-2)
- GIVEN el modo fuera apagado y el umbral del bot en 5 min WHEN una pregunta sigue sin respuesta
  a los 5 min THEN se reenvía con disparador `umbral`; con 0 (por defecto), al llegar.
### Respuesta desde la app (REQ-3, REQ-5)
- GIVEN un ítem abierto WHEN Denis elige b THEN el orquestador recibe `b` como respuesta al
  mensaje original y la aplica.
- GIVEN un ítem abierto cuya pregunta Denis ya respondió en la PC WHEN elige en la app THEN el bot
  no responde y cierra el ítem diciendo que ya estaba respondida.
### Falla (REQ-9)
- GIVEN el bot no existe o el envío falla WHEN toca reenviar THEN el panel lo muestra, queda en el
  registro y la pregunta sigue pendiente en el panel.

## Decisiones del orquestador (sin revisar por Denis)
- El bot responde con `reply --id <msg_id del orquestador>`; el plan arranca probando que un bot
  pueda responder un mensaje que no le llegó, y si no puede, vuelve a Denis.
- Prender el modo fuera reenvía también las preguntas ya abiertas.
- `dryRun` frena solo los despertares del vigía, no el reenvío.
- "Al instante" es la próxima lectura del worker (menos de un minuto).
- El `SOUL.md` del bot no se toca salvo que la prueba muestre que hace falta.

## Criterio para elegir tras la prueba
Por ahora el umbral queda en 0 y el modo fuera no cambia nada; para comparar, Denis sube el
umbral en los settings (msg_6fedbd05314c). Después de una semana así, con el registro de REQ-10: si el umbral reenvió preguntas que Denis
igual respondió en la PC, sobra; si alguna esperó sin el modo fuera mientras no estaba, el
umbral se queda. Decide Denis.

## Concerns
- Un ítem respondido en otro lado queda en la app hasta que Denis lo toca: cerrarlo antes cuesta
  otro despertar del bot, porque solo el bot escribe sus ítems ("Only a bot writes items").
- Costo: un despertar por pregunta reenviada y otro por respuesta. El modelo del bot queda como
  está; el registro de REQ-10 permite estimar el gasto.
- Hoy el vigía arranca con `dryRun` en verdadero: decidir si el reenvío por umbral respeta esa
  opción o va aparte.
