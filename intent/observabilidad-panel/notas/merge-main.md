Traer `main` a la primera entrega de `observabilidad-panel`, project-supervisor. Trabajás en el worktree donde arrancás, rama `observabilidad-panel/merge-main`. Decidido: sin brainstorming, plan mode ni aprobación.

**Qué:** `git merge --no-ff d41f32c4` (ese SHA, no `main`), con las dos features enteras. HEAD trae `observabilidad-panel` (qué espera cada trabajo cerrado, suspendido o dormido, «Te toca», recuadro «Trabajos quietos»; `intent/observabilidad-panel/spec.md`).
`d41f32c4` trae, entre otras, `preguntas-al-panel` (avisos de pestaña: `intent/preguntas-al-panel/`, en ese commit), `respuesta-tras-traspaso` (aviso «Todavía sin leer»), `panel-relee` y `panel-oculta`. Antes de resolver, leé las dos specs y, por cada archivo en conflicto,
`git log -p` de cada lado desde `0f359a57`. Preparás los índices con `python3 /home/denis/Proyectos/project-supervisor/supervisar/skills/supervisar/scripts/grafos` y ubicás código con `codegraph explore`.

**Conflictos (13).** Donde los dos lados agregan, van los dos: importaciones de `fuentes.ts` (`TabNotice`, `Turn`, `WaitingFor`), escenarios de `panel.check.ts`, tests de `panel.test.tsx`, `worker.test.ts` y `test_skill.py`, `escenarios.md` (E141 antes de E142, y las dos notas de fecha), `correr-escenario` (E139 a E144, sin saltear ninguno). Los que piden criterio:
1. `supervisar/skills/supervisar/scripts/estado`: conservá `unread` y `closed_meta`; `seen`, `quiet` y `archived_tabs`; `listed`, `current` y sus dos agregados. Leé cada función entera después de unir, no solo el bloque: `pregunta`, `own_tab`, `tasks` y `current` los usan los dos lados. `supervisar-orca/scripts/estado` es copia idéntica.
2. `panel.tsx`, estado vacío: sale con `total === 0` (los avisos de pestaña cuentan, como en `main`) y ahí elige entre «Te toca algo más abajo» (`hasTurnBelow`) y «Nadie te necesita». El filtro de proyectos es el de `main`, con `tabNoticesOf`. Revisá que `hasTurnBelow` y `total` no se contradigan con proyectos plegados.
3. `worker.ts`, respuesta desde el panel: el callback recibe `code`, guarda `waiting = code` y llama a `markAnswered(Boolean(conflict))`. Comprobá que `markAnswered` hace todo lo que hacían las líneas de `main` (`settled`, `answered`, `recent.view`) y que el resultado sigue devolviendo `waiting`.
4. `README.md`: el texto de `main` (avisos de pestaña, relectura a los 4 minutos, etc.) más el nuestro (**Cerrada** en lugar de **Pestaña cerrada** como nombre del grupo, «Te toca algo más abajo», **Trabajos quietos**, qué espera cada fila). Una frase corregida: «la relectura no se atrasa más de 15 segundos desde el primero sin leer» pasa a «… desde el primer evento sin leer».
5. `supervisar/orca-catalog.json`: dejá la versión de `d41f32c4`; el release lo fija después el orquestador. `test_catalogo.py` falla hasta entonces: es lo único que puede fallar.

**Lo que no marca conflicto y hay que mirar:**
- El grupo ahora se llama «Cerrada, no sigue sola». En `respond` de `panel.tsx`, el aviso «Todavía sin leer» pasa de «reabrila desde «Pestaña cerrada»» a «reabrila desde «Cerrada, no sigue sola»», y su test, a ese texto exacto. El «Pestaña cerrada» que va junto a «Ir a la pestaña» y el error de foco no cambian. Buscá otros usos del nombre viejo del grupo en `supervisar-orca/`, `supervisar/skills/` y los tests que trae `main`.
- Los cuatro grupos siguen dentro del `Box`, y los avisos de pestaña, afuera, en su proyecto.
- Toda llamada a `python3 -c` del plugin lleva `-I`, también las de nuestro lado (`isolated-python.test.ts`).
- `SKILL.md`, `protocol.ts` y `test_estado.py` se unen solos: leé el resultado y comprobá que no se repita ni se contradiga una regla.

**Tests:** uno nuevo por cada cruce que ninguno de los dos lados prueba, como mínimo: solo un aviso de pestaña y una fila «te toca» (no sale el estado vacío, el aviso queda fuera del recuadro); responder desde el panel con el destinatario sin avisar (`waiting`) y una fila de En espera que nombra esa pregunta (sale «Todavía sin leer» y se va la fila). No aflojes, saltees ni borres ninguno; si un test de un lado contradice al otro, frená y avisame por Orca con los dos.

**Alcance.** Solo el merge y lo de arriba. No toques `intent/`. Si aparece otro defecto, informalo sin arreglarlo.

**Checks**, con carga menor a 16 en `/proc/loadavg` (si no, esperá): `orca plugin check` y `orca plugin test` en `supervisar-orca/`; `git diff --check`; `cmp` de las dos copias de `estado` y de `responder`; y con `python3 tests/ci.py supervisar/tests/<archivo>` (mirá su ayuda) `test_estado.py`, `test_skill.py`, `test_responder.py`, `test_sin_mandar.py`, `test_reconocer.py`, `test_adversario_conjunto.py`, `test_adversario_pestania_cerrada.py`, `test_adversario_reabrir.py` y `test_adversario_ya_respondida.py`, en partes paralelas de a tres como mucho; el plugin, solo. Borrá el `__pycache__` que dejen. `git merge-base --is-ancestor 4b364e7 HEAD` tiene que salir con 1. No corras `orca plugin update`, `install`, `restart` ni `dev load`.
El repo es público: datos inventados. No abras secretos, no delegues, no hagas push. Un solo commit de merge, `merge: main into observabilidad-panel`, con árbol limpio.

**Entrega (`worker_done`):** SHA; cómo resolviste cada uno de los 13 archivos y lo que tocaste fuera de los conflictos; tests nuevos y qué rompe cada uno si se saca el cruce; cada check con su resultado; y lo que no pudiste comprobar.
