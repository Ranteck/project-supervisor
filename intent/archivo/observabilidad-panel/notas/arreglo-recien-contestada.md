Arreglo de un hallazgo de los audits (`h_a8997de7f6e2`) en la primera entrega de `intent/observabilidad-panel/`, project-supervisor. Trabajás en el worktree donde arrancás, rama `observabilidad-panel/e1-aud`, base `f4e0a76`. Diseño decidido: sin brainstorming, plan mode ni aprobación.

**Antes:** corré `python3 /home/denis/Proyectos/project-supervisor/supervisar/skills/supervisar/scripts/grafos` y ubicá el código con `codegraph explore`. Contexto: `intent/observabilidad-panel/spec.md` (aceptado).

**Falla.** Un orquestador abierto y quieto con una sola pregunta sale en «En espera» con `te_toca`. Al contestarla desde el panel (o con «Ya resuelta»), `filterSnapshot` (`supervisar-orca/src/worker.ts`) la saca de `questions` y `conflicts`, pero la fila de `en_espera` sigue marcada hasta la próxima lectura, hasta un minuto después. Con la cola vacía, el panel dice «Te toca algo más abajo» por lo que se acaba de contestar.

**Cambio**
1. `estado`, armado de `en_espera`: agregar `waiting_msg` cuando la fila lleva `te_toca`. En las dos copias, idénticas. La salida de texto de `estado` no cambia.
2. Pasarlo por el script de `fuentes.ts`, su validación (como en `waitingFor`: uno inválido se descarta solo, sin perder la fila) y el tipo `Waiting` de `protocol.ts`.
3. `filterSnapshot`: sacar de `en_espera` la fila cuyo `waiting_msg` sea una pregunta (sin `free_text`) o un conflicto que **ese mismo filtro acaba de sacar de la vista**. No alcanza con mirar `answered`/`settled`: una lectura posterior puede traer el mismo id con razón (dormida con «Nadie leyó tu respuesta…», o contestada con otro texto) y esa fila tiene que quedar. Un conflicto sobre un id ya contestado también queda hasta que se resuelva. Sin `en_espera` en la vista, el campo sigue ausente.
4. No toques `caidos`, `suspendidos` ni `dormidas`: ahí, contestada la pregunta, sigue habiendo que reabrir el trabajo y la marca es cierta.
5. Una frase en `supervisar-orca/README.md`, donde describe **En espera**, solo si lo que dice deja de ser cierto.

**Tests primero, y verlos fallar.** De punta a punta con el worker y el panel si los tests existentes lo permiten; si no, en cada capa: contestar la única pregunta de una fila en espera → «Nadie te necesita» y sin el grupo «En espera»; lo mismo con «Ya resuelta» y con un conflicto resuelto; con dos preguntas del mismo trabajo, contestar una deja la otra en la cola; tras una lectura nueva con el mismo `waiting_msg` y la pregunta ya fuera de `questions`, la fila aparece; una fila sin `waiting_msg` (`estado` viejo) queda como hoy. Un test existente cambia solo si compara la fila entera y le falta el campo nuevo; no aflojes ninguno.

**Alcance.** Solo eso. No toques `supervisar/orca-catalog.json` (`test_catalogo.py` falla hasta refijar el release) ni `SKILL.md`.

**Checks:** en `supervisar/tests`, `python3 -B -m unittest test_estado test_adversario_pestanas`; `bash tests/supervisar-orca-copia.sh`; en `supervisar-orca/`, `orca plugin check` y `orca plugin test` (674 y los nuevos). Antes de cada suite completa mirá `/proc/loadavg` y esperá a que baje de 16; para el ciclo rojo-verde corré solo los tests que tocás. No corras `orca plugin update`, `install` ni `restart`.

Datos inventados: el repo es público. No abras secretos, no delegues, no hagas push ni merge. Un commit en inglés con el estilo de `git log`, con los trailers `Fixes: f4e0a76` y `Severity: importante`, árbol limpio.
**Entrega (`worker_done`):** SHA, qué hiciste por cada punto, la falla vista antes del arreglo, cada check con su resultado y lo que no pudiste comprobar.
