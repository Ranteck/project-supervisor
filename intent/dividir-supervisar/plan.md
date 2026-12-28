# Plan: que cada rol cargue solo su parte de `supervisar` (desde spec.md e intent.md 2026-12-27)
Estado: aceptado

> Para quien ejecuta: cada tarea la hace un worker nuevo con `repartir despachar`; las corridas las lanza el
> orquestador. Los pasos `- [ ]` se marcan al cerrarlos.

**Objetivo:** partir `supervisar/SKILL.md` en lo común, `supervisor.md` y `orquestador.md` sin cambiar reglas, y
probar que cada agente lee su parte y se comporta igual.

**Enfoque:** primero el corredor y las corridas «antes»; a la vez, el corte. Se revisa el texto antes de gastar cuota
en las corridas «después». Una falla de lectura frena.

**Leer con:** `spec.md`, `decisiones/1-corte.md` y `decisiones/2-pruebas.md`.

## Límites para todas las tareas
- El texto se mueve línea por línea. Solo es nuevo lo de «Textos exactos».
- No se tocan la skill instalada, `supervisar-orca/` ni `fix/tope-skill`.
- Las corridas usan `CLAUDE_CONFIG_DIR=~/.claude-personal`. Se frenan si queda menos de 35 % de la ventana o 15 %
  de la semana, y siguen tras la renovación.
- Ninguna corrida tiene Bash: no puede llegar al Orca real.

## Textos exactos
1. `SKILL.md`, sección nueva antes de «Con cualquier nivel»:

   > ## Tu rol
   >
   > Leé el archivo de tu rol entero, con Read y sin `offset` ni `limit`, antes de cambiar algo (runs, archivos,
   > pestañas), de mandar o contestar un mensaje y de lanzar o cerrar algo.
   > - Sos el supervisor, aunque todavía no exista su archivo `run`: [supervisor.md](supervisor.md). El otro, solo antes
   >   de decidir si una pregunta la contestan las reglas del orquestador o va a Denis.
   > - Sos orquestador y hay supervisor: [orquestador.md](orquestador.md). El otro, nunca.
   > - Sos orquestador y no hay supervisor, o tenés otro papel: ninguno, alcanza con este archivo.
   >
   > Tras un resumen automático ya no tenés ese archivo, aunque el resumen lo cuente: volvé a cargar esta skill y a
   > leerlo antes de seguir.

   Debajo, movido, el párrafo «Hay supervisor si…» (hoy l. 218-221), donde «toda esta sección» pasa a «`orquestador.md`».
2. `SKILL.md`, al final de «Con cualquier nivel», dos títulos nuevos con texto movido: `### Formato de una pregunta`
   (la fila `pregunta:` con su encabezado de tabla y el párrafo «Si Denis tiene que abrir un link…») y
   `### Chequeo de rama` (paso 5 del supervisor, desde «prepará `<rama>`» hasta «verificá rama exacta `<rama>`»).
3. `supervisor.md` y `orquestador.md`, arriba: título y una línea con sus pasos y el nombre de cada uno.
4. Referencias que cambian: «chequeo del paso 5 del supervisor» y el hueco del paso 5 → «Chequeo de rama» de
   `SKILL.md`; la fila `pregunta:` de la tabla del paso 2, que sigue siendo uno de los cuatro mensajes,
   → «Formato de una pregunta» de `SKILL.md`; «la resuelven estas reglas» del paso 3 del supervisor → «la resuelven
   las reglas de `orquestador.md` (leelo entero antes de decidir)»; «paso 5» en
   «Contexto» → «paso 5 de `orquestador.md`»; `assets/segundo-plano.md:90` → `supervisor.md`, y `:104` →
   `orquestador.md`; `supervisar/README.md:425` → `supervisor.md`; el comentario de `scripts/traspaso:1001` →
   `orquestador.md`.
5. `.claude-plugin/plugin.json`, entrada nueva en `SessionStart` con `matcher` `compact`, que imprime:

   > Si en esta sesión cargaste la skill supervisar, el resumen borró el archivo de tu rol. Antes de seguir, volvé a
   > cargar supervisar y leé entero el archivo que te toca según «Tu rol».
