# Plan: el bot explica cada pregunta como el panel (desde spec.md e intent.md, 2026-12-27)
Estado: borrador

> Para quien ejecuta: cada `### Tarea <n>` es un paso del run; la hace un worker con
> `superpowers:test-driven-development`, sin delegarla. El orquestador revisa el diff y corre los checks.

**Objetivo:** que cada pregunta llegue al bot con lo que muestra el panel, y que una respuesta escrita
llegue al orquestador o el ítem vuelva a «Te necesita» con el motivo.

**Arquitectura:** el plugin arma los textos y el bot los publica sin cambiarlos. La explicación va en el
comentario del ítem y el proyecto al principio de la pregunta. El bot cierra el ítem al recibir una
respuesta, como hoy; si el plugin no la pudo entregar, le pide que lo reabra con la misma pregunta. La
fila de la pestaña es un despacho de Orca que el plugin crea y completa antes de publicar.

**Stack:** TypeScript del plugin (`orca/testing`) y Python 3 embebido, sin dependencias nuevas.

**Spec:** `intent/bot-como-panel/spec.md`. Hechos de Orca: `relevamiento.md`, misma carpeta.

## Restricciones globales
- El bot está en uso: ningún worker lo pausa, le reinicia el chat, le publica ni contesta ítems.
- El panel no cambia: sus tests (`panel*.test.tsx`, `adversario*.tsx`) quedan sin editar.
- Un texto libre no autoriza: `control.py` no se toca y sigue exigiendo la opción exacta.
- El texto de una pregunta o respuesta no va a los logs.
- Topes de Orca: pregunta 500, título 200, opción 150, comentario 8000, descripción 20.000.
- Repo público: sin preguntas reales en tests ni capturas commiteadas.

## Foco de revisión
- Contesta en un ítem publicado antes de instalar, con una opción cortada a la vieja: llega entera
  (tarea 2).
- El plugin se reinicia mientras manda un texto libre: no lo da por perdido ni lo repite (tarea 2).
- Contesta mal dos veces seguidas: el ítem vuelve las dos veces, con el motivo de cada una (tarea 3).
- La misma pregunta se contesta desde el panel mientras el ítem se reabre: se cierra (tarea 3).
- La pestaña se cierra justo antes de publicar: la pregunta sale igual, sin fila (tarea 4).

## Archivos

| Archivo en `supervisar-orca/` | Tarea | Qué cambia |
| --- | --- | --- |
| `src/pregunta.ts` (nuevo) | 1 | textos que comparten el panel y el bot |
| `src/panel.tsx` | 1 | importa de ahí lo que hoy define |
| `src/bot.ts` | 1, 2, 3 | textos del ítem, lectura de la respuesta y motivos |
| `src/fuentes.ts` | 2, 3, 4 | medir la respuesta, avisos al ítem, despacho de la fila |
| `src/bot-worker.ts` | 1 a 4 | título guardado, reapertura y fila |
| `test/bot.test.ts`, `test/worker.test.ts` | 1 a 4 | tests |
| `README.md` | 5 | sección del bot |

Fuera de esa carpeta: `supervisar/skills/repartir/scripts/despachos.py` y su test (tarea 4),
`supervisar/tests/test_freno.py` (tarea 1) y `supervisar/orca-catalog.json` (tarea 5).

## Tests por requisito

| REQ | Test | Tarea |
| --- | --- | --- |
| 1, 13 | el comentario trae resumen, contexto que no es ruta y quién recibe la respuesta | 1 |
| 2, 3 | la pregunta empieza con el proyecto; pregunta, título y opción se cortan entre palabras | 1 |
| 4 | la recomendada sale numerada desde 1; sin recomendada, no sale | 1 |
| 5 | un texto con saltos de línea llega en un renglón al orquestador, con y sin opciones | 2 |
| 6 | «dale» y «a) Autorizar, dale» llegan y `_etiqueta_estricta` da `None` | 2 |
| 7 | cada rechazo reabre con motivo; envío incierto avisa y no reenvía | 3 |
| 8 | una marca con el formato viejo acepta botón y texto | 2 |
| 9 | sin resumen se publica; el pedido de `freno pedir` no deja JSON en el ítem | 1 |
| 10 | el despacho apunta a la pestaña y queda completado; si falla, se publica sin fila | 4 |
| 11 | los tests del botón y del panel siguen pasando; con el bot, el botón manda la opción exacta | 2, 5 |
| 12 | la descripción y el encargo traen el mismo aviso de ítem cerrado | 1 |

