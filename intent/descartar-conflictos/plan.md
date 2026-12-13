# Plan: descartar conflictos (desde spec.md 2026-12-13 e intent.md 2026-12-13)
Estado: borrador · Spec: `intent/descartar-conflictos/spec.md` (aceptado, 6e953b9)

> **Para workers:** cada `### Tarea` es un paso. Leé plan, spec y `fable-respuesta-*.md`. TDD.

## Restricciones globales
- Arranca tras el merge de `bot-supervisor` a `main`, rebasando la rama: parte de su
  `answer_label` con separadores, `questions()` y `answerQuestion(…, origin)`.
- `estado` tiene copia idéntica en `supervisar-orca/scripts/estado` (`tests/supervisar-orca-copia.sh`).
- Prefijos del cuerpo: `definitiva: ` (`Re:`) y `anulada: ` (`decisión:`, marca como
  `ya resuelta (panel)`); `estado` los lee sin distinguir mayúsculas ni el espacio.
- Contrato de origen (REQ-4), en cada conflicto de `estado`: lista `answers` de `{ text, origin }`
  en orden de llegada, con `origin` `supervisor` (`Re:` desde la terminal registrada del
  supervisor), `tab` (`decisión:`) u `other` (otro `Re:`: panel, bot o un supervisor anterior).
  Reemplaza a `supervisor_answers` y `tab_answers` en todos sus consumidores.

## Archivos que cambian
Existentes: en `supervisar/`, `skills/supervisar/scripts/estado`, `skills/supervisar/SKILL.md`,
`tests/test_estado.py`, `tests/escenarios.md`, `orca-catalog.json`; en `supervisar-orca/`,
`scripts/estado`, `src/{worker,fuentes,protocol}.ts`, `src/panel.tsx`, `src/panel.check.ts`,
`test/{worker,panel,vigia-worker}.test.*`, `test/fixtures/estado.json`, `README.md`; `src/bot-worker.ts` si lee conflictos.
Nuevos: ninguno.

## Tests a escribir
| Test (comportamiento observable) | REQ |
| --- | --- |
| `estado`: conflicto + `ya resuelta (panel)` → cerrada `resolved`, `answers: []`, fuera de `conflicts` | REQ-1 |
| `worker`: "Ya resuelta" sobre un conflicto manda solo la marca al supervisor, nada al orquestador; la barra deja de contarlo sin otra lectura | REQ-1, REQ-2 |
| `estado`: `Re:` `definitiva: b) no` tras `a` y `b` → `answered` con `b) no`; dos definitivas → la última por fecha, con la entrada invertida; `definitiva:` vacía no cuenta | REQ-3 |
| `worker`: respuesta del panel sobre un conflicto sale como `definitiva: <texto>`, también texto fuera de opciones; desde el bot sigue `closed: conflict` | REQ-3 |
| `worker`: conflicto cerrado entre lectura y envío → rechazo sin envío, para responder y descartar; envío fallido → el conflicto sigue | REQ-1, REQ-3 |
| `estado`: dos `Re:` distintos → `answers` con origen `supervisor` y `other` | REQ-4 |
| `panel`: un conflicto muestra origen (`other`), opciones, campo, aviso sin pestaña e "Ir a la pestaña" secundario; tocar una opción, enviar texto o "Confirmar" lo saca y baja el contador; "Cancelar" no | REQ-1, REQ-3, REQ-4 |
| `estado`: `Re:` `a — aprobado` + `decisión:` `a) Permission granted…` → `answered`; con rótulo distinto, sigue en conflicto | REQ-5 |
| `estado`: `pregunta: … reemplaza a <id>` cierra el conflicto en los dos órdenes (`Re:` luego `decisión:` y al revés) | REQ-6 |
| `estado`: `decisión:` `anulada: …` y después `Re:` `a` (uno y dos) → cerrada, fuera de `conflicts` | REQ-7 |
| `escenarios.md`, corridos con `correr-escenario`: `decisión:` con rótulo, `definitiva:` del supervisor y del orquestador, repregunta con `reemplaza a` y ambas respuestas, anulación con gate y respuesta tardía | REQ-3, REQ-5, REQ-6, REQ-7 |

## Orden de trabajo
### Tarea 0: contrato (REQ-4)
`estado` emite `answers`, también en su markdown, y todos los consumidores la leen: un commit.
El resultado de `answerQuestion` sigue con `answers: string[]` (`msg_868bbd109681`).

### Tarea 1: `estado` (REQ-1, 3, 5, 6, 7)
En `questions()`, en este orden: una definitiva cierra `answered` con la última, sin prefijo y sin
pasar por `answer_label`, aunque haya marca o motivo; lo que hoy cierra, cierra igual; lo que
sería conflicto con marca cierra `resolved`, `answers: []`. `anulada:` no es respuesta. Sin terminal
registrada, todo `Re:` es `other`. Copia y pytest.

### Tarea 2: worker (REQ-1, 2, 3)
En `answerQuestion` con origen `panel`, `resuelta` y `reply` se aceptan sobre un conflicto de la
lectura fresca; `reply` manda `definitiva: <body>` (el largo aplica al texto de Denis). Origen
`bot`: sin cambios. `filterSnapshot` filtra también `conflicts`; `panel.responder` registra si
salió como definitiva. Un test lee la salida real de `estado` con el parser del plugin.

### Tarea 3: panel (REQ-1, 4)
El detalle de un conflicto es el de una pregunta normal más el bloque de respuestas con origen
(`other`: «otro canal») y los mismos controles habilitados y confirmación que una pregunta normal:
fuera el bloqueo por conflicto, el botón sólido, el pie oculto y el ternario de las opciones. Aviso: el de `fable-respuesta-spec-3.md`. `panel.check.ts` y README.

### Tarea 4: reglas en `SKILL.md` (REQ-3, 5, 6, 7)
Fila `decisión:`: con opciones, empieza con `<rótulo>) `; para retirar, `anulada: <motivo>`.
Paso 3 del supervisor: la `decisión:` tras `orca search` lleva rótulo; cuando Denis elige en un
conflicto, `reply` con `definitiva: …` si sigue abierto. Paso 4 del orquestador: `definitiva:`
gana; si había repreguntado, cierra esa con `decisión:` sin prefijo y con su rótulo y resuelve su
gate; respuesta distinta de la aplicada → `pregunta:` con `reemplaza a <msg_id>` y las dos
respuestas; una respuesta a una pregunta retirada no se aplica. Paso 9: retirar resuelve el gate
con `anulada: …`. `escenarios.md`: actualizar E3, sacar "sin reemplaza a" y sumar la tabla.

### Tarea 5: release
Tras el merge a `main` y el espejo: un pin vigente en `supervisar/orca-catalog.json`, coherente con el
manifiesto espejo, como `227e23e`, coordinado con la Tarea 6 de `bot-supervisor`; `test_catalogo.py` verde.

Paralelismo: 0 primero; después 1 a 4 juntas (no comparten archivos); 5 tras el merge.

## Riesgos
- `estado` corre en el panel y en el supervisor: una regresión deja ambos sin lista.

## Prueba
pytest de `supervisar/tests`, `bash tests/supervisar-orca-copia.sh`, `orca plugin test` y
`orca plugin check`. Prueba final de `supervisar` en carpeta limpia. Prueba manual reinstalando el plugin:
descartar un conflicto y responder otro.
