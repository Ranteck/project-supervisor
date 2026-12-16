# Plan: claridad del panel Supervisar (desde spec.md 2026-12-15 e intent.md 2026-12-14)
Estado: aceptado

Base: `feat/panel-claridad` con `main` integrado (`ad75603`), que trae la copia de `estado`
sincronizada por el supervisor (`msg_c9b7bafd9f3d`, b): `tests/supervisar-orca-copia.sh` y la
suite del plugin (232/232) en verde.

## Archivos que cambian
Existentes, bajo `supervisar-orca/`:
- `src/protocol.ts`: `BotStatus.thresholdMinutes`; `Snapshot.complete`; `ConflictAnswer.label`
  (`null` sin opciones o ambigua); salida de `bot` sin cambios (el `saved` previsto se sacó: nadie lo leía); salida
  de `responder`: `{ ok: true } | { ok: false; uncertain: true; message: string }`.
- `src/bot-worker.ts`: umbral validado desde la primera lectura; ante degradación, el último válido.
- `src/worker.ts`: `uncertain` solo en el handler del panel y solo para respuestas; un envío que
  seguro no salió, también por timeout previo, lanza `action_failed`; el resultado del bot no cambia.
- `src/fuentes.ts`: el puente carga `answer_label` de la copia propia con `SourceFileLoader`
  (no del `estadoPath` que los tests reemplazan) y anota cada respuesta.
- `src/panel.tsx`, `src/panel.check.ts`, `test/worker.test.ts`, `test/bot.test.ts`,
  `test/panel.test.tsx`, `README.md:72-76`.

## Tests a escribir
| Test (comportamiento observable) | REQ |
| --- | --- |
| "Ya resuelta": consecuencia y "Sacar sin avisar"; cancelar no envía | 1 |
| Aviso entre datos y opciones con destino y posición; con la última de la cola, en la lista | 2 |
| Tras avanzar solo, un toque antes de 1 s a la siguiente no envía; a 1 s, sí; navegar a mano no espera | 2 |
| Opciones como filas (`ListItem`) con salto de línea, texto literal, ★, rótulo sin `muted`, grupo con nombre accesible | 3 |
| Fila de dos líneas, pregunta hasta 90 | 4 |
| ≤200 de una línea: título entero; 300 sin punto: 200 en palabra y el resto debajo, fuera de la tarjeta; multilínea con formato; contexto largo: tarjeta solo con contexto, desplaza a 240 px y no se encoge | 5 |
| Modo apagado: nada del bot arriba; plegable abajo con `Switch` en recuadro, umbral 0 ("también con esto apagado") y 10, resumen al estar cerrado; el `Switch` conserva el valor pedido mientras guarda | 6 |
| Modo encendido: franja con "Volví" que lo apaga, "Guardando…" en el texto; su error, arriba | 6 |
| Umbral en el primer `pendientes` y en la respuesta degradada | 6 |
| Pendientes en un aviso con estado y motivo; abre la pregunta solo si está; "Reintentar" | 7 |
| Reinicio: tooltip; aviso de guardado, de falla y de sin confirmar | 8 |
| Dos opciones de igual texto: solo la tocada dice "Enviando…" y sigue habilitada; resto deshabilitado; sin segundo envío; el pie solo con borrador | 9 |
| Incierto o `timeout` del pedido: "Puede que haya llegado", borrador intacto, sin avanzar, pestaña; falla: "No se envió" | 10 |
| `responder`: `uncertain` solo en respuestas inciertas; timeout previo, `action_failed`; el bot igual | 10 |
| Cerrada en lectura completa: con borrador, advertencia persistida hasta cerrarla; sin borrador, aviso común "Pregunta cerrada"; parcial, con error o con envío propio: detalle sigue, sin aviso | 11 |
| Al responder la más vieja, la siguiente y "i / n" siguen el nuevo orden | 12 |
| `label` como `estado`: rótulo, separador, texto, ambiguo, sin opciones | 13 |
| Conflicto: quién eligió cada opción; sin rótulo, aparte con origen | 13 |
| "sí↵pero" → "sí pero"; "a ↵ b" → "a b"; "a  b" igual; contador en 450, no en 449; 500 tope | 14 |
| Sin pestaña: deshabilitado con "Pestaña cerrada" | 15 |

