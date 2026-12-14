# Plan: bot Supervisor de Orca para responder desde el celular
Estado: aceptado (msg_7f51c4e65b1d, opción a) · Spec: `intent/bot-supervisor/spec.md` (aceptado, d3179f4)

> **Para workers:** cada `### Tarea` es un paso de Orca; leé este plan y el spec. TDD: test que
> falla, código mínimo, test verde, commit. Checks del plugin: `orca plugin test supervisar-orca --json`
> y `orca plugin check supervisar-orca --json`; de la skill:
> `uv run --with pytest python -m pytest supervisar/tests -q -k "not Catalog"` (el catálogo fija el
> commit espejo y se actualiza en la Tarea 6) y `bash tests/supervisar-orca-copia.sh`.

**Objetivo:** el worker de `supervisar-orca` reenvía las preguntas abiertas al bot de Orca y
manda la elección que Denis hace en el ítem, sin que el bot responda nunca.

**Arquitectura** (decisiones de Fable, 2026-12-13): como el vigía, `src/bot.ts` puro (qué
reenviar, vínculo, elección), `src/bot-worker.ts` con storage, envíos y lectura de ítems, y la E/S
en `fuentes.ts`. `worker.ts` llama a `bot-worker` después de `vigilar`, dentro del mismo `read()`
(un solo ciclo; el tick del minuto es `read()` entero), toma el menor de los dos plazos y registra
el request `bot`. La regla de primera respuesta válida vive en `estado` (canónico en
`supervisar/skills/supervisar/scripts/`, copiado al plugin) y en `SKILL.md`.

**Stack:** TypeScript del plugin de Orca (`orca/worker`, `orca/testing`), Python 3 (`estado` y el
lector de ítems).

## Restricciones globales
- Bot por defecto `Supervisor` (setting `botName`), en `claude-sonnet-5-5`; umbral
  `botThresholdMinutes`, entero, 0–1440, por defecto 0; modo fuera en storage (`bot:away`),
  arranca apagado.
- El bot solo publica y cierra ítems; nunca manda `reply` ni escribe a orquestadores o supervisores.
- Al bot le llegan solo `msg_id`, proyecto, pregunta y opciones (REQ-7); los avisos llevan un
  motivo de la lista fija `respondida`, `reemplazada`, `caida`, `conflicto`, `multilinea`, `largo`,
  `opcion_invalida`, `fallo_envio`, nunca texto de otra respuesta ni de Denis.
- Primera línea exacta de la descripción del ítem: `Mensaje original: <msg_id>`. Alcanza para no
  reenviar; para responder hace falta además el chat registrado en su `Sent`, que sale de Orca y nunca de
  texto del bot, y que el último `ask` del ítem (`prompt` y botones) y la descripción completa sean los que el
  worker mandó (concilio 2026-12-13: dos preguntas iguales de proyectos distintos en el mismo chat). Sin chat registrado, el worker no responde: el panel lo muestra.
- Respuesta válida en `estado` y `SKILL.md`: con opciones, el rótulo solo (`a`, `1`), `rótulo)`,
  `rótulo) …`, el rótulo seguido de `—`, `–`, `-`, `:`, `.` o `,` (no `a + c` ni `a en …`) o el
  texto exacto de una opción, comparando rótulos sin mayúsculas y con espacios
  recortados; sin opciones, cualquier texto. El worker es más estricto: con opciones manda solo
  el texto exacto de una de `question.options`. Cuerpo: una línea, hasta 500 caracteres, sin
  caracteres de control (una sola función para panel y bot).
- Elección del dueño: vale el primer evento `owner` con `answers` igual al id del último evento
  con `ask`, en orden de evento; los siguientes se ignoran. Cada evento procesado se guarda con su
  resultado y no se reprocesa.
- Ante incertidumbre (envío o respuesta sin confirmar) no se repite solo: el panel lo muestra y
  Denis decide.
- Avisos al bot y borrado de marcas solo con lectura completa del proyecto (si `estado` de ese
  proyecto falla, no se avisa ni se borra nada).
- Inicio del bot (REQ-12, Fable 2026-12-13 20:15): todas las preguntas van al Inicio con `--chat
  <id> --type handoff --subject <msg_id>`; nunca `--chat new`, nunca `question`. El id sale de
  `homeChat`, leído antes de cada tanda de envíos, y cada `Sent` lo guarda como `chatId` antes del
  envío. Storage `bot:chat = { id, count }`. Sin registro, con `count` ≥ `QUESTIONS_PER_CHAT = 12`
  (`shortcut:` medido en la 0b, 3,3 mil por pregunta corta sobre 103 mil de base; cuenta preguntas,
  no lo que Denis converse en el Inicio; si un Inicio pasa de 150 mil, bajarlo) o con el pedido de
  «Reiniciar chat del bot» (guardado aparte, `bot:restart`), el worker corre `orca bot new-chat --bot
  <bot>`, vuelve a leer `homeChat` (haya funcionado o no) y registra ese Inicio con `count` 0. Antes
  de contar, si el id del Inicio no es el del registro, se adopta con `count` 0 sin reiniciar. El
  reinicio espera si algún `Sent` está `enviado` sin ítem dentro de su plazo de 10 min, y el
  automático (primera vez y `count`) además si el Inicio tuvo actividad (`lastActivityAt`) en los
  últimos 5 min: así no corta una conversación de Denis ni descarta correo sin leer (el reinicio lo
  descarta). Si el reinicio falla, la pregunta sale al Inicio que se leyó después y se reintenta en
  la tanda siguiente. Un envío a un Inicio que ya no es el vigente (carrera con un reinicio ajeno)
  queda `envio_sin_confirmar`, sin reenvío (riesgo aceptado, igual que un aviso `noteBotItem` sin
  leer descartado por un reinicio: su ítem ya está cerrado en `estado`). Un ítem solo se vincula si su evento `made` trae como `title` y
  `description` los enviados (sin contar el espacio final) y no tiene ningún evento `edited`
  (`shortcut:` cualquier edición lo descarta; si el bot reedita sin cambiar el texto, comparar
  `fields.description.to`). Las pruebas (también la final) usan el Inicio. El worker nunca abre ni
  cierra chats; los ítems del Inicio anterior se siguen respondiendo y avisando por `--item`.
