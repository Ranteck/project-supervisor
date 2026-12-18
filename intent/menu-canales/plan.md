# Menú de canales: plan de implementación (desde spec.md 2026-12-17 e intent.md 2026-12-17)
Estado: aceptado

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** interruptores por canal en un menú de tres puntos del panel, con la pregunta de las
anteriores al prender y sin avisos de canales apagados.

**Architecture:** el estado pasa a `~/.local/state/supervisar/canales.json`, escrito solo por
`scripts/canal` bajo bloqueo; el archivo viejo `canal` queda en `panel\n`. Python lo lee con un
módulo compartido (`canales.py`), el plugin con `readChannels`. El menú pide los cambios al worker,
que corre su copia de `canal`.

**Tech Stack:** Python 3 (stdlib, `fcntl`), TypeScript del plugin de Orca (`orca` components).

**Spec:** `intent/menu-canales/spec.md`; diseño en `intent/menu-canales/revision-cruzada/registro.md`.

## Global Constraints
- Canales: exactamente `panel`, `bot`, `telegram`. Todo apagado es válido.
- El token de Telegram nunca entra al repo, a los logs ni a la salida de `canal` (REQ-11).
- Las respuestas siguen saliendo por `responder` (Telegram: su excepción `--from run:`).
- Un `canales.json` inválido no habilita ningún envío y no se reescribe solo.
- Copias del plugin idénticas a la skill: `bash tests/supervisar-orca-copia.sh`.
- Logs con `evento(...)` (Python) y el logger del worker (TS), sin datos de preguntas.

## Review Focus
- Menú y chat cambian a la vez: el bloqueo serializa; ninguno se pierde (Tarea 1, test de dos procesos).
- `created_at` igual al corte: cuenta como nueva (Tareas 2 y 3).
- `canales.json` truncado o con versión desconocida: nada se envía y el panel lo dice (Tareas 1, 3, 5).
- Telegram reinicia con una pregunta de anteriores sin contestar: no la repite (Tarea 2).
- Botón viejo de anteriores tras apagar y prender: «venció», nada se manda (Tareas 1 y 2).

---

## Contrato compartido (lo usan todas las tareas)
```json
{"version": 2,
 "activos": {"telegram": {"id": "<32 hex>", "desde_ms": 1766012345678,
                          "anteriores": "pendiente", "por": "menu"}}}
```
- `anteriores`: `pendiente|si|no`; `panel` siempre `no`. `por`: `menu|chat|telegram`.
- Sin `canales.json`: rige la palabra de `canal` (sin archivo, `panel`), con `anteriores: "no"`.
- Al primer cambio se escribe `canales.json` y después `canal` = `panel\n`. Si luego `canal` dice
  otra cosa, `canal_viejo: true` (lo escribió una skill vieja): se avisa, no se importa.
- Atrasada: abierta, `created_at` < `desde_ms`, sin publicar en ese canal. `desde_ms` se trunca al segundo, la precisión de `created_at` en Orca.

### Task 1: `canales.py` y `scripts/canal`
**Files:**
- Create: `supervisar/skills/supervisar/scripts/canales.py`
- Modify: `supervisar/skills/supervisar/scripts/canal` (`_consultar` :253, `_cambiar` :305, `main` :371)
- Test: `supervisar/tests/test_canal.py`

**Interfaces:**
- Produces: `canales.leer(home=None) -> Estado`; `Estado(activos: dict[str, Activacion], origen: Literal["json","canal","defecto"], invalido: str | None, canal_viejo: bool)`; `Activacion(id: str, desde_ms: int, anteriores: str, por: str)`; `canales.cambiar(op: str, canal: str | None, *, por: str, id: str | None = None, respuesta: str | None = None, home=None) -> Estado` (lanza `Vencida`, `Invalido`); `CONTRATO = 2`.
- CLI: `canal` (consulta), `canal <c>` (solo c), `canal prender|apagar <c>`, `canal anteriores <c> <id> si|no`; `--por menu|chat|telegram` (default `chat`), `--json`. Salidas: exit 0; 1 fallo de escritura; 2 argumentos; 3 vencida; 4 estado inválido, que solo `canal <c>` reemplaza.
- JSON: `{"activos": [...], "entrega": {c: {"estado", "motivo"}}, "pendientes": [{"canal","id","por"}], "canal_viejo": bool, "origen"}`.

- [x] **Step 1: tests que fallan:** `test_migra_palabra_a_json_y_deja_canal_en_panel`, `test_prender_y_apagar_solo_ese`, `test_usa_x_deja_solo_x_y_conserva_su_activacion`, `test_todo_apagado_es_valido`, `test_prender_externo_queda_pendiente_y_panel_no`, `test_anteriores_vigente_se_guarda_y_no_prende`, `test_anteriores_de_otra_activacion_sale_3_vencida`, `test_dos_procesos_a_la_vez_no_pierden_cambios`, `test_json_invalido_sale_4_sin_reescribir`, `test_canal_viejo_reescrito_se_avisa`, `test_telegram_sin_contrato_2_no_entrega`.
- [x] **Step 2:** `uv run --offline --with pytest python3 -m pytest supervisar/tests/test_canal.py -q` → fallan.
- [x] **Step 3:** implementar con `fcntl.flock` sobre `canales.lock` y escritura atómica como `escribir_canal`; `verificar_telegram` exige la línea `contrato 2` del latido.
- [x] **Step 4:** el mismo comando → pasan; la suite de `test_canal.py` existente sigue verde.
- [x] **Step 5:** commit `feat(canal): store active channels per activation`.