El de "sí↵pero" se escribe primero y se ve fallar con el código de hoy (6.3). Cambia
`panel.test.tsx:757` (lectura incompleta volvía a la lista): REQ-11 pide que el detalle siga;
conserva su aserción de que la confirmación no se rearma.

## Orden de trabajo
### Tarea 1: contrato del worker (REQ-6, 8, 10, 11, 13)
`protocol.ts`, `bot-worker.ts`, `worker.ts`, `fuentes.ts` y sus tests. Actualiza los literales
existentes de `panel.check.ts`, `panel.test.tsx`, `worker.test.ts` y `adversario.test.ts` para que
compilen, y el panel no avanza ni borra el borrador si `responder` devuelve `uncertain`.

### Tarea 2: detalle y envío (REQ-1, 2, 3, 5, 9, 10, 11, 13, 14, 15)
`panel.tsx` y su test. `title` recibe el tope (90 en la fila, 200 en el título); la guarda de 1 s
solo tras el avance automático; `key` por id de pregunta; la opción enviada se identifica por
posición; el aviso de REQ-11 persiste. El nombre del grupo va en un componente que acepte `label`.
Antes de aceptarla: captura a 390 px de una opción larga. Si el botón no hace salto de línea, se
eleva una `pregunta:`.

### Tarea 3: lista y bot (REQ-4, 6, 7, 8, 12)
`panel.tsx`, su test y `README.md`. "Reintentar" va fuera de la fila (`ListItem` con `onPress` no
admite controles); el error del bot se ve arriba con el modo encendido.

### Tarea 4: escenarios
`panel.check.ts`: `lista`, `conflicto` y `modo-fuera` al día; nuevos `cerrada-afuera` y
`bot-pendientes`. La entrega incierta no tiene escenario (`check` no simula toques): la cubren los
tests. `orca plugin test . --json` y `orca plugin check . --json` en verde.

En serie: 2 y 3 escriben el mismo archivo y 2 usa el contrato de 1. Nombres inventados.

## Riesgos
- Doble toque: guarda de 1 s y opción habilitada se prueban juntas.
- El handler `bot` de `fix-bot-timeout-2` (12 s, 20 s, respuesta degradada) conserva sus tiempos.
- Importar `estado` como módulo: su guarda `__main__` evita ejecutarlo.

## Prueba
- Por tarea: el worker corre la suite y `tests/supervisar-orca-copia.sh`; yo leo el diff y la
  repito (8.2).
- Al terminar: agente adversario (6.4), `/code-review medium main...feat/panel-claridad` y
  `/pr-review-toolkit:review-pr tests errors comments types`.
- Capturas a 390 px, tema oscuro, de `lista`, `detalle`, `conflicto`, `vacio`, `error`,
  `modo-fuera`, `cerrada-afuera` y `bot-pendientes`: Denis minimiza Orca.
- Fable repite la crítica; después, prueba final y prueba manual de Denis.

## Cambios
Lo construido se apartó de este plan en:
- Tarea 2: el `Button` del kit no hace salto de línea a 390 px; las opciones son filas
  (`ListItem`), con la enmienda de REQ-3 del 2026-12-15.
- Tarea 1: el `saved` de la salida de `bot` se sacó en la revisión de cierre, porque nadie lo leía.
- Capturas: `orca plugin shot --scenario` no funciona bajo Umbriel. Las reemplazó Fable,
  dibujando los escenarios con el CSS del kit en Chrome sin ventana.
- Después de la crítica repetida (28/40), arreglos N1, N2 y N4 a N8, N11 y N16 sin cambiar las
  tareas; enmiendas de REQ-5, REQ-11 y del texto del umbral (2026-12-16); y el control "Fuera de
  la PC" según la opción A de Fable, que eligió Denis.
