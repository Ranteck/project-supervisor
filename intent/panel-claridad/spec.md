# Spec: claridad del panel Supervisar (desde intent.md 2026-12-14)
Estado: aceptado

Textos de cada F y reglas de diseño R1-R8 (restricciones de todo el panel): `tarea-critica.md`.
Origen sin otra cita: Resultado esperado. RDP: `responder-desde-panel`; BS: `bot-supervisor`.

## Requisitos
- REQ-1 MUST: la confirmación de "Ya resuelta" dice la consecuencia y "Sacar sin avisar" (F2).
- REQ-2 MUST: en el detalle, el aviso de envío va entre los datos y las opciones y nombra
  destino y posición (F3); un toque que llega menos de 1 s después de pasar a la pregunta
  siguiente no envía. R4.
- REQ-3 MUST: las opciones son filas que muestran su texto completo, con saltos de línea (sigue
  REQ-5 de RDP; su texto se envía literal); el rótulo y el nombre accesible del grupo dicen que
  elegir envía (F4, F5). R3.
- REQ-4 MUST: la fila tiene dos líneas: la pregunta, hasta 90 caracteres; debajo, orquestador,
  conflicto y antigüedad (F7). Enmienda REQ-4 de RDP. Origen: "Dos líneas, enmendar REQ-4".
- REQ-5 MUST: una pregunta de una línea y hasta 200 caracteres va entera en el título; otra, el
  título lleva su primera línea u oración, hasta 200 caracteres cortados en palabra, y el resto
  va debajo, con formato y sin tope de alto. La tarjeta lleva solo el contexto y se desplaza
  pasados 240 px (F8, F24). R6.
- REQ-6 MUST: los controles del bot van debajo de la cola, plegados en "Bot del celular": un
  interruptor y cuándo reenvía según el umbral; con el modo encendido, arriba solo una línea con
  "Volví", y su error se ve ahí (F9-F11). Enmienda REQ-6 de BS (botón → interruptor). Origen:
  "Abajo, plegados". R1, R8.
- REQ-7 MUST: los pendientes del bot van en un solo aviso, con estado y motivo; un ítem abre su
  pregunta si sigue en la cola, y "Reintentar" sigue como hoy (F18, F19).
- REQ-8 MUST: "Reiniciar chat del bot" explica qué hace y cuándo (REQ-12 de BS) y avisa si el
  pedido quedó registrado o falló (F20).
- REQ-9 MUST: mientras envía, la opción tocada (por posición, no por texto) sigue habilitada y
  dice "Enviando…" sin enviar dos veces; el resto se deshabilita; el pie lo dice solo si envió el
  borrador (F13, F26). Enmienda REQ-8 de RDP. Origen: Cambios, `msg_4abd3a263525`.
- REQ-10 MUST: si una respuesta pudo haber llegado (entrega incierta o sin contestación del
  worker), el título dice "Puede que haya llegado", el borrador queda y se ofrece la pestaña; una
  falla confirmada sigue siendo "No se envió" (F14).
- REQ-11 MUST: si una lectura completa muestra cerrada la pregunta abierta, sin envío propio en
  curso, el panel vuelve a la lista. Con borrador, un aviso `warning` (F15) lo cita y queda hasta
  que Denis lo cierra; recién entonces se borra el borrador. Sin borrador, va el aviso común, que
  se va con la acción siguiente. Sigue REQ-8 de RDP.
- REQ-12 MUST: los grupos se ordenan por su pregunta más vieja, y "i / n" sigue ese orden (F16).
- REQ-13 MUST: en un conflicto, cada opción dice quién la eligió, con el criterio de rótulos de
  `estado`; las respuestas que no coinciden siguen aparte, con origen (F17; REQ-10 de RDP).
- REQ-14 MUST: cada tramo de caracteres de control del campo pasa a un espacio (ninguno junto a
  otro espacio), sin tocar los demás espacios; desde 450 caracteres se ve "{n}/500" (F21).
- REQ-15 MUST: sin pestaña, "Ir a la pestaña" sigue deshabilitado con "Pestaña cerrada" al lado
  (F12). R7.

## Capacidades y escenarios
### Responder (REQ-1-3, 9, 10)
- GIVEN preguntas de `orq-demo` y `orq-beta` WHEN Denis toca una opción THEN, junto a las
  opciones, "Enviado a orq-demo: «…». Ahora: … · 1 de 1"
- GIVEN recién enviada WHEN un toque cae en la siguiente antes de 1 s THEN no envía
- GIVEN una entrega incierta THEN "Puede que haya llegado" y el borrador sigue; GIVEN una falla
  confirmada THEN "No se envió"
- GIVEN "Ya resuelta" WHEN Denis cancela THEN no sale nada

### Leer (REQ-4, 5, 11-13, 15)
- GIVEN una oración de 300 caracteres THEN el título lleva 200 y el resto va debajo, fuera de la
  tarjeta
- GIVEN la más vieja en el último proyecto de Orca THEN su grupo va primero
- GIVEN un borrador WHEN la responden en la pestaña THEN aviso con el borrador hasta cerrarlo;
  GIVEN ningún borrador WHEN la responden en la pestaña THEN aviso común; GIVEN una lectura con
  error THEN no hay aviso y el detalle sigue
- GIVEN `a` por rótulo y "otra cosa" THEN la opción a dice quién y "otra cosa" va aparte

### Bot (REQ-6-8)
- GIVEN el modo apagado y umbral 0 THEN "Al celular: al instante, también con esto apagado"; con
  10, "más de 10 min"
- GIVEN el modo encendido WHEN "Volví" falla THEN el error se ve arriba
- GIVEN un pendiente cuya pregunta ya salió THEN muestra su motivo y no abre nada

### Escribir (REQ-14)
- GIVEN "sí↵pero primero X" WHEN se envía THEN llega "sí pero primero X"; "a  b" llega igual

## Concerns
- La captura en vivo a 390 px mostró que el `Button` del kit no hace salto de línea: una opción
  larga quedaba cortada con scroll horizontal. Por eso REQ-3 pasó de botones a filas (ver Cambios).
  Falta ver la fila de la lista y el interruptor plegado.
- REQ-2 agrega una guarda de 1 s que la crítica no pedía: cierra el doble toque que REQ-9 y F3
  dejan abierto (concilio).

## Cambios
- 2026-12-15: REQ-3 pasa de "botones" a "filas" porque el `Button` del kit no hace salto de línea
  a 390 px. Es el reemplazo que prevé `tarea-critica.md` (Sin verificar, F4): F4 se cierra con F5
  y F13. Denis eligió la opción a (msg_f7cc48073b55).
- 2026-12-16: REQ-5 saca el resto de la pregunta de la tarjeta de 240 px, que queda solo para el
  contexto: en una pregunta larga, lo que se pregunta solía quedar escondido al final de la caja
  (N3 de la crítica repetida por Fable). Denis eligió la opción a (msg_011e13c520b9).
- 2026-12-16: REQ-11 deja la advertencia que hay que cerrar solo para cuando hay borrador; sin
  borrador, va el aviso común (N9 de la crítica repetida). Denis eligió la opción a
  (msg_27668a422dc1).
- 2026-12-16: con umbral 0 (el valor por defecto) el modo fuera no cambia nada, así que el texto
  del umbral lo dice: "Al celular: al instante, también con esto apagado" (N16 de la crítica
  repetida). Denis eligió la opción a (msg_1e59fd7d35ff).
