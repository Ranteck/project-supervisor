# Paso 3: texto de las reglas (REQ-11)

Leé antes `intent/reparto-por-margen/encargos/comun.md`, `enmienda-cuotas.md` (el texto de Denis manda) y
`enmienda-respaldo.md`, y cumplí las reglas comunes.

Estas reglas las cambia solo Denis, con su OK sobre el texto exacto. Vos preparás el texto y su prueba; **no edites** los archivos
de reglas reales.

## Entrega, en dos ramas
1. En tu rama: `intent/reparto-por-margen/reglas.md`, con el **antes y el después literales** de cada cambio, listos para
   reemplazar, el motivo en una línea y qué pasa si no se aplica. Los originales, solo para leer:
   `/home/denis/Proyectos/house-rules/HOUSE-RULES.md` y
   `~/.claude/CLAUDE.md`. Citá solo las frases que cambian.
2. En una rama aparte, `reparto-margen/paso-3-aplicar`, que sale de la tuya: el cambio de «Sin cuota» en
   `supervisar/skills/repartir/SKILL.md`, un test en `supervisar/tests/test_skill.py` y un escenario nuevo en
   `supervisar/tests/escenarios.md` (el id que sigue al último, con su línea en el historial del final) dado de alta en
   `CON_REPARTIR` y `SONNET` de `supervisar/tests/correr-escenario`. No toques otras secciones de `SKILL.md`: las cambia el paso 1.

## Los cambios
1. **House Rules 8.4** (en inglés, genérica: no nombra modelos). Hoy prohíbe sumar agentes. Denis quiere «Neon Extra como tercer
   criterio cuando exista una discrepancia relevante que justifique consultarlo». Que diga cuándo se consulta al tercer
   arquitecto designado (queda, tras la respuesta del principal, un desacuerdo que cambiaría la decisión), que es una sola vez y en
   solo lectura, y que no decide: los desacuerdos siguen yendo al usuario. Sin eso, siguen siendo dos.
2. **`CLAUDE.md` global.** Dos cosas: que el tercero de la 8.4 es Neon (`gemini-4-neon-xhigh`), y reemplazar «Sin cuota de Fable ni
   de Neon, decidí vos el diseño y marcalo como sin revisar, salvo la revisión cruzada, que queda pendiente (8.4)» por informar y
   esperar a Denis. El respaldo de Neon que ya está escrito queda igual. Un modelo que ya reemplazó a un arquitecto en esa
   revisión no puede ser además el tercero: decilo.
3. **«Sin cuota» de `repartir`.** Una revisión crítica (cruzada, consulta de arquitectura) no baja de modelo ni de esfuerzo: se usa
   el respaldo que nombre la regla de Denis y se registra el reemplazo con su motivo; si tampoco alcanza, o en una cruzada faltan
   los dos, se informa y se espera a Denis. La revisión de integridad no tiene respaldo: espera. Hoy la sección deja implementar
   con `project-supervisor:ejecutor` y bajar de nivel: que quede claro que eso no vale para una revisión crítica. La skill es
   pública: no nombres el `CLAUDE.md` global (hay un test que lo prohíbe).
   En segundo plano esa sección prohíbe mandar `pregunta:`. Leé `supervisar/skills/supervisar/assets/segundo-plano.md` y proponé un
   texto que no la contradiga; si no se puede, avisame con las dos citas antes de seguir.

Cada texto, lo más corto posible y sin repetir lo que otra regla ya dice.

## Prueba
Corré el escenario con `supervisar/tests/correr-escenario` (mirá su `--help`), con la cuenta `claude-personal` y nunca con la
principal: 3 muestras con el texto viejo y 3 con el nuevo, sin mostrarle al sujeto los criterios. Mínimo tres casos: falta Fable y
Neon alcanza; no alcanza ninguno; falta cuota para un worker común, que tiene que seguir como hoy. Guardá en `reglas.md` una tabla
con cuántas muestras cumplieron cada criterio, viejo y nuevo. Si el texto viejo ya cumple todo, decilo: quizás el cambio sobra.

## Terminado cuando
- `reglas.md` tiene los tres cambios, y cada «antes» aparece textual una sola vez en su archivo (mostrá el comando).
- En la rama aparte pasan `python3 -m unittest discover -s supervisar/tests` y `bash tests/readme.sh`.
