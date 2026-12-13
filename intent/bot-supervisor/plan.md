# Plan: bot Supervisor de Orca para responder desde el celular
Estado: borrador · Spec: `intent/bot-supervisor/spec.md` (aceptado, d3179f4)

> **Para workers:** cada `### Tarea` es un paso de Orca; leé este plan y el spec. TDD: test que
> falla, código mínimo, test verde, commit. Checks del plugin: `orca plugin test supervisar-orca --json`
> y `orca plugin check supervisar-orca --json`; de la skill: `python3 -m pytest supervisar/tests -q`
> y `bash tests/supervisar-orca-copia.sh`.

**Objetivo:** el worker de `supervisar-orca` reenvía las preguntas abiertas al bot de Orca y
manda la elección que Denis hace en el ítem, sin que el bot responda nunca.

**Arquitectura** (decisiones de Fable, 2026-12-13): como el vigía, `src/bot.ts` puro (qué
reenviar, vínculo, elección), `src/bot-worker.ts` con storage, envíos y lectura de ítems, y la E/S
en `fuentes.ts`. `worker.ts` llama a `bot-worker` después de `vigilar`, toma el menor de los dos
plazos y registra el request `bot`. La regla de primera respuesta válida vive en `estado`
(canónico en `supervisar/skills/supervisar/scripts/`, copiado al plugin) y en `SKILL.md`.

**Stack:** TypeScript del plugin de Orca (`orca/worker`, `orca/testing`), Python 3 (`estado`).

## Restricciones globales
- Bot por defecto `Supervisor` (setting `botName`); umbral `botThresholdMinutes`, entero, 0–1440,
  por defecto 0; modo fuera en storage (`bot:away`), arranca apagado.
- El bot solo publica y cierra ítems; nunca manda `reply` ni escribe a orquestadores o supervisores.
- Al bot le llegan solo `msg_id`, proyecto, pregunta y opciones (REQ-7); los avisos llevan un
  motivo de la lista fija `respondida`, `reemplazada`, `caida`, `conflicto`, `multilinea`, `largo`,
  `opcion_invalida`, `fallo_envio`, nunca texto de otra respuesta ni de Denis.
- Primera línea exacta de la descripción del ítem: `Mensaje original: <msg_id>`. Alcanza para no
  reenviar; para responder hace falta además el chat registrado, que sale de Orca y nunca de
  texto del bot. Sin chat registrado, el worker no responde: el panel lo muestra.
- Respuesta válida con opciones (Tareas 1, 2 y 3): el rótulo solo (`a`, `1`), `rótulo)`,
  `rótulo) …` o el texto exacto de una opción. Sin opciones, cualquier texto. Cuerpo: una línea,
  hasta 500 caracteres, sin caracteres de control (una sola función para panel y bot).
- Terminales temporales con títulos que empiezan con `Supervisar · ` (`estado` los ignora todos).
- `dryRun` frena solo al vigía. Sin dependencias nuevas. Logs JSON con `orca.log`, un evento por
  operación, sin cuerpos de preguntas ni respuestas.

## Foco de revisión
1. Un ítem cuya descripción nombra un `msg_id` que el worker no le mandó a ese chat: no se envía nada.
2. Una elección del dueño que no responde al `ask` publicado (comentario suelto): no se envía nada.
3. Reinicio del plugin entre `storage.set` y el envío, o entre el `reply` y su marca: ni ítem ni
   respuesta duplicados, ni aviso al bot por la propia respuesta.
4. Lista de ítems paginada o lectura fallida: no se envía nada hasta leer todo.
5. Respuesta libre multilínea o de más de 500 caracteres: se conserva y se avisa, sin cortar.

---

