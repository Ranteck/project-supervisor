# Intención: responder desde el panel de Supervisar
Autor: Denis · Estado: aceptado · Fecha: 2026-12-11

## Problema
Denis, sobre el panel "Preguntas pendientes" del plugin `supervisar-orca`: "If I want to, I
can't answer it from there […] Right now, I can't interact from this." Con el bot Supervisor del
Activity Center sí podía: el ítem tenía caja de comentario y el bot reenviaba la respuesta al
orquestador.

Además, la lista es casi todo ruido: de las 15 preguntas abiertas de `project-supervisor`
(2026-12-11), 14 son de intents terminados o decisiones ya tomadas, varias con `orq-?`.

## Resultado esperado
Denis pidió "something similar to this" (el bot) y crítica: "If in the design my idea it wasn't
entirely a good idea, please be critical and change it." Propuesta:
1. La lista muestra solo preguntas que alguien espera: deja fuera las de orquestadores con
   `cierre:` o reemplazados por un alta más nueva del mismo intent, en el panel y en el resumen
   del supervisor.
2. Cada pregunta se responde desde el panel con un botón por opción o con texto libre, viendo la
   pregunta completa, sus opciones, el archivo de contexto y el orquestador. La respuesta le llega
   al orquestador igual que la del supervisor (`reply` al `msg_id`).
3. Antes de enviar, el panel verifica que siga abierta y sin otra respuesta; si la hay, muestra
   ambas y no envía.
4. "Ir a la pestaña" del orquestador, para responder ahí con todo el contexto.
5. "Descartar" una pregunta vieja que quede, avisándole al orquestador que se descartó.

## Usuarios y sistemas afectados
Denis en Orca de escritorio; el plugin `supervisar-orca`, el script `estado` de `supervisar` (lo
usan el panel y el supervisor) y los orquestadores que reciben las respuestas.

## Restricciones
- El supervisor sigue respondiendo como hoy; una respuesta del panel nunca pisa otra.
- Permisos nuevos del plugin en Orca, push, merge, publicar y borrar piden OK de Denis.
- Denis aprueba intent, spec y plan; después "it's all free to go until the entire project is
  end", en paralelo donde se pueda.

## Fuera de alcance
- Ítems del Activity Center o responder desde el celular: la API de plugins de Orca no los
  ofrece (tiene `Input`, `Textarea`, `RadioGroup` y `plugin.request`, sin Activity Center); solo
  un bot vivo los crea, y en la prueba del 2026-12-10 el envío desde el celular no llegó.
- Cambiar el protocolo de mensajes (alta, pregunta, decisión, cierre).

## Preguntas abiertas
Ninguna, si Denis acepta la propuesta.

## Cambios
