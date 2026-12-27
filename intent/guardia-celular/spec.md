# Spec: guardia-celular (desde intent.md 2026-12-27)
Estado: borrador

## Requisitos
- REQ-1 MUST: cuando la guardia abre un episodio de caída (orquestador caído o reinicio de la PC),
  manda por Orca una `pregunta:` al run del supervisor de cada proyecto afectado, con el texto de
  la notificación de la PC y la opción `a) Visto`, que el bot lleva al celular. Origen: Resultado esperado, «con Orca andando, el aviso de una caída le
  llega por Orca».
- REQ-2 MUST: el envío por Orca no depende de que la pestaña del supervisor esté viva: alcanza con
  que el proyecto tenga run de supervisor y que Orca acepte el mensaje. Origen: Resultado esperado,
  «le llega al celular aunque el push de Claude no funcione».
- REQ-3 MUST: si Orca no acepta el mensaje (cerrada, sin run de supervisor o con error), la guardia
  avisa igual por la notificación de la PC y el push de Claude, como hoy, y en las pasadas siguientes
  reintenta solo el envío por Orca mientras el episodio siga abierto. Origen: Restricciones, «La
  guardia sigue avisando aun sin Orca».
- REQ-4 MUST: cada canal avisa una vez por episodio: ni la notificación de la PC, ni el push, ni la
  `pregunta:` aceptada por Orca se repiten en pasadas siguientes. Origen: Restricciones, «Un aviso
  por episodio, como hoy».
- REQ-5 MUST: un push con «Mobile push requested» queda registrado como pedido, no como entregado;
  ni el registro de la guardia ni `estado` lo presentan como recibido. Origen: Resultado esperado,
  «no anota como entregado lo que no sabe si llegó».
- REQ-6 MUST: el evento de cada pasada dice, por episodio y canal, el resultado (Orca aceptado o
  código de falla, push pedido o no, notificación mostrada o no), sin el texto de los avisos. Origen: Restricciones, «Repo público».

## Capacidades y escenarios
### Aviso de caída con Orca andando (REQ-1, REQ-2, REQ-4)
- GIVEN un proyecto con run de supervisor, la pestaña del supervisor dormida y Orca abierta
- WHEN la guardia detecta un orquestador caído
- THEN el run del supervisor recibe una `pregunta:` con el aviso y `a) Visto`, el bot la publica,
  y también salen la notificación de la PC y el push
- WHEN corre la pasada siguiente con el episodio abierto
- THEN no sale ningún aviso nuevo de ese episodio por ningún canal

### Reinicio de la PC sin Orca (REQ-3, REQ-4)
- GIVEN un reinicio con trabajo abierto en dos proyectos y Orca todavía cerrada
- WHEN corre la primera pasada
- THEN salen la notificación de la PC y el push, y el envío por Orca queda pendiente con su código
- WHEN Denis abre Orca y corre la pasada siguiente
- THEN cada supervisor recibe una sola `pregunta:` del episodio y no se repiten la notificación ni el
  push

### Sin supervisor y push pedido (REQ-3, REQ-5, REQ-6)
- GIVEN un proyecto afectado sin run de supervisor y un push que responde «Mobile push requested»
- WHEN la guardia abre el episodio
- THEN avisa por la PC y el push; el evento dice `sin_supervisor` para Orca y el push figura
  como pedido, no como entregado, también en `estado`

## Decisiones
- Preguntas del intent: sin Orca alcanzan la PC, el push sin confirmar y el reintento por Orca
  (REQ-3); otro camino queda fuera de alcance. El aviso va al run aunque la pestaña del supervisor
  duerma (REQ-2): el bot publica las preguntas del run sin depender de ella.

## Concerns
- Una `pregunta:` sin contestar queda abierta en `estado` y en el bot hasta que Denis elige
  `a) Visto`; varias caídas seguidas suman preguntas.
- Comprobado por el supervisor: un `send` desde systemd sin pestaña falla (pide `--from`). El plan
  elige cómo mandarlo (p. ej. una pestaña corta de Orca, `msg_ccb91bb7618c`) y lo prueba real.
- El vigía de Orca avisa caídas al supervisor como `vigía:`, que el bot no publica: no se duplica
  en el celular.
