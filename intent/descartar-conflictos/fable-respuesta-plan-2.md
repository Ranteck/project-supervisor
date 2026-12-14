# Respuesta de Fable: revisión final del plan `descartar-conflictos`

Veredicto: **aprobado con cambios**. Codex 1 se resuelve sin ninguna de las tres opciones, con
tres palabras en la Tarea 4. Codex 4 es (a), con dos precisiones. Los 21 cambios de abajo dejan
el plan en 748 palabras.

## 1. Codex 1: la `decisión:` de cierre va solo si la repregunta sigue abierta
El conflicto en P2 lo crea el propio orquestador: P2 con `Re: a` ya está `answered`, y lo único
que la reabre es la `decisión: b` que manda para "cerrarla". Esa `decisión:` existe en REQ-3 para
sacar la repregunta del panel; si ya tiene respuesta, ya salió.

Regla para el paso 4: al llegar una `definitiva:` sobre la original, el orquestador la aplica
siempre y manda la `decisión:` de cierre solo si la repregunta sigue sin respuesta. Con eso:
- P1 queda `answered` con `b` (la definitiva gana a `replaced`, paso 1 de la Tarea 1).
- P2 queda `answered` con `a`, como estaba. Nada en el panel.
- El orquestador aplica `b`, que es lo que pide REQ-3 ("la aplica por encima de las anteriores").

No toca `estado` ni el spec. Lo que queda inexacto: el registro de P2 dice `a` y rige `b`. Solo se
ve en el mensaje de cierre si alguien intenta responder P2 desde una vista vieja.

Por qué no las otras:
- (a) contradice texto aceptado: REQ-3 y su escenario dicen "sin el prefijo". Pide el OK de Denis
  para enmendar el spec y una forma más de mensaje en `estado`, y solo compra el registro exacto
  de una pregunta ya cerrada.
- (b) contradice el escenario aceptado "GIVEN el orquestador ya repreguntó WHEN llega
  `definitiva: b) no` THEN cierra la nueva", y descarta un fallo explícito de Denis.
- (c) pide que `estado` siga la cadena P1→P2; hoy solo guarda el conjunto de reemplazadas.

El caso es angosto. El panel no puede mandar una definitiva sobre P1 una vez que existe P2: la
lectura fresca la encuentra cerrada y rechaza. Quedan los segundos entre esa lectura y el envío,
y un supervisor que no verifique que el conflicto sigue abierto (la Tarea 4 ya se lo pide).

El orden inverso no cambia: si el `Re: a` sobre P2 llega después de la `decisión: b` de cierre,
P2 queda en conflicto y corre REQ-6 como siempre.

## 2. Codex 4: (a), con dos precisiones
Con (b) queda un gate abierto que nombra una pregunta cerrada. El paso 9 busca por `msg_id`, así
que un orquestador que retoma tras un traspaso tendría que reconstruir la cadena desde los
asuntos. Con (a) vale siempre lo mismo: todo gate abierto nombra una pregunta abierta.

Precisiones:
- **En el flujo de REQ-6 el gate de P1 casi siempre ya está resuelto**: el paso 9 lo resuelve con
  la primera respuesta válida y el conflicto aparece con la segunda. Ahí lo que importa es el
  gate nuevo: P2 lleva el suyo si lo que frena sigue sin despachar. "Resolver el viejo con
  `reemplazada por <P2>`" aplica cuando sigue abierto, que es el flujo "`Re:` no válido →
  `reemplaza a`" del paso 4 de `bot-supervisor` (`d5ccf8b`), que hoy tiene este mismo hueco. Una
  sola regla en el paso 9 cubre los dos.
- **Orden**: primero el gate nuevo, después resolver el viejo, para que la tarea nunca quede sin
  gate. No verifiqué si Orca admite dos gates abiertos en una tarea (la ayuda no lo dice y no
  creé gates: solo lectura). Si no los admite, resolver y crear en el mismo turno, sin lanzar
  nada entre medio. El escenario de REQ-6 lo define al correrlo.

El gate nuevo va sobre la misma tarea si sigue sin despachar; si ya se lanzó, rige la regla
general del paso 9 (tarea nueva con `task-create`).

