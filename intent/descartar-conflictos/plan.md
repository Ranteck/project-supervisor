# Plan: descartar conflictos (desde spec.md 2026-12-13 e intent.md 2026-12-13)
Estado: borrador · Spec: `intent/descartar-conflictos/spec.md` (aceptado, 6e953b9)

> **Para workers:** cada `### Tarea` es un paso. Leé plan, spec y `fable-respuesta-spec*.md`. TDD.

## Restricciones globales
- Arranca tras el merge de `bot-supervisor` a `main`, rebasando la rama: parte de su
  `answer_label` con separadores, `questions()` y `answerQuestion(…, origin)`.
- `estado` tiene copia idéntica en `supervisar-orca/scripts/estado` (`tests/supervisar-orca-copia.sh`).
- Marcas fijas: `ya resuelta (panel)` y cuerpos de `decisión:` que empiezan con `anulada: `
  cierran sin respuesta; un `Re:` cuyo cuerpo empieza con `definitiva: ` es el fallo de Denis.
- Contrato de origen (REQ-4), en cada conflicto de `estado`: lista `answers` de `{ text, origin }`
  con `origin` `supervisor` (`Re:` desde la terminal registrada del supervisor), `pestaña`
  (`decisión:` del orquestador) u `otro` (`Re:` desde otra terminal: panel o bot). Reemplaza a
  `supervisor_answers` y `tab_answers` en todos sus consumidores.

## Archivos que cambian
Existentes: en `supervisar/`, `skills/supervisar/scripts/estado`, `skills/supervisar/SKILL.md`,
`tests/test_estado.py`, `tests/escenarios.md`, `orca-catalog.json`; en `supervisar-orca/`,
`scripts/estado`, `src/{worker,fuentes,protocol}.ts`, `src/panel.tsx`, `src/panel.check.ts`,
`test/{worker,panel}.test.*`, `README.md`; `src/bot-worker.ts` (de `bot-supervisor`) si lee
conflictos. Nuevos: ninguno.

## Tests a escribir
| Test (comportamiento observable) | REQ |
| --- | --- |
| `estado`: conflicto + `ya resuelta (panel)` → cerrada `resolved`, `answers: []`, fuera de `conflicts` | REQ-1 |
| `worker`: "Ya resuelta" sobre un conflicto manda solo la marca al supervisor, nada al orquestador | REQ-1, REQ-2 |
| `estado`: `Re:` `definitiva: b) no` tras `a` y `b` → `answered` con `b) no`; dos definitivas → la última | REQ-3 |
| `worker`: respuesta del panel sobre un conflicto sale como `definitiva: <texto>`, también texto fuera de opciones; desde el bot sigue `closed: conflict` | REQ-3 |
| `worker`: conflicto cerrado entre lectura y envío → rechazo sin envío, para responder y descartar | REQ-3 |
| `estado`: dos `Re:` distintos → `answers` con origen `supervisor` y `otro` | REQ-4 |
| `panel`: en un conflicto hay opciones, campo, "Ya resuelta" (y Cancelar); el aviso no nombra la pestaña; "Ir a la pestaña" es secundario | REQ-1, REQ-4 |
| `estado`: `Re:` `a — aprobado` + `decisión:` `a) Permission granted…` → `answered`, sin conflicto | REQ-5 |
| `estado`: `pregunta: … reemplaza a <id>` cierra el conflicto en los dos órdenes (`Re:` luego `decisión:` y al revés) | REQ-6 |
| `estado`: `decisión:` `anulada: …` y después `Re:` `a` (uno y dos) → cerrada, fuera de `conflicts` | REQ-7 |
| `escenarios.md`: definitiva, repregunta con `reemplaza a` y ambas respuestas, anulación con gate | REQ-3, REQ-6, REQ-7 |

## Orden de trabajo
### Tarea 1: `estado` (REQ-1, 3, 4, 5, 6, 7)
En `questions()`: las definitivas no pasan por `answer_label` y cierran `answered` con la última
sin prefijo; sin definitiva, una marca cierra `resolved` con dos o más respuestas (con una, la
precedencia de hoy); `anulada:` no es respuesta. Lista `answers` con origen. Copia y pytest.

### Tarea 2: worker (REQ-1, 2, 3)
En `answerQuestion` con origen `panel`, `resuelta` y `reply` se aceptan sobre un conflicto de la
lectura fresca; `reply` manda `definitiva: <body>` (el largo aplica al texto de Denis). Origen
`bot`: sin cambios. `Conflict.answers` en `protocol.ts`, `fuentes.ts` y los mensajes de cierre.

### Tarea 3: panel (REQ-1, 4)
El detalle de un conflicto es el de una pregunta normal más el bloque de respuestas con origen:
fuera el botón sólido, el pie oculto y el ternario que reemplaza las opciones. Aviso: «Tocá la
respuesta que vale o escribí otra: le llega al orquestador como definitiva. Si ya está resuelto,
"Ya resuelta" lo saca de acá sin avisarle.» `panel.check.ts` y README.

### Tarea 4: reglas en `SKILL.md` (REQ-3, 5, 6, 7)
Fila `decisión:`: con opciones, empieza con `<rótulo>) `; para retirar, `anulada: <motivo>`.
Paso 3 del supervisor: la `decisión:` tras `orca search` lleva rótulo; cuando Denis elige en un
conflicto, `reply` con `definitiva: …` si sigue abierto. Paso 4 del orquestador: `definitiva:`
gana; si había repreguntado, cierra esa con `decisión:` sin prefijo y con su rótulo y resuelve su
gate; respuesta distinta de la aplicada → `pregunta:` con `reemplaza a <msg_id>` y las dos
respuestas; una respuesta a una pregunta retirada no se aplica. Paso 9: retirar resuelve el gate
con `anulada: …`. `escenarios.md`: sacar "sin reemplaza a" y sumar los escenarios de la tabla.

### Tarea 5: release
Tras el merge a `main` y el espejo: entrada nueva en `supervisar/orca-catalog.json` fijada en el
commit espejo, como `227e23e`; `test_catalogo.py` verde. Aviso a `orq-bot-supervisor` si su
Tarea 6 sigue pendiente.

Paralelismo: 1 y 4 juntas; 2 tras 1 (contrato `answers`); 3 tras 2; 5 tras el merge.

## Riesgos
- Cambiar `supervisor_answers`/`tab_answers` rompe consumidores que no se actualicen (worker,
  panel, bot-worker): el contrato va en un solo commit con todos.
- `estado` corre en el panel y en el supervisor: una regresión deja ambos sin lista.

## Prueba
pytest de `supervisar/tests`, `bash tests/supervisar-orca-copia.sh`, `orca plugin test` y
`orca plugin check`. Prueba final de `supervisar` en carpeta limpia. Prueba manual de Denis,
reinstalando el plugin: descartar y responder un conflicto real desde el panel.
