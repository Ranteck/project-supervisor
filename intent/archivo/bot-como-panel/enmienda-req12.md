# Enmienda: el comentario en un ítem ya contestado llega
Estado: aceptado · 2026-12-27 · pedido del supervisor (`msg_acd2411548b2`), aprobado por Denis (`msg_aa807a32de9b`, a;
respuesta `msg_44a3a154d431`, canal `bot`). Ya está en `spec.md` y `plan.md`.

Denis usa los comentarios después de elegir una opción: 6 en los ítems 79 a 112, uno con captura (medido por el
supervisor). El REQ-12 aprobado solo le avisa que no llegó.

## REQ-12, texto nuevo
MUST: un comentario del dueño en un ítem cerrado o ya contestado le llega a quien preguntó, con la ruta de cada
captura, marcado como comentario. No cuenta como respuesta ni autoriza nada. Si la pestaña de quien preguntó ya no
está, o no se sabe si llegó, el ítem lo dice. Origen: Resultado 5.
- GIVEN un ítem contestado y la pestaña abierta, WHEN Denis comenta con una captura, THEN el orquestador recibe el
  texto y la ruta, una sola vez, y la respuesta anterior sigue valiendo.
- GIVEN un freno rechazado, WHEN Denis comenta «a) Autorizar», THEN el comentario llega y el freno sigue rechazado.
- GIVEN la pestaña cerrada, WHEN Denis comenta, THEN el ítem dice que no llegó.

## Evidencia
- **Se puede leer** (probado): el comentario queda como evento `commented` del dueño, sin `answers`. El de la captura
  trae `images: [{name, path, bytes}]` y el archivo existe. Hay capturas guardadas de hace 20 días.
- **No cuenta como respuesta** (probado con `estado`, datos sintéticos): un mensaje suelto `comentario: <msg_id>` deja la
  pregunta abierta si no tenía respuesta, y no cambia la que tenía. Mandado como `Re:`, abre un conflicto: por eso va
  con `send` y no con `reply`.
- **Se sabe si hay a quién mandarlo** (probado, igual): `estado` da `terminal` para una pregunta cerrada, la pestaña
  actual del orquestador, o vacío si ya no está. Al terminar un intent, el orquestador cierra su pestaña.
- **Despierta al orquestador:** los mensajes del supervisor a este run llegan por ese mismo camino.
- **Costo:** una lectura de la lista por minuto, 0,2 s, sin tokens (`lastEventId` dice qué ítem cambió). Cada
  comentario gasta un turno del orquestador; el del bot ya se gasta hoy. Suma una tarea al plan.

## Tarea 6 del plan (después de la 3, antes de la 5)
**Archivos:** `src/fuentes.ts`, `src/bot-worker.ts`, `src/bot.ts` y sus tests.

- La marca se conserva 7 días desde que el ítem se cierra, con el último evento visto. Se vigila aunque cambie el canal.
- Mensaje: asunto `comentario: <msg_id>`; cuerpo con el aviso «Comentario en el ítem <n>, ya contestado. No es una
  respuesta ni autoriza nada.», el texto entero y un renglón `Captura: <ruta>` por imagen. Va por archivo, a la
  `terminal` que da `estado`. El texto no va a los logs.
- El evento se guarda antes de mandar, así un reinicio no lo repite. Si no se sabe si llegó, se avisa y no se reenvía.
- `closedNotice` pasa a ser: `Se lo paso a <quien> como comentario. Si no se puede, te aviso acá. Pasados 7 días del
  cierre ya no llega.` El bot lo comenta como estaba previsto, sin reenviar nada por su cuenta.
- Aviso de falla: `Tu comentario no le llegó a <quien>: su pestaña ya no está.`, sin reabrir el ítem.
- Tests: los tres escenarios; dos comentarios seguidos llegan en orden, uno cada uno; un comentario de más de 500
  caracteres llega entero; reinicio a mitad del envío; un comentario del bot no se reenvía; una respuesta en un ítem
  reabierto (tarea 3) no se manda también como comentario.

## Límites
- Un ítem cerrado antes de instalar esto no se vigila.
- Con la pestaña dormida el comentario no se guarda para después: el ítem dice que no llegó.
- Si quien preguntó archivó el intent pero dejó la pestaña abierta, le llega igual.
