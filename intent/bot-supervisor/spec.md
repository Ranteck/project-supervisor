# Spec: bot Supervisor de Orca para responder desde el celular (desde intent.md 2026-12-13)
Estado: aceptado (enmendado 2026-12-13: REQ-12)

Preguntas abiertas resueltas por Denis el 2026-12-13: msg_971268fff914 ("away mode but right
now, both so we can try it"), msg_b534bd5ff225 (reenvía el worker de `supervisar-orca`, sin IA;
el modo fuera es un botón del panel) y msg_6fedbd05314c (umbral en 0 por ahora). Diseño revisado
por Fable (arquitecto) y dos rondas de concilio (Codex y Antigravity) el 2026-12-13.

## Requisitos
- REQ-1 MUST: con el modo fuera prendido, cada pregunta abierta de un orquestador de cualquier
  proyecto (las que el resumen del supervisor lista como abiertas, sin caídos ni conflictos) se
  reenvía al bot `Supervisor`, a su Inicio (REQ-12), y aparece en la app como ítem «Needs you» con su
  pregunta y sus opciones, o para respuesta libre si no tiene. Origen: Resultado esperado.
- REQ-2 MUST: con el modo fuera apagado, una pregunta abierta se reenvía al vencer el umbral del
  bot, contado desde que se hizo la pregunta, aunque ningún agente cambie de estado. El umbral es
  propio, no el del vigía: 0 por defecto (la siguiente lectura del worker), configurable en los
  settings de Orca del plugin. Origen: Preguntas abiertas; Cambios 2026-12-13.
- REQ-3 MUST: el worker toma como elección de Denis solo una respuesta del dueño a la pregunta
  publicada en un ítem que él mismo envió (su chat registrado, con la pregunta, los botones y la
  descripción que mandó para ese mensaje), nunca un comentario suelto ni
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
  supervisores. Sus instrucciones viajan en cada mensaje y la regla de no responder está también en su
  `SOUL.md`. Le llegan solo el id del mensaje, el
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
- REQ-12 MUST: todas las preguntas van al Inicio del bot (su Home Chat) y aparecen en «Te
  necesita»; el worker nunca abre un chat ni una pestaña. Para renovar el contexto del bot, el
  worker reinicia el Inicio: la primera vez que lo usa, cada 12 preguntas y cuando Denis lo pide con
  un botón del panel, y solo si ninguna pregunta enviada espera todavía su ítem; el reinicio
  automático espera además a que el Inicio lleve 5 minutos sin actividad. Si el Inicio lo
  reinició otro (el bot o Denis), el worker sigue en el nuevo. Los ítems abiertos del Inicio
  anterior se siguen respondiendo y cerrando. Ni un reinicio ni una pregunta perdida en él dan a una
  pregunta un segundo envío automático.
  Origen: Denis, 2026-12-13 18:30, vía
  supervisor: "si queremos hacer un handoff podemos utilizar eso mismo y si queremos llegar las
  preguntas tiene que ser por otro medio" y "me refiero al handoff en el caso del chatbot, en donde
  el bot completó su contexto o hay que reiniciar el contexto. Bueno, ahí se reinicia con eso mismo." Y
  (19:17): "la próxima vez que se utilice el bot, no me manden así en varias pestañas porque no me
  sirve. Mándenme las preguntas. El uso de las pestañas vendría a ser el equivalente al handoff en
  donde se tiene que iniciar un nuevo chat." Y (19:26): "Que las próximas pestañas, las preguntas
  aparezcan no en tabs nuevos, sino en los mismos." Y (19:54): "¿No hay alguna cola en donde simplemente
  le mande ítems ahí y que el bot lo rescata si tiene ganas? Porque ahí a la derecha aparece con
  preguntas solamente." Vale también para las pruebas: usan el Inicio.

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
- GIVEN dos preguntas abiertas WHEN se reenvían THEN quedan dos ítems en el Inicio del bot y no se
  abre ninguna pestaña.
- GIVEN el Inicio ya recibió 12 preguntas o Denis tocó «Reiniciar chat del bot» WHEN toca reenviar
  otra THEN el worker reinicia el Inicio antes de enviarla, y un ítem abierto del Inicio anterior
  todavía se responde.
- GIVEN una pregunta enviada cuyo ítem todavía no apareció WHEN toca reiniciar THEN el reinicio
  espera a que aparezca o venza su plazo.
- GIVEN el bot o Denis reiniciaron el Inicio WHEN toca reenviar otra THEN va al Inicio nuevo sin
  otro reinicio, y una pregunta que se perdió en ese reinicio queda sin confirmar, sin reenvío.
