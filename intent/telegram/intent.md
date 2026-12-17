# Intención: preguntas de los supervisores por Telegram
Autor: Denis · Estado: aceptado · Fecha: 2026-12-15

## Problema
Denis (2026-12-15), estando fuera de la PC: "Estoy luchando con el bot de orca, porque estoy fuera
y no tiene conexión por relay, duet no recibe mensajes así que solo cuando duet pushea. Me estoy
quedando sin opciones."

Las preguntas llegan por el panel de Orca, su bot Supervisor o una sesión con Remote Control, y
fuera de la PC los tres dependen de Orca, Remote Control o la cuota de Claude.

## Resultado esperado
Denis: "algo en telegram donde caigan ahí las preguntas como botones para que sea solo tocar".
"Sí, lo lógico es con Telegram." "Serían literalmente solo recibir las preguntas."
- Cada pregunta abierta de cualquier proyecto con supervisor le llega a Telegram, cuando Telegram
  es el canal elegido (`intent/canales/`), con su proyecto,
  orquestador, pregunta y opciones como botones; tocar uno responde la pregunta.
- La recomendación la trae la pregunta (la escribe el orquestador, que tiene el contexto; `estado`
  la marca con ★): Telegram la muestra, no la decide.
- Lo que se responde en Telegram desaparece del panel y del supervisor, y al revés.
- Un botón "Más" muestra un resumen breve de qué está pasando, escrito por el orquestador al
  preguntar: "no estaría necesitando un LLM que me haga que esté gastando tokens en ese momento".

## Usuarios y sistemas afectados
Denis, en el celular. Los supervisores de sus proyectos y `estado` (fuente de las preguntas).

## Restricciones
- Sin depender de Orca abierto, Remote Control ni la cuota de Claude para recibir y responder.
- El bot atiende solo el chat de Denis; su token es un secreto, fuera del repo y de los logs.
- Las respuestas siguen el protocolo de `supervisar` (respuesta con el identificador exacto de la
  opción), como el panel.

## Fuera de alcance
- Que Telegram recomiende o decida por su cuenta (Denis: "al no tener contexto de nada, no me puede
  recomendar").
- Reemplazar el panel de Orca.

## Preguntas abiertas
Ninguna.

## Cambios
- 2026-12-15: Denis: el bot de Orca queda como está ("en algún momento tal vez lo solucionan");
  corre en su PC; este bot es el supervisor de supervisores; "Más" trae un resumen que escribe el
  orquestador al preguntar, sin LLM en el bot. Una pregunta sin opciones se contesta escribiendo
  en el chat y el bot pasa el texto tal cual.
- 2026-12-16: con `intent/canales/`, las preguntas llegan a Telegram solo si es el canal elegido
  (Denis, `msg_0b6ad6758e46`, a).
