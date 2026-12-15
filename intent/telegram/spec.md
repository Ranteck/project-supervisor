# Spec: preguntas de los supervisores por Telegram (desde intent.md 2026-12-15)
Estado: borrador

Diseño y revisión cruzada (Fable y Astra, effort max): `arquitectura/revision-cruzada.md`.

## Requisitos
- REQ-1 MUST: cada pregunta abierta de cualquier proyecto con supervisor llega sola al chat de
  Denis en Telegram, con proyecto, orquestador, pregunta y un botón por opción. Origen: Resultado
  esperado, "Cada pregunta abierta de cualquier proyecto con supervisor le llega a Telegram con su
  proyecto, orquestador, pregunta y opciones como botones".
- REQ-2 MUST: tocar un botón responde esa pregunta y ninguna otra, con el identificador exacto de
  la opción, como el panel. Origen: Resultado esperado, "tocar uno responde la pregunta";
  Restricciones, "respuesta con el identificador exacto de la opción".
- REQ-3 MUST: la opción recomendada por el orquestador lleva ★ y el bot no agrega ni cambia
  recomendaciones. Origen: Resultado esperado, "Telegram la muestra, no la decide".
- REQ-4 MUST: una pregunta respondida en el panel, el supervisor o la pestaña pierde sus botones
  en Telegram y dice que ya se respondió; una respondida en Telegram deja de figurar en el panel y
  en el supervisor. Origen: Resultado esperado, "desaparece del panel y del supervisor, y al revés".
- REQ-5 MUST: el orquestador puede sumar a la `pregunta:` un resumen breve de la situación; el
  botón "Más" lo muestra sin usar un LLM, y sin resumen no hay botón. Sumarlo nunca cambia las
  opciones, la recomendada ni el contexto que lee ningún lector de preguntas. Origen: Resultado
  esperado, "resumen breve […] escrito por el orquestador al preguntar".
- REQ-6 MUST: una pregunta sin opciones se contesta respondiendo a su mensaje con texto, que se
  pasa tal cual; un texto que no responde a una pregunta abierta no se envía a nadie y el bot lo
  dice. Origen: Cambios 2026-12-15, "se contesta escribiendo en el chat y el bot pasa el texto tal
  cual".
- REQ-7 MUST: nunca se responde una pregunta que ya no está abierta, que cambió desde que se
  publicó o desde una copia vieja del mensaje, ni dos veces por un toque repetido. Origen:
  Restricciones, "siguen el protocolo de `supervisar`".
- REQ-8 MUST: el bot atiende solo el chat de Denis e ignora el resto; el token no está en el repo
  ni en los logs, y sin configuración válida el bot no arranca. Origen: Restricciones.
- REQ-9 MUST: recibir y responder funciona sin el relay ni el bot de Orca, sin Remote Control y
  sin cuota de Claude. Origen: Restricciones, "Sin depender de Orca abierto, Remote Control ni la
  cuota de Claude" (alcance de "Orca abierto": ver Concerns).
- REQ-10 SHOULD: si el bot no puede leer las preguntas (Orca o la red caídos), Denis recibe un
  aviso en vez de silencio, y los toques de ese lapso se rechazan con el motivo. Origen: Resultado
  esperado, "Cada pregunta abierta […] le llega".
- REQ-11 SHOULD: el bot corre en la PC, arranca con la sesión y se recupera solo si se cae. Origen:
  Cambios 2026-12-15, "corre en su PC".

## Capacidades y escenarios
### Recibir y responder (REQ-1, 2, 3, 7)
- GIVEN un orquestador pregunta con opciones a y b (recomendada)
- WHEN pasa la siguiente lectura
- THEN llega un mensaje con proyecto, `orq-<slug>`, la pregunta y los botones a y b ★
- WHEN Denis toca b
- THEN el orquestador recibe `b` y el mensaje queda sin botones, marcado como respondido
- GIVEN Denis toca un botón de una pregunta ya respondida en el panel
- THEN no se envía nada y el mensaje dice que ya estaba respondida

### Otros canales (REQ-4)
- GIVEN una pregunta publicada en Telegram
- WHEN Denis la responde en el panel
- THEN el mensaje de Telegram pierde sus botones y dice "respondida"

### Más (REQ-5)
- GIVEN una pregunta con resumen
- WHEN Denis toca "Más"
- THEN ve el resumen y los botones siguen
- GIVEN un resumen con el texto ` · opciones: x) …`
- THEN las opciones y la ★ no cambian en `estado` ni en el panel

### Texto libre (REQ-6)
- GIVEN una pregunta sin opciones
- WHEN Denis responde a su mensaje con "usá la rama vieja"
- THEN el orquestador recibe "usá la rama vieja"
- WHEN Denis escribe un texto suelto
- THEN no se envía nada y el bot le pide responder al mensaje de la pregunta

### Rechazos (REQ-8, 10)
- GIVEN un mensaje desde otro chat → se ignora sin respuesta
- GIVEN el runtime de Orca inaccesible → un único aviso, y los toques se rechazan con el motivo

## Concerns
- **Alcance de "sin Orca abierto" (decide Denis):** las preguntas viven en el runtime de Orca, que
  hoy sirve la app de escritorio, y los orquestadores corren en sus terminales. El spec lo lee como
  "Orca corriendo en la PC, sin depender de su relay ni de su bot". Lo que pasa al cerrar la
  ventana no se probó; si hace falta Orca sin ventana, va en otro intent.
- Las preguntas y los resúmenes pasan por los servidores de Telegram.
- Quien controle la cuenta de Telegram de Denis responde por él: conviene la verificación en dos
  pasos.
- Los agentes corren como el mismo usuario y pueden leer el token; el plan suma una regla de
  permisos en los dos perfiles.
- Antes de construir, el plan prueba que un `reply` sin terminal de Orca se aplica.
- El resumen es un cambio al protocolo de `supervisar`: primero se actualizan los lectores
  (incluida la copia de `estado` del plugin) y después la regla para los orquestadores.