## 3. Revisión final
Los cambios del concilio están bien aplicados. Sobre ellos:
- **El test de salida real pasa a la Tarea 0.** Es la prueba del contrato y va con el commit que
  lo introduce: las tareas 1 a 4 arrancan de un contrato verificado. Sigue sin solapar archivos.
  Cómo obtener la salida real (correr `estado` desde el test o un golden que pytest compare) lo
  elige el worker.
- **La Tarea 3 pierde el inventario** (bloqueo, botón sólido, pie, ternario). Codex 2 pedía
  reemplazarlo, no sumarle: fue el inventario el que omitió `replyDisabled`. Queda la conducta, y
  la fila 7 la prueba con interacción.
- **Salen frases que ya dicen una fila de tests o una restricción**: "`anulada:` no es respuesta"
  (la restricción de prefijos y la fila 10), "Origen `bot`: sin cambios" (fila 4) y "Sin terminal
  registrada…" (pasa a "si hay" en el contrato).
- **`src/bot-worker.ts` sale de "Existentes"**: no existe en esta rama y, por `msg_868bbd109681`,
  recibe las respuestas como `string[]` desde `answerQuestion`.
- Cada REQ MUST conserva su test: REQ-1 (filas 1, 2, 5, 7), REQ-2 (2), REQ-3 (3, 4, 5, 7, 11),
  REQ-4 (6, 7), REQ-5 (8, 11), REQ-6 (9, 11), REQ-7 (10, 11).

No hace falta otra ronda de concilio: los dos cambios de diseño resuelven hallazgos suyos con
texto de reglas, sin código ni `estado`, y los escenarios los ejercitan con agentes reales. En
`concilio-plan.md`: Codex 1 resuelto con "si sigue abierta" y Codex 4 con (a).

No corrí tests ni escenarios. La reproducción de Codex 1 la tomé de su reporte y la contrasté
leyendo `questions()` de `bot-supervisor`.

## Cambios al plan
El número entre paréntesis es la diferencia de palabras.

**1. Encabezado para workers** (-5)

Antes:

````text
> **Para workers:** cada `### Tarea` es un paso. Leé plan, spec y `fable-respuesta-*.md`. TDD.
````

Después:

````text
> **Para workers:** leé plan, spec y `fable-respuesta-*.md`. TDD.
````

**2. Restricciones: arranque** (-2)

Antes:

````text
- Arranca tras el merge de `bot-supervisor` a `main`, rebasando la rama: parte de su
  `answer_label` con separadores, `questions()` y `answerQuestion(…, origin)`.
````

Después:

````text
- Arranca tras el merge de `bot-supervisor` a `main` (rebase): parte de su `answer_label` con
  separadores, `questions()` y `answerQuestion(…, origin)`.
````

**3. Restricciones: copia** (-1)

Antes:

````text
- `estado` tiene copia idéntica en `supervisar-orca/scripts/estado` (`tests/supervisar-orca-copia.sh`).
````

Después:

````text
- `estado` tiene copia idéntica en `supervisar-orca/scripts/estado`.
````

**4. Restricciones: contrato** (-8)

Antes:

````text
  en orden de llegada, con `origin` `supervisor` (`Re:` desde la terminal registrada del
  supervisor), `tab` (`decisión:`) u `other` (otro `Re:`: panel, bot o un supervisor anterior).
  Reemplaza a `supervisor_answers` y `tab_answers` en todos sus consumidores.
````

Después:

````text
  en orden de llegada, con `origin` `supervisor` (`Re:` desde la terminal registrada del
  supervisor, si hay), `tab` (`decisión:`) u `other` (otro `Re:`). Reemplaza a
  `supervisor_answers` y `tab_answers`.
````

**5. Archivos** (-7)

Antes:

````text
Existentes: en `supervisar/`, `skills/supervisar/scripts/estado`, `skills/supervisar/SKILL.md`,
`tests/test_estado.py`, `tests/escenarios.md`, `orca-catalog.json`; en `supervisar-orca/`,
`scripts/estado`, `src/{worker,fuentes,protocol}.ts`, `src/panel.tsx`, `src/panel.check.ts`,
`test/{worker,panel,vigia-worker}.test.*`, `test/fixtures/estado.json`, `README.md`; `src/bot-worker.ts` si lee conflictos.
Nuevos: ninguno.
````

