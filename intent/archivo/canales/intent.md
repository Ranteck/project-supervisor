# Intención: un canal elegido para las preguntas
Autor: Denis · Estado: aceptado · Fecha: 2026-12-16

## Problema
Cada pregunta de un orquestador llega a la vez a varios canales: el panel Supervisar, el bot
«Supervisor» de Orca (umbral 0 por defecto) y Telegram si su servicio está activo. Denis
(2026-12-16): "Yo digo para que no se esté mandando todo en todos lados. Ahora mismo se está
mandando en el plugin y en el bot. Y por eso, el plugin me conviene usarlo cuando estoy ya en una
terminal con un solo proyecto."

Un umbral no lo resuelve: "Es que yo no creo que tendría que mandarla a los 10 minutos, sino que
tendría que ser algo como quiero usar este canal y punto."

## Resultado esperado
- Denis elige un canal (panel, bot o Telegram) diciéndoselo al chat: "Igual ten en cuenta que eso
  simplemente se lo digo al chat y listo. Le digo, mira, quiero que uses el bot, o estoy usando
  el bot, o cosas así."
- Desde ese momento, las preguntas le avisan solo por ese canal, hasta que elija otro. El panel
  igual las muestra todas, porque no empuja nada al celular (Denis, `msg_7f2eba4db2b2`, a).
- Si todavía no eligió ninguno, rige el panel (Denis, `msg_20bc929684f7`, a).
- Cada canal tiene su uso recomendado, pero la elección es suya: "simplemente que sean de uso por
  recomendaciones o porque gusto". El panel, "cuando estoy ya en una terminal con un solo
  proyecto"; el bot, "si estoy con varios proyectos al mismo tiempo"; Telegram, "si estoy afuera".

## Usuarios y sistemas afectados
Denis, en la PC y en el celular. El supervisor (`supervisar`), que recibe el pedido; el plugin
Supervisar para Orca (panel y relé del bot); el bot de Telegram; sus README.

## Restricciones
- La elección se hace hablando con el chat, sin configurar umbrales a mano.
- Las respuestas siguen el protocolo de `supervisar`, vengan del canal que vengan.
- El token de Telegram sigue fuera del repo y de los logs.

## Fuera de alcance
- Elegir el canal en forma automática (por hora, umbral o actividad).
- Lo que tocan `panel-proyectos` (plegar por proyecto) y las métricas de `project-supervisor`.

## Preguntas abiertas
Ninguna.

## Cambios
- 2026-12-16: suma el arreglo del aviso «Envío sin confirmar» que el panel sigue mostrando, con
  «Reintentar», para preguntas ya respondidas: debe descartarse solo (Denis, vía supervisor,
  `msg_d86b3526da04`).
- 2026-12-16: suma dos hallazgos del panel: una respuesta no espera al relé del bot, y al tocar
  una opción el panel pasa a la siguiente y avisa solo si el envío falla (Denis, vía supervisor,
  `msg_9644a61d6694`).