### Tarea 0: prueba previa (compuerta)
Sin código en el repo. Un worker, con Denis tocando el celular cuando el orquestador se lo pida.
- [ ] Desde una terminal temporal (`orca terminal create` + `close`), mandar a `bot:Supervisor`
  con `--chat new --type handoff --json` y un asunto con el `msg_id` un cuerpo de prueba con el
  formato de `botBrief` (Tarea 3). Esperado: un ítem «Needs you» con la primera línea exacta. Si
  `handoff` no lo publica, repetir con `--type question` y anotarlo.
- [ ] De dónde sale el id del chat: de la salida `--json` del envío o de `orca bot chats` por el
  título. Si no sale de ninguna, el orquestador consulta al arquitecto antes de la Tarea 3.
- [ ] Con el ítem abierto, tras la elección de Denis: `orca bot item show <n> --json` muestra
  `kind: "commented"`, `actor.kind: "owner"`, `data.answers` igual al id del `ask` y `data.text`.
  Anotar si `data.text` es la opción carácter por carácter, qué llega si Denis escribe en vez de
  tocar, y qué llega en una pregunta sin opciones. Anotar si el bot cerró el ítem y en cuánto.
- [ ] Que corra desde afuera `orca bot item list --bot Supervisor --chat <id> --all --json`.
- [ ] Si llega `agent.status.changed` al despertar el bot.
- [ ] `--item <n> --type handoff` con un motivo de la lista fija: el bot lo anota y cierra el ítem.
- [ ] Entregar en `worker_done` los JSON relevantes (sin datos personales).

### Tarea 1: primera respuesta válida y títulos en `estado` (REQ-11)
**Archivos:** `supervisar/skills/supervisar/scripts/estado` (`questions` y el filtro de títulos
de ~línea 373), `supervisar/tests/test_estado.py`, copia idéntica en `supervisar-orca/scripts/estado`.
**Contrato con la Tarea 4b:** `closed_questions[…].answers`, `supervisor_answers` y `tab_answers`
siguen con el texto crudo, uno por rótulo distinto (`worker.ts:225` toma `answers.length > 1` como
conflicto; `test_estado.py:609` espera `["a) CSV"]`).
- [ ] Tests que fallan: `test_respuesta_ambigua_no_cierra` (`Re:` "no sé" a `a) sí · b) no` → sigue
  abierta); `test_misma_opcion_distinto_texto_no_es_conflicto` (`a` y `a) sí, dale` → `answered`,
  sin conflicto); `test_opciones_distintas_conflicto` (`a` y `b`); `test_sin_opciones_cualquier_texto_vale`;
  `test_decision_texto_libre_cierra` (`decisión:` "dale, la a" cierra); `test_titulos_supervisar_ignorados`
  (`Supervisar · bot`, `· respuesta`, `· resuelta` no cuentan como sesión viva).
- [ ] `answer_label(answer: str, options: list[str]) -> str | None` según «Restricciones globales».
  Los `Re:` sin rótulo no cuentan; una `decisión:` cierra siempre y compara por su rótulo si lo
  tiene, o por su texto. El conflicto compara rótulos. El filtro de títulos ignora todo lo que
  empieza con `Supervisar · `.
- [ ] Copiar al plugin; pytest y `bash tests/supervisar-orca-copia.sh`.
- [ ] Commit `feat(estado): count only valid answers and ignore all Supervisar terminals`.

### Tarea 2: reglas en `SKILL.md` (REQ-11)
**Archivos:** `supervisar/skills/supervisar/SKILL.md`, `supervisar/tests/escenarios.md`.
- [ ] Paso 3 del supervisor: si la pregunta tiene opciones, el cuerpo del `reply` empieza con el
  rótulo (`a` o `a) <texto de Denis>`).
- [ ] Paso 4 de «Si reportás a uno»: se aplica la primera respuesta válida (formas de
  «Restricciones globales»), venga de donde venga; otra posterior se ignora si elige lo mismo y,
  si elige otra cosa, no se aplica y va una `pregunta:` de conflicto. Ante un `Re:` no válido, la
  `pregunta:` nueva lleva `reemplaza a <msg_id>` en el asunto.
