# Revisión 1-textos
Opus, contexto nuevo, solo lectura, sobre `ed6f684`: las dos hojas contra el código. Agente `af9700b5794846860`. Informe textual, sin decidir hallazgos.

**Veredictos**
- `project-supervisor.md`: aprobada con cambios.
- `trading-engine.md`: aprobada con cambios.

No corrí tests. Miré todos los hallazgos citados (título y revisión) y los commits T1-T8 (mensaje y archivos); abrí el diff solo de algunos.

**project-supervisor**

importante | «Behavior the accepted spec or plan asks for» | Calla un defecto grave si el spec lo pide, y choca con «Serious here». Además no tiene dos casos: `h_ba57172adf25` es «lo pide el plan», pero `h_2cda2be715c5` es lo contrario («el spec no lo pide»). | `A missing feature or a wording choice that the accepted spec or plan already settles, unless it causes something in "Serious here".`

importante | «Tests that were already failing on `main`» | Le queda un solo caso. `h_616706f99e17` no es un test en rojo: `tests/plugin.sh` no corre `ai-native-sdlc/tests`. El registro lo describe mal (REQ-3). También puede tapar una falla nueva en un test ya rojo. | Sacarla o buscar otro caso; si queda: `Tests that fail on main with the same error: name them, but they are not a finding on this change.`

importante | Encabezados con listas de archivos | Se leen como alcance y dejan afuera archivos donde se vio la clase: P1 en `cierre` (`h_b69d1eb4f423`), P6 en `control.py:122` (`h_859cfcd4dc53`). También escriben `firma`, `guardia`, `nivel` y `telegram`. | En la intro: `The files named are examples, not the scope.` Y sumar `cierre` a Tests, y `control.py` y `firma` a Scripts that write.

menor | «`connected`… does not» | `estado:933-935` cuenta a propósito como viva una pestaña `exited` con `connected=True` (dormida). La frase absoluta invita a un falso positivo. | `What proves the session is running, and not asleep or gone? Being listed, connected or in the same folder is not enough alone.`

menor | «installers» | No hay instalador vigente; el caso es `intent/archivo/menos-tokens/configurar.py`. | `scripts that edit settings files`

menor | «an item with nothing to quote» / «at every level» | No se entiende sin conocer el repo. | `a blocking review point with no quote` / `at both levels (foco and segundo-plano)`

menor | «Which operation, destination and version…» | Mezcla P11 y P10. | Separar: `Which exact operation, destination and version does this approval cover?` y `Can another option, or an answer with a condition, count as a yes?`

menor | «Can the reader run what the text orders…» | Mezcla P4 con P3. | Hacerla una pregunta aparte.

menor | «copies…, compared by a test» | `tests/supervisar-orca-copia.sh` compara solo cinco nombres fijos y no encontré quién lo corra. | `copies of …: only check that they match (tests/supervisar-orca-copia.sh).`

**trading-engine:** los hallazgos se guardan en su repo, que es privado.

**Clases**
P1 a P13 y T1 a T7 tienen línea; T8 está explicada. Las clases de las preguntas tienen dos tareas según el criterio del registro. No encontré un test o lint que atrape entera ninguna línea.
