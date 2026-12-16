# Tarea: aplicar la crítica Impeccable del 2026-12-14 al panel
Estado: alcance aprobado por Denis · Escribe: Fable 5.2 · Base: 877f35a

Todo se resuelve en `supervisar-orca/` con el kit de componentes de Orca (`orca plugin types <dir>`
escribe sus tipos). Las líneas sin archivo son de `supervisar-orca/src/panel.tsx` en 877f35a.

## Origen
Crítica Impeccable del panel: 24/40, 42 hallazgos (3 P1, 23 P2, 16 P3). Dos pases aislados: una
revisión de diseño (Opus) sobre el código y dos capturas del panel en vivo a ~390 px, y evidencia
medida (Sonnet): `impeccable detect` (0 hallazgos; no aplica a un panel `"ui": "components"`),
`orca plugin check` (8 escenarios válidos) y contraste y tamaños sobre las capturas. Fable contrastó
con el código y con los tipos del kit lo que se cita acá; lo que no, está en "Sin verificar".

Informe completo, solo en la máquina de Denis y fuera de git:
`/home/denis/Proyectos/project-supervisor/.impeccable/critique/2026-12-15T02-21-48Z__supervisar-orca-src.md`.

## Decisiones de Denis (2026-12-14, en la sesión de Fable)
- Alcance. Pregunta: "La crítica de Impeccable del panel de supervisar-orca dio 24/40 con 42
  hallazgos (3 P1, 23 P2, 16 P3). ¿Cuáles mando a implementar?". Respuesta: "P1 y P2 sin decisiones
  (Recomendado)": "Los 3 P1 y los P2 que no cambian nada que ya decidiste ni piden soporte del kit".
- Fila. Pregunta: "Mostrarlas en dos líneas contradice REQ-4 (una línea por fila). ¿Qué hacemos con
  la fila?". Respuesta: "Dos líneas, enmendar REQ-4 (Recomendado)": "La pregunta arriba, hasta 90
  caracteres; orquestador y antigüedad en la segunda línea. Entran menos filas por pantalla."
- Bot. Pregunta: "los controles del bot […] están entre el título 'Te necesitan 5' y la primera
  pregunta. […] ¿Dónde los querés?". Respuesta: "Abajo, plegados (Recomendado)": "Debajo de la cola,
  en un plegable 'Bot del celular' con un Switch y un texto que dice cuándo reenvía. Arriba solo
  aparece una línea con 'Volví' mientras el modo fuera está encendido."
- Reparto: "en un worktree implementalo con un orquestador que responda al supervisor".

## Lo que no cambia
Decisiones anteriores de Denis que la crítica quiso reabrir y quedan como están:
- Un toque envía la opción y no se deshace; el deshacer de 5 s está descartado
  (`intent/archivo/responder-desde-panel/intent.md`, Cambios 2026-12-13). F1 es riesgo aceptado.
- El pie fijo con el campo, "Enviar" y "Ya resuelta" debajo con su paso de confirmación
  (`intent/archivo/responder-desde-panel/critica-panel.md`). F6 y F29 quedan fuera.
- REQ-13: el plegado "Sin nadie esperando · N" y sus datos. F22 queda fuera.
- REQ-9: sin pestaña, "Ir a la pestaña" queda deshabilitado (F12 solo agrega el motivo).

## Proceso
- Cadena de `ai-native-sdlc` con aprobación de Denis en cada artefacto. Si esto va como feature
  nueva en `intent/panel-claridad/` o como reapertura de `responder-desde-panel` lo decide esa
  skill; reabrir un archivado pide el OK de Denis. La enmienda de REQ-4 ya está aprobada (cita de
  arriba) y se registra como diga la skill.
- Antes del spec, contrastá F9 a F11 y F17 a F20 con `intent/archivo/bot-supervisor/spec.md` y
  `intent/archivo/descartar-conflictos/spec.md`. Si un cambio contradice un REQ que Denis no
  enmendó acá, frená y preguntale.
- `intent/observabilidad-panel/` (borrador) va a tocar el mismo panel: coordiná con el supervisor
  el orden de los dos trabajos.
- El repo es público: tests, escenarios y docs usan nombres inventados (`alpha`, `orq-demo`), nunca
  los de otros proyectos de Denis.

## Hallazgos a implementar (21)
`{orquestador}` es el nombre que muestra el panel.

