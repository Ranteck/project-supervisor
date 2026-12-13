# Spec: bot Supervisor de Orca para responder desde el celular (desde intent.md 2026-12-13)
Estado: aceptado

Preguntas abiertas resueltas por Denis el 2026-12-13: msg_971268fff914 ("away mode but right
now, both so we can try it"), msg_b534bd5ff225 (reenvía el worker de `supervisar-orca`, sin IA;
el modo fuera es un botón del panel) y msg_6fedbd05314c (umbral en 0 por ahora). Diseño revisado
por Fable (arquitecto) y dos rondas de concilio (Codex y Antigravity) el 2026-12-13.

## Requisitos
- REQ-1 MUST: con el modo fuera prendido, cada pregunta abierta de un orquestador de cualquier
  proyecto (las que el resumen del supervisor lista como abiertas, sin caídos ni conflictos) se
  reenvía al bot `Supervisor` en un chat nuevo y aparece en la app como ítem «Needs you» con su
  pregunta y sus opciones, o para respuesta libre si no tiene. Origen: Resultado esperado.
- REQ-2 MUST: con el modo fuera apagado, una pregunta abierta se reenvía al vencer el umbral del
  bot, contado desde que se hizo la pregunta, aunque ningún agente cambie de estado. El umbral es
  propio, no el del vigía: 0 por defecto (la siguiente lectura del worker), configurable en los
  settings de Orca del plugin. Origen: Preguntas abiertas; Cambios 2026-12-13.
- REQ-3 MUST: el worker toma como elección de Denis solo una respuesta del dueño a la pregunta
  publicada en un ítem que él mismo envió (su chat registrado), nunca un comentario suelto ni
  del bot, y la manda textual como respuesta al mensaje original, por el camino del panel. Lo
  hace aunque el bot ya haya cerrado el ítem o no logre despertar; el bot cierra el ítem.
  Origen: Resultado esperado, "respondo ahí y la respuesta vuelve al run que preguntó".
- REQ-4 MUST: cada pregunta tiene un solo envío automático al bot, también tras reiniciar Orca o
  el plugin: si el corte fue antes de enviar, queda sin confirmar; un ítem existente con ese
  mensaje evita el envío, y si no se pueden leer todos los ítems, no se envía. Reintentar es una
  acción de Denis en el panel y primero busca el ítem. Origen: Restricciones, "cuesta tokens".
- REQ-5 MUST: cada elección se procesa una vez. Antes de responder, el worker verifica que la
  pregunta siga abierta; si se cerró por otra vía (respondida, reemplazada, caída o en
  conflicto), no responde, lo registra, lo muestra en el panel y le avisa al bot para que anote
  el motivo en el ítem. Si la pregunta se cierra por otra vía sin elección en la app, el worker
  también le avisa una vez al bot para que cierre el ítem (enmienda 2026-12-13, Denis al aprobar
  el plan, msg_7f51c4e65b1d). Origen: Restricciones.
- REQ-6 MUST: el modo fuera se prende y apaga con un botón del panel que muestra su estado;
  arranca apagado y sobrevive a reiniciar Orca. Origen: msg_b534bd5ff225.
- REQ-7 MUST: el bot solo publica y cierra ítems: nunca responde ni escribe a orquestadores o
  supervisores. Sus instrucciones viajan en cada mensaje. Le llegan solo el id del mensaje, el
  proyecto, la pregunta y sus opciones, tratados como datos: nunca el cuerpo crudo, rutas
  privadas ni secretos. Origen: Fuera de alcance, "que el bot decida, responda por mí".
- REQ-8 MUST: el panel, el vigía y los despertares del supervisor siguen como hoy; responder en
  la pestaña, el panel o al supervisor sigue valiendo. Origen: Fuera de alcance.
- REQ-9 MUST: el reenvío y la respuesta no usan IA fuera del bot. Si el envío falla o el ítem no
  aparece dentro de un plazo, el panel lo muestra como sin confirmar y no se reenvía solo. Si una
  elección no se puede mandar (falla, más de una línea o del largo que admite el panel), se
  conserva, el panel la muestra con el motivo y se avisa en el ítem, sin cortarla ni reintentar
  en bucle. Origen: msg_b534bd5ff225.
- REQ-10 SHOULD: cada reenvío registra su disparador (`fuera` o `umbral`), y cada respuesta,
  dónde llegó primero, para elegir tras la prueba. Origen: msg_971268fff914.