Después:

````text
Existentes: en `supervisar/`, `skills/supervisar/{scripts/estado,SKILL.md}`,
`tests/{test_estado.py,escenarios.md}`, `orca-catalog.json`; en `supervisar-orca/`,
`scripts/estado`, `src/{worker,fuentes,protocol,panel.check}.ts`, `src/panel.tsx`,
`test/{worker,panel,vigia-worker}.test.*`, `test/fixtures/estado.json`, `README.md`.
Nuevos: ninguno.
````

**6. Tests, fila 1** (-1)

Antes:

````text
→ cerrada `resolved`, `answers: []`, fuera de `conflicts` | REQ-1 |
````

Después:

````text
→ `resolved`, `answers: []`, fuera de `conflicts` | REQ-1 |
````

**7. Tests, fila 3** (-1)

Antes:

````text
| `estado`: `Re:` `definitiva: b) no` tras `a` y `b` → `answered` con `b) no`; dos definitivas → la última por fecha, con la entrada invertida; `definitiva:` vacía no cuenta | REQ-3 |
````

Después:

````text
| `estado`: `Re:` `definitiva: b) no` tras `a` y `b` → `answered` con `b) no`; de dos, la última por fecha, con la entrada invertida; vacía no cuenta | REQ-3 |
````

**8. Tests, fila 4** (-2)

Antes:

````text
| `worker`: respuesta del panel sobre un conflicto sale como `definitiva: <texto>`, también texto fuera de opciones; desde el bot sigue `closed: conflict` | REQ-3 |
````

Después:

````text
| `worker`: del panel, la respuesta a un conflicto sale como `definitiva: <texto>`, también texto libre; del bot sigue `closed: conflict` | REQ-3 |
````

**9. Tests, fila 5** (-1)

Antes:

````text
rechazo sin envío, para responder y descartar; envío fallido → el conflicto sigue | REQ-1, REQ-3 |
````

Después:

````text
rechazo sin envío, al responder y al descartar; envío fallido → sigue | REQ-1, REQ-3 |
````

**10. Tests, fila 7** (-3)

Antes:

````text
tocar una opción, enviar texto o "Confirmar" lo saca y baja el contador; "Cancelar" no | REQ-1, REQ-3, REQ-4 |
````

Después:

````text
opción, texto o "Confirmar" lo sacan y bajan el contador; "Cancelar" no | REQ-1, REQ-3, REQ-4 |
````

**11. Tests, fila 8** (-2)

Antes:

````text
→ `answered`; con rótulo distinto, sigue en conflicto | REQ-5 |
````

Después:

````text
→ `answered`; con otro rótulo, conflicto | REQ-5 |
````

**12. Tests, fila 11** (+6)

Antes:

````text
`definitiva:` del supervisor y del orquestador, repregunta con `reemplaza a` y ambas respuestas, anulación con gate y respuesta tardía | REQ-3, REQ-5, REQ-6, REQ-7 |
````

Después:

````text
`definitiva:` del supervisor y del orquestador (repregunta abierta y respondida), repregunta con `reemplaza a`, ambas respuestas y su gate, anulación con gate y respuesta tardía | REQ-3, REQ-5, REQ-6, REQ-7 |
````

**13. Tarea 0** (+9)

Antes:

````text
`estado` emite `answers`, también en su markdown, y todos los consumidores la leen: un commit.
El resultado de `answerQuestion` sigue con `answers: string[]` (`msg_868bbd109681`).
````

Después:

````text
`estado` emite `answers`, también en su markdown, y todos los consumidores la leen: un commit,
con un test que pasa su salida real por el parser del plugin. `answerQuestion` sigue devolviendo
`answers: string[]`.
````

**14. Tarea 1** (-11)

Antes:

````text
`resolved`, `answers: []`. `anulada:` no es respuesta. Sin terminal
registrada, todo `Re:` es `other`. Copia y pytest.
````

Después:

````text
`resolved`, `answers: []`. Copia y pytest.
````

**15. Tarea 2** (-17)

