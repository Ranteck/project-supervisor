# Paso 4: concilio sobre el código

Revisá en **solo lectura**: no edites, no commitees, no delegues. No busques ni leas nada en `~/.config` ni en perfiles del navegador, ni escribas
en `~/.local/state`. Si querés probar algo, HOME temporal.

**Rango:** `git diff main...HEAD -- supervisar/`. **Leé** en `intent/reparto-por-margen/`: `spec.md` (manda), `decisiones/1-interfaz-integridad.md`,
`intent.md`, `encargos/paso-1.md`, `encargos/paso-2.md` y el final de `avance.md`.

**Uso:** `repartir` lo corre cada orquestador de una sola persona, varios a la vez, para lanzar workers en todos sus proyectos. El merge lo
activa enseguida, sobre un registro con cientos de líneas de la versión vieja. Si se rompe, nadie lanza nada; si cuenta mal, gasta en
silencio la cuota de una revisión crítica.

**Buscá:**
1. REQ por REQ (1 a 10 y 12): dónde se cumple y qué test lo comprueba. Nombrá el que no se cumple o no tiene test.
2. Los escenarios del spec, corridos o seguidos en el código con sus números.
3. El paso de la versión vieja a la nueva: líneas sin `clase` ni `paso`, y sesiones que todavía corren con el código viejo.
4. Que un mensaje o el motivo digan algo falso o que un agente entendería mal. `SKILL.md` contra lo que el código hace.
5. Casos normales que cambian sin que el spec lo diga: segundo plano, concilio, terminal reusada, `--retry-of`.
6. Código que sobra.

**Ya decidido, no lo reabras:** los costos y mínimos del spec; Codex sin lugar para rutina la mayor parte del día; en segundo plano no hay
Antigravity; «Sin cuota» de `SKILL.md` cambia aparte, con otro OK; y los riesgos aceptados y lo descartado del adversario en `avance.md`.

Un hallazgo pide cambio si falla en el uso normal, pierde datos o expone secretos. Lo raro que se repara repitiendo va en una línea como
riesgo aceptado. Cada hallazgo lleva severidad (critico, importante, menor), archivo y línea, el caso concreto con sus números y el cambio que harías.
Verificá cada cita antes de reportarla y marcá las opiniones.

Cerrá con un veredicto: aprobado, aprobado con cambios o rechazado. Mandá todo en el cuerpo de `worker_done`, sin escribir archivos.
