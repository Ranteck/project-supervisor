# Spec: responder desde el panel de Supervisar (desde intent.md, enmienda 2026-12-13)
Estado: aceptado

Diseño de Fable 5.2 (2026-12-11), rediseñado el 2026-12-12 con el modelo del Activity Center
(`propuesta-rediseno.md`, aprobado en msg_2f0cef736b60).

## Requisitos
- REQ-1 MUST: panel y supervisor listan una pregunta solo si su run no tiene `cierre:`, no fue
  reemplazado por un alta más nueva de otro run del mismo intent, su intent no está en
  `intent/archivo/`, su orquestador sigue vivo (pestaña o sesión) y, si su remitente no tiene
  alta, su pestaña sigue existiendo. Las de orquestadores caídos van con su caído (REQ-13).
  Origen: Resultado 1.
- REQ-2 MUST: cada pregunta trae todas sus opciones, una por una, y su contexto, en el panel y en
  el supervisor. Origen: Resultado 2.
- REQ-3 MUST: al abrir, el panel dice "Te necesitan N" (preguntas y conflictos de orquestadores
  vivos); con cero, un único estado vacío. La barra muestra el mismo número y se oculta en cero.
  Origen: Resultado 6.
- REQ-4 MUST: la lista tiene una fila de una línea por pregunta, bajo la etiqueta de su proyecto
  (no plegable): orquestador, inicio de la pregunta truncado y antigüedad, en tono de aviso
  pasadas 24 h. Tocar una fila abre su detalle. Origen: Resultado 6.
- REQ-5 MUST: el detalle muestra texto completo, contexto (prosa tal cual; una ruta, como
  código), proyecto y orquestador, las opciones tocables y numeradas, con ★ en la que marca
  "(recomendado)" o "[recomendada]" (sin la marca en el texto; sin marca, ninguna), el compositor
  de REQ-6, "Ya resuelta", "Ir a la pestaña" y volver a la lista. Origen: Resultado 2.
- REQ-6 MUST: tocar una opción envía su texto como `reply` al `msg_id`, sin pasar por el
  compositor ni por lo que haya escrito en él. El compositor, una línea sin caracteres de control
  con tope de 500, queda para escribir otra respuesta; Enter o "Enviar" la manda. Origen:
  Resultado 2 y Cambios 2026-12-13.
- REQ-7 MUST: "Ya resuelta" saca la pregunta del panel y del supervisor sin que el orquestador
  reciba nada. Origen: Resultado 5.
- REQ-8 MUST: antes de enviar, se relee la pregunta; si ya no está abierta, no se envía y se
  avisa con la otra respuesta si la hay. Mientras envía, los controles se deshabilitan; con
  éxito, la pregunta desaparece al instante y no vuelve; con falla, se ve el error, el texto se
  conserva y sigue abierta. Origen: Resultado 3 y Restricciones.
- REQ-9 SHOULD: "Ir a la pestaña" enfoca la pestaña del orquestador; sin pestaña, queda
  deshabilitado. Origen: Resultado 4.
- REQ-10 MUST: un conflicto es una fila más, con distintivo; su detalle muestra ambas respuestas.
  Origen: Resultado 3.
- REQ-11 MUST: el supervisor responde como hoy, y lo respondido en un lado desaparece del otro.
  Origen: Restricciones.
- REQ-12 MUST: un evento de log por envío con `msg_id`, acción, resultado y código, sin el texto.
  Origen: Restricciones.
- REQ-13 MUST: los caídos van en un grupo plegado "Sin nadie esperando · N", cada uno con sus
  preguntas, sin sumar a REQ-3, y solo si su intent no está archivado, Orca conoce su run y su
  alta tiene menos de 7 días. Origen: Resultado 1.
- REQ-14 MUST: el plugin lee con su propia copia de `estado` (y de lo que `estado` invoca), que un
  test mantiene idéntica a la de `supervisar`; no hay ruta configurable. Origen: Resultado 7.