| ID | P | Dónde | Qué pasa | Cambio |
|---|---|---|---|---|
| F2 | P1 | :327-339 | La consecuencia de "Ya resuelta" está solo en el tooltip, que desaparece al tocar; la confirmación muestra "Confirmar" y "Cancelar" sin texto. | Con la confirmación abierta, `Callout tone="warning"`: "{orquestador} no recibe nada. Si todavía espera, sigue bloqueado y la pregunta deja de aparecer acá." El botón pasa a "Sacar sin avisar" (`tone="danger"`). Se conserva el orden de los botones y el tooltip. |
| F3 | P1 | :115-118, :259 | Tras enviar, la pregunta siguiente se abre en el mismo lugar y el aviso de éxito sale arriba del `Toolbar`, lejos de las opciones. Un segundo toque puede contestar la pregunta siguiente, que va a otro orquestador y no se deshace. | En el detalle, `<Notice />` va entre la línea de datos y las opciones, y nombra destino y posición: "Enviado a {orquestador}: «{respuesta}». Ahora: {siguiente} · {i} de {n}". En la lista sigue arriba. |
| F4 | P2 | :212, :302 | El mismo `ListItem` abre una pregunta en la lista y envía una respuesta en el detalle; su hover se lee como fila seleccionada. | Opciones como `Button variant="outline"` en `Stack gap="xs" align="stretch"`; la recomendada conserva la estrella (`icon="star"`) y "Recomendada" (REQ-5). Condición en "Sin verificar". |
| F5 | P2 | :299, :301 | El único aviso de que tocar envía es `Text muted size="sm"`, y el grupo se llama solo "Opciones". | Rótulo sin `muted`: "Elegí una: se envía a {orquestador} al instante". Nombre accesible del grupo: "Opciones: elegir una la envía". |
| F7 | P2 | :213-219 | En la captura de Denis las cinco preguntas se cortan entre 29 y 38 caracteres y el orquestador se ve entero. | Fila de dos líneas: arriba, `Text` con `title(item.question)` sin `truncate`; abajo, orquestador (`muted size="sm"`), `Badge` de conflicto y antigüedad. `Text` solo tiene `truncate`: el kit no corta a N líneas. |
| F8 | P2 | :251-252, :268, :279-281 | El encabezado muestra la primera oración, cortada a 90, y la `Card` repite la pregunta entera. | Ninguna oración dos veces en la pantalla. Si la pregunta es corta (el spec fija el tope, del orden de 200 caracteres), el `Heading` la muestra completa y la `Card` lleva solo el contexto; si es larga, el spec define qué parte va en cada lugar. |
| F9 | P2 | :413, :186-191 | `BotControls` ocupa la fila entre el título y la primera pregunta. | Debajo de la cola, en `Collapsible title="Bot del celular"`. Arriba, solo con `bot.away`: una línea "Fuera de la PC: las preguntas van al celular" y `Button size="sm"` "Volví", que apaga el modo. Actualizar `supervisar-orca/README.md:73`, que hoy dice "Arriba de la lista". |
| F10 | P2 | :187-188 | El interruptor es un `Button` de etiqueta fija más un `Text` "Apagado" o "Encendido". | `<Switch label="Fuera de la PC" checked={bot.away} disabled={busy} onChange={away => controlBot({ away })} />`. |
| F11 | P2 | :188; `bot.ts:33`; `README.md:75-76` | Con `botThresholdMinutes` en 0, su valor por defecto, el bot reenvía al instante también con el modo apagado; "Apagado" dice lo contrario. | `BotStatus` suma el umbral vigente y el panel dice lo que pasa: "Al celular: al instante" o "Al celular: las que esperan más de {n} min". |
| F12 | P2 | :275-276 | Sin pestaña, "Ir a la pestaña" queda atenuado (3,79:1 medido) sin decir por qué. | El botón sigue deshabilitado (REQ-9) y al lado va `Text muted size="sm"` "Pestaña cerrada". |
| F13 | P2 | :302-303, :324 | Al tocar una opción, la opción no cambia: se apagan todas y "Enviando…" aparece en el botón del pie aunque el campo esté vacío. | `ReplyForm` guarda el texto enviado. Mientras envía, la opción con ese texto muestra "Enviando…"; el botón del pie lo dice solo cuando lo enviado es el borrador. |
| F14 | P2 | :120-124; `worker.ts:24`, `:48` | Todo fallo de envío se titula "No se envió", también cuando el worker marca la entrega como incierta. | Ese dato llega al panel y el título pasa a "Puede que haya llegado", con "Ir a la pestaña" para comprobar antes de reintentar. |
| F15 | P2 | :377-382 | Si la pregunta abierta se responde o se cierra en otro lado, la lectura siguiente vuelve a la lista sin aviso y el borrador queda guardado. | Al leer (no durante el render), si la seleccionada ya no está: aviso "La pregunta de {orquestador} se cerró en otro lado. Tu borrador no se envió." El spec decide qué pasa con el borrador. |
| F16 | P2 | :352, :416 | Los grupos siguen el orden de proyectos que devuelve Orca: la pregunta más vieja puede quedar en el último grupo, y "i / n" sigue ese orden. | Ordenar los grupos por su entrada más vieja antes de aplanar. |
| F17 | P2 | :286-310 | En un conflicto, las respuestas recibidas y las opciones van en listas separadas: hay que cruzar "Otro canal: a" con "a) …". | Cada opción dice quién la eligió ("Elegida por Supervisor y Otro canal"); el `KeyValue` queda para las respuestas que no coinciden con ninguna opción. Todas las respuestas siguen a la vista (REQ-10). |
| F18 | P2 | :193-205 | Un `Callout` por ítem pendiente del bot (4 en el escenario `modo-fuera`) baja la cola varios cientos de píxeles. | Un solo `Callout tone="warning"` ("El bot necesita que revises {n} preguntas") con una `List`. Sigue arriba de la cola. |
| F19 | P2 | :193-204 | "Elección rechazada", "Respuesta sin confirmar" e "Ítem en otro chat" no ofrecen acción, aunque uno dice "respondé en la PC". | Cada ítem de esa lista abre su pregunta (`go(entry.id)`). "Reintentar" se conserva para `envio_sin_confirmar`. |
| F20 | P2 | :189-190 | "Reiniciar chat del bot" no explica qué hace ni confirma que se pidió. | `tooltip` con lo que hace y aviso al terminar la llamada; el texto sale de `intent/archivo/bot-supervisor/spec.md`. |
| F21 | P2 | :128-130 | `cleanDraft` borra los caracteres de control sin dejar espacio: "sí↵pero primero X" queda "sípero primero X". El corte a 500 no se avisa. | Reemplazarlos por un espacio y colapsar los espacios repetidos; contador "{n}/500" cerca del tope. Es un bug: primero el test que lo reproduce (6.3). |
| F24 | P2 | :258, :279-284 | Con un contexto largo, las opciones quedan fuera de la primera vista y solo se ve el campo fijo. | La `Card` de contexto dentro de `Box maxHeight={240} scroll="y"`. |
| F26 | P2 | :302-303 | La opción con foco se deshabilita durante el envío y `key={i}` reusa el nodo en la pregunta siguiente. | No deshabilitar la opción tocada (`respond` ya descarta el doble envío en :97) y `key` con el id de la pregunta. |

