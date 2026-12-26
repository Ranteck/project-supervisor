# Preguntas al panel: plan de implementación (desde spec.md 2026-12-24 e intent.md 2026-12-24)
Estado: aceptado · Firmó: Denis · `msg_c81b3ba28a4d`

> Ejecución: Native, con un worker de Orca por tarea en su propio worktree y revisión del orquestador en cada una.

**Goal:** que una pregunta a Denis no termine un turno sin estar en el panel, y que una pestaña frenada se vea ahí.
**Architecture:** un hook `Stop` nuevo mira el texto final, lo compara con `estado --json` y frena una vez; si el agente
insiste, deja un archivo por pestaña. `estado` junta ese archivo con los carteles que informa Orca, y el panel lo muestra.
**Tech Stack:** Python 3 estándar (hook, `estado`), TypeScript del plugin de Orca. Sin dependencias ni permisos nuevos.
**Spec:** `spec.md`. **Contratos:** `decisiones/1-reconocer-preguntas.md` (qué cuenta) y `decisiones/2-aviso-de-pestana.md`.

## Global Constraints
- El texto de una pregunta, un comando o un archivo no sale de la pestaña: ni al aviso ni al registro.
- Ante cualquier error propio, el turno termina. Un freno por turno como mucho, contado por `prompt_id`.
- `pregunta:`, `responder`, `metricas`, `traspaso` y los grupos de hoy del panel no cambian.
- `estado` cambia igual en sus dos copias (`supervisar/skills/supervisar/scripts/` y `supervisar-orca/scripts/`).
- Tests primero. Ningún worker abre `settings.json`, credenciales ni lo que lista `~/.config/supervisar/secretos`.

## Review Focus
Cada línea tiene su test en la tarea indicada.
1. Una pregunta citada con «», comillas, `>` o código no es del agente: no frena (T1).
2. Un `?` dentro de una URL no es una pregunta (T1).
3. Dos preguntas que solo difieren en lo citado («¿Aprobás «x»?» y «¿Aprobás «y»?») son distintas (T1).
4. `traspaso` frena el mismo turno: el control igual da su freno y no lo cuenta como propio (T1).
5. Una charla que cita el cartel de auto mode no produce un aviso (T2).

### Task 1: el control al terminar el turno (REQ-1, 2, 3, 5, 6, 7)
**Files:** Create `supervisar/skills/supervisar/scripts/reconocer.py`, `supervisar/skills/supervisar/scripts/sin-mandar`,
`supervisar/tests/test_reconocer.py`, `supervisar/tests/test_sin_mandar.py`. Modify `.claude-plugin/plugin.json`: segundo
hook dentro del grupo `Stop` que ya existe, `timeout` 15 (así `test_traspaso.py` sigue igual).

**Interfaces.** Produces:
- `reconocer.frases(texto: str) -> list[Frase]`, con `Frase(texto: str, clave: str, ids: tuple[str, ...])`: cada pregunta y
  cada pedido de la lista de la decisión 1. `ids` son los `msg_…` de su misma línea, también en código.
- `reconocer.clave(texto: str) -> str`: sin mayúsculas, marcas de Markdown ni espacios de más, y con lo citado puesto.
- El archivo por pestaña de la decisión 2.

- [ ] Tests de `reconocer`: los puntos 1 a 3 de Review Focus; «¿Lo borro?» y «Lo borro?» cuentan; una retórica cuenta; cada
  pedido de la lista cuenta sin «?»; «avisame» dentro de otra palabra no. Órdenes: «1. Corré esto», «Si te sirve, abrí el
  enlace» y «entrá a la pestaña y tocá Enviar» cuentan; «el test corre solo», «ayer abrí la pestaña» y «Abri» sin tilde, no.
- [ ] Tests de `sin-mandar`, con un `orca` falso como en `test_traspaso.py`:

| Caso | Sale |
| --- | --- |
| Pregunta sin mandar, primera vez | `decision: block`; el motivo trae la frase y el comando de `pregunta:` |
| Mismo `prompt_id`, insiste | sin bloqueo; archivo con `aviso: true`; ni el archivo ni el registro traen la frase |
| Otro `prompt_id` | bloquea otra vez |
| `stop_hook_active` por `traspaso`, sin freno propio en ese `prompt_id` | bloquea |
| Freno, turno bien, `traspaso` lo hace seguir y pregunta con el mismo `prompt_id` | no bloquea; aviso |
| Misma clave que una abierta, o el `msg_…` de una abierta en su línea | nada, y apaga el aviso |
| Abierta con dos frases («El árbol está limpio. ¿Lo borro?») o con ` · reemplaza a msg_…`, repetida igual | nada |
| `msg_…` de una cerrada | bloquea |
| Supervisor repite una contestada | bloquea; el motivo trae además el `msg_…` y la respuesta |
| Orquestador repite una contestada | bloquea sin la respuesta |
| Sin `ORCA_TERMINAL_HANDLE` (una terminal común), sin supervisor, sin run, run de otro objetivo, orquestador cerrado, `agent_id`, SDK, informe de `turno-noche` abierto | nada, ni `systemMessage` |
| `estado` falla o pasa 7 s, u Orca no responde | sin bloqueo; `systemMessage` «No pude comprobar si esta pregunta está en el panel.» |
| No se puede escribir el archivo | igual que el anterior |
| Turno sin frases | no llama a Orca, y apaga el aviso que hubiera |

- [ ] Implementar, en este orden:
  1. Descartes sin Orca y `frases`; sin frases, apaga el aviso y termina.
  2. `_info_repo`, `_llamar_run_current` y `_buscar_informe_turno_noche` de `traspaso`, cargado como `firma` carga sus módulos. Sin
     run de supervisor en el repo no se llama a Orca. No usar `_resolver_rol`: escribe el estado de `traspaso` y manda mensajes.
  3. `estado --json` como proceso, en el `cwd` del payload, 7 s. Abiertas: `questions`, `conflicts` y las de cada fila de `caidos` y
     `suspendidos`. Rol: supervisor si su run es el del repo; orquestador si su objetivo nombra `intent/`, salvo que su fila de
     `orchestrators` diga `open: false`. Sin fila cuenta como abierto.
  4. Una frase está en el panel si su clave es la del asunto entero, sin la marca de reemplazo, o la de una de `frases(asunto)`.
  5. Solo el supervisor con algo sin mandar lee `orca orchestration inbox --limit 30000 --full --json` (3 s) para el texto de las
     contestadas; la respuesta sale de `closed_questions[<msg>].answers`, con `reason: answered`.
- [ ] Registro en `~/.local/state/supervisar/sin-mandar.log`, una línea por turno con frases: `ts`, `event`, `session_id`, `rol`,
  `prompt_id`, `run`, `outcome` (`en_panel`, `frenado`, `aviso`, `sin_comprobar`), `frases` (cantidad), `codigo` y `duration_ms`.
- [ ] `python3 -m unittest supervisar.tests.test_reconocer supervisar.tests.test_sin_mandar supervisar.tests.test_traspaso`: OK. Commit.

### Task 2: `estado` informa los avisos (REQ-2, 4, 8)
**Files:** Modify las dos copias de `estado`. Test: `supervisar/tests/test_estado.py`.
**Interfaces.** Consumes: el archivo por pestaña. Produces: `avisos_pestana` (decisión 2).

- [ ] Tests: un permiso da `permiso` sin el `message`; la captura de `pantalla-auto-mode.txt`, copiada a
  `supervisar/tests/fixtures/`, da `auto_mode` aunque el agente figure trabajando; el punto 5 de Review Focus no da nada; el
  archivo con `aviso: true` da `sin_mandar`, también en una pestaña dormida, y con `false`, vencido, ilegible o con el agente
  trabajando, nada; la pestaña del supervisor entra, también con otro handle tras despertar; un worker o un run cerrado, no; uno archivado sin `cierre`, sí (spec, «Pestaña del flujo»; corregido el 2026-12-25); dos motivos dan una fila; sin avisos falta la clave y el
  resto del JSON es idéntico al de hoy.