### Task 2: servicio de Telegram
**Files:** Modify `supervisar/skills/supervisar/scripts/telegram` (`leer_preguntas` :273, `_proyectar` :529, publicación :610-630, `responder` :642, `_parsear_comando_canal` :490, `guardar_latido` :850); Test `supervisar/tests/test_telegram.py`.

**Interfaces:** Consumes `canales.leer`/`cambiar` (import como `metricas` importa `medidas`). Produces callback `a:<id>:si|no`; `mensajes.json` suma `anteriores_preguntadas: [<id>]`.

- [x] **Step 1: tests:** `test_publica_solo_con_telegram_prendido`, `test_corte_por_created_at_empate_es_nueva`, `test_anteriores_si_publica_una_vez`, `test_pregunta_anteriores_solo_si_por_telegram_y_una_vez_tras_reiniciar`, `test_boton_anteriores_vencido_responde_vencio`, `test_canal_prender_y_apagar_desde_telegram`, `test_apagado_igual_edita_respondida_sin_notificar`, `test_latido_lleva_contrato_2`, `test_otro_chat_ignorado_y_token_fuera_del_log`.
- [x] **Step 2:** correr `test_telegram.py` → fallan.
- [x] **Step 3:** `Pregunta` suma `created_at`; el lazo usa `canales.leer` y el corte; `/canal` pasa los argumentos a `canal` con `--por telegram`; el latido agrega `contrato 2`.
- [x] **Step 4:** pasa toda `supervisar/tests`. **Step 5:** commit `feat(telegram): obey per-activation channel switches`.

### Task 3: lectura en el plugin y relé del bot
**Files:** Modify `supervisar-orca/src/protocol.ts` (:50, :56, :83-89), `bot-worker.ts` (`readChannel` :31, `readChannelStatus` :52, decisiones :235-336, marcas :424-434, :613-625), `bot.ts` (`Sent` :8-22, `dueForward` :40); Test `supervisar-orca/test/bot.test.ts`, `worker.test.ts`.

**Interfaces:**
- Produces: `readChannels(stateDir: string): Promise<ChannelsState>`; `type Activation = { id: string; desdeMs: number; anteriores: 'pendiente'|'si'|'no'; por: 'menu'|'chat'|'telegram' }`; `type ChannelsState = { kind: 'ok'; activos: Partial<Record<'panel'|'bot'|'telegram', Activation>>; legacyWritten: boolean } | { kind: 'invalid'; errorCode: string }`; `Sent` suma `activation: string`; `BotStatus` suma `stale: string[]`.
- `dueForward(questions, sent, items, activation: Activation)`: incluye solo `created_at >= desdeMs` o `anteriores === 'si'`, nunca marcas inciertas de otra activación.

- [x] **Step 1: tests:** `sends only while bot is on`, `cuts by activation and sends earlier ones once on si`, `respects QUESTIONS_PER_CHAT`, `off bot shows no pending notices and keeps reading published answers`, `reactivation shows no old notices`, `uncertain earlier send is stale, not resent`, `invalid canales.json sends nothing`.
- [x] **Step 2:** `cd supervisar-orca && orca plugin test . --json` → fallan.
- [x] **Step 3:** implementar; `pendingMark` solo para marcas de la activación vigente.
- [x] **Step 4:** el mismo comando → pasan. **Step 5:** commit `feat(bot): follow channel activations`.

### Task 4: worker y copia de `canal`
**Files:** Create `supervisar-orca/scripts/canal`, `supervisar-orca/scripts/canales.py` (copias); Modify `supervisar-orca/src/worker.ts` (handlers :241-497, snapshot :163), `fuentes.ts` (:26), `protocol.ts` (`PluginRequests` :91), `tests/supervisar-orca-copia.sh`; Test `worker.test.ts`.

**Interfaces:** Consumes `readChannels`, `runOrcaCommand`. Produces handler `canales`: input `{op: 'prender'|'apagar', canal} | {op: 'anteriores', canal, id, respuesta: 'si'|'no'}` (otras claves rechazadas) → output `ChannelsView = ChannelsState & { entrega: Partial<Record<'bot'|'telegram', 'si'|'no'|'sin verificar'>>; pendientes: { canal: string; id: string; cantidad: number }[] }`; snapshot `channels: ChannelsView` en lugar de `channel`.

- [x] **Step 1: tests:** `rejects unknown canales input`, `runs bundled canal with --por menu and returns reread state`, `reports failure when canal exits non-zero`, `exit 3 reports vencida`, `snapshot counts earlier open questions per pending activation`.
- [x] **Step 2–4:** fallan, implementar, pasan; `bash tests/supervisar-orca-copia.sh` incluye `canal` y `canales.py`.
- [x] **Step 5:** commit `feat(supervisar-orca): change channels from the worker`.

