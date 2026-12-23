# Intención: hook de handoff
Autor: Denis · Estado: borrador · Fecha: 2026-12-23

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
de cada diez, 86 o más). Umbrales: pregunta abierta.

## Usuarios y sistemas afectados
Denis. Las sesiones de supervisor y de orquestador de los dos perfiles; las skills `supervisar` y
`handoff-clear` con sus hooks; `statusline.sh`, que escribe la ventana que lee `scripts/contexto`.

## Restricciones
- No cambia lo aceptado en `menos-tokens`: umbral de 30 %, traspaso "solo entre pasos, sin entregas a
  medio revisar" y resumen automático "solo para cuando el traspaso falle".
- No depende de que Denis mire la pestaña ni de que el agente decida medir.

## Fuera de alcance
- Mover el resumen automático (400 mil por defecto, 500 mil en orquestadores): Fable recomendó no
  tocarlo (evidencia relevada el 2026-12-22).
- Bajar el contexto de arranque: Denis, "ya estoy intentando bajarlo".

## Preguntas abiertas
Antes del spec:
1. Si la sesión sigue trabajando después de la orden: ¿insistir en cada turno, impedirle lanzar
   trabajo nuevo o avisarle a Denis por el panel?
2. ¿El supervisor traspasa solo, sin proponérselo a Denis?
3. ¿Aplica también a sesiones en foco y workers?
4. ¿Cuántos turnos pasada del 30 % se le toleran a una sesión para cerrar lo recibido?

## Cambios
Ninguno.
