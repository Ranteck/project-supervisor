# Preguntas por el canal elegido: plan de implementación (desde spec.md 2026-12-29 e intent.md 2026-12-29)
Estado: aceptado · 2026-12-29 (`msg_36b5c588b6dc`, a)

> Ejecución: Native, con un worker de Orca por tarea en su propio worktree y revisión del orquestador en cada una.

**Goal:** que ninguna respuesta del bot se pierda y que toda pregunta salga por el canal elegido.
**Architecture:** el plugin reconoce el ítem por lo que muestra y anota cuáles reconoció; `guardia` avisa por las que faltan. En la parte 2 los hooks
anotan las sesiones sueltas que preguntaron y `guardia` manda y retira su aviso.
**Tech Stack:** Python 3 estándar y TypeScript del plugin. Sin dependencias ni permisos nuevos.
**Spec:** `spec.md`. **Contratos:** `decisiones/1-quien-avisa.md` (C1, C2, C3).

## Global Constraints
- El bot no se pausa, no se le reinicia el chat ni se prueba sobre él: los tests usan un `orca` falso.
- Ningún aviso, archivo ni registro lleva texto de la pregunta ni de la pestaña.
- Lo que `supervisar-orca/scripts/` copia cambia igual en las dos copias (`tests/supervisar-orca-copia.sh`).
- Repo público: los casos de prueba usan proyectos inventados.
- Tests primero. La parte 1 no toca hooks ni reglas.

## Review Focus
1. Dos preguntas abiertas con el mismo texto y un ítem sin `msg_…`: no se aplica a ninguna y el ítem lo dice (T1).
2. La PC despierta de una suspensión con el archivo viejo: no sale un aviso falso (T2).
3. El bot se apagó y prendió con preguntas ya publicadas: no avisa por ellas (T2, T3).
4. El propio aviso queda mal guardado en el bot: no genera otro (T2).
5. Una sesión suelta preguntó y después vuelve un subagente: el aviso sale igual (T5).

## Parte 1: respuestas perdidas

### Task 1: reconocer el ítem por lo que muestra (REQ-1, REQ-2)
**Files:** `supervisar-orca/src/fuentes.ts` (lectura de ítems), `bot.ts`, `bot-worker.ts`. Tests: `test/bot.test.ts`, `test/worker.test.ts`.
**Produces:** `BotItem.doneMeans: string`; `itemText(item): string`, la descripción o, si está vacía, `doneMeans`; `canAnswer`, `linkedItem`, `dueForward` y
`matchesItem` leen `itemText`.

Título, pregunta y botones se exigen iguales, como hoy. Del texto:

| El ítem trae | Resultado |
| --- | --- |
| el `msg_…` de esta pregunta, aunque el resto difiera | se aplica |
| el `msg_…` de otra | no se aplica |
| ningún `msg_…`, creado después de mandar la pregunta, sin otra marca que lo use, y una sola pregunta y un solo ítem posibles en ese chat | se aplica |
| ningún `msg_…`, y más de una pregunta o ítem posible | no se aplica; el ítem dice que puede ser de dos preguntas |
| pregunta o botón recortados al publicar, sin el texto completo | no se aplica; el ítem lo dice |
| una edición del bot anterior a la respuesta, que no toca el título | se decide con lo que mostraba al contestar, según las filas de arriba |
| cualquier otra edición | no se aplica, como hoy: no se sabe qué mostraba al contestar |

Para encontrar un ítem sin `msg_…`, el listado suma el título y el detalle suma la hora del evento `made`; solo se abren los que coinciden en título.

- [ ] Tests de la tabla, con la forma real de los ítems 212 a 214 (`made` trae `doneMeans` y no `description`) y textos inventados. Una pregunta reemplazada y ya
  contestada, con el mismo texto y sin `msg_…`, no contesta a la nueva. Y uno de punta a punta: marca en `envio_sin_confirmar`, ítem `done` con el texto en `doneMeans` y `a)` elegida; quien preguntó recibe
  `a)` una sola vez, también tras otro `refresh`.
- [ ] Verlos fallar, implementar, correr `python3 tests/ci.py supervisar-orca`, commit.

Cambia una prueba existente: `bot.test.ts`, «rejects a made from another question, missing creation fields…», deja de rechazar la falta de descripción.

