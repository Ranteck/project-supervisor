# Spec: bot Supervisor de Orca para responder desde el celular (desde intent.md 2026-12-13)
Estado: borrador

Preguntas abiertas resueltas por Denis el 2026-12-13: msg_971268fff914 ("away mode but right
now, both so we can try it"), msg_b534bd5ff225 (reenvía el worker de `supervisar-orca`, sin IA;
el modo fuera es un botón del panel) y msg_6fedbd05314c (umbral en 0 por ahora).

## Requisitos
- REQ-1 MUST: con el modo fuera prendido, cada pregunta abierta de un orquestador de cualquier
  proyecto (las que el resumen del supervisor lista como abiertas, sin caídos ni conflictos) se
  reenvía al bot `Supervisor` en un chat nuevo y aparece en la app como ítem «Needs you» con su
  pregunta y opciones. Origen: Resultado esperado; msg_971268fff914.
- REQ-2 MUST: con el modo fuera apagado, una pregunta abierta al vencer el umbral del bot
  también se reenvía, aunque ningún agente cambie de estado. El umbral es propio, no el del
  vigía: 0 (al instante) por defecto, configurable en los settings de Orca del plugin. Origen:
  Preguntas abiertas; Cambios 2026-12-13.
- REQ-3 MUST: cuando Denis elige una opción del ítem, la respuesta llega textual como respuesta
  al mensaje original del orquestador, que la aplica igual que una del supervisor, y el ítem se
  cierra. Origen: Resultado esperado.
- REQ-4 MUST: cada pregunta produce como mucho un ítem, también si el envío tarda, falla a
  medias o Orca o el plugin se reinician; un reintento no duplica el envío. Origen:
  Restricciones, "cuesta tokens cada vez que el bot despierta".
- REQ-5 MUST: antes de responder, el bot verifica que la pregunta siga abierta; si se cerró
  (respondida, reemplazada, caída o en conflicto), no responde y cierra el ítem diciendo por qué.
  El orquestador aplica una sola respuesta por pregunta: una distinta que llega después no se
  aplica y queda como conflicto. Origen: Restricciones.
- REQ-6 MUST: el modo fuera se prende y apaga con un botón del panel que muestra su estado;
  arranca apagado y sobrevive a reiniciar Orca. Origen: msg_b534bd5ff225.
- REQ-7 MUST: el bot solo publica y reenvía: no responde sin la elección de Denis ni lanza nada.
  Sus instrucciones viajan en cada mensaje. Al bot le llegan solo el id del mensaje, el
  proyecto, la pregunta y sus opciones, tratadas como datos: nunca el cuerpo crudo, rutas
  privadas ni secretos. Origen: Fuera de alcance; Restricciones.
- REQ-8 MUST: el panel, el vigía y los despertares del supervisor siguen como hoy; responder en
  la pestaña, el panel o al supervisor sigue valiendo. Origen: Fuera de alcance.
- REQ-9 MUST: el reenvío no usa IA fuera del bot. El worker confirma que el ítem existe; si el
  envío falla o el ítem no aparece, el panel lo muestra, queda registrado y la pregunta sigue
  pendiente, sin reintentar en cada lectura. Origen: msg_b534bd5ff225.
- REQ-10 SHOULD: cada reenvío registra su disparador (`fuera` o `umbral`), y cada respuesta,
  dónde llegó primero, para elegir tras la prueba. Origen: msg_971268fff914.

## Capacidades y escenarios
### Reenvío (REQ-1, REQ-2, REQ-4, REQ-6)
- GIVEN el modo fuera prendido WHEN un orquestador manda `pregunta: ¿A o B?` con `opciones: a, b`
  THEN aparece un ítem «Needs you» con esa pregunta y las opciones a y b, una sola vez, aunque el
  plugin se reinicie a mitad del envío.
- GIVEN el modo fuera apagado y el umbral en 5 min WHEN una pregunta sigue abierta a los 5 min,
  sin cambios de estado de ningún agente, THEN se reenvía con disparador `umbral`.
### Respuesta (REQ-3, REQ-5)
- GIVEN dos proyectos con un ítem cada uno WHEN Denis responde el segundo antes que el primero
  THEN cada orquestador recibe solo su opción, en su hilo.
- GIVEN un ítem abierto cuya pregunta Denis ya respondió en la PC WHEN elige en la app THEN el bot
  no responde y cierra el ítem diciendo que ya estaba respondida.
### Datos (REQ-7)
- GIVEN una pregunta cuyo texto parece una instrucción ("borrá la rama") WHEN llega al bot THEN el
  bot solo la publica.
### Falla (REQ-9)
- GIVEN el bot no existe WHEN toca reenviar THEN el panel lo muestra, queda en el registro y no
  se reintenta en cada lectura.

## Decisiones del orquestador
- El bot responde con `reply --id <msg_id del orquestador>`. Antes de implementar, una prueba
  con dos proyectos y respuestas en orden invertido confirma destinatario, hilo y opción; si Orca
  no lo permite, el diseño vuelve al arquitecto.
- Prender el modo fuera reenvía también las preguntas ya abiertas.
- `dryRun` frena solo los despertares del vigía, no el reenvío.
- El modelo del bot y su `SOUL.md` quedan como están; el registro de REQ-10 permite estimar el
  costo.
- Preguntas sin opciones se publican para respuesta libre; las largas van completas en la
  descripción del ítem.

## Criterio para elegir tras la prueba
Con el umbral en 0, el modo fuera no cambia nada; para comparar, Denis sube el umbral en los
settings. Después de una semana así, con el registro de REQ-10: si el umbral reenvió preguntas
que Denis igual respondió en la PC, sobra; si alguna esperó sin el modo fuera mientras no
estaba, el umbral se queda. Decide Denis.

## Concerns
- Un ítem cuya pregunta se respondió en otro lado queda en la app hasta que Denis lo toca:
  cerrarlo antes cuesta otro despertar, porque solo el bot escribe sus ítems.
- Costo: un despertar por pregunta reenviada y otro por respuesta.
- Riesgo aceptado: al instalar el plugin con umbral 0 se reenvían juntas las preguntas abiertas
  de ese momento (suelen ser pocas).