- REQ-15 SHOULD: el detalle muestra "i / n" con anterior y siguiente; tras enviar o "Ya resuelta"
  pasa a la siguiente o, si no hay, vuelve a la lista. Origen: Resultado 6.
- REQ-16 SHOULD: si las opciones no forman una serie `a)`, `b)`… o `1)`, `2)`…, se muestran como
  texto y se responde escribiendo. Origen: Resultado 2.
- REQ-17 MUST: cuando el supervisor comprueba (con `orca search`) que Denis ya respondió una
  pregunta abierta en la pestaña, manda `decisión: <msg_id>` a su run con la respuesta textual, y
  la pregunta sale del panel y del supervisor. Origen: Cambios 2026-12-12.

## Capacidades y escenarios
### Lista sin ruido (REQ-1, REQ-2, REQ-11, REQ-13)
- GIVEN una pregunta de un run reemplazado, otra `orq-?` sin pestaña, otra de un intent archivado,
  otra de un orquestador caído y otra viva con `opciones: a) sí · b) no · contexto: intent/x/plan.md`
- WHEN el panel o el supervisor piden el estado
- THEN cuenta solo la viva, con sus dos opciones y su contexto; la del caído va plegada con él

### Abrir (REQ-3, REQ-4, REQ-10, REQ-14)
- GIVEN la copia de trabajo del repo en `main` sin esta feature, WHEN Denis abre el panel, THEN
  ve "Te necesitan N" con N igual al del `estado` de la feature, una fila de una línea por
  pregunta bajo su proyecto
- GIVEN cero pendientes, WHEN abre el panel, THEN ve un único estado vacío y la barra no muestra
  número

### Responder (REQ-5, REQ-6, REQ-8, REQ-15, REQ-16)
- GIVEN el detalle de una pregunta con "b) no (recomendado)", WHEN Denis ve las opciones, THEN "b)
  no" lleva ★; WHEN la toca, THEN el orquestador recibe `Re:` con "b) no", la pregunta
  desaparece y el panel pasa a la siguiente
- GIVEN un texto escrito sin enviar, WHEN toca una opción, THEN sale la opción y no el texto
- GIVEN un envío que falla al tocar una opción, WHEN ve el error, THEN puede volver a tocarla
- GIVEN opciones que no forman serie, WHEN abre el detalle, THEN las ve como texto y responde
  escribiendo
- GIVEN ya respondida por el supervisor, o un envío que Orca rechaza, WHEN Denis envía, THEN no
  sale nada (o falla), el panel avisa y su texto sigue ahí

### Ya resuelta y respondidas en la pestaña (REQ-7, REQ-17)
- GIVEN una respondida en la pestaña sin `decisión:`, WHEN Denis toca "Ya resuelta" o el
  supervisor la encuentra con `orca search`, THEN desaparece del panel y del supervisor y el
  orquestador no recibe nada

### Ir a la pestaña (REQ-9)
- GIVEN pestaña viva, WHEN la toca, THEN Orca la enfoca; cerrada, el botón está deshabilitado

## Concerns
- Supervisor y panel usan cada uno su copia de `estado`; con versiones distintas pueden listar
  distinto un tiempo (riesgo aceptado). Lo respondido se cruza igual porque viaja en los mensajes.
- Se quitan la compatibilidad con el formato viejo de `estado` (c09e524) y sus tests: con la copia
  propia no hay formato viejo que leer.
- Una respuesta en la pestaña que el supervisor no llega a comprobar sigue hasta "Ya resuelta".
- Un trabajo pausado más de 7 días sale del panel; sigue en "Sesiones" del supervisor.
- Dos runs a propósito sobre el mismo intent: REQ-1 oculta las del viejo (`estado` ya avisa el
  duplicado).
- "Ya resuelta" despierta al supervisor un turno corto.
- Un toque equivocado en una opción no se deshace: el orquestador la recibe y actúa. Se corrige
  en su pestaña (riesgo aceptado por Denis el 2026-12-13).