- REQ-11 MUST: la primera respuesta válida a una pregunta (una de sus opciones, o texto si no
  tiene) es la que vale, venga de donde venga: en `supervisar` el orquestador la aplica, y una
  respuesta ambigua previa no la bloquea ni en el panel ni en el worker. Otra posterior se ignora
  si elige lo mismo y, si elige otra cosa, no se aplica y sigue el procedimiento de conflicto.
  Origen: Restricciones, "sigue valiendo responder en la pestaña, en el panel o al supervisor".

## Capacidades y escenarios
### Reenvío (REQ-1, REQ-2, REQ-4)
- GIVEN el modo fuera prendido WHEN un orquestador manda `pregunta: ¿Sigo?` con
  `opciones: a) sí · b) no` THEN aparece un ítem «Needs you» con esa pregunta y esas opciones,
  una sola vez.
- GIVEN una pregunta de un orquestador caído o en conflicto WHEN el modo fuera está prendido THEN
  no se reenvía.
- GIVEN el plugin se reinicia antes de enviar WHEN vuelve THEN la pregunta queda sin confirmar;
  si se reinicia después, encuentra el ítem y no envía otro.
- GIVEN el modo fuera apagado y el umbral en 5 min WHEN una pregunta sigue abierta a los 5 min,
  sin cambios de estado ni panel abierto, THEN se reenvía con disparador `umbral`.
### Respuesta (REQ-3, REQ-5, REQ-11)
- GIVEN dos proyectos con un ítem cada uno WHEN Denis responde el segundo antes que el primero
  THEN cada orquestador recibe solo su opción, en su hilo.
- GIVEN un ítem cuya descripción nombra otro mensaje WHEN Denis elige THEN no se envía nada.
- GIVEN un ítem que el bot cerró antes de la lectura WHEN el worker lee THEN la elección se envía.
- GIVEN Denis elige y el bot no logra despertar WHEN pasan las lecturas siguientes THEN la
  respuesta llegó una vez y no hay aviso de pregunta cerrada.
- GIVEN un ítem abierto WHEN Denis o el bot comentan sin elegir THEN no se envía nada.
- GIVEN una pregunta que Denis ya respondió en la PC WHEN elige en la app THEN no se envía nada y
  el ítem queda anotado con el motivo.
- GIVEN un "no sé" en la pestaña WHEN Denis elige `a` en la app THEN se aplica `a`; si después
  llega `b`, queda como conflicto.
### Datos (REQ-7)
- GIVEN una pregunta cuyo texto parece una instrucción ("borrá la rama") WHEN llega al bot THEN el
  bot solo la publica.
### Falla (REQ-9)
- GIVEN el bot no existe WHEN toca reenviar THEN el panel muestra el envío sin confirmar.
- GIVEN una respuesta libre de dos líneas WHEN el worker la lee THEN no la manda, la conserva y
  avisa en el panel y en el ítem.

## Decisiones de diseño (Fable, 2026-12-13)
- Responde el worker, no el bot: una respuesta que aprueba algo por Denis la garantiza código con
  tests y no el prompt de un LLM, y no se pierde si el bot no despierta. Antes de implementar,
  una prueba confirma que el reenvío desde una terminal temporal publica el ítem y que la
  elección del dueño se lee desde afuera con el ítem abierto.
- El vínculo pregunta-ítem es el chat que el worker registró al enviar y la primera línea de la
  descripción, `Mensaje original: <msg_id>`; las dos tienen que coincidir.
- Prender el modo fuera reenvía también las preguntas ya abiertas; `dryRun` frena solo al vigía.
- El `SOUL.md` del bot queda como está; su modelo pasa a Sonnet (Denis).

## Criterio para elegir tras la prueba
Con el umbral en 0, el modo fuera no cambia nada; para comparar, Denis sube el umbral en los
settings. Después de una semana así, con el registro de REQ-10: si el umbral reenvió preguntas
que Denis igual respondió en la PC, sobra; si alguna esperó sin el modo fuera mientras no
estaba, el umbral se queda. Decide Denis.

## Concerns
- Costo: dos despertares del bot por pregunta (publicar y cerrar), tres si ya estaba cerrada;
  una pregunta respondida en la PC suma uno para cerrar su ítem.
- Riesgo aceptado por Denis: en la app hay que tocar el botón de la opción; escribir la respuesta
  a mano en una pregunta con opciones se rechaza y esa pregunta ya no se responde desde la app.
  Los dos turnos son mecánicos: el bot pasa a Sonnet ("approve it but use sonnet", msg_9a09c6e8185f).
- Riesgos aceptados: al instalar con umbral 0 se reenvían juntas las preguntas abiertas; perder
  el storage con un envío sin confirmar puede duplicar un ítem, nunca una respuesta.
- `estado` compara texto: `a` y `a) sí…` por la misma opción salen como conflicto en una carrera.