### Task 5: menú en el panel
**Files:** Modify `supervisar-orca/src/panel.tsx` («Actualizar» :770, `channelLine` :444, `ChannelWarning` :453, `BotSettings` :472, `BotPending` :407); Test `panel.test.tsx`.

**Interfaces:** Consumes handler `canales` y `snapshot.channels`. `IconButton icon="more" label="Configuración"` junto a «Actualizar» abre un bloque: «Canales» con `Switch` «Diálogo en la PC», «Bot de Orca», «Telegram», la entrega de cada prendido, «¿Mandar las N anteriores a <canal>?» con «Sí»/«No», la línea «N no se reenviaron: envío anterior sin confirmar» con «Reintentar» (handler `bot` actual); «Acciones» con «Reiniciar chat del bot» solo con el bot prendido. Se quita «Bot del celular». «Avisos por: panel, telegram» o «Sin avisos».

- [x] **Step 1: tests:** `menu opens from more button`, `switch shows saved state and reverts on failure with notice`, `pending earlier question answers si and no`, `stale line retries`, `acciones shows restart only with bot on`, `legacy canal warning`, `sin avisos line`, `menu is keyboard operable`.
- [x] **Step 2–4:** fallan, implementar, pasan. **Step 5:** commit `feat(panel): three-dot channel menu`.

### Task 6: supervisor, README y pin
**Files:** Modify `supervisar/skills/supervisar/SKILL.md` (paso 3 :52-60, paso 6 :127-131), `supervisar/README.md` («Question channels», «Channels as connectors», Telegram `/canal`), `supervisar-orca/README.md`, `supervisar/orca-catalog.json`.

- [x] **Step 1:** paso 3: diálogo solo si `panel` está en `activos`; aviso único por externo que no entrega; pendientes `por: chat` se preguntan en el chat y se contestan con `canal anteriores`. Paso 6: «usá X» → `canal X`; «prendé/apagá X» → `canal prender|apagar X`.
- [x] **Step 2:** README con interruptores, anteriores, aviso de `canal` viejo y actualización conjunta.
- [x] **Step 3:** repin del catálogo (`git subtree split` y `orca plugin release-entry`); `test_catalogo.py` verde. Commit `docs(supervisar): channel switches`.

## Tests a escribir
| Test (comportamiento observable) | REQ |
| --- | --- |
| Task 5: menu opens, switch shows state and reverts on failure | REQ-1 |
| Task 1: todo apagado; Task 3: sends only while bot is on | REQ-2 |
| Task 6 paso 3 (escenario del supervisor: diálogo solo con `panel`) | REQ-3 |
| Task 1: usá X / prender / apagar; Task 2: `/canal` prender y apagar | REQ-4 |
| Tasks 1-3: corte, «sí» una vez, vencida, pregunta una vez | REQ-5 |
| Task 3: off sin avisos, reactivación sin avisos viejos | REQ-6 |
| Task 1: canal queda en `panel`; Task 2: contrato 2 | REQ-7 |
| Task 2: apagado edita respondida; Task 3: lee respuestas publicadas | REQ-8 |
| Task 3: stale; Task 5: stale line retries | REQ-9 |
| Task 5: acciones con el bot | REQ-10 |
| Task 2: otro chat ignorado, token fuera del log | REQ-11 |
| Task 6: README revisado en la prueba final | REQ-12 |

## Orden de trabajo
1. Task 1. 2. Tasks 2 y 3 en paralelo (fijan el contrato de arriba). 3. Task 4. 4. Task 5. 5. Task 6.

## Riesgos
Un perfil con la skill vieja escribe `canal` (se avisa); un Telegram sin reiniciar calla y figura
«no entrega»; un `canales.json` inválido apaga todos los avisos externos.

## Entrega y vuelta atrás
Antes de la prueba final: pytest de `supervisar/tests` y `orca plugin test .` verdes,
`tests/supervisar-orca-copia.sh` ok y el pin de `orca-catalog.json` igual a `supervisar-orca/` del commit.
Después del merge: en `~/Proyectos/project-supervisor`, `orca plugin update local.supervisar-orca --json`,
`orca plugin restart local.supervisar-orca` y `systemctl --user try-restart supervisar-telegram`.
Comprobación: `contentHash` de `orca plugin list --json` igual al pin; `canal` responde con los
prendidos; el menú abre y muestra el estado; `canal` (el archivo) dice `panel`.
Señal para volver atrás: el panel deja de mostrar preguntas abiertas, o algún canal avisa estando apagado.
Cómo deshacer: `git diff --binary <previo> <nuevo> | git apply -R --index`, `git commit -m "revert: menu-canales"`,
push, update, restart y `try-restart`; borrar `canales.json` devuelve la palabra de `canal`, que hay que volver a elegir.

## Prueba
Suites completas de Python y del plugin; prueba manual de Denis: prender Telegram desde el menú con
una pregunta abierta, contestar «sí», apagar el bot y ver que no quedan avisos.
