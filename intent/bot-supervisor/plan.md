# Plan: bot Supervisor de Orca para responder desde el celular
Estado: borrador · Spec: `intent/bot-supervisor/spec.md` (aceptado, d3179f4)

> **Para workers:** cada `### Tarea` es un paso de Orca; leé este plan y el spec. TDD: test que
> falla, código mínimo, test verde, commit. Checks del plugin: `orca plugin test supervisar-orca --json`
> y `orca plugin check supervisar-orca --json`; de la skill: `python3 -m pytest supervisar/tests -q`
> y `bash tests/supervisar-orca-copia.sh`.

**Objetivo:** el worker de `supervisar-orca` reenvía las preguntas abiertas al bot de Orca y
manda la elección que Denis hace en el ítem, sin que el bot responda nunca.

**Arquitectura:** lógica pura nueva en `supervisar-orca/src/bot.ts` (qué reenviar, vínculo
ítem-pregunta, lectura de la elección), E/S en `fuentes.ts` (comandos `orca` con salida JSON por
terminal temporal), cableado en `worker.ts` y botón/avisos en `panel.tsx`. La regla de primera
respuesta válida vive en `estado` (canónico en `supervisar/skills/supervisar/scripts/`, copiado al
plugin) y en el paso 4 de «Si reportás a uno» de `SKILL.md`.

**Stack:** TypeScript del plugin de Orca (`orca/worker`, `orca/testing`), Python 3 (`estado`).

## Restricciones globales
- Bot por defecto `Supervisor` (setting `botName`); umbral `botThresholdMinutes`, entero, mínimo 0,
  por defecto 0; modo fuera en storage, arranca apagado.
- El bot solo publica y cierra ítems; nunca manda `reply` ni escribe a orquestadores o supervisores.
- Al bot le llegan solo `msg_id`, proyecto, pregunta y opciones (REQ-7).
- Primera línea exacta de la descripción del ítem: `Mensaje original: <msg_id>`.
- Terminales temporales con títulos que `estado` ignora: `Supervisar · lectura`,
  `Supervisar · vigía`, `Supervisar · respuesta`, `Supervisar · bot`.
- `dryRun` frena solo al vigía. Sin dependencias nuevas. Logs JSON con `orca.log`, un evento por
  operación, sin cuerpos de preguntas ni respuestas.

## Foco de revisión
1. Un ítem cuya descripción nombra un `msg_id` que el worker no le mandó a ese chat: no se envía nada.
2. Una elección del dueño que no responde al `ask` publicado (comentario suelto): no se envía nada.
3. Reinicio del plugin entre `storage.set` y el envío, o entre el `reply` y su marca: ni ítem ni
   respuesta duplicados.
4. Lista de ítems paginada o lectura fallida: no se envía nada hasta leer todo.
5. Respuesta libre multilínea o de más de 500 caracteres: se conserva y se avisa, sin cortar.

---

### Tarea 0: prueba previa (compuerta)
Sin código en el repo. Un worker, con Denis tocando el celular cuando el orquestador se lo pida.
- [ ] Desde una terminal temporal (`orca terminal create` + `close`), mandar a `bot:Supervisor`
  con `--chat new --type handoff` un cuerpo de prueba hecho con `botBrief` (Tarea 3) a mano.
  Esperado: el bot crea un ítem «Needs you» con la primera línea de descripción exacta.
  Si `handoff` no lo publica, repetir con `--type question` y anotarlo.
- [ ] Con el ítem abierto, después de que Denis elija: `orca bot item show <n> --json` muestra un
  evento `kind: "commented"`, `actor.kind: "owner"`, `data.answers` igual al id del evento `ask`,
  y `data.text` con la opción. Anotar si el bot ya cerró el ítem y en cuánto tiempo.
- [ ] Anotar si llegó `agent.status.changed` al despertar el bot (log del worker o `orca agent`).
- [ ] Anotar el `chat.id` del ítem y si `orca orchestration send --json` lo devuelve al enviar.
- [ ] Mandar `--item <n> --type handoff` con un motivo y ver que el bot lo anota en el ítem.
- [ ] Entregar en `worker_done` los JSON relevantes (sin datos personales). Si algo falla, el
  orquestador consulta al arquitecto antes de la Tarea 3.

