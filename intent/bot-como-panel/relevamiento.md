# Relevamiento: qué deja hacer Orca con los ítems de un bot
2026-12-27 · Orca 1.4.323, leído en el código público (`stablyai/orca`, etiqueta `v1.4.323`). Nada de
esto se probó todavía en un celular.

## Qué se ve en el celular
- **Tarjeta del chat:** la pregunta (`--ask`) y un botón por opción, hasta 5. No muestra el
  comentario, la descripción ni el detalle de una opción. Si el ítem tiene comentario, agrega «Tap to
  read more» y tocarla abre el ítem (`MobileNativeChatBotItemAskRow.tsx:126-165`).
- **Recomendada:** en la tarjeta va primera, y sin recomendada los botones salen atenuados (`quiet`).
  En el ítem lleva su marca (`MobileBotItemAskCard.tsx`, `askPrompt`).
- **Ítem abierto:** el comentario se ve entero, como Markdown (`MobileBotItemCommentCard.tsx`).
- Entonces la explicación va en `--comment` y se lee al abrir el ítem. El proyecto, para verse en la
  tarjeta, tiene que ir dentro de `--ask`.

## Límites
- `--ask`: 500 caracteres. Los 140 de la ayuda son un consejo (`Tip`), no un rechazo
  (`bot-item-ask.ts:11-17`, `bot-item-ask-advice.ts`).
- Título 200, comentario 8000 (consejo: 300), opción 150, 8 opciones. `--recommended` cuenta desde 1.

## Respuestas
- Un botón manda el texto exacto de la opción. «Otra opción…» manda el texto escrito, con los saltos
  de línea que tenga; si además hay una opción marcada, van juntas y separadas por coma (`answerOf`).
- Ningún campo distingue lo tocado de lo escrito.
- Al contestar, el ítem pasa a en curso. Un ítem cerrado no vuelve directo a «Te necesita»: primero
  se reabre con `--status in-progress` (`bot-items-tables.ts`, `assertBotItemOpen`).
- Hoy el plugin descarta el texto propio en `ownerChoice` (`supervisar-orca/src/bot.ts:114-116`), y el
  bot cierra el ítem igual porque el encargo le dice que lo cierre al recibir una respuesta.
- `scripts/telegram` también lo rechaza si hay opciones (líneas 790-792), con un aviso.

## Abrir la pestaña (punto 6)
- **No sirve un enlace:** el texto del ítem solo abre `http(s)`, correo, archivos e ítems
  (`markdown-href-routing.ts`); `item link` guarda como archivo todo lo que no sea `http(s)`, y rechaza
  `term_…`. Los `orca://bot` llevan al bot o al ítem, no a una pestaña.
- **Candidato:** un ítem con `dispatch:<id>` enlazado muestra una fila que, al tocarla, abre la
  pestaña de ese despacho (`bot-item-worker-open.ts`). Orca la ubica por el panel guardado en el
  despacho, aunque ya esté cerrado (`orchestration-party-location.ts`, `locateDispatchAssignee`).
- **Probado el 2026-12-27 con pestañas descartables:** `orca orchestration dispatch` sin `--inject` no
  escribe en la pestaña; cerrar el despacho enseguida no la cierra; el correo a la pestaña y a su run
  llega igual con el despacho abierto o cerrado. El ítem 97 aceptó el enlace.
- **Falta:** tocar la fila en el celular (`msg_90538eb6f663`).