## Tests actuales que cambian
Todos por pedido del spec; el resto queda igual.
- «a handwritten label or changed option blocks…»: ahora ese texto se manda (REQ-5).
- «retains free answers exactly…», «checks the full option body…» y «a loose comment does not relay…»:
  los saltos de línea y espacios de más ya no se rechazan (REQ-5); vacío y más de 500, sí.
- El caso `' a) Seguir '` de «rejects a made from another question…»: ahora vale como `a) Seguir`.
- «the brief quotes only allowed fields…» y «unstructured options appear…»: el ítem trae contexto y
  orquestador (REQ-1, REQ-13); la ruta y la terminal siguen prohibidas.
- «bot sends handoffs…»: el aviso lleva texto en llano, no un código (REQ-7).
- «review 3.2: treats terminal.create failure…» y su par: el envío incierto deja un comentario (REQ-7).
- «a forged choice cannot consume…»: ese ítem se reabre una vez con su motivo (REQ-7); la elección
  falsa sigue sin mandarse.

## Tareas
La 1 va primero. Después van en paralelo la 2 y la 4, cada una en su worktree, y al final la 3 y la 5.

### Tarea 1: el ítem trae lo que muestra el panel
**Archivos:** `src/pregunta.ts`, `src/panel.tsx`, `src/bot.ts`, `src/bot-worker.ts` (`storedMark`),
`test/bot.test.ts`, `supervisar/tests/test_freno.py`.

**Produce:**
- `pregunta.ts`, movido de `panel.tsx` sin cambios: `safeSlice`, `cutAtWord(text, max)`,
  `withoutReplacement(question)`, `UNNAMED`, `askerName(name, unnamed?)`, `jobLabel(name)`, y
  `isPath(context: string): boolean` con la expresión `PATH`.
- `PublishedQuestion = { ask: string; buttons: string[]; description: string; title?: string }`. Sin
  `title` es una publicación vieja y se compara con `ask`.
- `closedNotice(orchestrator: string): string`
- `botBrief(question: Question, project: string, link?: string): PublishedQuestion & { title: string; body: string }`

**Textos exactos** (`<quien>` es `askerName(orchestrator)`):
- Pregunta: `<proyecto>: <pregunta>`, sin la marca de reemplazo y sin agregarle «?».
- Comentario, separado por renglones vacíos: resumen; contexto si no es ruta;
  `Tu respuesta le llega a <quien>, de <proyecto>.`
- `closedNotice`: `Este ítem está cerrado: lo que comentes acá no le llega a <quien>. Escribile en su pestaña.`
- Descripción: la de hoy, más el renglón `Aviso de cerrado: <closedNotice>`. Solo si el comentario pasa
  de 8000, además `Contexto: <contexto entero>`.

- [ ] **Paso 1:** tests que fallan en `bot.test.ts`:

```ts
const brief = botBrief({ ...question, summary: 'Qué cambia.', context: 'Dato suelto.' }, 'Alpha')
assert.equal(brief.ask, 'Alpha: ¿Sigo?')
assert.equal(data.Comentario, 'Qué cambia.\n\nDato suelto.\n\nTu respuesta le llega a orq-x, de Alpha.')
assert.equal(data.Recomendada, 1)          // recommended: 0; con null, null
assert.equal(data.Enlace, null)            // con link 'dispatch:ctx_1', ese valor
assert.ok(!brief.body.includes('intent/private/plan.md')) // contexto que es ruta
```

  Más: 300 caracteres salen enteros; con 600 y espacios, `ask` ≤ 500, `title` ≤ 200 y los dos terminan
  en una palabra entera y «…»; `orq-?` se nombra «quien preguntó»; sin resumen ni contexto, el
  comentario es solo quién recibe; `closedNotice` está en la descripción y en el encargo.
- [ ] **Paso 2:** en `test_freno.py`, pasar por `estado.question_fields` el cuerpo que arma
  `freno pedir`: dos opciones, contexto vacío y ningún `{` en opciones ni resumen.
- [ ] **Paso 3:** correr `orca plugin test . --json` en `supervisar-orca/`: fallan los nuevos.
- [ ] **Paso 4:** implementar. El encargo al bot suma: comentario con `--comment-file -`,
  `--recommended` si hay, `--link` en `item add` (si Orca lo rechaza, crear el ítem sin él), cerrar
  también cuando el dueño contesta con sus palabras, y ante un comentario en el ítem cerrado,
  comentar siempre y solo el «Aviso de cerrado» de la descripción, sin reabrirlo.
- [ ] **Paso 5:** todo verde, también `orca plugin check . --json`; commit
  `feat(supervisar-orca): explain each question in the bot item`.

### Tarea 2: una respuesta escrita llega
**Archivos:** `src/bot.ts` (`ownerChoice`, `replyBodyError`), `src/fuentes.ts` (`botRead`),
`src/bot-worker.ts` (rama `respondiendo` con la pregunta cerrada), tests.

