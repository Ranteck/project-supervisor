# Plan: decirle al revisor dónde se rompe cada repo (desde spec.md e intent.md 2026-12-22)
Estado: aceptado
Aprobación: Denis, `msg_5a56c37d610c` a la pregunta `msg_ee508a7acc9e` (a), sobre la versión `46d4598979b8`.

Aceptarlo acepta también `textos/`, con la regla 6.8 de house rules.

## Archivos que cambian
- Nuevo: `REVIEW.md` en la raíz, con el texto de `textos/project-supervisor.md`.
- `intent/deuda.md`, y en `intent/review-md/`, `fallas-repetidas.md` y `avance.md`.
- Fuera de este repo: `HOUSE-RULES.md` de `Ranteck/house-rules` y `REVIEW.md` de trading-engine.

## Tests a escribir
| Comprobación (son textos) | REQ que cubre |
| --- | --- |
| Cada hoja tiene las tres partes y hasta 60 líneas | 1, 2 |
| Cada línea está en el registro, con sus dos tareas o su cita | 3, 4 |
| Ningún test o control atrapa entera una línea, y ninguna repite house rules o el repo | 5, 6 |
| `avance.md` tiene el mensaje a `aprender-de-fallas` con las propuestas de test | 5 |
| La 6.8 está en house rules y en las reglas instaladas de Claude, Codex y Gemini | 7 |
| Un revisor de Claude, sin que le nombren la hoja, la abre | 8, 9 |
| `/code-review` la recibe, después de publicar | 8, 9 |
| La fila del piloto dice quién, cuándo y cómo, y el método da un número con una fecha de corte | 10 |

## Orden de trabajo
Las tareas 1 a 3 van en paralelo; 4 y 5, después de la 1 (la 5, también de la 2); la 6, después de la 4.

### Tarea 1: hoja de project-supervisor (REQ-1 a REQ-6, REQ-8)
Un worker contrasta `textos/project-supervisor.md` con el código y el registro, crea `REVIEW.md` y anota en el
registro la clase de cada línea. No agrega líneas; las que saque o cambien de sentido se le muestran a
Denis en el cierre. El orquestador le manda a `aprender-de-fallas` T8 y lo que un test atrapa en parte.

### Tarea 2: house rules (REQ-7)
El orquestador se lo pide al supervisor, que abre una sesión común en ese repo (en `foco`; desde `aislado` no se
puede). Agrega la regla de
`/home/denis/orca/workspaces/project-supervisor/review-md/intent/review-md/textos/house-rules.md`,
corre `tests/install.sh`, commitea y pushea `main` en la carpeta principal, que es la instalada, y corre
`sync-agents --apply`. El orquestador lee lo instalado.

### Tarea 3: trading-engine (REQ-1 a REQ-6, REQ-9)
El orquestador le manda `textos/encargo-trading-engine.md` a `run_13ed79ca0644`. Sobre lo que devuelve hace las
tres primeras comprobaciones, anota la clase de cada línea y le muestra a Denis en el cierre las que cambiaron.

### Tarea 4: cuenta del piloto y prueba de Codex (REQ-9, REQ-10)
Un worker escribe en el registro cómo contar por clase los hallazgos, escapes y `fix` posteriores a la hoja, lo
prueba y agrega a `intent/deuda.md` dos filas: la cuenta del piloto y la prueba de Codex. La
primera apunta a `intent/archivo/review-md/fallas-repetidas.md` y nombra la fila de la revisión del piloto.

### Tarea 5: prueba de lectura (REQ-8, REQ-9)
Sobre un commit que ya tiene la hoja, un worker prepara un solo commit con dos fallas, una de una clase de la hoja y
otra ajena, que no toca `REVIEW.md` ni `intent/`. Un revisor de Claude nuevo recibe solo «revisá `<base>...<rama>`».
En `avance.md` queda si abrió la hoja antes que otro archivo que la nombre, y qué informó. El cambio y el encargo se
guardan para `/code-review` y Codex.

### Tarea 6: revisión de la hoja (REQ-1 a REQ-6, REQ-10)
Un agente nuevo hace las tres primeras comprobaciones y sigue el método de la cuenta.

## Riesgos
- **La hoja distrae.** Si en la tarea 5 el revisor pierde la falla ajena, se corre dos veces con la hoja y dos sin
  ella, antes del merge.
- **Un agente no carga house rules.** Se le propone a Denis nombrar la hoja en el encargo del concilio.

## Entrega y vuelta atrás
Antes de la prueba final: tareas 1, 2, 4, 5 y 6 anotadas en `avance.md`. La 3 frena solo el cierre.
Después del merge: `freno publicar main`; `/code-review` sobre el cambio de la tarea 5.
Comprobación: `git show origin/main:REVIEW.md` da la hoja, y el registro de la corrida la contiene o la cita.
Señal para volver atrás: la falla ajena sale en las dos corridas sin la hoja y en ninguna con ella.
Cómo deshacer: revertir según `CLAUDE.md`, Entrega; en house rules, quitar la 6.8 y correr `sync-agents --apply`; en
trading-engine, quitar la hoja.

## Prueba
`tests/plugin.sh`, `tests/readme.sh` y `tests/espejos.sh` siguen como en `main`. Después, `/code-review medium`,
`pr-review-toolkit` y la revisión de cierre.