Antes:

````text
(el largo aplica al texto de Denis). Origen
`bot`: sin cambios. `filterSnapshot` filtra también `conflicts`; `panel.responder` registra si
salió como definitiva. Un test lee la salida real de `estado` con el parser del plugin.
````

Después:

````text
(el largo aplica al texto de Denis).
`filterSnapshot` filtra también `conflicts`; `panel.responder` registra si salió como definitiva.
````

**16. Tarea 3** (-21)

Antes:

````text
El detalle de un conflicto es el de una pregunta normal más el bloque de respuestas con origen
(`other`: «otro canal») y los mismos controles habilitados y confirmación que una pregunta normal:
fuera el bloqueo por conflicto, el botón sólido, el pie oculto y el ternario de las opciones. Aviso: el de `fable-respuesta-spec-3.md`. `panel.check.ts` y README.
````

Después:

````text
El detalle de un conflicto es el de una pregunta normal, con sus controles habilitados y su
confirmación, más el bloque de respuestas con origen (`other`: «otro canal»). Aviso: el de
`fable-respuesta-spec-3.md`. `panel.check.ts` y README.
````

**17. Tarea 4** (+12)

Antes:

````text
Fila `decisión:`: con opciones, empieza con `<rótulo>) `; para retirar, `anulada: <motivo>`.
Paso 3 del supervisor: la `decisión:` tras `orca search` lleva rótulo; cuando Denis elige en un
conflicto, `reply` con `definitiva: …` si sigue abierto. Paso 4 del orquestador: `definitiva:`
gana; si había repreguntado, cierra esa con `decisión:` sin prefijo y con su rótulo y resuelve su
gate; respuesta distinta de la aplicada → `pregunta:` con `reemplaza a <msg_id>` y las dos
respuestas; una respuesta a una pregunta retirada no se aplica. Paso 9: retirar resuelve el gate
con `anulada: …`. `escenarios.md`: actualizar E3, sacar "sin reemplaza a" y sumar la tabla.
````

Después:

````text
Fila `decisión:`: con opciones, empieza con `<rótulo>) `; para retirar, `anulada: <motivo>`.
Paso 3 del supervisor: su `decisión:` tras `orca search` lleva rótulo; ante un conflicto abierto,
`reply` con `definitiva: …`. Paso 4 del orquestador: `definitiva:` gana; si la repregunta sigue
abierta, la cierra con `decisión:` sin prefijo y con su rótulo y resuelve su gate; respuesta
distinta de la aplicada → `pregunta:` con `reemplaza a <msg_id>` y las dos respuestas; la
respuesta a una pregunta retirada no se aplica. Paso 9: retirar resuelve el gate con
`anulada: …`; al repreguntar, gate nuevo y el viejo, si sigue abierto, resuelto con
`reemplazada por <msg_id>`. `escenarios.md`: actualizar E3, sacar "sin reemplaza a" y sumar la
tabla.
````

**18. Tarea 5** (-1)

Antes:

````text
coherente con el
manifiesto espejo, como `227e23e`, coordinado con la Tarea 6 de `bot-supervisor`; `test_catalogo.py` verde.
````

Después:

````text
coherente con el
manifiesto espejo y coordinado con la Tarea 6 de `bot-supervisor`; `test_catalogo.py` verde.
````

**19. Paralelismo** (-4)

Antes:

````text
Paralelismo: 0 primero; después 1 a 4 juntas (no comparten archivos); 5 tras el merge.
````

Después:

````text
Paralelismo: 0 primero; después 1 a 4 juntas (no comparten archivos).
````

**20. Tests, fila 2** (-3)

Antes:

````text
manda solo la marca al supervisor, nada al orquestador; la barra
````

Después:

````text
manda solo la marca al supervisor; la barra
````

**21. Tests, fila 9** (-2)

Antes:

````text
cierra el conflicto en los dos órdenes (`Re:` luego `decisión:` y al revés) | REQ-6 |
````

Después:

````text
cierra el conflicto con `Re:` y `decisión:` en los dos órdenes | REQ-6 |
````

Con los 21 cambios el plan queda en 748 palabras (límite 750, mismo conteo de siempre).
