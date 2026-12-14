# Respuesta de Fable: plan `descartar-conflictos`

Veredicto: **aprobado con cambios**. Las cuatro elecciones tuyas quedan (1a, 2a, 3a, 4 sí), con
ajustes en 1, 3 y 4. La revisión suma un bug que el plan no cubre (la barra sigue contando el
conflicto respondido) y un orden de tareas que contradice su propio riesgo. Los 15 cambios de
abajo dejan el plan en 748 palabras.

## Lo que verifiqué
- `worker.ts:48-57`: `filterSnapshot` filtra solo `questions`. Tras un envío, `worker.ts:239`
  guarda esa vista y `vigia-worker.ts:14` cuenta `questions + conflicts`.
- Buzón real: los 142 `Re:` a preguntas del supervisor salieron de 12 terminales; la registrada
  hoy en `supervisar/terminal` mandó 2. El panel responde desde una terminal nueva por envío
  (`fuentes.ts:414`, `Supervisar · respuesta`).
- `test_catalogo.py:44-51`: `releases[-1].commit` tiene que ser el subtree split de
  `supervisar-orca` en HEAD. `227e23e` cambió `commit` y `contentHash` de la única entrada
  (0.1.0); no agregó otra.
- Consumidores de `supervisor_answers`/`tab_answers`: `estado` (dos copias, también su salida en
  markdown, líneas 517-518), `fuentes.ts`, `protocol.ts`, `worker.ts`, `panel.tsx`,
  `panel.check.ts`, `test/fixtures/estado.json` y los tests de worker, panel, vigia-worker y
  `test_estado.py`.
- `questions()` de `bot-supervisor` (196-284): con motivo excluyente y respuestas ya pisa a
  `answered`, y toda pregunta cerrada emite `answers` con todos los cuerpos.

## 1. Contrato de origen: (a), con valores `supervisor`, `tab`, `other`
Una lista conserva el orden de llegada, y la primera es la que el orquestador aplicó (REQ-11 de
`bot-supervisor`). (b) cambia en silencio qué significa `supervisor_answers` (hoy son todos los
`Re:`): un consumidor sin actualizar mostraría menos en vez de fallar en el parser. (c) no
alcanza: `estado` no ve el storage del plugin, así que el origen se completaría en el worker y
quedarían dos fuentes para un campo.

Ajustes:
- Valores en inglés, como `tab_answers`, `missing_tab` y los `reason`: `supervisor`, `tab`,
  `other`.
- `supervisor` es solo la terminal registrada hoy. Un `Re:` del supervisor anterior a un traspaso
  sale `other`, igual que el panel y el bot. Por eso el panel muestra `other` como «otro canal»,
  nunca «panel». Alcanza para "cuando se conoce" de REQ-4.
- La `decisión:` que el supervisor se manda tras `orca search` sale `tab`: es una respuesta dada
  en la pestaña.
- El contrato va primero y solo (Tarea 0). El plan pone "2 tras 1, 3 tras 2" y a la vez "el
  contrato en un solo commit con todos": con ese orden, el commit de la Tarea 1 deja al parser
  del plugin sin poder leer `estado` hasta la Tarea 2, y los tests del plugin no lo ven porque
  leen un fixture. Con la Tarea 0 hecha, 1 a 4 no comparten archivos y van juntas.

## 2. Cuándo arrancar: (a)
Lo fija el spec aceptado (Concerns: "Va después del merge de `bot-supervisor`"). (b) tampoco
entrega antes: una rama apilada sobre `feat/bot-supervisor` no se puede mergear hasta que mergee
la de ellos, y la Tarea 1 toca la función vecina a `answer_label`, donde ellos todavía tienen que
meter los separadores. Si ese merge se atrasa, cambiar el orden es decisión de Denis.

Avisale ahora a `orq-bot-supervisor` que `supervisor_answers` y `tab_answers` pasan a
`answers: [{ text, origin }]`, para que `bot-worker` reciba las respuestas de un conflicto solo
por `answerQuestion` y no lea esos campos.

## 3. Release: (a), y no es una entrada nueva
No hay opción real: el test exige que el pin sea el split de HEAD, así que cada merge que toque
`supervisar-orca/` lo mueve. Es la misma entrada con `commit` y `contentHash` nuevos. Si la
Tarea 6 de `bot-supervisor` sigue pendiente cuando mergees, un solo pin sirve a los dos; el
aviso que ya tiene el plan lo cubre.

`test_catalogo.py` va a dar rojo desde la Tarea 0 hasta la 5 (lo deduzco del test, no lo corrí):
es lo esperado y el test no se toca.