- Envío al bot (compuerta del paso 0, Fable 2026-12-13): el
  botón de cada opción es `optionButton(opción)` y la elección vale solo por igualdad exacta con
  ese botón (el `body` es la opción completa). Orca 1.4.306 (paso 0 y 0b; hoy 1.4.309, `engines.orca` ≥ 1.4.306): botón ≤150, 8 opciones, `|` parte el
  botón. El `chatId` sale solo de `homeChat`, nunca de `item.chat.id`.
- Terminales temporales con títulos que empiezan con `Supervisar · ` (`estado` los ignora todos).
- `dryRun` frena solo al vigía. Sin dependencias nuevas. Logs JSON con `orca.log`, un evento por
  operación, sin cuerpos de preguntas ni respuestas.

## Contrato compartido (lo commitea el orquestador en `src/protocol.ts` antes de lanzar 3 y 4a)
- `type BotEvent = { id: string; kind: string; actor: string; ask?: { prompt: string; labels: string[] }; answers?: string; text?: string; textLength?: number }`
- `type BotItem = { number: number; status: string; chatId: string; description: string; events: BotEvent[] }`
  (`status` cerrado es `done` o `canceled`; `description` es la primera línea en `list` y completa en `show`; `events` es
  `[]` en `list`)
- `type Reason = 'respondida' | 'reemplazada' | 'caida' | 'conflicto' | 'multilinea' | 'largo' | 'opcion_invalida' | 'fallo_envio'`
- Mapeo desde `orca bot item … --json` (en `show`, `result.item` y `result.events` vienen como
  hermanos): `id` ← `event.id`; `kind` ← `event.kind`; `actor` ←
  `event.actor.kind`; `ask` ← de `event.data.ask.questions`, solo si hay exactamente una: `{ prompt, labels }` con
  los `label` de sus `options` en orden; con otra cantidad, `{ prompt: '', labels: [] }`; `answers` ← `event.data.answers`; `text` ←
  `event.data.text`, o `textLength` sin `text` si pasa de 500 caracteres. `number` ← `item.number`;
  `status` ← `item.status`; `chatId` ← `item.chat?.id ?? ""`; `description` ← `item.description ?? ""`: en `list` solo la primera línea, en `show` completa (hay ítems con `description: null`).

## Foco de revisión
1. Un ítem cuya descripción nombra un `msg_id` que el worker no le mandó a ese chat, o cuyo último
   `ask` o descripción completa no son los que el worker mandó para ese `msg_id`: no se envía nada.
2. Una elección del dueño que no responde al `ask` publicado (comentario suelto), o una segunda
   elección que corrige la primera: no se envía nada más.
3. Reinicio del plugin entre `storage.set` y el envío, o entre el `reply` y su marca: ni ítem ni
   respuesta duplicados, ni aviso al bot por la propia respuesta.
4. Lista de ítems que crece, lote truncado, lectura de ítems fallida o `estado` de un proyecto
   ilegible: no se envía, avisa ni borra nada hasta leer todo, y el sondeo sigue.
5. Respuesta libre multilínea o de más de 500 caracteres: se conserva y se avisa, sin cortar.
6. Texto escrito a mano que empieza con un rótulo válido («a) pero sin el paso 2»), o un botón que
   el bot alteró: `opcion_invalida`, nunca la opción limpia.
7. Dos preguntas con las mismas opciones en el mismo chat y el bot publica la segunda sobre el ítem
   de la primera, o reescribe con la segunda el ítem de la primera (antes o después de la elección,
   también si las dos salieron antes de que existiera el ítem): la elección nunca va a la segunda.
8. Reinicio del Inicio, propio o ajeno, con ítems abiertos en el anterior: su elección se manda, y
   ninguna pregunta tiene un segundo envío automático.

---

### Tarea 0: prueba previa (compuerta)
Resultado (2026-12-13, task_f6825c69a743): pasan 1, 2, 3, 7 y 9; falla 5 (botón ≤150) y 4 y 6
quedan sin verificar. Fable decidió `optionButton` y `findBotChat` (cambios ya en este plan) y que
3 y 4a arrancan. Las verificaciones 4, 5 y 6 pasan a la corrida corta (Tarea 0b), que frena el
cierre de la 4b.

