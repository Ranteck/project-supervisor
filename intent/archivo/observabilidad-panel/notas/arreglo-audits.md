Arreglo de los audits de la primera entrega de `intent/observabilidad-panel/` en project-supervisor. Trabajás en el worktree donde arrancás. Diseño decidido: sin brainstorming, plan mode ni aprobación.

**Antes:** corré `python3 /home/denis/Proyectos/project-supervisor/supervisar/skills/supervisar/scripts/grafos` y ubicá el código con `codegraph explore`. Contexto: `intent/observabilidad-panel/spec.md` (aceptado).

**Cambios**
1. `supervisar-orca/src/panel.tsx`, `EmptyState` «Nadie te necesita» (`h_fac31127e763`): puede salir con un «te toca» plegado más abajo (una respuesta que nadie leyó, o la pregunta de una pestaña cerrada). Si alguna fila de En espera, Pestaña cerrada, Suspendido o Dormida tiene `te_toca`, en su lugar va otro `EmptyState` con título «Te toca algo más abajo», descripción «Abrí los grupos que dicen «te toca».» y sin el icono de tilde (uno que el host tenga y encaje). Las demás condiciones, el contador y el encabezado no cambian (REQ-9). Primero el test, y verlo fallar: una cerrada, una dormida y una en espera con la marca; sin marca sigue «Nadie te necesita».
2. `estado`, `waiting_text` (`h_cec703e7623b`): «Nadie leyó tu respuesta, hay que reabrirla» pasa a «Nadie leyó tu respuesta, hay que reabrir el trabajo». Cambialo en las dos copias, los tests, `panel.check.ts` y `intent/observabilidad-panel/plan.md`. No toques las pistas «Tocá para reabrirla…», que hablan de la pestaña.
3. `TurnLine` (`h_2ddcd270c2dd`): «Avisado » antes de la hora, dentro de un `Text` atenuado, como hace «Actualizado» en el encabezado.
4. `FallenRow` (`h_f7707ebbac9d`): la pista para tocar (`hint`) va `muted size="sm"`.
5. `supervisar-orca/README.md`, segundo párrafo (`h_628b98c0c62b`): «hace cuánto» → «hace cuánto lo avisó»; «La pregunta que ese texto ya nombra» → «La pregunta que ese texto muestra entera»; y cuándo sale «Te toca algo más abajo» en vez del estado vacío.

**Alcance.** Solo eso. Las dos copias de `estado` quedan idénticas. No toques `supervisar/orca-catalog.json` (`test_catalogo.py` falla hasta refijar el release) ni `SKILL.md`. Descartados, no los hagas: evitar que una pregunta de más de 200 caracteres salga cortada y después entera (es a propósito); el aviso «Sus preguntas no le llegan a nadie…». Un test cambia solo donde cambia el texto pedido; no aflojes ninguno.

**Checks**, a la vez los que no dependan entre sí: en `supervisar/tests`, `python3 -B -m unittest test_estado` y `test_adversario_pestanas`; `bash tests/supervisar-orca-copia.sh`; en `supervisar-orca/`, `orca plugin check` y `orca plugin test` (672 y los nuevos). No corras `orca plugin update`, `install` ni `restart`.

Datos inventados: el repo es público. No abras secretos, no delegues, no hagas push ni merge. Commits en inglés con el estilo de `git log`, árbol limpio.
**Entrega (`worker_done`):** SHA, qué hiciste por cada punto, cada check con su resultado y lo que no pudiste comprobar.
