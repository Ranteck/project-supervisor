# Spec: claridad del panel Supervisar (desde intent.md 2026-12-14)
Estado: borrador

Textos de cada F y reglas de diseño R1-R8 (restricciones de todo el panel): `tarea-critica.md`.
Origen sin otra cita: Resultado esperado. RDP: `responder-desde-panel`.

## Requisitos
- REQ-1 MUST: la confirmación de "Ya resuelta" dice la consecuencia y "Sacar sin avisar" (F2).
- REQ-2 MUST: en el detalle, el aviso de envío va entre los datos y las opciones y nombra
  destino y posición (F3). R4.
- REQ-3 MUST: las opciones son botones (REQ-5 de RDP sigue); el rótulo y el nombre accesible
  dicen que elegir envía (F4, F5). R3.
- REQ-4 MUST: la fila tiene dos líneas: la pregunta, hasta 90 caracteres; debajo, orquestador,
  conflicto y antigüedad (F7). Enmienda REQ-4 de RDP. Origen: "Dos líneas, enmendar REQ-4".
- REQ-5 MUST: hasta 200 caracteres, el título la muestra entera y la tarjeta solo el
  contexto; más larga, el título lleva la primera oración (o 200 caracteres cortados en palabra,
  con "…") y la tarjeta el resto, que se desplaza pasados 240 px (F8, F24). R6.
- REQ-6 MUST: los controles del bot van debajo de la cola, plegados en "Bot del celular": un
  interruptor y cuándo reenvía según el umbral; con el modo encendido, arriba solo una línea
  con "Volví" (F9-F11). Origen: "Abajo, plegados". R1, R8.
- REQ-7 MUST: los pendientes del bot van en un solo aviso; cada ítem abre su pregunta (F18, F19).
- REQ-8 MUST: "Reiniciar chat del bot" explica qué hace y cuándo (REQ-12 de `bot-supervisor`) y
  avisa que quedó pedido (F20).
- REQ-9 MUST: mientras envía, la opción tocada sigue habilitada y dice "Enviando…" sin enviar dos
  veces; el resto se deshabilita; el pie dice "Enviando…" solo si envió el borrador (F13, F26).
  Enmienda REQ-8 de RDP. Origen: Cambios, `msg_4abd3a263525`.
- REQ-10 MUST: una entrega incierta se titula "Puede que haya llegado" y ofrece "Ir a la pestaña"
  (F14).
- REQ-11 MUST: si la pregunta abierta se cierra en otro lado, el panel vuelve a la lista con el
  aviso de F15, que cita el borrador sin enviar, y lo borra.
- REQ-12 MUST: los grupos se ordenan por su pregunta más vieja, y "i / n" sigue ese orden (F16).
- REQ-13 MUST: en un conflicto, cada opción dice quién la eligió, sin ocultar respuestas (F17;
  REQ-10 de RDP).
- REQ-14 MUST: el campo cambia los caracteres de control por un espacio, colapsa espacios y
  muestra "{n}/500" cerca del tope (F21).
- REQ-15 MUST: sin pestaña, "Ir a la pestaña" dice "Pestaña cerrada" (F12). R7.

## Capacidades y escenarios
### Responder (REQ-1-3, 9, 10)
- GIVEN preguntas de `orq-demo` y `orq-beta` WHEN Denis toca una opción THEN, junto a las
  opciones, "Enviado a orq-demo: «…». Ahora: … · 1 de 1"
- GIVEN un envío en curso WHEN tocan otra vez la opción THEN no sale otro envío
- GIVEN una entrega incierta THEN "Puede que haya llegado"

### Leer (REQ-4, 5, 11-13, 15)
- GIVEN 150 caracteres THEN la fila muestra 90 y el detalle, una vez
- GIVEN la más vieja en el último proyecto de Orca THEN su grupo va primero
- GIVEN un borrador WHEN la responden en la pestaña THEN lista y aviso con el borrador

### Bot (REQ-6-8)
- GIVEN el modo apagado y umbral 0 THEN "Al celular: al instante"
- GIVEN el modo encendido WHEN tocan "Volví" THEN se apaga
- GIVEN 4 pendientes THEN un aviso con 4 ítems que abren su pregunta

### Escribir (REQ-14)
- GIVEN "sí↵pero primero X" WHEN se envía THEN llega "sí pero primero X"

## Concerns
- Sin capturas (Orca en pantalla): si un botón largo hace salto de línea a 390 px (si no, REQ-3
  queda en filas), la fila, el interruptor plegado y si pegar mete saltos de línea.
- Un error de `plugin.request` solo trae `code` y mensaje: REQ-10 cambia lo que responde el worker.