- [ ] Fila `decisión:` de la tabla: solo por una respuesta que el orquestador aplica.
- [ ] Escenario: "no sé" del supervisor, luego `a` desde el panel, luego `b` desde la app.
- [ ] `python3 -m pytest supervisar/tests -q`. Commit `docs(supervisar): apply the first valid answer`.

### Tarea 3: lógica pura del relé (REQ-1 a 4, 7, 10)
**Archivos:** crear `supervisar-orca/src/bot.ts` y `supervisar-orca/test/bot.test.ts`.
**Produce:**
- `type BotItem = { number: number; status: string; chatId: string; description: string; events: BotEvent[] }`
- `type BotEvent = { id: string; kind: string; actor: string; answers?: string; text?: string }`
- `type Sent = { msgId: string; chatId?: string; item?: number; at: number; trigger: 'fuera' | 'umbral'; state: 'enviando' | 'enviado' | 'sin_confirmar'; noted?: boolean }`
- `dueForward(questions: Question[], sent: Map<string, Sent>, items: BotItem[], away: boolean, thresholdMs: number, now: number): { msgId: string; trigger: 'fuera' | 'umbral' }[]`
  (recibe las preguntas ya filtradas por `answered`)
- `nextDeadline(questions, sent, away, thresholdMs, now): number | undefined`
- `linkedItem(msgId: string, items: BotItem[]): BotItem | undefined` (primera línea exacta) y
  `canAnswer(item: BotItem, sent: Sent | undefined): boolean` (exige `chatId` registrado igual).
- `ownerChoice(item: BotItem, question: Question): { body: string } | { rejected: 'sin_eleccion' | 'opcion_invalida' | 'multilinea' | 'largo' }`
  — solo eventos `owner` con `answers` igual al id del último `ask`; con opciones, solo el texto
  exacto de una de `question.options`.
- `botBrief(question: Question, project: string): string` — instrucciones y campos permitidos;
  la pregunta como dato citado, `--ask` hasta 139 caracteres y el texto completo en la
  descripción, una `--option` por opción o respuesta libre si no hay.
- [ ] Tests (líneas 1, 2 y 5 del Foco de revisión, más): umbral 0 → se reenvía; umbral 5 min → no
  a los 4, sí a los 5 desde `created_at`; con registro o ítem vinculado → no; un registro
  ilegible cuenta como enviado; `botBrief` no incluye `context` ni rutas.
- [ ] Implementar; `orca plugin test supervisar-orca --json`; commit `feat(supervisar-orca): add the bot relay logic`.

### Tarea 4a: E/S con Orca (en paralelo con la 3)
**Archivos:** `supervisar-orca/src/fuentes.ts`, `supervisar-orca/test/worker.test.ts`.
**Consume:** `BotItem`, `BotEvent` (Tarea 3, contrato escrito arriba).
- [ ] `runOrcaJson(orca, workspaceId, own, title, operation, commands: string[][]): Promise<unknown[]>`
  con el enmarcado base64 de `readFrames`, varios comandos en una terminal.
- [ ] `listBotItems(bot)` recorre `--all --limit 100 --cursor` hasta el final y falla entera si una
  página falla; `showBotItems(bot, numbers)`; `sendToBot(bot, msgId, brief)` devuelve el `chatId`
  según la Tarea 0; `noteBotItem(bot, item, reason)` con `--item <n> --type handoff`.
- [ ] Tests con `mockHost`; commit `feat(supervisar-orca): read and write bot items through Orca`.

### Tarea 4b: cableado (REQ-1 a 6, 9, 10)
**Archivos:** crear `supervisar-orca/src/bot-worker.ts`; modificar `worker.ts`, `protocol.ts`,
`orca-plugin.json`, `test/worker.test.ts`.
**Consume:** Tareas 1, 3 y 4a. **Produce:** request de panel `bot`
(`{ away?: boolean; retry?: string }` → `{ away: boolean; pending: { msgId: string; state: string; reason?: string }[] }`)
y el campo `bot` en `Snapshot`.
- [ ] Extraer el núcleo de `responder` a `answerQuestion(project, msgId, body, origin: 'panel' | 'bot')`;
  panel y bot comparten `sending` y `answered`; emite `panel.responder` o `bot.answer`, no los dos.