- [ ] Implementar sobre las pestañas de la lista `quiet` de `_snapshot` más la del supervisor. Cada pantalla se lee una vez y su
  salida cruda la comparten este control y `read_notice`. Con `--pregunta` no se calcula. El resumen en texto suma «Pestañas que te esperan» solo si hay.
- [ ] `python3 -m unittest supervisar.tests.test_estado` y `tests/supervisar-orca-copia.sh`: OK. Commit.

### Task 3: el panel los muestra (REQ-2, 4, 8)
**Files:** Modify `supervisar-orca/src/{fuentes.ts,protocol.ts,panel.tsx,worker.ts,vigia-worker.ts}` y `supervisar-orca/README.md`.
Tests en `supervisar-orca/test/{worker,panel,vigia-worker}.test.*`.
**Interfaces.** Consumes: `avisos_pestana`. Produces: `ProjectView.avisos_pestana?: TabNotice[]`, con
`TabNotice = { terminal: string; name: string; kind: 'permiso' | 'auto_mode' | 'sin_mandar'; since: string }`.

- [ ] Tests: la fila sale en la lista de su proyecto, antes de las preguntas, con la insignia «?» y uno de estos textos:
  «Frenada por un permiso», «Frenada por el cartel de modo automático», «Te preguntó algo sin mandarlo»; tocarla llama a
  `ir-a-pestana`, y si falla se avisa; suma en «Te necesitan N», en el título del proyecto, en las plegadas y en la barra
  de estado; con solo avisos no aparece «Nadie te necesita»; una fila inválida se descarta y las demás quedan; sin la clave
  todo se ve igual; el bot y Telegram no la reciben.
- [ ] Test del plazo: si la última lectura buena tuvo proyectos, `worker.ts` vuelve a leer a los 4 minutos sin eventos, también
  después de una lectura fallida; sin proyectos, no.
- [ ] Implementar. La clave también va en la lista de campos que copia `read_project`, en `fuentes.ts`: si falta ahí, se pierde
  sin error. `orca plugin test . --json` y `orca plugin check . --json` en `supervisar-orca/`: OK. Commit.

### Task 4: la medida de los siete días (REQ-9)
**Files:** Create `intent/preguntas-al-panel/medir.py` y `intent/preguntas-al-panel/test_medir.py`.
**Interfaces.** Consumes: `reconocer.frases` y `sin-mandar.log`.

- [ ] Test con transcripts de ejemplo: cuenta turnos del supervisor y de los orquestadores desde `--desde`, cuántos salieron
  `frenado`, `aviso` y `sin_comprobar` (cruzados por `session_id` y `prompt_id`), y lista por sesión y hora, sin texto, los que hay
  que leer: con frases y sin registro, o con `fijate`, `probá`, `mirá`, `revisá`, `elegí`, `contame`, `mandame`, `pasame`,
  `escribí` o `copiá`. El rol sale del título de la sesión y de las altas, como en `intent/archivo/hook-handoff/medir.py`.
- [ ] Implementar, correrlo sobre los últimos siete días como línea de base y anotarla en `avance.md`. Commit.

### Task 5: reglas y documentación (REQ-1, 5)
**Files:** Modify `supervisar/skills/supervisar/SKILL.md` (150 caracteres más como mucho), `supervisar/README.md`. Test: `supervisar/tests/test_skill.py`.

- [ ] En «Si reportás a uno», paso 2: al preguntar en la pestaña, el `msg_…` va en la misma línea, porque sin él un hook
  frena el turno. Test: la regla está en ese paso.
