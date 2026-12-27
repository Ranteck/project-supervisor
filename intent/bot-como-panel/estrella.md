# Estrella en la recomendada (pedido de Denis, 2026-12-27, relevado por el supervisor)

Denis: «Me gustaría que en las preguntas del bot aparezca con una estrella como en el panel.» «En el celu me refiero».

**Qué hay hoy (código de Orca):** una opción de un ítem del bot no tiene campo de ícono; `recommended` es solo un número
(`connector-contract/src/item-ask-messages.ts`). En el celular la recomendada lleva el rótulo «Recomendado», sin estrella
(`MobileNativeChatAskOptionRow.tsx`). Cada opción admite una línea de detalle (`etiqueta | detalle`, hasta 500 caracteres),
que el celular muestra debajo del botón y que no forma parte de la respuesta (`MobileBotItemAskCard.tsx`: la respuesta es `label`).

**Cambio propuesto:** la recomendada se publica con el detalle «★ Recomendada». El texto del botón no cambia, así que la
respuesta se sigue reconociendo y la opción exacta de frenos e intents sigue autorizando. Sin recomendada, ninguna lleva estrella.

**Qué cambia:** el spec no (REQ-4 ya pide que salga marcada). El plan suma la tarea 7, antes de la 5: el encargo al bot pide ese
detalle en la recomendada, con un test (con recomendada, solo esa lleva el detalle; sin recomendada, ninguna; tocar el botón
manda el texto exacto). La prueba en el celular suma mirar la estrella.

**Sin comprobar:** si la tarjeta de la lista, antes de abrir el ítem, muestra el detalle. Se ve en la prueba en el celular.
