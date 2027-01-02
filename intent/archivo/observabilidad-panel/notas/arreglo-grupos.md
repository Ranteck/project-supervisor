Separar las preguntas de los trabajos quietos y cambiar dos nombres en el panel de `supervisar-orca/`, project-supervisor. Trabajás en el worktree donde arrancás, rama `observabilidad-panel/e1-grupos`. Diseño decidido y aprobado por Denis: sin brainstorming, plan mode ni aprobación. Leé REQ-9, REQ-11 y REQ-12 de `intent/observabilidad-panel/spec.md` y mirá `intent/observabilidad-panel/notas/propuesta-recuadros.png` (opción a). Ubicá el código con `codegraph explore`, después de correr `python3 /home/denis/Proyectos/project-supervisor/supervisar/skills/supervisar/scripts/grafos`.

**Cambio, en `supervisar-orca/src/panel.tsx`, final de `Panel`:**
1. Los cuatro `Collapsible` de En espera, Pestaña cerrada, Suspendido y Dormida, en su orden de hoy, quedan dentro de un solo `<Box background="card" border radius="md" paddingX="xs" paddingY="md" gap="md">`, cuyo primer hijo es `<Heading level={1}>Trabajos quietos</Heading>`. El `Box` sale solo si alguno de los cuatro tiene filas. Las preguntas, los avisos y el `EmptyState` siguen afuera, arriba. Dos valores tienen motivo, que va en un comentario de una línea: `card` y no `muted`, porque en el tema claro `muted` es igual al fondo de la fila bajo el mouse; `xs` y no `sm`, porque a 320 px se cortaría «te toca N».
2. Grupo Pestaña cerrada: título `Cerrada, no sigue sola`, descripción `Los mensajes esperan hasta que la abras.`
3. Grupo Dormida: título `Dormida, se despierta sola`, descripción `Sigue cuando le llega un mensaje.` (hoy no tiene).
4. Los títulos siguen pasando por `marked` (cantidad y «te toca N»). No cambian qué entra en cada grupo, el orden, las filas, `FALLEN_REOPEN_HINT`, `DORMANT_HINT`, los `label` de las listas, el «Pestaña cerrada» que va junto a «Ir a la pestaña» en una pregunta, ni el contador.

**Tests, primero y verlos fallar** (`supervisar-orca/test/panel.test.tsx`, con los helpers que ya hay):
- con preguntas y con cada uno de los cuatro grupos por separado como único grupo: un solo «Trabajos quietos», el grupo adentro del `Box` y las preguntas afuera;
- sin ninguno de los cuatro: ni título ni `Box`, y «Nadie te necesita» como hoy;
- sin preguntas y con una fila «te toca»: «Te toca algo más abajo» afuera del `Box`;
- los dos títulos y descripciones exactos, con « · 3 · te toca 1».
Los tests que buscan los nombres viejos de los dos grupos (`panel.test.tsx`, `adversario-plegado.test.tsx`, `adversario-reabrir.test.tsx`, `adversario-pestanas.test.ts`) cambian solo esa cadena, porque el nombre cambió a pedido; no aflojes ninguno ni conviertas una cadena exacta en una expresión.

**`supervisar-orca/README.md`:** donde nombra el grupo **Pestaña cerrada**, poné **Cerrada**; **Dormida** queda. En la frase de la línea 5 que presenta los trabajos caídos, sumá una oración corta: los cuatro grupos van debajo de las preguntas, en el recuadro **Trabajos quietos**. No reescribas el resto.

**Alcance.** Solo eso. No toques `worker.ts`, `supervisar/orca-catalog.json` (`test_catalogo.py` falla hasta refijar el release) ni `intent/`.
**Checks:** en `supervisar-orca/`, `orca plugin check` y `orca plugin test` completo. Antes de la suite completa mirá `/proc/loadavg` y esperá a que baje de 16; en el ciclo rojo-verde corré solo los tests que tocás. No corras `orca plugin update`, `install`, `restart` ni `dev load`.
Datos inventados: el repo es público. No abras secretos, no delegues, no hagas push ni merge. Un commit en inglés con el estilo de `git log`, árbol limpio.
**Entrega (`worker_done`):** SHA, qué hiciste por cada punto, la falla vista antes del cambio, cada check con su resultado y lo que no pudiste comprobar.
