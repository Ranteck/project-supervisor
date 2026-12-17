# Intención: menú de tres puntos para los canales
Autor: Denis · Estado: aceptado · Fecha: 2026-12-17

## Problema
Hoy el canal se elige solo por el chat (`intent/archivo/canales/`). Denis (2026-12-17):
"you don't have the problem with orcas's bot. where the messages queues with a lot of error columns"; "para que no me esté tirando error
todo el tiempo".

Volver a encender un canal no debería romperlo: "si el día de mañana [vuelvo] a activar
orca, el bot o activar otra cosa, entonces para no estropear ese canal". Hoy, al elegir `bot`, el
relé le manda todas las abiertas que nunca le mandó (`dueForward` en `bot.ts`).

## Resultado esperado
- Un menú de tres puntos "where you can activate or deactivate" los canales, "sin pasármelo por
  el chat" ("Sí, abrilo ahora"). "Ahí puede ir el botoncito [...] para que activar la parte [...]
  de fuera de la PC, o que se active otra cosa, [...] algún que otro botón que se necesiten [...].
  O sea, actuaría como un menú" (`msg_e14ec88e5898`, b).
- Un canal apagado no muestra errores ni acumula avisos.
- Un canal reactivado no se llena de errores ni de lo que se juntó mientras estaba apagado.

## Usuarios y sistemas afectados
Denis, en la PC. El panel Supervisar para Orca (ya muestra «Avisos por: …» y «Bot del
celular»), el relé del bot, `scripts/canal` y los README.

## Restricciones
- Las respuestas siguen el protocolo de `supervisar` (`responder`), vengan del canal que vengan.
- El token de Telegram sigue fuera del repo y de los logs.
- El panel sigue mostrando todas las preguntas (`intent/archivo/canales/`).

## Fuera de alcance
- Elegir el canal en forma automática, como en `canales`.
- Arreglar el bot de Orca en sí ("en algún momento tal vez lo solucionan", `intent/telegram/`).

## Preguntas abiertas
- Antes del spec: ¿«activar o desactivar» es elegir un solo canal, como hoy, o prender varios a
  la vez?
- Antes del spec: al reactivar un canal, ¿qué pasa con las abiertas que se juntaron: ninguna,
  solo las nuevas o un resumen?
- ¿Elegir por el chat sigue funcionando junto con el menú? (propuesta: sí, como hoy)
- Qué otros botones lleva el menú: entran los que Denis nombre; el spec deja lugar sin
  inventarlos.
- Dónde va el menú dentro del panel y qué permite el plugin de Orca: se resuelve en el spec.

## Cambios