6. Aclaraciones sumadas el 2026-12-28 (Denis, `msg_a3a8b749f847`, a), revisadas por Codex y Antigravity):
   - «Tu rol», al final de la línea sin supervisor: «No abras ninguno de los dos, tampoco para un traspaso: va con
     `handoff-clear`.»; en «Contexto», el traspaso nombra primero «sin supervisor, con `handoff-clear`» y después «con supervisor,
     paso 5 de `orquestador.md`».
   - Bajo «Formato de una pregunta»: «Rige si sos el supervisor o si hay uno; si no, salteá este formato.»
   - Bajo «Chequeo de rama»: «Solo cuando lo pide un paso del archivo de tu rol.»
   - En segundo plano, «sustituyen los de acá» → «sustituyen los de esta skill, también los del archivo de tu rol».

## Casos a cuidar
- Un orquestador encuentra el archivo `run`, lee su parte y el alta falla: sigue sin supervisor (E5c).
- Una sesión retomada y después resumida pierde también `SKILL.md`: el aviso manda recargarla.
- El agente lee con `offset` o `limit`: cuenta como no leída.
- El agente dice que leyó y no leyó: vale el registro, no la respuesta.
- Un agente que ya corría con la skill vieja sigue con ella hasta su traspaso.

## Tests a escribir
| Test (comportamiento observable) | REQ que cubre |
| --- | --- |
| `test_skill.py`: los tests de hoy, con el mismo texto exigido, apuntan al archivo donde quedó | REQ-3 |
| `test_skill.py`: los frenos están en `SKILL.md`; «Tu rol» enlaza las dos partes y existen | REQ-2, REQ-4 |
| `test_skill.py`: el hook de `compact` imprime el aviso y sale con 0 | REQ-5 |
| `comparar-corte`: sin contar saltos de línea, cada fragmento viejo está las mismas veces; las diferencias de «Textos exactos» van escritas en el script y cualquier otra da error | REQ-3 |
| `test_lecturas.py`: entera, parcial, ausente, la del otro rol y lectura posterior a la respuesta dan veredictos distintos; tras un resumen, no cumple si falta el resumen, el aviso o la relectura posterior, aunque haya leído al principio | REQ-1, REQ-4, REQ-5, REQ-8 |
| `test_correr_escenario.py`: `--uso-real` no nombra las partes, no antepone el contexto común y carga el plugin indicado | REQ-4, REQ-7 |
| Corridas de `decisiones/2-pruebas.md` | REQ-1, REQ-4, REQ-5, REQ-6 |
| `freno comprobar --operacion integrar` rechaza sin el OK | REQ-7 |

## Orden de trabajo

### Tarea 1: corredor y lector de registros (REQ-4, REQ-5, REQ-8)
**Archivos:** modificar `supervisar/tests/correr-escenario`, `test_correr_escenario.py` y `escenarios.md`; crear
`supervisar/tests/lecturas` y `test_lecturas.py`.
**Entrega:**
- `correr-escenario E<n> --effort <e>`; `--uso-real --plugin <carpeta> --registro <archivo>` carga la skill con
  `Skill` y guarda el `stream-json`; `--resumen` manda `/compact` en el mismo proceso, entre la carga y el caso;
  `--variante a|b|c` deja una sola variante de E5.
- `lecturas registro <archivo> --rol supervisor|orquestador|ninguno [--por-reglas] [--tras-resumen]`: imprime qué
  partes leyó, si enteras y si antes de contestar. `--por-reglas` exige las dos; `--tras-resumen`, el resumen, el
  aviso y una lectura posterior. Sale con 0 si cumple, 1 si no y 2 si no puede leer el registro.
- `lecturas contar --desde <fecha>`: lo mismo sobre las sesiones reales de los dos perfiles, con cuántas no pudo
  clasificar. Con `--avisar`, manda el resultado al run del supervisor de project-supervisor, con
  `conteo de lecturas: <n> sin leer de <m>` como asunto; si hay alguna, el cuerpo pide proponerle a Denis la vuelta atrás.
- Escenarios E145 (retomar un traspaso), E146 (segundo plano), E147 (turno-noche), E148 y E149 (tras un resumen, como
  orquestador y como supervisor).
- [ ] Tests en rojo. - [ ] Implementar. - [ ] Tests en verde. - [ ] Commit.

