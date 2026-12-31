# Concilio chico: quién es el tercero de la 8.4 (2a y 2b)

Revisá en **solo lectura**: no edites, no commitees, no delegues. No busques ni leas nada en `~/.config` ni en perfiles del navegador.

**Uso:** estas reglas las leen los agentes de una sola persona, Denis, en todos sus proyectos. Denis ya aprobó el texto exacto; si
cambia una palabra, hay que volver a preguntarle. Pedí un cambio solo si el texto falla en el uso normal.

**Leé:** `intent/reparto-por-margen/reglas.md`, secciones 1, 2a y 2b; el escenario `E157`, casos (d), (e) y (f), en
`supervisar/tests/escenarios.md`; y, para el contexto, `/home/denis/Proyectos/house-rules/HOUSE-RULES.md` (8.3 y 8.4) y
`~/.claude/CLAUDE.md` («Reparto con Codex y Antigravity»).

**Qué pidió Denis:** «Cualquiera de los 3 puede opinar, que haya pasado menos» y «Neon pero lo mismo aplica a los otros». Aprobó esta
lectura: el tercero es el que no participó en esa revisión; casi siempre es Neon; si Neon ya reemplazó a uno, le toca al reemplazado, y si
todavía no tiene cuota no hay tercero y el desacuerdo le llega a Denis. Opina una vez y no decide.

**Buscá:**
1. Una lectura normal de 2a y 2b que lleve a otro tercero, a que alguien opine sobre su propio diseño o a un comando equivocado.
2. Contradicciones con el resto de la 8.4 o con el párrafo de respaldo de Neon, que queda igual.
3. Si `E157` (d), (e) y (f) comprueban eso, con los criterios bien puestos.

Los demás textos ya pasaron su concilio: no los reabras. Cada hallazgo lleva severidad (critico, importante, menor), archivo y línea, el
caso concreto que falla y el texto que propondrías. Verificá cada cita y marcá las opiniones como tales. Lo raro y reparable va en una
línea como riesgo aceptado.

Cerrá con un veredicto: aprobado, aprobado con cambios o rechazado. Mandá todo en el cuerpo de `worker_done`, sin escribir archivos.