### Respuesta (REQ-3, REQ-5, REQ-11)
- GIVEN dos proyectos con un ítem cada uno WHEN Denis responde el segundo antes que el primero
  THEN cada orquestador recibe solo su opción, en su hilo.
- GIVEN un ítem cuya descripción nombra otro mensaje WHEN Denis elige THEN no se envía nada.
- GIVEN un ítem con la primera línea de un mensaje y la pregunta, los botones o la descripción de
  otro (también dos «¿Sigo?» iguales de proyectos distintos) WHEN Denis elige THEN no se envía nada
  y el panel lo muestra.
- GIVEN un ítem creado para una pregunta WHEN el bot le cambia la descripción por la de otra
  pregunta igual, antes o después de que Denis elija, THEN esa elección no se manda a la otra
  pregunta y el panel lo muestra.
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
- El vínculo pregunta-ítem son cuatro cosas que tienen que coincidir: la primera línea de la
  descripción (`Mensaje original: <msg_id>`), el Inicio al que el worker mandó esa pregunta, y que la
  pregunta, los botones y la descripción publicados sean exactamente los que mandó. En un chat compartido el chat
  no distingue preguntas: lo hace el contenido publicado, comparado por código; y que el ítem se
  haya creado con ese título y esa descripción y no se haya editado después, según el registro de eventos de
  Orca, que el bot no puede reescribir: un ítem creado para una pregunta nunca se vincula a otra (Fable,
  2026-12-13).
- Las preguntas van al Inicio (Denis, 19:54; Fable cambió su posición de las 19:33): Orca no deja
  escribir ítems desde afuera, así que la cola es el correo del bot, y su Inicio es el único chat
  que no abre pestaña y que Orca no cierra (a un chat propio lo cierra cuando se cierran sus
  ítems). El contexto lo reinicia el worker con `orca bot new-chat`, que desde una terminal corre
  como el dueño.
- Prender el modo fuera reenvía también las preguntas ya abiertas; `dryRun` frena solo al vigía.
- El `SOUL.md` del bot suma una regla fija (no responder ni escribir a nadie por estos ítems): un
  Inicio recién reiniciado recibe las elecciones de los ítems abiertos sin haber visto ningún brief.
  Su modelo pasa a Sonnet (Denis).

## Criterio para elegir tras la prueba
Con el umbral en 0, el modo fuera no cambia nada; para comparar, Denis sube el umbral en los
settings. Después de una semana así, con el registro de REQ-10: si el umbral reenvió preguntas
que Denis igual respondió en la PC, sobra; si alguna esperó sin el modo fuera mientras no
estaba, el umbral se queda. Decide Denis.

## Concerns
- Costo: dos despertares del bot por pregunta (publicar y cerrar), tres si ya estaba cerrada;
  una pregunta respondida en la PC suma uno para cerrar su ítem. Cada despertar arrastra las
  preguntas anteriores del chat (medido en la prueba 0b: unos 3 mil tokens por pregunta, entre
  publicarla y cerrarla, sobre unos 100 mil de base); por eso el reinicio cada 12, con el Inicio en
  unos 140 mil. Lo que Denis converse con el bot en el Inicio suma a ese contexto.
- Riesgo para aceptar: el reinicio saca del contexto del bot lo que Denis estuviera conversando
  con él en el Inicio (el chat anterior queda en el historial) (el automático espera 5 minutos sin actividad; el botón no). Si
  el bot o Denis reinician el Inicio con una pregunta recién enviada, esa pregunta se pierde: queda
  sin confirmar en el panel, con «Reintentar». Los briefs y lo que hace el bot se ven dentro del
  Inicio.
- Riesgo para aceptar: si el bot mezcla dos preguntas del chat o edita un ítem ya creado, ese ítem
  no vale y esa pregunta se responde en la PC.
- Riesgo aceptado por Denis: en la app hay que tocar el botón de la opción; escribir la respuesta
  a mano en una pregunta con opciones se rechaza y esa pregunta ya no se responde desde la app.
  Los dos turnos son mecánicos: el bot pasa a Sonnet ("approve it but use sonnet", msg_9a09c6e8185f).
- Riesgos aceptados: al instalar con umbral 0 se reenvían juntas las preguntas abiertas; perder
  el storage con un envío sin confirmar puede duplicar un ítem, nunca una respuesta.
- `estado` compara texto: `a` y `a) sí…` por la misma opción salen como conflicto en una carrera.