- [ ] En el README: qué hace el control, qué cuenta como pregunta, dónde quedan el registro y los avisos, y cómo sacarlo. Commit.

### Task 6: integrar y probar de verdad (todos)
- [ ] Sesiones reales de Haiku con `--plugin-dir` sobre un repo y un run descartables, con `--keep-open`: se olvida y la manda;
  insiste; ya está en el panel; ya contestada; un permiso; un repo sin supervisor; y si `prompt_id` cambia cuando al turno lo
  despierta una tarea de fondo o un mensaje de Orca (si no cambia, ese turno da aviso en vez de freno). Anotar cada salida en `avance.md`.
- [ ] El cartel de auto mode no se puede provocar: se prueba con la pantalla capturada y se dice así.

## Tests a escribir
| Test | REQ |
| --- | --- |
| Frena la primera vez y deja pasar lo que ya está en el panel (T1) | REQ-1 |
| Insiste: aviso sin texto (T1); se va cuando la pestaña trabaja (T2); se ve y cuenta (T3) | REQ-2 |
| Una retórica con «?» cuenta (T1) | REQ-3 |
| Permiso y auto mode (T2), fila y relectura a los 4 minutos (T3) | REQ-4 |
| El supervisor recibe la respuesta ya dada (T1) | REQ-5 |
| Afuera del flujo y en `turno-noche`, nada (T1) | REQ-6 |
| Sin panel, termina y avisa; un freno por turno (T1) | REQ-7 |
| JSON y panel iguales sin avisos (T2, T3); suites de `responder`, `metricas` y `traspaso` sin cambios | REQ-8 |
| La medida cuenta turnos, escapadas y avisos (T4) | REQ-9 |

## Orden de trabajo
T1, T2, T3 y T5 a la vez, con los contratos de la decisión 2. T4 cuando T1 esté integrada. T6 al final.

## Riesgos
- Frena de más: un agente que ofrece algo con «?» recibe un freno. Son unos 100 turnos por semana, según el relevamiento.
- `intents-sin-arrancar` cambia `estado` y el release, y otras tres ramas cambian `SKILL.md`: la que integre última
  trae `main`, resuelve y vuelve a fijar el release.
- Si el supervisor pregunta con el diálogo `AskUserQuestion`, no hay texto final que mirar: queda fuera, como en el spec.
- La lectura cada 4 minutos corre `estado` (1,4 s) aunque no pase nada.

## Entrega y vuelta atrás
Antes de la prueba final: suites completas; un agente nuevo intenta romper el cambio (6.4); concilio de la regla; `/code-review
medium main...feat/preguntas-al-panel`; `/pr-review-toolkit:review-pr tests errors comments types`; `main` integrado;
`unslop-anything`, `unslop` e `impeccable` sobre el último commit; release fijado en `supervisar/orca-catalog.json`.
Después del merge, con el OK de Denis por `freno`: `orca plugin update` y `restart` de `local.supervisar-orca`; actualizar
el plugin `project-supervisor` en los dos perfiles.
Comprobación: `contentHash` igual al del catálogo; una pregunta de prueba olvidada en una pestaña real termina en el panel.
A los siete días, `medir.py`: el intent sigue abierto hasta tener ese resultado.
Señal para volver atrás: un turno frenado dos veces por este control, un turno que no puede terminar, o una pregunta que
estaba en el panel y dejó de verse.
Cómo deshacer: sacar el hook de `plugin.json` alcanza para el control. Todo: `git diff --binary <previo> <nuevo> | git apply -R
--index`, `git commit -m "revert: preguntas-al-panel"`, push, `update`, `restart` y comprobar el hash previo.

## Prueba
Los módulos de `supervisar/tests`; `orca plugin test` y `check`; `tests/plugin.sh`, `tests/readme.sh` y
`tests/supervisar-orca-copia.sh`. Todo en exit 0. La medida de REQ-9, a los siete días.