**Consume:** `PublishedQuestion` de la tarea 1. **Produce:** `ownerChoice` con la misma firma.

**Reglas:** el texto se pasa a un renglón antes de medirlo, también en `botRead`. La opción se busca por
su lugar en `brief.buttons`, no recalculando el botón. Un botón exacto manda la opción entera; dos
opciones distintas con el mismo botón se rechazan; cualquier otro texto se manda tal cual.

- [ ] **Paso 1:** tests que fallan:

```ts
assert.deepEqual(choose('mejor el\nlunes'), { eventId: choice.id, body: 'mejor el lunes' })
assert.deepEqual(choose('a) Seguir, dale'), { eventId: choice.id, body: 'a) Seguir, dale' })
assert.deepEqual(choose(' \n '), { eventId: choice.id, rejected: 'multilinea' })
assert.deepEqual(choose('x'.repeat(501)), { eventId: choice.id, rejected: 'largo' })
```

  En `worker.test.ts`: una marca escrita a mano con el formato viejo (título igual a la pregunta,
  opción cortada a 149 más «…») manda la opción entera con el botón, y el texto libre con «Otra
  opción…». Un reinicio con `answer: 'respondiendo'` y `free_text` igual a lo escrito en el ítem queda
  `respondida`; el test actual con un texto distinto sigue en `respuesta_sin_confirmar`.
  En `test_control.py`, REQ-6 con las opciones de un freno, si no hay ya un caso igual.
- [ ] **Paso 2:** verlos fallar. **Paso 3:** implementar; el comando de `botRead` no pasa de 4096
  (hoy usa unos 3400, y hay un control). **Paso 4:** todo verde.
- [ ] **Paso 5:** commit `feat(supervisar-orca): deliver written answers from the bot`.

### Tarea 3: si no llegó, el ítem vuelve y dice por qué
**Archivos:** `src/bot.ts`, `src/fuentes.ts` (`noteBotItem`), `src/bot-worker.ts`, tests.

**Produce:**
- `noteText(reason: Reason | 'sin_confirmar', orchestrator: string): string`
- `ItemNote = { action: 'cerrar' | 'avisar'; text: string } | { action: 'reabrir'; text: string; publication: PublishedQuestion; recommended: number | null }`
- `noteBotItem(orca, workspaceId, own, bot, item: number, note: ItemNote): Promise<void>`

| Motivo | Acción | Texto |
| --- | --- | --- |
| `largo` | reabrir | Tu respuesta pasa de 500 caracteres y no se mandó. Escribila más corta. |
| `multilinea` | reabrir | Tu respuesta llegó vacía y no se mandó. |
| `opcion_invalida` | reabrir | No se pudo saber qué opción elegiste. Escribí su letra o contestá en la pestaña. |
| `fallo_envio` | reabrir | Orca no pudo entregar tu respuesta. Contestá de nuevo. |
| `sin_confirmar` | avisar | No se sabe si tu respuesta le llegó a `<quien>`. No se volvió a mandar: fijate en su pestaña. |
| `respondida` | cerrar | Esta pregunta ya se contestó desde otro lado. |
| `reemplazada` | cerrar | Otra pregunta reemplazó a esta. |
| `caida` | cerrar | `<quien>` ya no espera esta respuesta. |
| `conflicto` | cerrar | Hay dos respuestas distintas. Elegí cuál vale en el panel. |

**Reglas:** «reabrir» solo con la pregunta abierta; si ya cerró, «cerrar». Reabrir son dos comandos:
`--status in-progress` y después `--status needs-you` con el motivo y la misma pregunta, opciones y
recomendada. Una marca `rechazada` acepta una elección con otro `eventId`, y al tomarla limpia
`reason` y `noted`. Si Orca rechaza el aviso (`orca_command_failed`), se reintenta en el ciclo
siguiente; con otro error no, para no publicar dos veces. Una respuesta en un ítem que no coincide con
lo pedido se trata como `opcion_invalida`: se reabre una sola vez y no gasta la elección.

- [ ] **Paso 1:** tests que fallan en `worker.test.ts`: 501 caracteres dan un aviso «reabrir» con el
  texto de la tabla y la pregunta exacta; tras una nueva publicación, una segunda respuesta larga da
  otro aviso y una tercera válida se manda una sola vez; `fallo_envio` reabre; un envío incierto da un
  solo «avisar» y ningún reenvío; contestada en el panel mientras se reabre, da «cerrar»; un aviso
  rechazado por Orca se repite una vez.