- [ ] Storage: `bot:sent:<msg_id>` (`enviando` antes de mandar; `sin_confirmar` si el ítem no
  aparece en 10 min, constante, o hubo corte antes de enviar; vuelve a `enviado` si el ítem
  aparece), `bot:done:<msg_id>` tras el `reply` (atajo: si falta y `estado` da `answered` con el
  mismo texto que la elección, se marca sin avisar al bot) y `bot:away`. Las marcas se borran
  cuando la pregunta dejó de estar abierta y su ítem está cerrado o no existe, con lectura completa.
- [ ] Lecturas: la lista completa solo cuando hay una pregunta sin registro para reenviar; por
  minuto, solo los ítems de envíos cuya pregunta sigue abierta, en una terminal por ciclo; `estado`
  del proyecto solo dentro de `answerQuestion`.
- [ ] Pregunta cerrada por otra vía con ítem abierto: `noteBotItem` una vez, marca escrita antes
  del aviso. [Pendiente del OK de Denis: también cuando Denis respondió en la PC sin tocar el ítem;
  ver «Decisión para Denis».]
- [ ] Logs: `bot.forward` (`msg_id`, `trigger`, `outcome`), `bot.answer` (`msg_id`, `outcome`,
  `code`), `bot.note` (`msg_id`, `reason`).
- [ ] Manifiesto: settings `botName` y `botThresholdMinutes`; `engines.orca` con la versión que
  trae ítems de bot (Tarea 0).
- [ ] Tests con `mockHost` para cada escenario del spec y las líneas 3 y 4 del Foco de revisión.
- [ ] `orca plugin test` y `orca plugin check`; commit `feat(supervisar-orca): relay questions to the bot and send owner choices`.

### Tarea 5: panel (REQ-6, 9)
**Archivos:** `supervisar-orca/src/panel.tsx`, `supervisar-orca/src/panel.check.ts`,
`supervisar-orca/test/panel.test.tsx`, `supervisar-orca/README.md`.
**Consume:** request `bot` y `Snapshot.bot` (Tarea 4b).
- [ ] Coordinación con `orq-responder-desde-panel` (run run_8b9858896110), que toca `panel.tsx`
  ~160-162 y el bloque Opciones ~224-250, `README.md:7` y `supervisar/orca-catalog.json`: arrancar
  sobre su rama ya mergeada o rebasear antes de los checks; el bloque nuevo va arriba de la lista;
  tests al final de `panel.test.tsx`; README en sección nueva al final; avisarle antes del catálogo.
- [ ] Botón «Fuera de la PC» con su estado; envíos sin confirmar con «Reintentar»; elecciones no
  enviadas y ítems sin chat registrado, con su motivo.
- [ ] Escenario de captura nuevo en `panel.check.ts`; tests del botón y del reintento.
- [ ] README: modo fuera, umbral, `botName`, costo.
- [ ] `orca plugin test` y `orca plugin check`; commit `feat(supervisar-orca): add the away toggle and bot status`.

## Orden y paralelismo
Tarea 0 primero (compuerta). Después, en paralelo: 1, 2, 3 y 4a. La 4b tras 1, 3 y 4a; la 5 tras
la 4b. Al final, prueba final de `supervisar` y prueba manual de Denis desde el celular.

## Decisión para Denis (enmienda al spec)
Fable: con umbral 0, una pregunta respondida en la PC deja su ítem «Needs you» para siempre. Para
que la lista del celular solo muestre lo vivo, el worker le avisa al bot una vez para que cierre
el ítem. Cuesta un despertar más por cada pregunta respondida en la PC. Si Denis no lo quiere,
queda como riesgo aceptado.