### Task 2: `guardia` avisa por las que faltan (REQ-3)
**Files:** `guardia`, `supervisar/README.md`. Create `supervisar-orca/test/fixtures/universo-bot.json`: preguntas, activación y los ids que entran.
Test: `supervisar/tests/test_guardia.py`. **Consumes:** C1.
- [ ] Tests: 599 s no avisa y 600 sí; reconocida, `a) Visto`, `free_text`, bot apagado y `anteriores` `no` o `pendiente` no avisan; dos del mismo proyecto,
  un aviso; la de un orquestador caído avisa; sigue abierta, no repite, tampoco si `estado` falla en el medio; archivo viejo en una pasada no y en dos sí, uno solo; sin archivo, `degraded`; el envío falla y no sale otro aviso
  por eso; el mensaje no trae la pregunta; un error propio no frena los avisos de caídas.
- [ ] Textos: `<proyecto>: una pregunta de <orq-slug> no aparece en el bot` · `<proyecto>: <n> preguntas no aparecen en el bot (<orq-slug>, …)` ·
  `El bot no confirma preguntas de <proyecto> (<orq-slug>, …)`,
  con cada proyecto. Si pregunta el supervisor, «del supervisor».
- [ ] Implementar, correr `python3 tests/ci.py supervisar/tests`, commit.

### Task 3: el plugin anota lo reconocido (REQ-3)
Después de T1 y T2. **Files:** `bot-worker.ts`, `supervisar-orca/README.md`. Test: `test/worker.test.ts`. **Consumes:** C1 y el fixture de T2.
- [ ] Tests: el fixture da el mismo universo; una marca de otra activación con ítem entra; ni una lectura fallida ni un proyecto ilegible la sacan; si falla la escritura,
  el relevo sigue y queda en el registro.
- [ ] Implementar, correr `python3 tests/ci.py supervisar-orca`, commit.

### Task 4: medir (REQ-10)
**Files:** create `intent/preguntas-por-canal/medir.py` y `test_medir.py`. Usa `intent/preguntas-al-panel/medir.py` para las preguntas solo en un chat.
- [ ] `medir.py --desde <fecha> --inbox <json> --items <json>`: cuántas respuestas del bot revisó y cuáles no llegaron. Sin datos no informa cero. Con los ítems del 2026-12-29 encuentra las perdidas. Commit.

### Task 9: sacar el push de Claude de `guardia` (REQ-3)
Después de T2; se suma a la entrega 1. Denis: «b) si, saca lo de haiku» (`msg_89f15a6ffb3c`).
**Files:** `guardia`, `supervisar/README.md`, `SKILL.md` (la frase de la guardia), `escenarios.md`, y `estado` en sus dos copias solo si su texto nombra el celular. Tests: `test_guardia.py`,
`test_adversario_guardia.py`, `test_estado.py`.
- [ ] Sale de todos los avisos: `enviar-push`, su lanzador, sus reintentos y lo que quede sin uso. La notificación de la PC y el envío por Orca, con sus reintentos, siguen iguales.
- [ ] «Sin entregar» pasa a ser: un aviso que sale por Orca y cuyo episodio termina sin que Orca lo haya aceptado en un proyecto con supervisor; y el de Orca caído, si falla la notificación de
  la PC. Un reinicio resume lo anterior, como hoy. Las filas ya guardadas se conservan y se limpian igual.
- [ ] Tests: un `guardia.json` con episodios que traen `push` en cada estado se lee sin error, sin repetir avisos y sin quedar trabado un `reinicio`; ningún aviso lanza `claude`; las dos
  definiciones de arriba y sus casos sanos.
- [ ] Implementar, correr `python3 tests/ci.py supervisar/tests`, commit.

**Entrega 1:** adversario, `/code-review high`, `pr-review-toolkit`, audits de Unslop, Unslop-anything e Impeccable, release refijado, prueba final y merge.

## Parte 2: control de preguntas
El código se escribe después de la entrega 1. No se integra hasta registrar la medida del 2027-01-01, con concilio y OK de Denis (REQ-9).

### Task 5: los hooks (REQ-4, REQ-5, REQ-6, REQ-7)
**Files:** `sin-mandar`, `.claude-plugin/plugin.json` (`PreToolUse` y `PostToolUse` de `AskUserQuestion`, `UserPromptSubmit`, `SessionEnd`), `supervisor.md` (paso 3).
Tests: `test_sin_mandar.py`. **Consumes:** C3.
- [ ] Primero, en una sesión real descartable: que los tres comienzos de C3 llegan así en `prompt`. Si no, avisar antes de seguir.
- [ ] Tests, una fila cada uno:

| Caso | Sale |
| --- | --- |
| Freno con solo `bot` activo, o con dos canales | nombra los activos y no «el panel» |
| Ventana en un orquestador | no se abre; recibe el comando de `pregunta:` |
| Ventana en el supervisor | se abre con el panel activo y esa pregunta abierta; si no, no |
| Suelta que pregunta o abre una ventana | nunca se frena; queda el archivo |
| Vuelve un subagente, o llega un mensaje de otra sesión o de Orca | el archivo sigue, con su `at` |
| Denis escribe, contesta la ventana o cierra la sesión | se borra |
| Worker, chat del bot, sin supervisor, `turno-noche`, subagente, SDK | como hoy |
| Error u Orca caído | el turno termina y la ventana se abre |

- [ ] Implementar, correr `python3 tests/ci.py supervisar/tests`, commit. En la semana medida, REQ-5 habría frenado hasta 7 ventanas, todas del supervisor.

### Task 6: el aviso de una suelta en `estado`, las respuestas y las métricas (REQ-6, REQ-8)
**Files:** `estado`, `responder`, `medidas.py`, `traza` (las dos copias), `telegram`, y en el plugin `fuentes.ts`, `protocol.ts`, `bot.ts`, `bot-worker.ts`.
Tests: los de cada uno. **Produces:** C2, `estado.es_aviso_suelta(mensaje) -> str | None`, que devuelve la pestaña.
- [ ] Tests: `a) Visto` lo cierra; otro texto no llega a nadie y lo dice en el ítem, en el panel y en Telegram; un comentario en el ítem cerrado, igual;
  la marca del plugin guarda y relee `suelta`; `metricas` y `traza` no lo cuentan; `freno` y `firma` no lo aceptan; un aviso de caída sigue como hoy.
- [ ] Implementar, correr `python3 tests/ci.py`, commit.

### Task 7: `guardia` manda y retira el aviso (REQ-6)
Después de T6. **Files:** `guardia`, `supervisar/README.md`. Test: `test_guardia.py`. **Consumes:** C2 y C3.
- [ ] Tests: 599 s no y 600 sí; uno por pestaña; se retira al borrarse el archivo, al cambiar su `at` o al cerrarse la pestaña; un worker no avisa; `worker-list` cortado o ilegible, no
  avisa y lo registra; sin supervisor, nada; con la pasada en 60 s se saltea; un error no toca `guardia.json`.
- [ ] Implementar, correr `python3 tests/ci.py supervisar/tests`, commit.

### Task 8: medir las sueltas (REQ-10)
Después de T5 y T7. **Files:** `intent/preguntas-por-canal/medir.py` y `test_medir.py`. Lee los registros de C3.
- [ ] `--sueltas`: cuántas revisó, cuáles quedaron sin respuesta ni aviso, y cuántos turnos del supervisor abrió un aviso. Sin registro no informa cero. Commit.

**Entrega 2:** como la 1, más concilio y OK de Denis.

## Tests a escribir
| Test | REQ |
| --- | --- |
| tabla de T1 y punta a punta | 1, 2 |
| T2 y T3, con el fixture común | 3 |
| T5: freno y ventanas | 4, 5 |
| T5 a T7: archivo, aviso y retiro | 6 |
| T5: filas «como hoy» y error | 7 |
| T6: métricas y autorizaciones | 8 |
| fecha y OK: gate sobre la integración de la parte 2 | 9 |
| T4 y T8: `test_medir.py` | 10 |

## Riesgos
- `guardia` y el plugin calculan el mismo universo en dos lenguajes: los une el fixture.
- Cada aviso despierta al supervisor; `medir.py` cuenta cuántos.
- `guardia` rige apenas se mergea y el plugin tras su update: entre los dos sale `degraded`, sin avisos.

## Entrega y vuelta atrás
Antes de la prueba final: `python3 tests/ci.py` en verde y catálogo con el `commit` y el `contentHash` nuevos.
Después del merge: en la carpeta principal, `orca plugin update local.supervisar-orca` y `orca plugin restart local.supervisar-orca`.
Comprobación: el `contentHash` instalado iguala al catálogo; `bot-reconocidas.json` se renueva cada minuto con preguntas abiertas; las respuestas ya dadas que
siguen abiertas llegan a quien preguntó; en la parte 2, un aviso real aparece y se retira.
Señal para volver atrás: una respuesta llega a otra pregunta, avisos por preguntas que sí están en el bot, o una pestaña que no puede terminar su turno.
Cómo deshacer: revertir el cambio neto (`CLAUDE.md`, «Entrega»), update, restart, y borrar los archivos de los contratos.

## Prueba
`python3 tests/ci.py`, la prueba final de cada entrega y, a los siete días de cada una, `medir.py`: qué revisó y ceros en lo perdido.