- [ ] **Paso 2:** verlos fallar. **Paso 3:** implementar. **Paso 4:** todo verde.
- [ ] **Paso 5:** commit `fix(supervisar-orca): reopen the bot item when an answer is not delivered`.

### Tarea 4: la fila que abre la pestaña
**Archivos:** `src/fuentes.ts`, `src/bot-worker.ts` (envío), `despachos.py`, tests.

**Consume:** `botBrief(…, link)`. **Produce:**
`tabDispatch(orca, workspaceId, own, bot, terminal: string): Promise<string>`, que da `dispatch:ctx_…`.

**Reglas:** en una sola terminal temporal, `run-create` con objetivo `bot: ir a la pestaña`,
`task-create` con título `Ir a la pestaña`, `dispatch` sin `--inject` y `task-update --status completed`.
Este último corre siempre que el despacho se haya creado, para no dejarlo abierto. Va antes de guardar la marca del envío. Sin
terminal no se llama; si falla, se publica sin fila y se registra `bot.link` con su código.
`despachos.py` saltea los runs con ese objetivo: Orca los lista como workers y ensuciarían el reparto.

- [ ] **Paso 1:** tests que fallan: los cuatro comandos en orden, sin `--inject`; el encargo lleva el
  `dispatch:` devuelto; con `terminal: null` no hay comandos; con `dispatch` rechazado la pregunta sale
  y el log no tiene su texto; en Python, un run con ese objetivo no aparece en el recuento.
- [ ] **Paso 2:** verlos fallar. **Paso 3:** implementar. **Paso 4:** todo verde.
- [ ] **Paso 5:** commit `feat(supervisar-orca): link the asking tab from the bot item`.

### Tarea 5: documentación, revisiones y release
**Archivos:** `supervisar-orca/README.md` (párrafos del bot), `supervisar/orca-catalog.json`.

- [ ] **Paso 1:** traer `main` y correr todas las suites.
- [ ] **Paso 2:** actualizar el README: qué trae el ítem, texto propio, reapertura, fila e ítem cerrado.
- [ ] **Paso 3:** audits de Unslop (`unslop-anything`, `unslop`) e Impeccable (`audit`), adversario en
  contexto nuevo (6.4), concilio, `/code-review medium main...feat/bot-como-panel` y
  `pr-review-toolkit` (tests, errors, comments, types). Lo confirmado se arregla.
- [ ] **Paso 4:** con un ítem de prueba armado por el código nuevo, Denis mira en el celular la tarjeta,
  la explicación y la fila (a un orquestador real y a una pestaña dormida), lo contesta y comenta dos
  veces el ítem cerrado. Es una sola `pregunta:` con los pasos. Cubre REQ-12, que depende del bot.
- [ ] **Paso 5:** fijar el release y commit `chore(supervisar-orca): pin the bot-como-panel release`.

## Riesgos
- El bot es un agente: puede copiar mal un texto. El plugin ya compara lo publicado con lo pedido y no
  acepta respuestas si difiere; el comentario no se compara.
- Cada pregunta suma una terminal temporal de unos segundos y un run chico. Orca lo guarda mientras el
  ítem lo enlace.
- Si el orquestador se traspasa después de publicar, la fila sigue apuntando a la pestaña vieja.
- Un ítem que el bot ya había rechazado antes de instalar esto no se reabre solo.

## Entrega y vuelta atrás
Antes de la prueba final: suites, audits y revisiones aprobados; release fijado; paso 4 de la tarea 5
contestado por Denis; `main` integrado y turno pedido al supervisor.
Después del merge: en `~/Proyectos/project-supervisor`, `orca plugin update local.supervisar-orca` y
`orca plugin restart local.supervisar-orca`; actualizar el plugin `project-supervisor` en los dos perfiles.
Comprobación: `source.contentHash` de `orca plugin list --json` igual al del release; la primera pregunta
real llega con proyecto, explicación y fila, y su respuesta llega al orquestador.
Señal para volver atrás: una pregunta que no llega al bot, un botón cuya opción no llega, una respuesta
mandada dos veces o un ítem que se reabre sin parar.
Cómo deshacer: anotar el SHA de `main` antes del merge; `git diff --binary <previo> <nuevo> | git apply -R
--index`, `git commit -m "revert: bot-como-panel"`, push, update, restart y comprobar el hash previo.
Las marcas nuevas las lee la versión vieja, que ignora `title`; los ítems abiertos en ese momento se
contestan desde el panel.

## Prueba
- `orca plugin test . --json` y `orca plugin check . --json` en `supervisar-orca/`; `python3 tests/ci.py`
  en la raíz. Todos con exit 0.
- Prueba final en un worktree limpio, con los escenarios del spec y la revisión de cierre.