## 4. Precedencia: sí, la definitiva gana a `replaced`
No es una regla nueva: `8e4ea52` ya pisa cualquier motivo con `answered` cuando hay respuestas.
La definitiva solo cambia cuáles se listan. En orden:
1. Hay un `Re:` con `definitiva:` → `answered`, `answers: [la última, sin prefijo]`.
2. Si no, lo que hoy cierra, cierra igual. Incluye marca con una sola respuesta (`answered`) y
   `replaced` con dos (`answered` con las dos).
3. Si no, lo que hoy sería conflicto, con marca → `resolved`, `answers: []`.
4. Si no, conflicto.

Tu redacción ("marca + dos o más respuestas → `resolved`") también cambiaría el caso `replaced`
con dos respuestas y marca, que hoy es `answered`. El paso 3 solo reemplaza la salida "conflicto".

En el paso 3 hay que vaciar `answers`: la línea de hoy emite todos los cuerpos y
`fuentes.ts:483` rechaza un `resolved` con respuestas. La fila 1 de tests ya lo pide.

## 5. Revisión del plan
- **La barra sigue contando el conflicto** (REQ-1). `filterSnapshot` no filtra `conflicts`: tras
  responder o descartar, la barra lo cuenta hasta la próxima lectura de `estado` (hasta un minuto)
  y, si el panel se vuelve a montar, reaparece y tocarlo da "ya fue respondida desde el panel".
  Va en la Tarea 2 con su test.
- **Prefijos escritos por un LLM.** `anulada:` la escribe el orquestador y `definitiva:` a veces
  el supervisor. Si `estado` exige la forma exacta, un `Anulada:` deja la pregunta en la lista,
  que es el bug de esta feature. Se escriben exactos; `estado` compara sin mayúsculas y con o sin
  espacio tras los dos puntos.
- **Tests.** Cada REQ MUST tiene el suyo. Faltaban tres casos que hoy nada comprueba: la regla de
  REQ-5 (la `decisión:` lleva rótulo) y "ignora las respuestas posteriores" de REQ-7 son conducta
  del orquestador y solo las ve `escenarios.md`; el envío fallido sobre un conflicto es un
  escenario del spec.
- **Log.** `panel.responder` tiene que decir si la respuesta salió como definitiva (house rules
  4.4).
- **Prueba manual.** Puede no haber conflictos reales ese día (hoy `estado` dio cero): se arman
  dos de prueba.
- **Palabras.** El texto del aviso ya está en `fable-respuesta-spec-3.md`; el plan lo cita.

## Fuera del plan
- Para el concilio (6.4): que ataque `questions()` con los mismos mensajes en otro orden
  (definitiva, marca, `reemplaza a`, `anulada:`).
- El parser del plugin se prueba con un fixture escrito a mano. Un desfase con la salida real de
  `estado` solo lo ve la prueba manual: no la saltees.
- El plan de `bot-supervisor` también dice "entrada nueva" en su Tarea 6.
- No verifiqué si Orca acepta dos entradas con la misma versión, ni corrí ningún test.

## Cambios al plan
El número entre paréntesis es la diferencia de palabras.

**1. Restricciones: prefijos** (-6)

Antes:

````text
- Marcas fijas: `ya resuelta (panel)` y cuerpos de `decisión:` que empiezan con `anulada: `
  cierran sin respuesta; un `Re:` cuyo cuerpo empieza con `definitiva: ` es el fallo de Denis.
````

Después:

````text
- Prefijos del cuerpo: `definitiva: ` (`Re:`) y `anulada: ` (`decisión:`, marca como
  `ya resuelta (panel)`); `estado` los lee sin distinguir mayúsculas ni el espacio.
````

**2. Restricciones: contrato** (+3)

Antes:

````text
lista `answers` de `{ text, origin }`
  con `origin` `supervisor` (`Re:` desde la terminal registrada del supervisor), `pestaña`
  (`decisión:` del orquestador) u `otro` (`Re:` desde otra terminal: panel o bot). Reemplaza a
  `supervisor_answers` y `tab_answers` en todos sus consumidores.
````

Después:

````text
lista `answers` de `{ text, origin }`
  en orden de llegada, con `origin` `supervisor` (`Re:` desde la terminal registrada del
  supervisor), `tab` (`decisión:`) u `other` (otro `Re:`: panel, bot o un supervisor anterior).
  Reemplaza a `supervisor_answers` y `tab_answers` en todos sus consumidores.
````

**3. Archivos** (+1)

Antes:

````text
`test/{worker,panel}.test.*`
````

Después:

````text
`test/{worker,panel,vigia-worker}.test.*`, `test/fixtures/estado.json`
````

