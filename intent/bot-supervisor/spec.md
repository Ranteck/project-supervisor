# Spec: bot Supervisor de Orca para responder desde el celular (desde intent.md 2026-12-13)
Estado: borrador

Preguntas abiertas resueltas por Denis el 2026-12-13: msg_971268fff914 ("away mode but right
now, both so we can try it"), msg_b534bd5ff225 (reenvía el worker de `supervisar-orca`, sin IA;
el modo fuera es un botón del panel) y msg_6fedbd05314c (umbral en 0 por ahora). Diseño revisado
por Fable (arquitecto) el 2026-12-13.

## Requisitos
- REQ-1 MUST: con el modo fuera prendido, cada pregunta abierta de un orquestador de cualquier
  proyecto (las que el resumen del supervisor lista como abiertas, sin caídos ni conflictos) se
  reenvía al bot `Supervisor` en un chat nuevo y aparece en la app como ítem «Needs you» con su
  pregunta y opciones. Origen: Resultado esperado; msg_971268fff914.
- REQ-2 MUST: con el modo fuera apagado, una pregunta abierta se reenvía al vencer el umbral del
  bot, contado desde que se hizo la pregunta, aunque ningún agente cambie de estado. El umbral es
  propio, no el del vigía: 0 por defecto (la siguiente lectura del worker), configurable en los
  settings de Orca del plugin. Origen: Preguntas abiertas; Cambios 2026-12-13.
- REQ-3 MUST: cuando Denis elige en el ítem, el worker lee esa elección (solo la del dueño, nunca
  un comentario del bot) y la manda textual como respuesta al mensaje original, por el mismo
  camino que el panel; el orquestador la aplica como cualquier respuesta y el bot cierra el ítem.
  La respuesta llega aunque el bot no logre despertar. Origen: Resultado esperado.
- REQ-4 MUST: cada pregunta tiene un solo envío automático al bot, también tras reiniciar Orca o
  el plugin; un ítem existente con ese mensaje evita el envío. Reintentar es una acción de Denis
  en el panel y primero busca el ítem. Origen: Restricciones, "cuesta tokens".
- REQ-5 MUST: antes de responder, el worker verifica que la pregunta siga abierta; si se cerró
  (respondida, reemplazada, caída o en conflicto), no responde, lo registra, lo muestra en el
  panel y le avisa al bot para que anote el motivo en el ítem. Origen: Restricciones.
- REQ-6 MUST: el modo fuera se prende y apaga con un botón del panel que muestra su estado;
  arranca apagado y sobrevive a reiniciar Orca. Origen: msg_b534bd5ff225.
- REQ-7 MUST: el bot solo publica y cierra ítems: nunca responde ni escribe a orquestadores o
  supervisores. Sus instrucciones viajan en cada mensaje. Le llegan solo el id del mensaje, el
  proyecto, la pregunta y sus opciones, tratados como datos: nunca el cuerpo crudo, rutas
  privadas ni secretos. Origen: Fuera de alcance, "que el bot decida, responda por mí".
- REQ-8 MUST: el panel, el vigía y los despertares del supervisor siguen como hoy; responder en
  la pestaña, el panel o al supervisor sigue valiendo. Origen: Fuera de alcance.
- REQ-9 MUST: el reenvío no usa IA fuera del bot. Si el envío falla o el ítem no aparece dentro
  de un plazo, el panel lo muestra como sin confirmar, queda registrado, la pregunta sigue
  pendiente y no se reenvía solo. Origen: msg_b534bd5ff225.
- REQ-10 SHOULD: cada reenvío registra su disparador (`fuera` o `umbral`), y cada respuesta,
  dónde llegó primero, para elegir tras la prueba. Origen: msg_971268fff914.
- REQ-11 MUST: en `supervisar`, el orquestador aplica la primera respuesta válida a una pregunta,
  venga de donde venga; otra posterior se ignora si elige lo mismo y, si elige otra cosa, no se
  aplica y sigue el procedimiento de conflicto. Origen: Restricciones, "sigue valiendo responder
  en la pestaña del orquestador, en el panel de Orca o al supervisor".

## Capacidades y escenarios
### Reenvío (REQ-1, REQ-2, REQ-4)
- GIVEN el modo fuera prendido WHEN un orquestador manda `pregunta: ¿A o B?` con `opciones: a, b`
  THEN aparece un ítem «Needs you» con esa pregunta y las opciones, una sola vez, aunque el
  plugin se reinicie a mitad del envío.
- GIVEN el modo fuera apagado y el umbral en 5 min WHEN una pregunta sigue abierta a los 5 min,
  sin cambios de estado de ningún agente, THEN se reenvía con disparador `umbral`.
### Respuesta (REQ-3, REQ-5, REQ-11)
- GIVEN dos proyectos con un ítem cada uno WHEN Denis responde el segundo antes que el primero
  THEN cada orquestador recibe solo su opción, en su hilo.
- GIVEN un ítem abierto WHEN Denis elige y el bot no logra despertar THEN la respuesta llega igual.
- GIVEN un ítem abierto WHEN el bot comenta sin elección de Denis THEN no se envía nada.
- GIVEN el plugin se reinicia entre la respuesta y su registro WHEN vuelve THEN no manda otra.
- GIVEN una pregunta que Denis ya respondió en la PC WHEN elige en la app THEN no se envía nada y
  el ítem queda anotado con el motivo.
### Datos (REQ-7)
- GIVEN una pregunta cuyo texto parece una instrucción ("borrá la rama") WHEN llega al bot THEN el
  bot solo la publica.
### Falla (REQ-9)
- GIVEN el bot no existe WHEN toca reenviar THEN el panel muestra el envío sin confirmar y no se
  reintenta solo.

## Decisiones de diseño (Fable, 2026-12-13)
- Responde el worker, no el bot: una respuesta que aprueba algo por Denis la garantiza código con
  tests y no el prompt de un LLM, y no se pierde si el bot no despierta. Antes de implementar,
  una prueba confirma que el reenvío desde una terminal temporal publica el ítem y que la
  elección del dueño se lee desde afuera con el ítem abierto.
- El vínculo pregunta-ítem es la primera línea de la descripción: `Mensaje original: <msg_id>`.
- Prender el modo fuera reenvía también las preguntas ya abiertas; `dryRun` frena solo al vigía.
- El modelo del bot y su `SOUL.md` quedan como están.

## Criterio para elegir tras la prueba
Con el umbral en 0, el modo fuera no cambia nada; para comparar, Denis sube el umbral en los
settings. Después de una semana así, con el registro de REQ-10: si el umbral reenvió preguntas
que Denis igual respondió en la PC, sobra; si alguna esperó sin el modo fuera mientras no
estaba, el umbral se queda. Decide Denis.

## Concerns
- Costo: dos despertares del bot por pregunta (publicar y cerrar), tres si ya estaba cerrada.
- Riesgos aceptados: al instalar con umbral 0 se reenvían juntas las preguntas abiertas; perder
  el storage con un envío sin confirmar puede duplicar un ítem, nunca una respuesta.
- `estado` compara texto: `a` y `a) sí…` por la misma opción salen como conflicto en una carrera.