### Tarea 1: primera respuesta válida en `estado` (REQ-11)
**Archivos:** `supervisar/skills/supervisar/scripts/estado` (función `questions`),
`supervisar/tests/test_estado.py`, copia idéntica en `supervisar-orca/scripts/estado`.
- [ ] Tests que fallan: `test_respuesta_ambigua_no_cierra` (pregunta con `opciones: a) sí · b) no`,
  `Re:` "no sé" → sigue en `questions`); `test_misma_opcion_distinto_texto_no_es_conflicto`
  (`a` y `a) sí, dale` → cerrada `answered`, sin conflicto); `test_opciones_distintas_conflicto`
  (`a` y `b` → `conflicts`); `test_sin_opciones_cualquier_texto_vale` (respuesta libre cierra).
- [ ] Implementar `answer_label(answer: str, options: list[str]) -> str | None`: con opciones, el
  rótulo (`a`, `1`) si la respuesta es el rótulo solo, `rótulo)` o `rótulo) …`, o el texto exacto
  de una opción; si no, `None`. Sin opciones, el texto recortado. `questions` cuenta solo
  respuestas con rótulo y compara rótulos.
- [ ] Copiar a `supervisar-orca/scripts/estado`; correr pytest y `bash tests/supervisar-orca-copia.sh`.
- [ ] Commit `feat(estado): count only valid answers and compare by option label`.

### Tarea 2: regla en `SKILL.md` (REQ-11)
**Archivos:** `supervisar/skills/supervisar/SKILL.md` (paso 4 de «Si reportás a uno»),
`supervisar/tests/escenarios.md`.
- [ ] Reescribir el paso 4: se aplica la primera respuesta válida (una opción, o texto si no hay
  opciones), venga del supervisor, la pestaña, el panel o la app; otra posterior se ignora si
  elige lo mismo y, si elige otra cosa, no se aplica y se manda una `pregunta:` nueva de conflicto.
  Una respuesta ambigua no cuenta y no bloquea la siguiente.
- [ ] Sumar un escenario: "no sé" del supervisor, luego `a` desde el panel, luego `b` desde la app.
- [ ] `python3 -m pytest supervisar/tests -q`. Commit `docs(supervisar): apply the first valid answer`.

### Tarea 3: lógica pura del relé (REQ-1, 2, 3, 4, 7, 10)
**Archivos:** crear `supervisar-orca/src/bot.ts` y `supervisar-orca/test/bot.test.ts`.
**Produce:**
- `type BotItem = { number: number; status: string; chatId: string; description: string; events: BotEvent[] }`
- `type BotEvent = { id: string; kind: string; actor: 'owner' | 'bot' | string; answers?: string; text?: string }`
- `type Sent = { msgId: string; chatId?: string; at: number; trigger: 'fuera' | 'umbral'; state: 'enviando' | 'enviado' | 'sin_confirmar' }`
- `dueForward(questions: Question[], sent: Map<string, Sent>, items: BotItem[], away: boolean, thresholdMs: number, now: number): { msgId: string; trigger: 'fuera' | 'umbral' }[]`
- `nextDeadline(questions, sent, away, thresholdMs, now): number | undefined`
- `linkedItem(msgId: string, sent: Sent | undefined, items: BotItem[]): BotItem | undefined` — exige
  primera línea exacta y `chatId` igual al registrado cuando hay registro.
- `ownerChoice(item: BotItem, question: Question): { body: string } | { rejected: 'sin_eleccion' | 'opcion_invalida' | 'multilinea' | 'largo' } `
  — solo eventos `owner` con `answers` igual al id del último evento `ask` del bot.
- `botBrief(question: Question, project: string): string` — instrucciones al bot y los campos
  permitidos; la pregunta va como dato citado, `--ask` hasta 139 caracteres y el texto completo en
  la descripción, una `--option` por opción o respuesta libre si no hay.
- [ ] Tests (uno por línea del Foco de revisión 1, 2 y 5, más): sin modo fuera y umbral 0 → se
  reenvía; umbral 5 min → no a los 4, sí a los 5 desde `created_at`; ya enviado o con ítem
  vinculado → no; caídos y conflictos no llegan (vienen fuera de `questions`); `botBrief` no
  incluye `context` ni rutas.
