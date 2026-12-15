# Intención: preguntas de los supervisores por Telegram
Autor: Denis · Estado: borrador · Fecha: 2026-12-15

## Problema
Denis (2026-12-15), estando fuera de la PC: "Estoy luchando con el bot de orca, porque estoy fuera
y no tiene conexión por relay, duet no recibe mensajes así que solo cuando duet pushea. Me estoy
quedando sin opciones."

Hoy las preguntas de los orquestadores le llegan por el panel de Orca, por el bot Supervisor de
Orca o por el diálogo de una sesión con Remote Control. Fuera de la PC, los tres dependen de Orca,
de Remote Control o de la cuota de Claude, y alguno falla.

## Resultado esperado
Denis: "algo en telegram donde caigan ahí las preguntas como botones para que sea solo tocar".
"Sí, lo lógico es con Telegram." "Serían literalmente solo recibir las preguntas."
- Cada pregunta abierta de cualquier proyecto con supervisor le llega a Telegram con su proyecto,
  orquestador, pregunta y opciones como botones; tocar uno responde la pregunta.
- La recomendación la trae la pregunta (la escribe el orquestador, que tiene el contexto; `estado`
  la marca con ★): Telegram la muestra, no la decide.
- Lo que se responde en Telegram desaparece del panel y del supervisor, y al revés.

## Usuarios y sistemas afectados
Denis, en el celular. Los supervisores de sus proyectos y `estado` (fuente de las preguntas).
Un bot de Telegram propio.

## Restricciones
- Sin depender de Orca abierto en pantalla, de Remote Control ni de la cuota de Claude para recibir
  y responder.
- El bot atiende solo el chat de Denis; su token es un secreto, fuera del repo y de los logs.
- Las respuestas siguen el protocolo de `supervisar` (respuesta con el identificador exacto de la
  opción), como el panel.

## Fuera de alcance
- Que Telegram recomiende o decida por su cuenta (Denis: "al no tener contexto de nada, no me puede
  recomendar").
- Reemplazar el panel de Orca.

## Preguntas abiertas
- Cuando la pregunta no alcanza para decidir: ¿un botón "Más detalle" que mande el archivo de
  contexto, o solo el aviso de mirarlo en la PC?
- Respuestas de texto libre (preguntas sin opciones): ¿se escriben en el chat o quedan para la PC?
- ¿Reemplaza al bot Supervisor de Orca o conviven?
- ¿Dónde corre: un servicio en la PC ahora y el homelab después?
- "Supervisor de supervisores" (un chat con Claude que use AskUserQuestion para todos los
  proyectos): ¿va en este intent o en otro después?

## Cambios
