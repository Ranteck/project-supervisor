Arreglo único de la primera entrega de `intent/observabilidad-panel/` en project-supervisor, por los hallazgos del adversario, `/code-review` y `pr-review-toolkit`. Trabajás en tu propio worktree. Diseño decidido: sin brainstorming, plan mode ni aprobación.

**Antes:** corré `python3 /home/denis/Proyectos/project-supervisor/supervisar/skills/supervisar/scripts/grafos` y usá `codegraph explore` y `graphify query`. Leé `intent/observabilidad-panel/spec.md` y «Contrato» y «waiting» de `plan.md`; están aceptados.

**Los tests del adversario ya están y fallan por cuatro defectos.** No los edites, salvo lo del punto 9:
`supervisar/tests/test_adversario_pestanas.py` y `supervisar-orca/test/adversario-pestanas.test.ts`.

**Código**
1. `panel.tsx`, `FallenRow`: la lista oculta la pregunta nombrada (`waiting_msg`) aunque `waiting` la traiga cortada a 200 caracteres. Ocultala solo si `waiting` contiene su texto entero (`withoutReplacement`). (`h_b17fb287a6e0`)
2. `estado`: una pregunta hecha después de despertar (handle nuevo, mismo pane, sin alta nueva) queda `missing_tab` al cerrar, y la fila dice «No avisó qué espera». Para trabajos cerrados o dormidos, sumá a lo pendiente las de su pane con motivo `missing_tab`, como ya se hace con `answered_unread`. Siguen sin aparecer en las listas comunes (REQ-9). (`h_dfc131ba9104`)
3. `estado`: con un `decisión:` del orquestador para esa pregunta, su respuesta sin leer no cuenta como `unread`. (`h_c92859ba247a`)
4. `estado`: una suspendida que está despierta no usa el último motivo (`stale`); eso vale solo cerrada o dormida. (`h_60ee74808697`)

**Tests que faltan**
5. Pestaña abierta y quieta con una pregunta sin contestar, y con un conflicto: la fila de «En espera» lleva `te_toca`. (`h_424275d2781d`)
6. Dormida con agente quieto y un `espera:` anterior a esa quietud: «No avisó qué espera».
7. `panel.test.tsx`: `waiting_at` distinto de `created_at`, y comprobar la hora que recibe `RelativeTime`.

**Textos**
8. `SKILL.md`, paso 2 de «Si reportás a uno»: que se lea que las opciones van en el cuerpo: «mandalo como `pregunta:`: en el asunto, qué hacer (con el link o comando); en el cuerpo, `opciones: a) Hecho · b) No pude`. Sin secretos (…)». Paso 11: después de «ni crees tareas» agregá «: `estado` daría el motivo por viejo».
   Comentarios y docs, con el código delante: `estado` (el de `unread` omite las resueltas; el docstring de `waiting_text` no nombra `stale` ni las filas que trabajan; el de «Las preguntas de los caídos salen de las listas comunes» se lee al revés); `resumen.md` («respuesta» también es condicional); `README.md` del plugin (la hora sale si no se sabe desde cuándo está quieto, también en una dormida sin agente a la vista; «Contestada» sale solo en Pestaña cerrada); `fuentes.ts` («nothing may refer to it»: `te_toca` sí queda); `test_estado.py` («regla de hoy» envejece); el título «with its three fields» de `worker.test.ts`.
9. `adversario-pestanas.test.ts` lee `../../supervisar/`, que no existe en el espejo de `supervisar-orca`: que los casos `e2e` se salteen con motivo si falta ese archivo, y que borren la carpeta temporal que crean.
10. `correr-escenario`: sumá `E139` al conjunto `SONNET`.

**Alcance.** Solo esos archivos y las dos copias de `estado`, que quedan idénticas. No toques `supervisar/orca-catalog.json` (`test_catalogo.py` falla hasta refijar el release). Descartados, no los hagas: `onDiscard` en `waitingFor`; que un motivo gane sobre una respuesta libre ya leída (regla 2 del plan). No aflojes tests.

**Checks:** `python3 tests/ci.py` con `test_estado`, `test_adversario_pestanas`, `test_skill`, `test_correr_escenario`, `test_guardia` y `test_traza`; `bash tests/supervisar-orca-copia.sh`; `orca plugin check` y `orca plugin test` en `supervisar-orca/` (668 y los nuevos). Corré a la vez los que no dependan entre sí. No corras `orca plugin update`, `install` ni `restart`.

Datos inventados: el repo es público. No abras secretos, no delegues, no hagas push ni merge. Commits en inglés con el estilo de `git log`, árbol limpio.
**Entrega (`worker_done`):** SHA, qué hiciste por cada punto, cada check con su resultado y lo que no pudiste comprobar.
