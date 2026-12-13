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
   `cierre:` o reemplazados por un alta más nueva del mismo intent, las de intents archivados y
   las de remitentes sin alta cuya pestaña ya no existe, en el panel y en el resumen del
   supervisor. Las de orquestadores caídos no cuentan: van aparte, plegadas con su caído.
2. Cada pregunta se responde desde el panel eligiendo una opción y enviando, o con texto libre, viendo la
   pregunta completa, sus opciones, el archivo de contexto y el orquestador. La respuesta le llega
   al orquestador igual que la del supervisor (`reply` al `msg_id`).
3. Antes de enviar, el panel verifica que siga abierta y sin otra respuesta; si la hay, muestra
   ambas y no envía.
4. "Ir a la pestaña" del orquestador, para responder ahí con todo el contexto.
5. "Ya resuelta" saca una pregunta que ya se resolvió por otro lado, sin escribirle al
   orquestador.
6. El panel sigue el modelo del Activity Center de Orca: al abrir, cuántas te necesitan y una
   línea por pregunta (orquestador, inicio de la pregunta y antigüedad), agrupadas por proyecto;
   al tocar una, su detalle con el contexto, las opciones numeradas con la recomendada marcada,
   una caja para responder y el paso a la anterior o la siguiente; un solo estado vacío si no
   hay ninguna.
7. El panel funciona con lo que trae instalado, sin depender de la rama de otra copia del repo.

## Usuarios y sistemas afectados
Denis en Orca de escritorio; el plugin `supervisar-orca`, el script `estado` de `supervisar` (lo
usan el panel y el supervisor), la skill `supervisar` y los orquestadores que reciben las
respuestas.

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
- Retomar orquestadores caídos desde el panel: va en otro intent.
- Detectar por sí solo una respuesta dada en la pestaña: la deja constar el supervisor con
  `decisión:` cuando la encuentra (Cambios 2026-12-12).

## Preguntas abiertas
Ninguna, si Denis acepta la propuesta.

## Cambios
- 2026-12-11: Denis rechazó el primer spec: "in the way I answered the questions, these questions
  should be deleted" y "I have an enormous list where I have to scroll down […] It's not
  practical". Rediseño consultado a Fable 5.2 y aprobado (msg_4f3956f7dfdc, a): lista compacta
  (6), opción más Enviar (2), "Ya resuelta" en vez de descartar con aviso (5) y limpieza de `orq-?`
  sin pestaña (1).
- 2026-12-12: con el panel instalado, Denis: "You failed to design this. Still unable to use."
  (leía el `estado` viejo de otra copia del repo y mostraba 39 pendientes), "Also check it when
  the questions are old or already responded." y, con capturas del Activity Center: "This is how
  the Orca supervisor or workabot shows the question or the things you need to resolve. Use this
  as an example or inspiration and fix what you have done." Rediseño consultado a Fable 5.2
  (`propuesta-rediseno.md`) y aprobado (msg_2f0cef736b60, a): lista mínima y detalle (6, reemplaza
  los proyectos plegables), fuera intents archivados y caídos (1), el plugin trae su copia de
  `estado` (7) y el supervisor deja `decisión:` cuando ve una respuesta dada en la pestaña.
- 2026-12-13: tocar una opción la envía, sin pasar por el campo ni por "Enviar". Denis: "the
  response is copied in there, and then you have to click in send it. I guess it's too many
  interactions. Perhaps we could implement it in an easier way ?" Diseño de Fable 5.2, aprobado
  por Denis en el diálogo de esa sesión ("Approve"), que también reabrió la feature: el campo
  queda para escribir otra respuesta; un toque equivocado no se deshace y se corrige en la
  pestaña del orquestador (riesgo aceptado). Descartados: un deshacer de 5 s (demora cada
  respuesta y suma estado que probar) y responder desde la lista (sin ver la pregunta completa).
  Reemplaza "opción más Enviar (2)" de 2026-12-11.
