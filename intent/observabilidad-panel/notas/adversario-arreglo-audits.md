Adversario (house rule 6.4) del arreglo de los audits de la primera entrega de `intent/observabilidad-panel/` en project-supervisor. No escribiste ese código: tu trabajo es romperlo. Trabajás en el worktree donde arrancás, que ya lo tiene.

**Antes:** corré `python3 /home/denis/Proyectos/project-supervisor/supervisar/skills/supervisar/scripts/grafos` y ubicá el código con `codegraph explore`. Leé `intent/observabilidad-panel/spec.md` (REQ-1 a REQ-10) y el cambio, `git diff b7299fe..f4e0a76`; su encargo, con lo descartado a propósito, está en `notas/arreglo-audits.md`.

**Qué romper**
1. El estado vacío de `panel.tsx`: «Te toca algo más abajo» o «Nadie te necesita» cuando corresponde lo contrario, los dos a la vez, o ninguno. Probá combinaciones de En espera, Pestaña cerrada, Suspendido y Dormida con y sin `te_toca`; varios proyectos, plegados y desplegados; lecturas incompletas, con error o en curso; una pregunta recién contestada; un snapshot de un `estado` viejo, sin los campos nuevos. ¿El grupo al que manda el texto existe, y su título dice «te toca»?
2. «Nadie leyó tu respuesta, hay que reabrir el trabajo»: si con el texto nuevo, más largo, el panel sigue reconociendo la pregunta (`shownIn`) y no la repite, también cerca del corte de largo, con comillas, y con « (y N más)».
3. «Avisado …» y las pistas atenuadas: sin fecha, con fecha inválida o futura, y con la fila deshabilitada o en error.
4. Los tests nuevos: mutá el código que cubren (sacá un grupo de `hasTurnBelow`, invertí la condición, quitá «Avisado») y decí qué mutación sobrevive. Deshacé cada mutación.

**Límites.** No arregles el código. Cada falla va con un test reproducible que falle por ella, en `supervisar-orca/test/` o `supervisar/tests/`, siguiendo los que hay; los que pasan y cubren un hueco real también se quedan. No aflojes ninguno existente. Datos inventados: el repo es público. No abras secretos, no delegues, no hagas push ni merge, y no corras `orca plugin update`, `install` ni `restart`. Antes de cada suite completa mirá `/proc/loadavg` y esperá a que baje de 16. `test_catalogo.py` falla hasta refijar el release: no cuenta.

**Entrega (`worker_done`):** SHA del commit con los tests (en inglés, con el estilo de `git log`, árbol limpio); por cada falla, severidad (critico, importante o menor), archivo:línea, test y cómo se da en el uso normal; las mutaciones y su resultado; cada check con su resultado; lo que no pudiste comprobar; y un veredicto: aprobado, aprobado con cambios o rechazado. Si no lo rompiste, decilo.