Sin código en el repo. Un worker, con Denis tocando el celular cuando el orquestador se lo pida.
Si una verificación marcada **(frena)** falla, el orquestador consulta al arquitecto antes de
lanzar las Tareas 3 y 4a. Ya verificado por Fable en Orca 1.4.306 desde fuera del chat del bot:
`list` y `show` corren, los eventos tienen la forma del contrato y `data.text` es el rótulo tocado
en una opción de 40 caracteres; alcanza con repetirlo desde la terminal temporal.
- [ ] `orca bot list`: el bot corre en `claude-sonnet-5-5`.
- [ ] Desde una terminal temporal, mandar a `bot:Supervisor` con `--chat new --type handoff --json`,
  un asunto con el `msg_id` y el brief tal como lo mandaría el worker: multilínea, con acentos, en
  base64 y por `--body-file -`. **(frena)** Aparece un ítem «Needs you» con la primera línea
  exacta. Si `handoff` no lo publica, repetir con `--type question` y anotarlo.
- [ ] **(frena)** El id del chat sale de Orca: de la salida `--json` del envío o de `orca bot chats`
  por el título.
- [ ] **(frena)** Con el ítem abierto, Denis toca una opción: `show --json` trae el evento del dueño
  con `data.answers` igual al id del evento con `ask` y `data.text` igual a la opción.
- [ ] **(frena)** Una opción de unos 300 caracteres con backticks, comillas y acentos vuelve entera
  en `data.text`. Si no, la alternativa es `--option '<rótulo> | <texto>'` y mapear el rótulo.
- [ ] Un ítem sin opciones (Denis escribe) y uno con opciones sin separar (`options: []` con
  `options_text`): anotar qué llega en `data.text`.
- [ ] Paginación: `orca bot item list --bot Supervisor --all --limit 1 --json` y el cursor; que
  corra `--chat <id>`.
- [ ] Si llega `agent.status.changed` al despertar el bot. Si el bot cerró el ítem, y en cuánto.
- [ ] `--item <n> --type handoff` con un motivo de la lista fija: el bot lo anota y cierra el ítem.
- [ ] `worker_done` entrega los JSON relevantes (sin datos personales) y el texto exacto del brief
  y del aviso que funcionaron: la Tarea 3 los usa tal cual.

### Tarea 0b: corrida corta con `optionButton` (frena el cierre de la 4b)
Resultado (2026-12-13, task_bfa51af0d9f1 y task_3a251de27119): pasan (a), (c), (d) y (e); lo escrito a
mano también trae `data.answers`, así que vale una sola regla de elección; el `Tip` no se
reprodujo. Contexto del bot: 103 k tras la primera pregunta, ~3,3 k por pregunta entre publicar y
cerrar. Orca trunca el título del chat con `…` y el bot agrega un salto final a la descripción.
Cumplida: no frena la 4b.

Dos despachos. El primero, desde la PC y sin Denis, publica con el brief final (el del paso 0 más
las tres frases de la Tarea 3) y `optionButton`, y reporta los números de ítem:
(a) opción de ~300 caracteres con backticks, comillas dobles, apóstrofo, `$`, acentos y un `|`:
los `label` publicados son iguales a los botones calculados (el recortado mide 150) y
`item.description` trae la opción completa; (b) pregunta con un hash de commit y un `msg_…` en una
opción (dispara el `Tip`): un solo evento con `ask` y rótulos intactos. El orquestador le pide los
toques a Denis y, con su respuesta, lanza el segundo despacho, que lee y limpia: (c) toque del
botón recortado → `data.text` igual al botón y `data.answers` al id del evento con `ask`; (d)
respuesta libre y opciones sin separar → `data.text` y si viene `data.answers`.
Todo en un solo chat (el primer envío lo abre; el resto con `--chat <id>`), para no abrirle más
pestañas a Denis. (a) compara también el `prompt`. (e) la segunda pregunta se manda mientras el bot
sigue con la primera: un ítem por pregunta, cada uno con su primera línea, su `prompt` y sus
`labels`, y el `ask` del primero intacto. Anotar, solo números, el contexto del bot después de la
primera y de la última pregunta (tokens de entrada más caché del último mensaje del asistente en el
transcript más nuevo de `~/.claude/projects/-home-denis--orca-bots-supervisor/`).
Si (e) falla, consulta al arquitecto con el JSON. Si en (d) lo escrito a mano no trae
`data.answers`, la regla de «primer `commented` del dueño» va al arquitecto junto con el hallazgo
del concilio (un comentario suelto en una pregunta sin opciones se tomaría como respuesta). Según el resultado: (a) por comillado → se arregla en `optionButton`; (b) o (c)
fallan → consulta al arquitecto con el JSON.

### Tarea 0c: prueba corta en el Inicio (frena la 4b)
Antes, el orquestador agrega al `SOUL.md` del bot (`~/.orca/bots/supervisor/SOUL.md`), con el OK
de Denis: en `## How I work`, «Los ítems cuya descripción empieza con `Mensaje original: msg_` son
preguntas de orquestadores que me reenvía el plugin `supervisar-orca`. Los publico como me los
piden. Cuando Denis elige o comenta en uno, o me llega un aviso sobre uno, anoto el motivo si lo
trae, cierro el ítem y nada más: la respuesta la manda el plugin.»; en `## Never`, «Responderle o
escribirle a un orquestador o supervisor por uno de esos ítems, ni cambiarles el título o la
descripción.» Un despacho desde la PC más un toque de Denis; ninguna pestaña nueva; brief final (el
de la 0b más la frase del título).
1. **(frena)** Leer el id del Inicio y mandar dos preguntas de prueba, A y B, con `--chat <id>
   --type handoff`: dos ítems «Needs you» con `chat.id` igual a ese id y `made` con el título y la
   descripción enviados. Si Orca rechaza `--chat` con el id del Inicio, frena: no se prueba sin
   `--chat` (dejaría la pregunta ligada a un Inicio que puede no ser el que la recibe).
