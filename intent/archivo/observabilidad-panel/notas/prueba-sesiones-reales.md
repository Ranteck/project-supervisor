Prueba con sesiones reales de la primera entrega de `intent/observabilidad-panel/` en project-supervisor. Hasta hoy las filas cerradas, suspendidas y dormidas solo se probaron con datos armados. No cambiás código: probás `estado` contra Orca de verdad y contás qué dijo. Diseño decidido: sin brainstorming ni plan mode.

**Antes:** leé `intent/observabilidad-panel/spec.md` (REQ-1 a REQ-10) y «Si reportás a uno» de `supervisar/skills/supervisar/SKILL.md` (cómo son `alta:`, `pregunta:` y `espera:`). El `estado` a probar es `supervisar/skills/supervisar/scripts/estado` de **este** worktree, no el instalado.

**Montaje, sin molestar a Denis.** El panel, el bot y la guardia miran los repos de `orca repo list`: el repo descartable **no se agrega a Orca** (nada de `orca repo add`), así ninguno lo ve ni le manda avisos. Comprobalo con `orca repo list` antes y después.
1. `mktemp -d` nuevo, `git init`, un commit inicial con `intent/prueba/intent.md` de dos líneas inventadas.
2. Todo lo que ata un run a una pestaña (`run-create`, `run-use`) corre en pestañas nuevas tuyas, creadas con `orca terminal create --worktree <este worktree> --command …`, que hacen `cd` al repo descartable. **Nunca** en tu propia pestaña, que está atada a tu despacho, ni con el run `run_1da32e39e141` ni con `run_164aee6c97c5`: a esos dos no les escribas más que tu `worker_done`.
3. Una pestaña de shell hace de supervisor: crea su run y guarda `run` y `terminal` en `.git/supervisar/` del repo descartable.
4. El orquestador de prueba es una sesión real: `claude --model haiku --permission-mode auto`, con un prompt corto que le da los comandos exactos (su `run-create`, su `alta:` al supervisor de prueba con sesión y perfil reales, y el aviso) y le pide terminar el turno sin hacer nada más.

**Casos.** En cada uno, corré `estado` y `estado --json` desde el repo descartable y copiá lo que dice la fila:
a. abierta y quieta tras `espera: <motivo>`;
b. la misma, con la pestaña cerrada: motivo y `waiting_at`;
c. `pregunta:` con opciones, abierta y después cerrada: pregunta, `te_toca`, `waiting_msg`;
d. c. contestada con la pestaña cerrada (con `responder` de este worktree, `--canal supervisor` y `--proyecto` el repo descartable; si no entrega en este montaje, `orca orchestration reply` desde la pestaña del supervisor de prueba): «Nadie leyó tu respuesta, hay que reabrir el trabajo»;
e. cerrada sin haber avisado nada: «No avisó qué espera»;
f. suspendida: con `nivel pausar` **solo** si acepta el repo descartable con `SUPERVISAR_CONTROL_DIR` apuntando a otro `mktemp -d`; nunca contra el control real;
g. dormida: solo si Orca deja dormir una pestaña desde el CLI (buscalo en `orca terminal --help` y `orca agent-context --json`). Si no, queda como no comprobado; no toques las opciones de Orca de Denis.

Cada diferencia con el spec va con el comando y la salida textual, y con el dato crudo de Orca que la explica.

**Límites.** Hasta tres sesiones de Haiku. No abras secretos, no delegues, no edites el repo, no hagas commit, push ni merge, y no corras suites ni `orca plugin …`. Cerrá solo las pestañas que creaste vos, por su handle. Al final borrá solo los `mktemp -d` que creaste, y dejá anotados los ids de los runs de prueba.

**Entrega (`worker_done`):** una línea por caso (`caso · esperado · visto · cumple | no cumple | no comprobado`), las diferencias con su evidencia, lo que no pudiste comprobar y qué quedó abierto.
