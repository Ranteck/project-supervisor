# Intención: hook de handoff
Autor: Denis · Estado: aceptado · Fecha: 2026-12-23
Aceptación: Denis, `msg_4d8efd2ee8a1` a la pregunta `msg_b235644b9956`, versión de3a20fd253a. Sin firma formal:
`firma` la rechazó con `not_segundo_plano` porque el proyecto ya había vuelto a foco.

## Problema
El traspaso al 30 % (`intent/archivo/menos-tokens/`) depende de que el agente corra `scripts/contexto`
y obedezca. Nada lo obliga, y para el supervisor la regla solo dice «propone». Denis: "la idea es yo
tener menos control asi que muchas veces no me entero de que no se hizo el handoff".

Transcripts del perfil personal, 10 días hasta el 2026-12-22 (267 sesiones):
- 70 pasaron los 300 mil tokens y ahí se gastó el 27,5 % de los tokens de entrada;
- diez, con 68 turnos o más pasadas del umbral, concentran dos tercios de ese gasto; las dos peores
  son de supervisor (352 y 213 turnos).

## Resultado esperado
Denis pidió "el hook de handoff" sobre esta propuesta de Fable: un hook que mida el contexto en cada
turno y le inyecte al agente la orden de traspasar al llegar al 30 %. El traspaso ocurre sin que
Denis mire la pestaña ni se entere.

Medida (propuesta), 10 días después de instalarlo: bajan la parte de los tokens de entrada gastada
sobre 300 mil (hoy 27,5 %) y los turnos que una sesión sigue pasada del umbral (hoy: mediana 10; una
de cada diez, 86 o más). Meta de turnos: 9 de
cada 10 sesiones de supervisor y orquestador cierran con 15 o menos pasadas del umbral (hoy, 88); la del
gasto se fija al medir.

## Usuarios y sistemas afectados
Denis. Las sesiones de supervisor y de orquestador de los dos perfiles; las skills `supervisar` y
`handoff-clear` con sus hooks; `statusline.sh`, que escribe la ventana que lee `scripts/contexto`.

## Restricciones
- No cambia lo aceptado en `menos-tokens`: umbral de 30 %, traspaso "solo entre pasos, sin entregas a
  medio revisar" y resumen automático "solo para cuando el traspaso falle".
- No depende de que Denis mire la pestaña ni de que el agente decida medir.
- Pasado el margen, la sesión no puede lanzar trabajo nuevo hasta traspasar; sí puede cerrar y guardar
  lo que ya recibió (Denis, `msg_d55e6b35116a`, a).
- El supervisor también traspasa solo, sin pedir OK, y se lo dice a Denis en una línea
  (`msg_5eefc9f8f480`, a). Cambia la regla de `supervisar` que hoy solo lo propone.
- Se aplica a supervisores y orquestadores, en foco y en segundo plano (`msg_9d5021dced4c`, a).
- Margen de 5 turnos desde el 30 % para cerrar lo que estaba a medias (`msg_b1f90869360a`, a). El 5
  es criterio del supervisor, sin medición: se puede ajustar después de usarlo.

## Fuera de alcance
- Mover el resumen automático (400 mil por defecto, 500 mil en orquestadores): Fable recomendó no
  tocarlo (evidencia relevada el 2026-12-22).
- Bajar el contexto de arranque: Denis, "ya estoy intentando bajarlo".
- Workers y sesiones sueltas: el hook no los obliga a traspasar (`msg_9d5021dced4c`, a).

## Preguntas abiertas
Ninguna.

## Cambios
- 2026-12-23: la meta de turnos pasa de 5 (el margen) a 15 para 9 de cada 10 sesiones. El traspaso solo ya
  lleva 5 turnos de mediana y 8 en los largos (`relevamiento.md`); el 15 es una estimación. El margen de 5
  no cambia. Aprobó Denis (`msg_6be7e9fa8276` a `msg_3d08405fabe2`, a).
