# Intención: claridad del panel Supervisar (crítica Impeccable)
Autor: Denis · Estado: borrador · Fecha: 2026-12-14

## Problema
La crítica Impeccable del panel de `supervisar-orca` dio 24/40 con 42 hallazgos (3 P1, 23 P2,
16 P3). Entre ellos: "Ya resuelta" explica su consecuencia solo en un tooltip; tras enviar, un
segundo toque contesta la pregunta siguiente, de otro orquestador; la lista corta las preguntas a
29-38 caracteres; los controles del bot tapan la primera pregunta. Detalle: `tarea-critica.md`.

## Resultado esperado
Alcance elegido por Denis: "Los 3 P1 y los P2 que no cambian nada que ya decidiste ni piden
soporte del kit" (21 hallazgos: F2-F5, F7-F21, F24, F26). En particular:
- Fila: "Dos líneas, enmendar REQ-4": "La pregunta arriba, hasta 90 caracteres; orquestador y
  antigüedad en la segunda línea. Entran menos filas por pantalla."
- Bot: "Abajo, plegados": "Debajo de la cola, en un plegable 'Bot del celular' con un Switch y un
  texto que dice cuándo reenvía. Arriba solo aparece una línea con 'Volví' mientras el modo fuera
  está encendido."
- Las 8 reglas de diseño de `tarea-critica.md` valen para todo el panel.

## Usuarios y sistemas afectados
Denis, en el panel de Orca (escritorio y ~390 px). Solo `supervisar-orca/` (panel, worker del bot,
README y escenarios); el bot y `estado` no cambian.

## Restricciones
- Siguen valiendo los REQ de `responder-desde-panel`, `bot-supervisor` y `descartar-conflictos`,
  salvo lo que Denis enmienda acá (REQ-4 y REQ-8 de `responder-desde-panel`).
- Solo componentes del kit de Orca. Repo público: tests con nombres inventados.
- Ningún test se afloja; los que cambian dicen por qué pedido.
- Fable repite la crítica antes de la prueba manual de Denis.

## Fuera de alcance
Lo que Denis ya decidió: un toque envía sin deshacer (F1), el pie fijo (F6, F29), "Sin nadie
esperando · N" (F22), "Ir a la pestaña" deshabilitado sin pestaña (REQ-9). F23 y F25 (el kit no
lo ofrece); de F26, foco y anuncio; los P3 (F27-F42); la línea de tiempo de `observabilidad-panel`.

## Preguntas abiertas
Ninguna.

## Cambios
- 2026-12-14: se enmienda REQ-8 de `responder-desde-panel` (`msg_4abd3a263525`, a): mientras
  envía, la opción tocada queda habilitada y muestra "Enviando…"; el resto se deshabilita.
- 2026-12-14: va antes que `observabilidad-panel` (`msg_e5c55d64d2c8`, a), y la implementación
  parte de `main` tras el merge de `Ranteck/fix-bot-timeout`, que toca el worker del bot.
- 2026-12-14: va como feature nueva y no como reapertura de `responder-desde-panel`, como
  `bot-supervisor` y `descartar-conflictos`, que también cambiaron ese panel; enmienda su REQ-4.