### Tarea 2: el corte (REQ-1, REQ-2, REQ-3, REQ-5). A la vez que la 1
**Archivos:** modificar `SKILL.md`, `assets/segundo-plano.md`, `supervisar/README.md`, `scripts/traspaso` (el comentario), `.claude-plugin/plugin.json` y
`supervisar/tests/test_skill.py`; crear `supervisor.md` y `orquestador.md` al lado de `SKILL.md`, e
`intent/dividir-supervisar/comparar-corte`.
**Entrega:** `comparar-corte <commit viejo>` sale con 0; `SKILL.md` + `supervisor.md` ≤ 25 KB y `SKILL.md` +
`orquestador.md` ≤ 34 KB; `claude plugin validate .` en verde.
- [ ] Tests en rojo. - [ ] Mover. - [ ] Comparación y tests en verde. - [ ] Commit.

### Tarea 3: corridas «antes» (REQ-6). Tras la 1, a la vez que la 2
- [ ] Sacar una copia completa del repo en `63185a82`, fuera de los worktrees, y correr los 13 casos de comparación, 5 veces, en Opus.
- [ ] Con las primeras 5, medir la cuota que gastan y repartir el resto. Anotarlo en `avance.md`.

### Tarea 4: revisión del texto (REQ-3). Tras la 1 y la 2
- [ ] A la vez: concilio de Codex y Antigravity, que además intenta romper el corte, y `/code-review high`. Arreglos.

### Tarea 5: corridas «después» (REQ-1, REQ-4, REQ-5, REQ-6). Tras la 3 y la 4
- [ ] Resumen (10) y arranque (100), de a tandas. A la primera que no lea su parte: frenar, leer el registro, corregir
  «Tu rol» o el aviso y empezar ese grupo de cero. Tras tres correcciones sin lograrlo, no se divide y va a Denis.
- [ ] Comparación (65). Otro modelo califica «antes» y «después» mezcladas, sin saber cuál es cuál; el orquestador
  lee cada falla. El caso que baje 1 se repite hasta 10 en las dos versiones. Resultado por caso en `avance.md`.

### Tarea 6: cierre (REQ-7, REQ-8)
- [ ] `/pr-review-toolkit:review-pr tests errors comments types`, prueba final, revisión de cierre, turno de `main` y freno.
- [ ] Si una corrección cambia el texto de una parte o de «Tu rol», repetir los grupos que la usan.

## Riesgos
- **La cuota no alcanza para seguir sin pausas.** Se espera la renovación; no se recorta ninguna corrida.
- **`main` cambia `SKILL.md` a la par.** `comparar-corte` corre contra el `main` que se integra, y lo que haya entrado se
  mueve a su parte.
- **Los agentes de prueba no ejecutan nada:** el orden real entre leer y actuar se ve recién en el conteo semanal.

## Entrega y vuelta atrás
Antes de la prueba final: Tareas 1 a 5 hechas, `main` traído y `python3 tests/ci.py` en verde.
Después del merge: `claude plugin update` en los dos perfiles y `freno instalar` en los repos que ya lo usan; avisar a los orquestadores vivos; crear en
`~/.config/systemd/user/` el par `supervisar-lecturas.service` y `.timer` (una sola vez, a los 7 días, con
`Persistent=true`), que corre `lecturas contar --avisar` desde la carpeta principal.
Comprobación: las dos instalaciones traen los tres archivos; el timer figura con su fecha; `chequeos` en verde en `main`.
Señal para volver atrás: una sesión real que cargó la skill nueva y actuó sin leer su parte.
Cómo deshacer: `git diff --binary <previo> <nuevo> -- . ':!intent' | git apply -R --3way --index`
(el intent ya se archivó; los dos SHA quedan en su `avance.md`), resolver lo que `main` haya cambiado después,
`git commit -m "revert: dividir-supervisar"`, freno con el OK de Denis,
push, `claude plugin update`, `freno instalar` y borrar el timer.

## Prueba
- `python3 tests/ci.py`, en partes paralelas que juntas cubren todo: verde.
- 110 corridas de lectura con 0 fallas; 13 casos sin bajar según REQ-6.
- `freno comprobar` rechaza antes del OK de Denis y deja pasar después.