## Fuera de alcance
- F1 (riesgo aceptado), F6 y F29 (pie fijo aprobado), F22 (REQ-13).
- F23 y F25: piden algo que el kit o el host no ofrecen (abrir un archivo, atajos de teclado). De
  F26, poner el foco y anunciar el aviso.
- Los 16 P3 (F27 a F42).

## Reglas de diseño: van al spec como restricciones
1. Entre el título de la lista y la primera pregunta no hay controles de configuración.
2. En la fila, la pregunta se corta siempre después que los metadatos.
3. Un toque que envía lo dice en texto sin `muted` y en el nombre accesible, nunca solo en un tooltip.
4. La confirmación de un envío aparece junto a lo que se tocó y nombra a quién le llegó.
5. `danger` es para fallas y acciones silenciosas; `warning`, para atención. Un concepto, un tono.
6. Ninguna oración aparece dos veces en la misma pantalla.
7. Ningún control queda deshabilitado sin un texto que explique por qué.
8. Un estado de sí o no usa `Switch`, y su texto dice lo que pasa.

## Sin verificar: comprobar antes de construir encima
- F4: que un `Button` con una opción larga haga salto de línea a 390 px. Si no, las opciones siguen
  en `ListItem`, F4 se cierra con F5 y F13 y queda dicho en el avance.
- F7: cómo dibuja `ListItem` dos líneas y cómo se ve con `current`.
- F10: cómo se dibuja `Switch` dentro del `Collapsible`.
- F14: cómo cruza un error por `plugin.request` (si llega algo más que el mensaje).
- F21: si el `Input` de una línea deja pasar saltos de línea al pegar.
- F26: qué hace el kit con el foco de un control que se deshabilita. Es una inferencia de la revisión.
- F3: que el aviso entre la línea de datos y las opciones no las saque de la vista.
- Los estados sin captura (conflicto, vacío, error, modo fuera, envío, confirmación) se juzgaron
  solo desde el código.

## Tests y verificación
- Los tests de `panel.test.tsx` que cambian lo hacen por un pedido de Denis: decí cuál y por qué en
  el commit (6.2). Ninguno se afloja.
- `orca plugin test . --json` y `orca plugin check . --json`, con los escenarios de `panel.check.ts`
  al día (fila de dos líneas, bot plegado, línea "Volví" en modo fuera).
- Capturas con `orca plugin shot . --scenario <nombre> --theme dark --width 390` de lista, detalle,
  conflicto, vacío, error y modo fuera. Necesita la ventana de Orca oculta o minimizada: pedíselo a
  Denis.

## Revisión de Fable
Al terminar, antes de la prueba manual de Denis, avisá a `term_ca614c86-ecdf-4527-91eb-888a57a7fcdc`
(la sesión de Fable de esta crítica, mientras siga abierta; si no, una consulta nueva a Fable con
este archivo) con el diff contra 877f35a, las capturas, la salida de los tests y qué quedó sin
verificar. Fable repite la crítica para comparar el puntaje.
