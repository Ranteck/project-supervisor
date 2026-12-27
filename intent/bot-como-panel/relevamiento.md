# Relevamiento: qué deja hacer Orca con los ítems de un bot
2026-12-27 · Orca 1.4.323, leído en el código público (`stablyai/orca`, etiqueta `v1.4.323`). En el
celular se probó solo lo que lo dice.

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
- **Probado en el celular el 2026-12-27** (ítem 97, `msg_90538eb6f663`, a): la fila abrió la pestaña de
  prueba. En el ítem se vieron la explicación entera, el proyecto, «Recomendado» y «Otra opción…». La
  tarjeta del chat no se vio.
- **Terminal o conversación** (leído, sin probar con un orquestador real): la app abre las pestañas en
  vista de terminal salvo que se cambie «Vista predeterminada del agente» en sus ajustes
  (`session-view-preferences.ts:14-15`). Con un agente que la app reconoce, el menú «⋯» ofrece «Cambiar
  al chat» y recuerda la elección en esa pestaña (`mobile-native-chat-toggle-action.ts`). La pestaña de
  prueba no tenía agente. En las dos vistas se puede escribir.
- **Dormida** (leído): sin proceso vivo, la lista de pestañas la da con `terminal: null`
  (`runtime-mobile-session-projection.ts:249,310`), la app no la encuentra
  (`mobile-agent-message-terminal.ts:59-61`) y avisa que «aún no está disponible». No la abre ni la
  despierta.
- **Cerrada** (leído): avisa «El panel del agente ya no está disponible». Orca reabre solo las de
  workers que cerró él (`closed-worker-terminal.ts:25-33`).
- **La fila, desde el plugin** (probado el 2026-12-27 con dos pestañas descartables, ya cerradas): una
  terminal temporal sin run crea el suyo, la tarea y el despacho a otra pestaña, y lo completa. No dio
  `consumer_fenced`, que sale al usar un run ajeno. Un despacho completado no limita a su pestaña
  (`worker-run-binding.ts`: solo cuentan los activos).
- **Cuánto dura** (leído): Orca borra los runs terminados a las 24 horas, salvo que un ítem enlace su
  despacho (`settled-run-retirement-holds.ts`).
- **Efecto en `repartir`:** `worker-list` muestra ese despacho, y `despachos.py` recorre todos los runs.
- **Comentario en un ítem cerrado** (leído): el correo le pide al bot que mire el ítem con `item show`
  antes de actuar (`bot-items-mail-text.ts`). Por eso el aviso va también en la descripción: sirve
  aunque el chat se haya reiniciado.
- **La fila tras un traspaso** (2026-12-27):
  - Probado: después de un traspaso real, `estado` da para la pregunta abierta la pestaña nueva, no la que
    la mandó.
  - Leído: no hay comando para sacar un enlace ni para cambiar la pestaña de un despacho. Orca junta en
    una fila los despachos de una cadena y abre el último, pero la cadena solo se arma con un
    seguimiento, que le escribe al agente; `dispatch` no la arma (`worker-follow-up-plan.ts`,
    `dispatch-row-writer.ts`). Queda sumar un segundo enlace.
  - Leído: solo escribe en un ítem el chat de un bot (`bots-items-write-support.ts`, `writerOf`), así que el
    enlace lo hace el bot. Con una pregunta abierta, el ítem sigue en «Te necesita» y no se manda correo
    (`bot-items-writes.ts`, `link`; lo cubre `bot-items-waiting.test.ts` para `worker-start`). Un ítem
    cerrado rechaza el enlace.
  - Probado con el código de Orca: con las dos filas terminadas, el celular pone primero la más nueva
    (`botItemLinksByImportance`) y la PC, última (`botItemLinkRows`). Falta verlo en el celular.
