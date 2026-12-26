Arreglo de lo que confirmaron el adversario, `/code-review` y `review-pr` en la primera entrega de `intent/observabilidad-panel/`, project-supervisor. Trabajás en el worktree donde arrancás, rama `observabilidad-panel/adv`, base `0a01516`, que ya trae el test que falla. Diseño decidido: sin brainstorming, plan mode ni aprobación.

**Antes:** corré `python3 /home/denis/Proyectos/project-supervisor/supervisar/skills/supervisar/scripts/grafos` y ubicá el código con `codegraph explore`. Contexto: `intent/observabilidad-panel/spec.md` (aceptado) y `notas/arreglo-recien-contestada.md`.

**Cambios de comportamiento**, test primero y verlo fallar:
1. `h_18130d3f6600`, `supervisar-orca/src/worker.ts`, `answerQuestion`. Si el panel contesta, o saca con «Ya resuelta», una pregunta que ya tenía respuesta en su pestaña, el handler `responder` devuelve `answered: true`: el panel la esconde, pero el worker no la da por contestada y «En espera» sigue diciendo «Te toca» por ella. En ese caso (origen `panel`, `closed: 'answered'`, una sola respuesta), el worker tiene que dejar su vista igual que tras un envío propio: marcarla en `answered`, rehacer `recent`, avisar `pendientes.changed` y actualizar la barra. Un solo código para los dos caminos. Los otros cierres (`conflict`, `replaced`, `resolved`…), los del bot y los errores quedan como hoy. El test ya está: «a question already answered in its tab does not leave Te toca algo más abajo for it»; no lo edites. Agregá el de «Ya resuelta».
2. `h_f2df0702b511`, `worker.ts`, `visible()`. Al reabrir una pestaña, su fila sale de `caidos`, `suspendidos` y `dormidas`, pero la de `en_espera` sigue pidiendo «Nadie leyó tu respuesta, hay que reabrir el trabajo» hasta la próxima lectura. Sacá de `en_espera` la fila de un run reabierto que lleve `te_toca` y cuyo `waiting_msg` no sea una pregunta ni un conflicto que siga a la vista tras `filterSnapshot`. Se quedan: la que nombra una pregunta todavía abierta (reabrir no la contesta), la que no lleva `te_toca` y la que no trae `waiting_msg`. No compares el texto de `waiting`. Tests: esos casos, y que otro run no se toque.
3. `h_661f5692269d`, `estado`, `question_line`, en las dos copias, idénticas: sacá la marca «reemplaza a msg_…» en cualquier posición, como `withoutReplacement` en `panel.tsx`; hoy solo al final. Test con la marca en el medio.

**Tests que faltaban** (pasan sin tocar el código; comprobá que fallan al mutarlo y deshacé la mutación):
4. `h_b8b6f98b6235`, `test_estado.py`, `test_la_respuesta_sin_leer_le_toca_a_denis_si_esta_cerrado_o_dormido`: sumá una respuesta `definitiva:` sin leer y el trabajo suspendido.
5. `h_aebc049aface`, `panel.test.tsx`: una pregunta con la marca de reemplazo y otra con un salto de línea, mostradas enteras en la fila, no se repiten en su lista.

**Textos:**
6. `h_4f2f660e2cb2`, `supervisar/skills/supervisar/SKILL.md`, «Si reportás a uno», párrafo «Si Denis tiene que abrir un link o correr un comando»: que diga que el cuerpo lleva `opciones: a) Hecho · b) No pude` y además `contexto:`, como toda `pregunta:`. Conservá ese literal entero, lo buscan `test_skill.py` y E141.
7. `h_5c27c4e9cd59`, `supervisar/skills/supervisar/assets/resumen.md`, «En espera»: agregá `` · `<msg_id>` `` después de «Te toca», que es lo que `estado` imprime. No cambies la salida de `estado`.
8. `h_4620974c25cf`, `supervisar-orca/README.md`: «Al contestar o resolver desde el panel lo que nombra una fila con **Te toca**, la fila sale en el momento» vale solo para las de **En espera**; decilo, y que en los otros grupos la marca queda porque todavía hay que reabrir el trabajo.

**Descartado a propósito:** sacar la marca de `caidos`, `suspendidos` o `dormidas` al contestar; registrar los campos inválidos que se descartan; tratar distinto una respuesta repetida sin leer.

**Alcance.** Solo eso. No toques `supervisar/orca-catalog.json` (`test_catalogo.py` falla hasta refijar el release) ni `intent/`. No aflojes ningún test.

**Checks:** en `supervisar/tests`, `python3 -B -m unittest test_estado test_adversario_pestanas test_skill`; `bash tests/supervisar-orca-copia.sh`; en `supervisar-orca/`, `orca plugin check` y `orca plugin test` completo. Antes de cada suite completa mirá `/proc/loadavg` y esperá a que baje de 16; en el ciclo rojo-verde corré solo los tests que tocás. No corras `orca plugin update`, `install` ni `restart`.

Datos inventados: el repo es público. No abras secretos, no delegues, no hagas push ni merge. Un commit en inglés con el estilo de `git log`, con los trailers `Fixes: f4e0a76` y `Severity: importante`, árbol limpio.
**Entrega (`worker_done`):** SHA, qué hiciste por cada punto, la falla vista antes de cada arreglo, cada check con su resultado y lo que no pudiste comprobar.