- [ ] Implementar; `orca plugin test supervisar-orca --json`; commit `feat(supervisar-orca): add the bot relay logic`.

### Tarea 4: E/S con Orca y cableado del worker (REQ-1 a 6, 9, 10)
**Archivos:** `supervisar-orca/src/fuentes.ts`, `supervisar-orca/src/worker.ts`,
`supervisar-orca/orca-plugin.json`, `supervisar-orca/test/worker.test.ts`.
**Consume:** Tarea 3. **Produce:** request de panel `bot` (`{ away?: boolean; retry?: string }` →
`{ away: boolean; pending: { msgId: string; state: string; reason?: string }[] }`) y el campo
`bot` en `Snapshot`.
- [ ] `runOrcaJson(orca, workspaceId, own, title, operation, args): Promise<unknown>` en
  `fuentes.ts`, con el enmarcado base64 de `readFrames`; `listBotItems(bot)` recorre `--cursor`
  hasta el final y falla entera si una página falla; `showBotItem(bot, n)`;
  `sendToBot(bot, brief)` con `--chat new --type <el de la Tarea 0>`; `noteBotItem(bot, n, reason)`.
- [ ] En `worker.ts`: tras cada `read()` completa, `storage` con claves `bot:sent:<msg_id>` (se
  escribe `enviando` antes de mandar; `sin_confirmar` si el ítem no aparece en 10 min o hubo corte
  antes de enviar), `bot:done:<msg_id>` tras un `reply` exitoso y `bot:away`. Un solo envío
  automático. La respuesta usa el núcleo de `responder` extraído a `answerQuestion(project, msgId,
  body, origin)`, con su chequeo de pregunta abierta; si se cerró, `noteBotItem` una vez.
- [ ] Timer: `schedule` toma el menor entre el deadline del vigía y `nextDeadline`; mientras haya
  envíos sin elección, una lectura de ítems por minuto.
- [ ] Logs: `bot.forward` (`msg_id`, `trigger`, `outcome`), `bot.answer` (`msg_id`, `origin`,
  `outcome`, `code`), `bot.note`.
- [ ] Manifiesto: settings `botName` (string, `Supervisor`) y `botThresholdMinutes` (0–1440,
  default 0); `engines.orca` con la versión que trae ítems de bot (Tarea 0).
- [ ] Tests con `mockHost` para cada escenario del spec y las líneas 3 y 4 del Foco de revisión.
- [ ] `orca plugin test` y `orca plugin check`; commit `feat(supervisar-orca): relay questions to the bot and send owner choices`.

### Tarea 5: panel (REQ-6, 9)
**Archivos:** `supervisar-orca/src/panel.tsx`, `supervisar-orca/src/panel.check.ts`,
`supervisar-orca/test/panel.test.tsx`, `supervisar-orca/README.md`.
**Consume:** request `bot` y `Snapshot.bot` (Tarea 4).
- [ ] Coordinación con `orq-responder-desde-panel` (run run_8b9858896110), que toca `panel.tsx`
  ~160-162 y el bloque Opciones ~224-250, `README.md:7` y `supervisar/orca-catalog.json`: el bloque
  nuevo va arriba de la lista, fuera de esas líneas; tests al final de `panel.test.tsx`; README en
  sección nueva al final; avisarle antes de tocar el catálogo. El que mergea segundo rebasea.
- [ ] Botón «Fuera de la PC» con su estado; lista de envíos sin confirmar con «Reintentar» y de
  elecciones no enviadas con su motivo.
- [ ] Escenario de captura nuevo en `panel.check.ts`; tests del botón y del reintento.
- [ ] README: modo fuera, umbral, `botName`, costo (dos despertares por pregunta, tres si ya cerró).
- [ ] `orca plugin test` y `orca plugin check`; commit `feat(supervisar-orca): add the away toggle and bot status`.

## Orden y paralelismo
Tarea 0 primero (compuerta). Después, en paralelo: Tarea 1, Tarea 2 y Tarea 3. Tarea 4 tras la
3; Tarea 5 tras la 4. Al final, prueba final de `supervisar` y prueba manual de Denis desde el
celular (modo fuera, una pregunta real, elección en la app).
