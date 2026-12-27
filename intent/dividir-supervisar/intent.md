# Intención: que cada rol cargue solo su parte de `supervisar`
Autor: Denis · Estado: aceptado · Fecha: 2026-12-27

## Problema
La skill `supervisar` pesa 43 KB y la cargan enteros el supervisor y cada orquestador, aunque cada uno
usa una parte. Creció 1,5 KB por día entre el 12 y el 24/12.

## Resultado esperado
Denis: «que el sup levante solo su parte, el orq, la suya y asi».
1. El supervisor deja de cargar lo del orquestador (unos 22 KB) y el orquestador, lo del supervisor
   (unos 12 KB). Lo común, con todos los frenos, lo siguen cargando los dos.
2. Las reglas siguen siendo las mismas: el texto se mueve, no se reescribe.
3. Ningún agente trabaja sin haber leído su parte, tampoco después de un resumen automático.

## Usuarios y sistemas afectados
El supervisor y los orquestadores de todos los proyectos de Denis, en los dos perfiles.

## Restricciones
- Antes de integrar se compara el comportamiento de antes y de después con las pruebas que propuso Fable
  (`msg_aefba525c190`), sin recortes. Una sola corrida que no abra su parte frena la entrega.
- El cambio de reglas de agentes pasa por el freno y lo aprueba Denis.

## Fuera de alcance
- Cambiar, sumar o sacar reglas.
- Dividir otras skills.

## Preguntas abiertas
- Después de dividir, ver si se puede hacer más concisa. Denis: «sino dejarlo sin tope y cuando se termine,
  ver si se puede ser mas conciso o modularizar». Va aparte, con su OK.

## Cambios
- 2026-12-27: Denis lo aceptó por el bot, con la opción a) (`msg_2db7275c8cfe` a `msg_61fbdc00abb1`).
