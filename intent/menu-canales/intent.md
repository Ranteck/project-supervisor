# Intención: menú de tres puntos para los canales
Autor: Denis · Estado: borrador · Fecha: 2026-12-17

## Problema
Hoy el canal de avisos se elige solo por el chat (`intent/archivo/canales/`), y Denis
no quiere que el bot de Orca le siga dejando errores (2026-12-17): "you don't have the problem with orcas's
bot. where the messages queues with a lot of error columns"; "para que no me esté tirando error
todo el tiempo".

Además, volver a encender un canal no debería romperlo: "si el día de mañana [vuelvo] a activar
orca, el bot o activar otra cosa, entonces para no estropear ese canal". Hoy, al elegir `bot`, el
relé le manda todas las preguntas abiertas que nunca le mandó (`dueForward` en `bot.ts`), no solo
las nuevas.

## Resultado esperado
- Un menú de tres puntos "where you can activate or deactivate" los canales, "sin pasármelo por
  el chat" (descripción del supervisor que Denis aprobó: "Sí, abrilo ahora").
- Un canal apagado no muestra errores ni acumula avisos.
- Al volver a encender un canal, queda en buen estado: no se llena de errores ni de lo que se juntó
  mientras estaba apagado.

## Usuarios y sistemas afectados
Denis, en la PC. El panel Supervisar para Orca (`supervisar-orca/src/panel.tsx`, que ya muestra
«Avisos por: …» y «Bot del celular»), el relé del bot (`bot.ts`), `scripts/canal` y los README.

## Restricciones
- Las respuestas siguen el protocolo de `supervisar` (`responder`), vengan del canal que vengan.
- El token de Telegram sigue fuera del repo y de los logs.
- El panel sigue mostrando todas las preguntas (`intent/archivo/canales/`).

## Fuera de alcance
- Elegir el canal en forma automática (por hora, umbral o actividad), como en `canales`.
- Arreglar el bot de Orca en sí ("en algún momento tal vez lo solucionan", `intent/telegram/`).

## Preguntas abiertas
- Antes del spec: ¿«activar o desactivar» es elegir un solo canal, como hoy, o prender y apagar
  varios a la vez? ¿Se puede apagar todo salvo el panel?
- Antes del spec: al volver a encender un canal, ¿qué pasa con las preguntas abiertas que se
  juntaron mientras estaba apagado: ninguna, solo las nuevas desde ese momento, o un resumen?
- ¿Elegir por el chat sigue funcionando junto con el menú? (propuesta: sí, como hoy)
- Dónde va el menú dentro del panel y qué permite el plugin de Orca: se resuelve en el spec.

## Cambios
