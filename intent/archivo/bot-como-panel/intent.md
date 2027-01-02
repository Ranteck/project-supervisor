# Intención: que el bot de Orca explique cada pregunta como el panel
Autor: Denis · Estado: aceptado · Fecha: 2026-12-27

## Problema
Denis, desde el celular: «En el panel tengo una sección que explica de que va la pregunta. Me
gustaría encontrar la manera de tener lo mismo en el bot».

Al bot llegan la pregunta y las opciones, sin la explicación. Lo largo se corta a mitad de palabra y
en la lista no se ve el proyecto. Si contesta con sus palabras una pregunta con opciones, la
respuesta no llega y el ítem queda como terminado (dos veces el 2026-12-27): «eso es una falla del
bot».

## Resultado esperado
Denis aprobó «si con todo»:
1. Cada pregunta trae en el bot la misma explicación que en el panel.
2. Se ve de qué proyecto es sin abrirla.
3. Un texto largo se corta entre palabras.
4. La opción recomendada está marcada. Es lo mínimo: «Al menos la recomendación».
5. Una respuesta con sus palabras llega al orquestador, como en el panel. Si una respuesta no
   llega, el ítem no queda como terminado y dice por qué.
6. «si es posible que me lleve a la pestaña. Tal cual como tengo en el panel de orca.»

Se da por bueno cuando Denis lo ve y contesta desde su celular.

## Usuarios y sistemas afectados
Denis, en la app de Orca; el bot Supervisor, el plugin `supervisar-orca` y los orquestadores.

## Restricciones
- Un texto libre nunca autoriza un freno ni un intent: solo la opción exacta.
- El bot publica, cierra, reabre y comenta ítems y les enlaza la pestaña; la respuesta la manda el plugin
  (`intent/archivo/bot-supervisor/`).
- Las preguntas ya publicadas se siguen pudiendo contestar.
- El texto técnico de un freno no se muestra como explicación.
- Una pregunta sin explicación se publica igual.

## Fuera de alcance
- Sumar, sacar o cambiar Telegram: con opciones, tampoco acepta texto propio.
- Cambiar el panel o cómo se escriben las preguntas.
- Que el bot decida o conteste por Denis.

## Preguntas abiertas
Las responde el orquestador con pruebas, para el spec:
- Si Orca deja abrir la pestaña desde el celular (punto 6). Si no, se le dice a Denis con la
  evidencia antes de que apruebe el spec.
- Qué se ve en la tarjeta de la lista y qué al abrir el ítem.

## Cambios
- 2026-12-27: Denis lo aceptó (`msg_a9bd9021c679`, a).
- El punto 5 reemplaza lo aceptado el 2026-12-13 en `bot-supervisor`: contestar solo
  con el botón de la opción.
- 2026-12-27: entra el arreglo del texto del panel «¿Mandar la anterior al bot de Orca?», que Denis marcó como mal
  redactado; es la única excepción a «Cambiar el panel» (`msg_7e75040cf323`, a).
- 2026-12-29: Denis da por buena la prueba hecha en la app de la PC, con el bot real, en lugar de «desde su celular»: «b) En la PC, y me
  alcanza así» (`msg_b87931db6719`, b).
- 2026-12-29: la restricción «El bot solo publica y cierra ítems» quedó vieja con el spec aceptado (REQ-7, REQ-10 y REQ-12): el bot también
  los reabre, los comenta y les enlaza la pestaña. Denis: «a) Sí, actualizala» (`msg_72613164e83f`, a).
- 2026-12-29: cada pregunta avisa que, si te contestan, llega en un ítem nuevo. Motivo: Denis contestó con sus palabras, el ítem se
  cerró y no vio que la respuesta venía en otro. «b) Sí, y que cada pregunta del bot avise que, si te contestan, llega en un ítem
  nuevo» (`msg_1130654a0c84`, b). Se hace en `intent/menu-canales/plan-interruptor.md`.