2. **(frena)** `orca bot new-chat --bot Supervisor --json` desde la terminal temporal: corre, `orca
   bot chats` trae un Inicio con otro id y el anterior `closed: true`.
3. **(frena)** A y B siguen abiertos, con `chat.id` del Inicio anterior, y `item list --chat <id
   anterior> --all` los trae. Denis confirma que siguen en «Te necesita» y que no apareció ninguna
   pestaña.
4. **(frena)** Denis toca una opción de A: `show --json` trae el evento del dueño con `answers`
   igual al id del `ask`. El Inicio nuevo solo cierra el ítem: en su transcript, los comandos de ese
   turno (solo nombres) no incluyen `orchestration send` ni `reply`, ni `item set` de título o
   descripción.
5. **(frena)** Aviso `--item <B> --type handoff` con motivo `respondida`: llega al Inicio nuevo, el
   bot anota el motivo y cierra B, sin escribirle a nadie.
6. Anotar, solo números, el contexto del Inicio nuevo en su primera llamada y después de 4 y 5.
Si falla 2, la alternativa es pedirle el reinicio al bot por `handoff` y vuelve al arquitecto; si
en 4 o 5 el bot le escribe a alguien, también.

### Tarea 1: primera respuesta válida y títulos en `estado` (REQ-11)
**Archivos:** `supervisar/skills/supervisar/scripts/estado` (`questions` y el filtro de títulos
de ~línea 373), `supervisar/tests/test_estado.py`, copia idéntica en `supervisar-orca/scripts/estado`.
**Contrato con la Tarea 4b:** `closed_questions[…].answers`, `supervisor_answers` y `tab_answers`
siguen con el texto crudo, uno por rótulo distinto (`worker.ts:225` toma `answers.length > 1` como
conflicto; `test_estado.py:609` espera `["a) CSV"]`). `bot-worker` no lee `supervisor_answers` ni `tab_answers` (descartar-conflictos los reemplaza): de un conflicto usa solo `{ closed: 'conflict' }` de `answerQuestion`.
- [ ] Tests que fallan: `test_respuesta_ambigua_no_cierra` (`Re:` "no sé" a `a) sí · b) no` → sigue
  abierta); `test_misma_opcion_distinto_texto_no_es_conflicto` (`a` y `A) sí, dale` → `answered`,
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
- [ ] pytest. Commit `docs(supervisar): apply the first valid answer`.

### Tarea 1b: opciones con botón en otras formas (REQ-11)
Pedido de Denis (23:40, vía supervisor, msg_0bee494e4baa): `msg_d5ae8a761553` llegó con
«opciones: a (aprobada), b (con cambios: decí cuáles)» y `estado --json` dio `options: []`, así
que ni el panel ni el bot muestran botones.
**Archivos:** `supervisar/skills/supervisar/scripts/estado` (`question_fields`) y su copia
`supervisar-orca/scripts/estado`, `supervisar/tests/` (tests de `estado`), `supervisar/skills/supervisar/SKILL.md`.
- [ ] `question_fields` reconoce también `a (texto)` → `a) texto` (paréntesis anidados dentro del
  texto se conservan; un `(recomendada)` sigue siendo marca, no texto) y la lista suelta `a, b, c`
  (o `1, 2, 3`) → `a)`, `b)`, `c)` sin texto. Las demás reglas no cambian: rótulos consecutivos
  desde `a` o `1`, y si no cumple, `options: []` con `options_text`. Tests: el cuerpo de
  `msg_d5ae8a761553`; `a, b, c`; `a (x (y)), b (z)`; `a (recomendada), b` → `a` recomendada;
  `a, c` → sin opciones; las formas de hoy siguen igual; `answer_label` acepta `a` para `a)`.
- [ ] `SKILL.md`, tabla del paso 2: `opciones: a) <texto> · b) <texto> · …`.
- [ ] `uv run --with pytest python -m pytest supervisar/tests -q -k "not Catalog"`, `bash tests/supervisar-orca-copia.sh`
  y `orca plugin test`; commit `fix(supervisar): read options written as "a (text)" or a bare list`.

### Tarea 3: lógica pura del relé (REQ-1 a 4, 7, 10)
**Archivos:** crear `supervisar-orca/src/bot.ts` y `supervisar-orca/test/bot.test.ts`.
**Consume:** el contrato compartido y el brief y el aviso de la Tarea 0. **Produce:**
- `type Sent = { msgId: string; project: string; chatId?: string; item?: number; at: number; trigger: 'fuera' | 'umbral'; state: 'enviando' | 'enviado' | 'envio_sin_confirmar'; choiceEventId?: string; answer?: 'respondiendo' | 'respondida' | 'respuesta_sin_confirmar' | 'rechazada'; reason?: Reason; noted?: boolean; closedAt?: number }`
  (ya integrado; la 4b cambia `relayChat` y `RelayChat` para el Inicio)
- `dueForward(questions: Question[], sent: Map<string, Sent>, items: BotItem[], away: boolean, thresholdMs: number, now: number): { msgId: string; trigger: 'fuera' | 'umbral' }[]`
  (recibe las preguntas ya filtradas por `answered`)
- `nextDeadline(questions, sent, away, thresholdMs, now): number | undefined` — el menor entre
  los umbrales pendientes y `now + 60_000` si alguna pregunta con marca sigue abierta.
- `type RelayChat = { subject: string; at: number; first: string; id?: string; count: number }` y
  `relayChat(chat: RelayChat | undefined, found: { id: string; open: boolean } | undefined, now: number): { use: string } | { create: true } | { wait: true }`
  — las cuatro causas de chat nuevo de las Restricciones globales; sin `id` antes de 10 min → `wait`.
- `linkedItem(msgId: string, items: BotItem[], chatId?: string): BotItem | undefined` (primera línea
  exacta; el de menor número; con `chatId`, solo entre los de ese chat) y
  `canAnswer(item: BotItem, sent: Sent | undefined): boolean` (exige `chatId` registrado igual).
- `ownerChoice(item: BotItem, question: Question, brief: { ask: string; buttons: string[]; description: string }, processed: string | undefined): { eventId: string; body: string } | { eventId?: string; rejected: 'sin_eleccion' | 'opcion_invalida' | 'multilinea' | 'largo' } | undefined`
  — sin `ask`, o sin evento `owner` con `answers` igual al id del último `ask` → `sin_eleccion` sin
  `eventId`; con elección del dueño, si el último `ask` no tiene `prompt === brief.ask` y `labels`
  iguales en orden a `brief.buttons`, o la descripción difiere de `brief.description` (comparando ambas con `trimEnd()`: el bot
  agrega un salto de línea final, prueba 0b), →
  `opcion_invalida` con ese `eventId` (sin elección, `sin_eleccion`); si no, primer evento `owner` con `answers` igual al id del
  último evento con `ask`; `undefined` si ese
  evento ya es `processed`; `textLength` → `largo`; vacío o con caracteres de control → `multilinea`.
  Con opciones, vale la opción `i` con `optionButton(question.options[i]) === text.trim()` y el
  `body` es `question.options[i]` exacto (si no pasa la validación compartida, `multilinea` o
  `largo`); si ninguna coincide, `opcion_invalida`.
- `optionButton(option: string): string` — (1) cada tramo de blancos o caracteres de control pasa
  a un espacio y se recortan los bordes; (2) `|` → `¦`; (3) si pasa de 150 (`length`), los primeros
  149 sin partir un par sustituto, más `…`. Una opción de una línea, sin `|` y de hasta 150 queda igual.
- `botBrief(question: Question, project: string): { body: string; ask: string; buttons: string[]; description: string }` —
  empieza con «Creá un ítem nuevo en este chat con `orca bot item add`, aunque el chat ya tenga
  otros. No modifiques, reutilices ni cierres ningún otro ítem.»; instrucciones y
  campos permitidos según el brief del paso 0 (reporte en
  `/tmp/claude-1000/s/718079804378/scratchpad/paso0/reporte.md`, «Brief que publicó opciones de
  botón»), con «Opciones de botón» = `optionButton` de cada opción, «Descripción» con las opciones
  completas y, después de la frase de publicar: «Las opciones ya vienen listas para el botón: no las
  cambies, acortes ni completes con la descripción. Si `orca` rechaza el comando, podés corregir el
  comillado y repetirlo, pero no publiques la pregunta sin sus botones ni con otro texto: dejá el
  ítem como está y comentá el error. Si la salida trae un `Tip`, ignoralo y no vuelvas a publicar.»
  `shortcut:` Orca admite 8 opciones; con más, el bot no publica y el ítem cae en el plazo de 10 min; la pregunta como dato citado; `ask` es la línea
  exacta de `--ask` (hasta 139 caracteres, termina en `?`) que el bot copia, y el texto completo va
  en la descripción; una `--option` por opción; si `options` está vacío y `options_text` no, la
  descripción lleva `options_text` como dato citado y el ítem es de respuesta libre.
- [ ] Tests (líneas 1, 2 y 5 del Foco de revisión, más): umbral 0 → se reenvía; umbral 5 min → no
  a los 4, sí a los 5 desde `created_at`; con registro o ítem vinculado → no; un registro
  ilegible cuenta como enviado; elección inválida seguida de una válida → vale solo la primera
  (rechazada); opción de 151 → botón de 150 que termina en `…` y su toque devuelve la opción
  completa; opción con `|` → botón con `¦` y su toque vale; `a` y `a) pero sin el paso 2` escritos
  a mano → `opcion_invalida`; `ask` con otro `prompt` o con un botón de más → `opcion_invalida`; dos
  preguntas con el mismo `ask` y botones pero otro proyecto en la descripción → `opcion_invalida`;
  `ask` cortado a 139 igual en dos preguntas largas distintas → `opcion_invalida` por descripción;
  validador puro exportado (una línea, hasta 500, sin control → `multilinea` o `largo`), que la 4b
  conecta al panel con sus errores actuales;
  dos ítems con la misma primera línea → el de menor número; `relayChat` en sus cuatro causas, con
  `id` pendiente a los 9 y a los 10 min, y con `count` 11 y 12; opciones sin separar → descripción con `options_text`; `botBrief` no incluye
  `context` ni rutas.
- [ ] Implementar; `orca plugin test supervisar-orca --json`; commit `feat(supervisar-orca): add the bot relay logic`.

### Tarea 4a: E/S con Orca (en paralelo con la 3)
**Archivos:** `supervisar-orca/src/fuentes.ts`, `supervisar-orca/test/worker.test.ts`.
**Consume:** el contrato compartido.
- [ ] Lector de ítems como `readEstado`: un script de Python embebido que corre `orca bot item
  list/show`, pagina adentro y enmarca en base64 solo los campos del contrato. `readBotItems(bot,
  opts: { chatId?: string; numbers?: number[]; all?: boolean }): Promise<{ items: BotItem[]; missing: number[] }>`:
  un `show` con `error.code: "not_found"` va a `missing` sin fallar el lote; cualquier otra falla
  de página o de `show` falla entero, y `output_too_large` si el marco supera el límite.
  `shortcut:` la lista completa crece con el historial; cortar al pasar el `created_at` de la
  pregunta más vieja sin registro cuando pese.
- [ ] `sendToBot(bot, subject, brief, chat: 'new' | string): Promise<void>` manda el brief en
  base64 por `--body-file -` con `--chat <chat> --type handoff` y lanza si el envío falla;
  `findBotChat(bot, subject): Promise<{ id: string; open: boolean } | undefined>` en el lector:
  exactamente un chat de `orca bot chats --bot <bot> --all --json` cuyo `title` termina con el asunto
  o, si termina en `…`, cuyo `title` sin el `…` es prefijo de `your owner's agent: <asunto>` (Orca trunca;
  prueba 0b) (cero o más de uno → `undefined`), enmarcando solo `id` y `closed` (`shortcut:` `chats` no pagina); `noteBotItem(bot, item, reason: Reason)` con `--item <n> --type handoff`.
- [ ] Tests: una página de 100 ítems con descripciones de 2 kB entra; un ítem con `description: null`
  y `show` con eventos hermanos se mapean; un número inexistente vuelve en `missing`; dos chats con el mismo final → `undefined`; chat cerrado → `open: false`; evento con dos
  preguntas en `ask` → `{ prompt: '', labels: [] }`; un marco que supera el
  límite falla entero con `output_too_large`; una página fallida falla todo. Commit
  `feat(supervisar-orca): read and write bot items through Orca`.

### Tarea 4b: cableado (REQ-1 a 6, 9, 10)
**Archivos:** crear `supervisar-orca/src/bot-worker.ts`; modificar `bot.ts` y `fuentes.ts` (cambios de abajo sobre lo integrado en 3 y 4a), `worker.ts`, `protocol.ts`,
`orca-plugin.json`, `test/worker.test.ts`, `src/panel.check.ts` (fixtures).
**Consume:** Tareas 1, 3 y 4a. **Produce:** request de panel `bot`
(`{ away?: boolean; retry?: string; newChat?: true }` → `{ away: boolean; pending: { msgId: string; state: 'envio_sin_confirmar' | 'respuesta_sin_confirmar' | 'rechazada' | 'sin_chat'; reason?: Reason }[] }`)
y el campo opcional `bot?` en `Snapshot`.
- [ ] Extraer el núcleo de `responder` a `answerQuestion(project, msgId, action: 'reply' | 'resuelta', body, origin: 'panel' | 'bot')`,
  que devuelve `{ ok: true } | { busy: true } | { closed: <motivo de estado> | 'conflict' | undefined; answers: string[] }`
  y lanza solo ante fallas: `msgId` en `answered` → `{ closed: 'answered', answers: [] }`; en
  `sending` → `{ busy: true }` (el bot difiere sin consumir la elección); el panel convierte esos
  resultados en los mismos errores que hoy (`already_answered`, `send_in_progress`); el panel arma sus mensajes como hoy (`worker.test.ts:406-438`). Panel
  y bot comparten `sending` y `answered`; emite `panel.responder` o `bot.answer`, no los dos.
- [ ] En `bot-worker`, mapeo a `Reason`: `answered`/`resolved` → `respondida`;
  `replaced`/`superseded` → `reemplazada`; `fallen`/`missing_tab`/`closed`/`archived` y sin
  `closed_question` (caídos) → `caida`; `conflict` → `conflicto`.
- [ ] Inicio (Restricciones globales), sobre lo integrado: en `bot.ts`, `RelayChat = { id: string;
  count: number }` y `relayChat(chat, home: { id: string; lastActivityAt: number } | undefined, awaitingItem:
  boolean, restartRequested: boolean, now: number): { use: string; adopt?: true } | { restart: true }
  | { wait: true }`, en este orden: sin `home` → `wait`; registro con otro id → `use` con `adopt`
  (también si tenía 12); pedido manual → `restart`, o `wait` con `awaitingItem`; sin registro o
  `count` ≥ 12 → `restart`, o `wait` con `awaitingItem` o actividad en los últimos 5 min; si no,
  `use`. Tests de esas ramas, con `count` 11 y 12, actividad a los 4 y 5 min y reinicio ajeno sobre
  un registro con 12 → adopta sin reiniciar, en lugar de los de las cuatro causas y
  del `id` pendiente; `Sent` sin `chatSubject`. En `fuentes.ts`, `findBotChat` pasa a
  `homeChat(bot): Promise<{ id: string; lastActivityAt: number } | undefined>` (la única fila
  abierta de `orca bot chats --bot <bot> --json` con `home: true` y `homeOf: "owner"`; cero o más de
  una → `undefined`), `restartHome(bot):
  Promise<void>` con `orca bot new-chat --bot <bot> --json`, que lanza si falla, y `sendToBot` sin
  `'new'`. Tests: un Inicio → su id; ninguno, cerrado o dos → `undefined`; `restartHome` que falla.
- [ ] Envíos: `bot:sent:<msg_id>` (un `Sent` con su `project` y el `chatId` del Inicio al que va) en
  `enviando` antes de `sendToBot`. `homeChat` se lee antes de cada tanda; si falla, no se envía ni
  se reinicia. Al arrancar, un `enviando` es `envio_sin_confirmar`; un `enviado` sin ítem, o con
  ítem cuyo último `ask` o descripción completa (`trimEnd()`) no coincide con lo enviado, a los 10 min (constante) también, y vuelve a
  `enviado` si el ítem aparece. Un solo envío automático. `retry` valida el `msg_id`, lee la lista
  completa, verifica que la pregunta siga abierta y recién entonces envía.
- [ ] Respuestas: antes del `reply`, guardar `choiceEventId` y `answer: 'respondiendo'`; después,
  `respondida`. Al arrancar, un `respondiendo` con la pregunta `answered` en `estado` es
  `respondida`; con la pregunta abierta, `respuesta_sin_confirmar` (no se repite). Una pregunta
  cerrada sin `choiceEventId` propio la respondió otro. Un rechazo o `fallo_envio` se guarda con
  `reason` y no se reintenta.
- [ ] Lecturas, dentro de cada `read()` y sobre su snapshot: lista completa (`all: true`, con los cerrados: de ella sale lo que mira `dueForward`) solo cuando hay una
  pregunta sin registro para reenviar o un `retry`; por chat (con `all: true`, que trae también los cerrados) mientras falte el número de ítem;
  `show` de todo ítem con marca viva, esté o no abierta su pregunta. `answerQuestion` relee el
  proyecto antes de responder, como hoy `responder`.
- [ ] Cierres y marcas: `closedAt` es cuándo el worker vio cerrada la pregunta por primera vez,
  con lectura completa del proyecto. Una elección en la app sobre una pregunta cerrada por otra
  vía → `noteBotItem` con su motivo una vez, marca escrita antes del aviso. También al ver cerrada
  por otra vía una pregunta cuyo ítem sigue abierto (Denis aprobó el cierre sin elección).
  En cada ítem se procesa primero su elección o su aviso y recién después se evalúa el borrado
  (un ítem ya `done` puede traer una elección del dueño). La marca se borra solo con la pregunta
  ya cerrada en `estado` y el ítem cerrado o en `missing`, o a las 24 h de `closedAt` (constante).
  Un ítem en `missing` con la pregunta abierta pasa a `envio_sin_confirmar`.
- [ ] Fallas y plazos: `bot-worker` atrapa sus fallas como `vigilar` (no rechaza `read()` ni cambia
  el snapshot) y devuelve `nextDeadline`; `worker.ts` programa el menor con el del vigía y, si la
  lectura falla, `now + 60_000` mientras la última lectura buena dejó preguntas con marca abiertas;
  prender `away` dispara una lectura inmediata.
- [ ] Vínculo por `made` (Fable, 2026-12-13): en `protocol.ts` y `fuentes.ts` (ya integrados),
  `BotEvent.description?: string` con `data.description` del evento `made`, validado como string en
  `bot_event` (si no, `invalid_output`). En `bot.ts`: la comparación de `ask` y descripción sale de
  `ownerChoice` a un predicado exportado que usan `ownerChoice` y el plazo de 10 min (para un ítem
  sin elección), y suma: el `made` trae la descripción enviada (`trimEnd()`) y como `title` el
  título del brief, y no hay ningún `edited`; `BotEvent.title?: string` desde `data.title` del
  `made`, como `description`. El brief fija el título: «Usá como título exactamente el valor de
  «Título»», con «Título» = `ask` en los datos citados. `linkedItem` pasa a devolver el ítem de
  menor número entre los del chat del `Sent`
  que cumplen el predicado; si ninguno cumple, el de menor número para mostrar el motivo, y una sola
  elección por `msg_id` (concilio 2026-12-13). `fuentes`: `show` recorre todas las páginas de
  eventos con `--after <último id>` hasta que no queden (un show de más de 50 eventos trae la
  elección y un `edited` posteriores); `QUESTIONS_PER_CHAT = 12`; en `botBrief`, la tercera frase pasa a «Usá como descripción
  el valor de «Descripción», conservando sus saltos de línea, en ese mismo `orca bot item add`;
  después no cambies el título ni la descripción.» Tests: reintento con un primer ítem inválido y uno válido → vale el válido; ítem con `made.title`
  de otra pregunta → no vale; `show` con 60 eventos y la elección en el 55 → se lee; `made` de otro
  mensaje con descripción actual, `ask`, botones y elección de la pregunta, las dos enviadas antes
  de que existiera el ítem → nada a esa pregunta, `opcion_invalida`; `made` correcto y un `edited`
  (ida y vuelta) → no vale; `made` sin `description` → no vale; `made` que difiere solo en el salto
  final, sin `edited` → vale; segunda pregunta igual enviada después de respondida la primera y el
  ítem de la primera reescrito → nada se envía y `envio_sin_confirmar` a los 10 min; `fuentes`:
  `made` con `data.description` → `description`, no string → `invalid_output`.
- [ ] `sin_chat` queda para un ítem con esa primera línea fuera del chat de su `Sent`. `newChat`
  guarda `bot:restart`, que se borra al reiniciar.
- [ ] Logs: `bot.chat` (`outcome`: `restarted`, `adopted` o `restart_failed`; `reason`: `first`,
  `count` o `manual`), `bot.refresh` por ciclo (`outcome`, pendientes, y `operation` y `code` si falla),
  `bot.forward` (`msg_id`, `trigger`, `outcome`), `bot.answer` (`msg_id`, `outcome`, `code`),
  `bot.note` (`msg_id`, `reason`).
- [ ] Manifiesto: settings `botName` y `botThresholdMinutes`; `engines.orca` con la versión que
  trae ítems de bot (Tarea 0).
- [ ] Tests con `mockHost` para cada escenario del spec, las líneas 3 y 4 del Foco de revisión,
  reinicio con `respondiendo`, proyecto ilegible, pregunta cerrada en la PC y elección en la app
  una hora después → un aviso `respondida`, a las 25 h → marca borrada sin aviso, lectura de
  ítems fallida seguida de una buena → la elección se manda una vez, ítem ya `done` en la primera
  lectura → su elección se procesa, respuesta del panel en curso → el bot difiere y responde o
  avisa en la lectura siguiente, reintento → va al Inicio vigente y el `Sent` toma ese `chatId`; dos preguntas → un `new-chat`
  antes de la primera y las dos con el mismo `--chat <id>`; decimotercera → reinicio antes de
  enviarla, y la elección de un ítem del Inicio anterior se manda; decimotercera con una enviada sin
  ítem → espera; Inicio con otro id → se adopta sin reinicio; `newChat` → reinicio antes de la
  siguiente; reinicio que falla → la pregunta sale al Inicio releído; reinicio → `Sent.chatId` y
  `--chat` con el id releído, nunca el anterior; Inicio con actividad hace 4 min → no se reinicia
  solo; envío al id de un Inicio reemplazado → `envio_sin_confirmar` sin reenvío; falla de `homeChat` → no se envía ni se
  reinicia.
- [ ] `orca plugin test` y `orca plugin check`; commit `feat(supervisar-orca): relay questions to the bot and send owner choices`.

### Tarea 5: panel (REQ-6, 9)
**Archivos:** `supervisar-orca/src/panel.tsx`, `supervisar-orca/src/panel.check.ts`,
`supervisar-orca/test/panel.test.tsx`, `supervisar-orca/README.md`.
**Consume:** request `bot` y `Snapshot.bot` (Tarea 4b).
- [ ] Parte del `main` con `responder-desde-panel` ya mergeado (4f74281): el bloque nuevo va arriba
  de la lista, fuera del envío y del bloque Opciones; tests al final de `panel.test.tsx`; README
  en sección nueva al final, sin tocar la línea 7.
- [ ] Botón «Fuera de la PC» con su estado y, junto a él, «Reiniciar chat del bot» (request `bot` con
  `newChat: true`); pendientes por estado: envío sin confirmar (con
  «Reintentar»), respuesta sin confirmar, elección rechazada e ítem sin chat, con su motivo.
- [ ] Escenario de captura nuevo en `panel.check.ts`; tests de los dos botones y del reintento.
- [ ] README: modo fuera, umbral, `botName`, costo, que las preguntas van al Inicio del bot, cuándo se reinicia y la regla de `SOUL.md`, y que en la app se responde tocando la opción.
- [ ] `orca plugin test` y `orca plugin check`; commit `feat(supervisar-orca): add the away toggle and bot status`.

### Tarea 6: release del plugin
Después del merge a `main` y del espejo `Ranteck/supervisar-orca`: entrada nueva en
`supervisar/orca-catalog.json` fijada en el commit espejo, como hizo `responder-desde-panel`
(227e23e), con aviso previo a `orq-responder-desde-panel` si sigue activo; `test_catalogo.py` verde.

## Orden y paralelismo
Tarea 0 primero (compuerta). Después el orquestador commitea el contrato compartido en
`protocol.ts`, y en paralelo van 1, 2, 3, 4a y 0b. La 4b tras 1, 3 y 4a, el OK de Denis a la enmienda REQ-12 del spec, la regla en `SOUL.md` y la 0c; la 5 tras la 4b; la 6 tras el
merge. Al final, prueba final de `supervisar` y prueba manual de Denis desde el celular.

## Decisiones de Denis al aprobar (opción a)
- **Cierre de ítems sin elección (enmienda REQ-5): sí.** Con umbral 0, una pregunta respondida en
  la PC deja su ítem «Needs you». Fable recomienda que el worker le avise al bot una vez para que
  lo cierre: cuesta un despertar más por cada pregunta respondida en la PC. Sin eso, los ítems
  quedan abiertos, el worker los mira 24 h y después un toque tardío en la app se pierde sin aviso.
- **Riesgo aceptado.** Si en una pregunta con opciones Denis escribe a mano en la app («la a»)
  en vez de tocar el botón, el worker la rechaza (`opcion_invalida`) y esa pregunta ya no se puede
  responder desde la app: vale solo la primera elección.

## Cambios durante la ejecución
- 2026-12-14, tras el `/code-review high` (arreglo 4815b3e): `show` va de a un ítem por comando;
  la lectura global antes de enviar trae solo ítems abiertos (el «lee la lista completa» del
  reintento pasa a ser esa lista más `--chat <id> --all` del chat de la marca), por el límite de
  45 kB por frame; `read()` publica la vista sin esperar al bot y el bot avisa con otro
  `pendientes.changed`; una marca de un proyecto que ya no está se cierra con `caida`; un `reply`
  de entrega incierta queda `respuesta_sin_confirmar`; un reinicio fallido en el mismo Inicio no
  pone `count` en 0; una marca ilegible de una pregunta cerrada se borra.