**4. Tests, fila 2** (+8)

Antes:

````text
nada al orquestador | REQ-1, REQ-2 |
````

Después:

````text
nada al orquestador; la barra deja de contarlo sin otra lectura | REQ-1, REQ-2 |
````

**5. Tests, fila 5** (+6)

Antes:

````text
para responder y descartar | REQ-3 |
````

Después:

````text
para responder y descartar; envío fallido → el conflicto sigue | REQ-1, REQ-3 |
````

**6. Tests, fila 6** (+0)

Antes:

````text
con origen `supervisor` y `otro` | REQ-4 |
````

Después:

````text
con origen `supervisor` y `other` | REQ-4 |
````

**7. Tests, fila 11** (+7)

Antes:

````text
| `escenarios.md`: definitiva, repregunta con `reemplaza a` y ambas respuestas, anulación con gate | REQ-3, REQ-6, REQ-7 |
````

Después:

````text
| `escenarios.md`: `decisión:` con rótulo, definitiva, repregunta con `reemplaza a` y ambas respuestas, anulación con gate y respuesta tardía | REQ-3, REQ-5, REQ-6, REQ-7 |
````

**8. Tarea 0 nueva y Tarea 1** (+20)

Antes:

````text
### Tarea 1: `estado` (REQ-1, 3, 4, 5, 6, 7)
En `questions()`: las definitivas no pasan por `answer_label` y cierran `answered` con la última
sin prefijo; sin definitiva, una marca cierra `resolved` con dos o más respuestas (con una, la
precedencia de hoy); `anulada:` no es respuesta. Lista `answers` con origen. Copia y pytest.
````

Después:

````text
### Tarea 0: contrato (REQ-4)
`estado` emite `answers`, también en su markdown, y todos los consumidores la leen: un commit.

### Tarea 1: `estado` (REQ-1, 3, 5, 6, 7)
En `questions()`, en este orden: una definitiva cierra `answered` con la última, sin prefijo y sin
pasar por `answer_label`, aunque haya marca o motivo; lo que hoy cierra, cierra igual; lo que
sería conflicto con marca cierra `resolved`, `answers: []`. `anulada:` no es respuesta. Copia y
pytest.
````

**9. Tarea 2** (+1)

Antes:

````text
Origen
`bot`: sin cambios. `Conflict.answers` en `protocol.ts`, `fuentes.ts` y los mensajes de cierre.
````

Después:

````text
Origen
`bot`: sin cambios. `filterSnapshot` filtra también `conflicts`; `panel.responder` registra si
salió como definitiva.
````

**10. Tarea 3** (-20)

Antes:

````text
más el bloque de respuestas con origen:
fuera el botón sólido, el pie oculto y el ternario que reemplaza las opciones. Aviso: «Tocá la
respuesta que vale o escribí otra: le llega al orquestador como definitiva. Si ya está resuelto,
"Ya resuelta" lo saca de acá sin avisarle.» `panel.check.ts` y README.
````

Después:

````text
más el bloque de respuestas con origen
(`other`: «otro canal»): fuera el botón sólido, el pie oculto y el ternario que reemplaza las
opciones. Aviso: el de `fable-respuesta-spec-3.md`. `panel.check.ts` y README.
````

**11. Tarea 5** (+2)

Antes:

````text
entrada nueva en `supervisar/orca-catalog.json` fijada en el
commit espejo, como `227e23e`
````

Después:

````text
la entrada de `supervisar/orca-catalog.json` pasa al `commit` y
`contentHash` del espejo, como `227e23e`
````

**12. Paralelismo** (-2)

Antes:

````text
Paralelismo: 1 y 4 juntas; 2 tras 1 (contrato `answers`); 3 tras 2; 5 tras el merge.
````

Después:

````text
Paralelismo: 0 primero; después 1 a 4 juntas (no comparten archivos); 5 tras el merge.
````

**13. Riesgos** (-20)

Antes:

````text
- Cambiar `supervisor_answers`/`tab_answers` rompe consumidores que no se actualicen (worker,
  panel, bot-worker): el contrato va en un solo commit con todos.
````

Después:

````text
(se borra)
````

**14. Prueba** (-1)

Antes:

````text
descartar y responder un conflicto real desde el panel.
````

Después:

````text
descartar un conflicto de prueba y responder otro.
````

**15. Encabezado para workers** (+0)

Antes:

````text
Leé plan, spec y `fable-respuesta-spec*.md`.
````

Después:

````text
Leé plan, spec y `fable-respuesta-*.md`.
````

Con los 15 cambios el plan queda en 748 palabras (límite 750, mismo conteo que el spec).
