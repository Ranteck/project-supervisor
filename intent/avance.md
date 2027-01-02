# Avance: project-supervisor (intent raíz)

## 2026-12-15 · revisión de producto (fuente del intent nuevo)

Revisión solo lectura del intent de la migración, hecha con `product-management:product-brainstorming` y enviada al supervisor (`msg_f269dd51719d`). Copiada de un scratchpad que se borra. Denis aprobó resolver 1, 2, 3 y 5; 4 y 6 quedan para que decida si entran. Nota del orquestador: la cita del README de `supervisar-orca` sobre `skillPath` (hallazgo 4) no se verificó; `skillPath` aparece solo en `supervisar-orca/test/worker.test.ts`.


1. **Es el intent de una migración ya terminada, pero sigue actuando como intent raíz del producto.** La prueba final aprobó (intent/avance.md:147, :158). Aun así, el hook lo inyecta en cada sesión, y su "Fuera de alcance" dice "Cambiar qué hace cada skill". Bot-supervisor, observabilidad, descartar-conflictos y telegram cambian justamente eso. Cada orquestador debería frenar, o aprende a ignorar el intent raíz. Propuesta: archivar la migración (intent, spec, plan y avance) en `intent/archivo/migracion/` y escribir un intent raíz corto sobre el producto.

2. **Falta el problema del producto.** Ya no es "demasiadas skills". Por las features de hoy, parece este: coordinar varios orquestadores en paralelo sin vigilarlos y contestar incluso desde el celular. El intent nuevo debería decir eso, a quién sirve y cómo se mide el éxito. Ejemplos: preguntas que esperan más de X min, intervenciones de Denis por intent, tokens del orquestador. Hoy no hay ninguna métrica.

3. **Hay una contradicción de alcance.** El 2026-12-07 el nombre se eligió porque el repo junta "solo las del flujo de supervisión". El 2026-12-10 pasa a ser "un conglomerado de sus skills y plugins; ante la duda, lo nuevo entra". Las dos frases deciden al revés sobre `daily-flock` y `graph-engineer`. Hay que elegir una.

4. **El supuesto de los usuarios externos es débil.** Se protegen estrellas y forks, pero el monorepo tiene 0 estrellas y los espejos no funcionan solos. `supervisar` depende de Orca y de `handoff-clear`. En `supervisar-orca`, el default de `skillPath` no existe (README). El idioma tampoco está decidido: las skills están en español y los README en inglés. Propuesta: declarar si el usuario externo es objetivo. Si lo es, agregar un requisito: "cada espejo se instala y funciona solo".

5. **Sobra texto que ya no aplica.** Las restricciones sobre `feat/supervisar-orca` y `.git/supervisar/` ya se cumplieron. La CLI "después de migrar" nunca tuvo su `intent/cli/`. Cambios ocupa más de la mitad de los 6,2 KB que se inyectan en cada sesión.

6. **Falta un riesgo: un espejo puede desincronizarse.** El intent no dice quién detecta un push fallido o un commit directo en un espejo (`scripts/espejos.sh`). Si los usuarios externos importan, falta definir cómo se detecta.

Recomendación: empezar por 1 y 2 juntos. Un solo intent raíz nuevo resuelve 1, 3 y 5, y deja claro de qué cuelgan `telegram` y `observabilidad-panel`.

## 2026-12-15 · decisiones del arquitecto para el plan de métricas

Consulta 8.3 a Fable 5.2 (solo lectura). Verificado por el orquestador: `feat/telegram` en `origin/main`; tokens duplicados en `traza:1667-1670` y `traza:1738-1741`; tope de 10.000 mensajes en `estado:99`. F1 pendiente de Denis (`msg_f843ba5748b2`).


Fable 5.2 · 2026-12-15 · solo lectura. Contrasté los hechos con el código, el buzón real (3.989
mensajes), los 20 runs con alta, la telemetría del 14 y 15/12 y Langfuse.

### Resumen
- **D1:** c, pero más chica. Telegram y la pestaña ya se distinguen en Orca y no escriben nada. El
  registro es solo para panel, bot y supervisor, lo escribe un único script y la clave es el id del
  reply, sin fallback a `msg_id`.
- **D2:** tu elección alcanza. No propagues task/dispatch id.
- **D3:** CLI nuevo `metricas`, sí; importar el modelo de `traza`, no. El cálculo va en un módulo
  común que usan los dos.
- **Faltan cuatro decisiones** (F1 a F4). F1, el consumo del supervisor, necesita el OK de Denis
  porque agrega algo al spec aceptado.

### Correcciones a los hechos relevados
- `feat/telegram` ya está en `main` (`94cc1d1`), y `estado` cambió ahí. Traé `main` a tu rama antes
  de planificar.
- Panel y bot sí se distinguen dentro del proceso: `answerQuestion` recibe `'panel'`
  (`worker.ts:349`) o `'bot'` (`bot-worker.ts:378`). El dato se pierde recién en el `reply`.
- Un `reply --from run:<supervisor>` queda guardado con ese `from_handle`
  (`intent/telegram/avance.md:94-108`). Los 184 `Re:` a preguntas del supervisor salen de `term_…`.

### D1 · Canal de cada respuesta
**Elección: c, reducida.**

| Canal | De dónde sale |
| --- | --- |
| Telegram | `from_handle` del reply igual al `to_handle` de la pregunta (`run:<supervisor>`) |
| pestaña | `decisión: <id>`, la mande el orquestador o el supervisor |
| panel, "resuelta" | cuerpo `ya resuelta (panel)`; cierra la espera y se rotula aparte |
| panel, bot, supervisor | línea del registro |
| resto | "canal sin datos" |

- **Registro:** `<git-common-dir>/supervisar/respuestas.jsonl`, una línea
  `{"reply_id","canal"}`. Pregunta y fecha ya están en el mensaje de Orca.
- **Un solo escritor:** script `responder --id --canal --body-file [--proyecto]`. Hace el
  `reply --json`, toma `result.messageId` y agrega la línea. El plugin lo empaqueta como `estado` y
  `avisos` (sumalo a `tests/supervisar-orca-copia.sh`) y solo cambia los `args` de
  `sendPanelResponse`.
- **Si falla el registro, `responder` sale con 0 y avisa por stderr.** La respuesta ya salió; si
  devolviera error, el panel la daría por fallida y Denis contestaría dos veces.
- **Sin fallback a `msg_id`:** con dos replies a la misma pregunta no dice cuál es cuál. Sin id,
  "sin datos".
- **Canal `reglas`, además de `supervisor`:** el paso 3 de `supervisar` hace que el supervisor
  conteste solo lo que ya resuelven las reglas. Eso no lo respondió Denis y va aparte. `--canal`
  es obligatorio para que no se omita.

**Qué cuenta como una respuesta:** una por pregunta, con el canal de la primera válida. Una cadena
de `reemplaza a` cuenta una vez. Hay un relé que hoy se contaría como pestaña: tras una
`definitiva:`, el orquestador cierra la repregunta con `decisión:` (paso 4 de "Si reportás a
uno"). Ese `decisión:` no suma.

**Motivo:**
- (a) rompe la validez de las respuestas.
- (b) no sirve para panel ni bot: `--from` es la identidad de un buzón real, y la única sin
  terminal que está probada ya la usa Telegram.
- Un mensaje extra de Orca despertaría al supervisor y gastaría tokens por cada respuesta.

**Telegram:** no tiene que escribir el registro, ni ahora ni después. Alcanza con un comentario en
`telegram:638` y un test que fije que ese `--from` es la marca del canal.

**Orden:** el cambio del plugin va después de integrar `feat/panel-claridad`, que toca `worker.ts`,
`fuentes.ts` y `bot-worker.ts`. Hasta entonces, panel y bot salen "canal sin datos".

**Riesgo:** el supervisor es un LLM y puede usar `orca orchestration reply` directo; esa respuesta
queda sin canal. También lo anterior al cambio. No toques el `origin` de `estado`: lo consumen el
panel y Telegram.

**Qué lo comprobaría:** un test por canal; dos replies a la misma pregunta; registro sin permiso de
escritura (el reply sale y el código es 0); `definitiva:` con repregunta abierta (cuenta 1). En
uso real, la proporción de "canal sin datos" tiene que bajar casi a cero.

### D2 · Tokens por tarea y vueltas
**Elección: derivar todo de Orca y la telemetría actual.**

**Motivo:** de 305 terminales de workers, 303 tuvieron una sola tarea, así que terminal → dispatch
→ tarea es casi 1 a 1. Las otras 2 se separan por fecha. De 310 workers, 3 no tienen terminal:
"sin datos".

**Clasificá por estructura, no por título.** En los datos hay 47 hijas tituladas `paso N: …` y 31
con otros nombres (`impl`, `worker`, `hija`):
- **Paso:** raíz `paso N:` sin dispatch. Aceptado: `completed` con `result` que empieza con
  `aceptado:` (71 casos reales).
- **Hija de un paso:** concilio o arreglo según el título; el resto es la construcción.
- **Vuelta:** una por tarea, con los tokens de todos sus dispatches. Así el relanzado no se
  duplica.
- **Prueba final fallida:** se decide por el encabezado del `body`, como en `estado:task_status`,
  no por el `status`. Sus arreglos hijos suman tokens a esa misma vuelta, sin contar otra.
- **Arreglos sin paso padre** (12 raíces): se muestran aparte, no se descartan.

**Riesgo:** Antigravity no emite telemetría, así que un run que lo usa más parece más barato. Cada
fila de REQ-5 tiene que mostrar su cobertura ("6 de 11 agentes con datos"). Separá los motivos:
sin telemetría, anterior al colector (empezó el 14/12), `run_not_found`.

**Qué lo comprobaría:** una prueba de partición: tareas + sin tarea + supervisor + ajenos = total
de tokens de la ventana. Con `telegram`, los tokens por tarea tienen que coincidir con los que hoy
da `traza` por participante.

**Cuándo propagar el id:** si la partición muestra terminales con varias tareas superpuestas en el
tiempo. Hoy no pasa.

### D3 · Dónde vive
**Elección: `metricas` como CLI nuevo y el cálculo en un módulo importable** (p. ej. `medidas.py`,
al lado de `genai.py`): preguntas con su espera y canal, lectura de usos y clasificación de
tareas. Lo importan `metricas` y `traza`. `metricas` no importa `traza`.

**Motivo:**
1. `traza` arma el modelo por slug y toma el último run del intent (`traza:766-768`). Con 5, 3 y 2
   runs en tres intents, 7 de los 20 quedan fuera, y REQ-5 pide una fila por run.
2. REQ-7 necesita la clasificación dentro del exportador de `traza`. Si viviera en `metricas`, la
   importación sería circular.
3. `intent/observabilidad-panel/` (borrador) pide "mismos cálculos, sin una segunda versión de la
   lógica".
4. `traza` aborta con una fecha ilegible; el escenario de REQ-1 pide mostrar el resto.
5. `traza` carga toda la ventana en memoria: 32 MB de dos días ocupan unos 150 MB. Un mes por cada
   run no escala. `metricas` tiene que leer los archivos una sola vez, en streaming, y asignar cada
   evento a un único dueño. Dos terminales de orquestador ya pasaron por dos runs, y sumar run por
   run puede contarlas doble.

**Alcance en `traza`:** usa el módulo para las preguntas (corrige `traza:1190`, que toma la primera
respuesta aunque no sea válida) y para REQ-7. Lo demás queda igual. Para validar respuestas,
reusá `estado.question_fields` y `estado.answer_label`, sin modificar `estado`.

**Riesgo:** el protocolo de respuestas queda en `estado.questions()` y en el módulo, y pueden
divergir.

**Qué lo comprobaría:** un test que, con los mismos mensajes, exija que el módulo y
`closed_questions` de `estado` coincidan en qué preguntas están respondidas. Los tests actuales de
`traza` tienen que pasar; si alguno fija la primera respuesta inválida, explicá el cambio (6.2).

### Decisiones que faltaban

### F1 · El supervisor no aparece en ningún lado (pregunta para Denis)
REQ-5 lista runs con alta, y el supervisor no tiene alta. Desde el 14/12, sus tres sesiones suman
unos 191 M de tokens, contra 160 M de todos los orquestadores juntos. Denis quiere saber si vale
"lo que consume todo este flujo", y sin esta línea falta la parte más grande.

Además hoy se atribuye mal: `traza` solo excluye la terminal actual, y en Langfuse la "consulta"
más cara de un intent (29 M) es `term_96f8db47`, una sesión anterior del supervisor.

- **Elección:** una línea "supervisor" en el resumen por rango, fuera de los runs, y excluir esas
  terminales de los runs.
- **Cómo identificarlas, sin guardar nada nuevo:** la del archivo `terminal` más toda terminal que
  respondió una `pregunta:` de su buzón. Las temporales del panel y del bot no tienen telemetría.
- **Límite:** es una inferencia. Una sesión que no respondió nada queda en "sin atribuir", que hay
  que mostrar.
- **Trámite:** agrega algo a REQ-5; mandalo como `pregunta:` con esta recomendación.

### F2 · Un total único de tokens no sirve para juzgar desperdicio
El 96 % de la entrada de Claude y el 94 % de la de Codex son lecturas de caché, mucho más baratas.
Un total mezclado mide sobre todo cuánto duró la sesión.

- **Elección:** tres números siempre: entrada nueva, caché leída y salida. Para ordenar o comparar,
  el costo estimado de REQ-8; por eso conviene hacerlo aunque sea MAY.
- **Cambio:** `genai.uso` solo informa la caché de Codex (`genai.py:506`); falta la de Claude.
- **Rótulo:** `traza` dice "medido" para Claude. Es el precio de lista que calcula Claude Code, no
  lo que paga Denis con la suscripción. Va como estimación.

### F3 · Langfuse ya cuenta todo doble (bloquea REQ-7)
`traza` pone los tokens en el span del participante (`traza:1667-1670`) y otra vez en sus `chat`
hijos (`traza:1738-1741`). Langfuse suma ambos: 79.616.082 en `chat` y exactamente 79.616.082 en
participantes.

- **Elección:** tokens solo en los `chat`. El participante lleva tipo de tarea, id de tarea y marca
  de vuelta, y los `chat` heredan esos atributos para poder filtrar. Sumalos a
  `ATRIBUTOS_ORCA_TRAZA`, o el colector los descarta.
- **Ojo:** los `chat` de intentos anteriores hoy no se exportan; hay que incluirlos o se pierden
  los tokens de los relanzados.
- **Qué lo comprobaría:** reexportar un run y comparar el total de Langfuse con el de `metricas`.
  No verifiqué si reexportar pisa los spans viejos.

### F4 · "Sin tarea" necesita desglose
En `telegram`, el orquestador (US$ 22,30) y la consulta a Fable (US$ 12,54) son el 88 % del costo
con datos, y los dos caen en "sin tarea".

- **Elección:** mostrar "sin tarea" por rol: orquestador, consulta y sin atribuir. Cabe en REQ-3,
  que pide tokens por agente.

### Para el plan
- **Orden:** (1) traer `main`; (2) `medidas.py` y la corrección de `traza`; (3) `metricas`; (4)
  `responder` y `supervisar`; (5) Langfuse; (6) plugin, tras `panel-claridad`. 4 y 5 pueden ir en
  paralelo después de 2.
- **Fecha del rango (REQ-5):** la primera alta válida del run. Con cualquier alta, un run retomado
  entraría en dos períodos.
- **Historia:** 4 de los 20 runs ya dan `run_not_found` (no sé por qué). No guardaría copias
  todavía; van "sin datos".
- **Fuera de este intent, para avisar:** `estado` falla al llegar a 10.000 mensajes. Hoy hay 3.989
  y en diciembre entraron unos 117 por día: a ese ritmo, a principios de febrero dejan de funcionar
  `estado`, el panel, Telegram y estas métricas.
- **8.4:** no la veo necesaria. El registro es interno, sin migración, y `estado` no cambia.

## 2026-12-15 · aprobación del plan de métricas

Denis (`msg_031ba21669b6`, a): "no quiero que baje el consumo porque sí. Quiero saber si vale la pena el consumo o hay que bajarlo: si mayor consumo significa mejores cosas o no. Tal vez no es lineal el exceso de consumo con mejores cosas." El spec mide consumo y vueltas, pero no lo que se obtuvo a cambio: queda como candidato a enmienda después de este plan.

## 2026-12-16 · prueba final · run run_e692f911affd · task_a04828a6373c

prueba final: aprueba · commit fb28422c3c697c95b5c0c7a833f4e59ef8f62e81

- git rev-parse HEAD = fb28422c3c697c95b5c0c7a833f4e59ef8f62e81 · git status --porcelain vacío
- M project-supervisor → exit 0
- M project-supervisor --json → exit 0
- M telegram → exit 0
- M --desde 2026-12-14 → exit 0
- T telegram → exit 0
- bash tests/supervisar-orca-copia.sh → exit 0
- uvx --offline pytest supervisar/tests -q → exit 0 (225 passed, 8 xfailed, 244 subtests passed)
- orca plugin test . --json → exit 0 (fail 0)
- orca plugin check . --json → exit 0 (issues [], warnings [])
- Espera → pasa (medidas.analizar_preguntas con fixture propio: q1 2400 s, q2 abierta 600 s, mayor 2400, mediana 1500; fecha ilegible → espera None, "fecha ilegible", fuera de la mediana)
- Canales → pasa (telegram 3, pestaña 1, canal sin datos 1)
- Tokens → pasa (clasificar_tareas_y_vueltas con buckets reales: tarea A 600/400/50; tarea B sin_datos_motivo "sin telemetría" y tokens None, no 0; total_parcial True)
- Vueltas → pasa (arreglo 1, arreglo 2 con dos dispatches y prueba final fallida = 3 vueltas; el relanzado aparece una vez y suma sus dos dispatches: 4 dispatches de 100/10 = 400/40)
- Comparación → pasa (M --desde 2026-12-14: 6 filas por run con estado terminado/abierto, y aparte las líneas supervisor y sin atribuir)
- Slug y rango → pasa (panel-claridad run_c32b1dc5f516: por slug y por rango, entrada nueva 4376371, caché 176245039, salida 763604, US$ 85.9150)
- responder → pasa (orca falso y repo git temporal: escribe {reply_id, canal} en .git/supervisar/respuestas.jsonl, también desde un worktree en el common dir; registro no escribible → exit 0, recorded false, warning registry_write_failed; orca rechaza → exit 1)
- Privacidad → pasa (M project-supervisor --json no tiene claves body, payload ni cuerpos; solo títulos de tareas y asuntos)
- Langfuse → pasa (construir_otlp_payload sin exportar: 922 spans con tokens, todos chat; cada chat lleva orca.task.id, orca.task.tipo y orca.vuelta; 0 desacuerdos de marca de vuelta contra M panel-claridad --json; suma input 180621410 − caché 176245039 = 4376371, caché 176245039, salida 763604, igual a metricas. Las 8 vueltas de panel-claridad no tienen telemetría, así que ningún chat lleva orca.vuelta=true, coherente con metricas, que las da sin datos)
- Revisión de cierre (hecha por mí, sin avance.md):
- Problema · "Coordinar varios orquestadores en paralelo... contestar sus preguntas incluso desde el celular" → no verificable · requiere a Denis usándolo; hay 6 runs en paralelo en M --desde 2026-12-14
- Resultado esperado · "algo en telegram... botones" → no verificable · feature intent/telegram/ con run abierto (run_dc122bacdcce), fuera de lo construido aquí
- Resultado esperado · "mayor visibilidad en el movimiento de los bots" → no verificable · intent/observabilidad-panel/intent.md sigue en borrador
- Resultado esperado · "tiempo de espera" → cumple · M --desde 2026-12-14 muestra mayor espera por run; escenario Espera
- Resultado esperado · "intervenciones" / "Denis entra menos a las pestañas" → cumple (medición) · M muestra respuestas por pestaña por run; escenario Canales; si baja con el tiempo es no verificable sin umbrales
- Resultado esperado · "tokens... muchas vueltas o se desperdician" → cumple · tokens por run, tarea y vueltas en M project-supervisor y en el resumen; escenarios Tokens y Vueltas
- Resultado esperado · "para eso está Langfuse" → cumple · escenario Langfuse; genai.py:70-73 deja pasar orca.task.id, orca.task.tipo y orca.vuelta en el colector (no exporté)
- Usuarios · "para mí y para el que lo necesite", PC y celular → no verificable · requiere uso real después del merge
- Restricciones · "Los repos originales nunca se borran ni se archivan" → cumple · gh repo view: los 6 espejos de espejos.txt existen con isArchived=false
- Restricciones · "Renombrar, archivar, crear repos... pide el OK de Denis" → no verificable · no hay registro observable en el repo
- Restricciones · "house-rules y AI-NATIVE-SDLC.md viven fuera del monorepo" → cumple · git ls-files solo tiene intent/archivo/house-rules-fuera/*, ni HOUSE-RULES ni AI-NATIVE-SDLC.md
- Fuera de alcance · "daily-flock, backoffice-flock, graph-engineer" → cumple · git ls-files no los tiene; carpetas: ai-native-sdlc, handoff-clear, jam-noctura (turno-noche, apagado-seguro, despertador-limite), orquestar, supervisar, supervisar-orca
- Fuera de alcance · "que cada espejo se instale solo, detectar espejos desincronizados" → cumple · nada nuevo para eso; tests/supervisar-orca-copia.sh solo compara la copia del plugin
- Cambios · 2026-12-15 migración archivada → cumple · intent/archivo/migracion/ existe
- Cambios · 2026-12-15 "solo el flujo de supervisión" → cumple · igual que Fuera de alcance
- Preguntas abiertas · "Umbrales de cada métrica" → no verificable · sigue abierta; el spec aceptado la deja fuera ("el spec mide y compara, no juzga", intent/spec.md Concerns), y fijarla le toca a Denis. Si el criterio "que no queden preguntas abiertas" se aplica estricto al intent raíz, esta línea sería no cumple
- Finalización · intent, spec y plan en Estado: aceptado → cumple · las cabeceras de los tres lo dicen
- Finalización · plan hecho → cumple · pasos 1-5 ejercitados arriba; paso 6: supervisar-orca/src/fuentes.ts:26 empaqueta scripts/responder, panel.tsx:201 lo pide, y la copia es idéntica según supervisar-orca-copia.sh
- Finalización · nada sin commitear → cumple · git status --porcelain vacío
- Flujo de punta a punta · metricas, traza y responder → cumple · los comandos de arriba salen 0 con datos reales; responder probado con orca falso
- Canal de una respuesta real desde el panel o el bot → no verificable · requiere a Denis usando el panel después del merge

Complemento del mismo worker (`msg_aec78625d128`): en `run_e692f911affd`, sin exportar, 72 spans `chat` llevan
`orca.vuelta=true` y suman lo mismo que las 7 vueltas de `metricas` con tokens (92685 / 2169261 / 8514).

### Export a Langfuse, comprobado aparte
- Reexportar pisa los spans con el mismo id, pero no borra los que ya no se generan: siguen sumando
  hasta borrar la traza en Langfuse.
- Langfuse 4.97.0 resta la caché de la entrada y toma `gen_ai.usage.cost` como costo total.
- Codex no informa su costo: ahí Langfuse hace su propia estimación. Para comparar costos entre runs,
  vale `metricas`.
- Denis aprobó borrar y reexportar las 4 trazas viejas (`msg_d8d0a06f9cea` y `msg_df397114754c`, a).
  La clave del proyecto no tiene `traces:delete` (HTTP 403), así que se borraron desde la web con la
  sesión de Denis. Costo en Langfuse antes → después, y el de `metricas`: `panel-claridad` US$ 266 →
  85,92 (85,91); `observabilidad` 86,47 → 3,34 (3,26); `descartar-conflictos` 14,95 → 1,03 (1,02);
  `bot-supervisor` sin tokens. Los tokens coinciden exactos.
- Langfuse borra en diferido (hasta un minuto y medio acá): se reexporta recién cuando no queda
  ningún span.

## 2026-12-16 · merge a main

`6f7d20b` en `main`, espejos sincronizados (Actions 49925181213) y plugin actualizado en Orca con el hash del
pin (`3975ccb2…`). Canal comprobado con una respuesta real: `metricas` muestra `panel` en
`msg_2281e6cf7287` (run `run_0bd14b1acb1b`).

## 2026-12-17 · prueba final · run run_e692f911affd · task_11b9d13e15fd

prueba final: aprueba · commit 987f28e0f5651bec6cb46b5484db305bb9e6c01d
arranque: git rev-parse HEAD = 987f28e0f5651bec6cb46b5484db305bb9e6c01d, git status --porcelain vacío (antes y después).
python3 S/metricas panel-claridad → exit 0
python3 S/metricas panel-claridad --json → exit 0
python3 S/metricas intent/intent.md → exit 0
python3 S/metricas --desde 2026-12-14 --hasta 2026-12-16 --json → exit 0
python3 S/hallazgo --help → exit 0
uvx --offline pytest supervisar/tests -q → exit 0 (usé uvx; 350 passed, 10 xfailed, 299 subtests)
bash tests/supervisar-orca-copia.sh → exit 0
orca plugin test . --json → exit 0 (pass 337, fail 0; igual desde la raíz y desde supervisar-orca)
orca plugin check . --json → exit 0 con issues [] y errors [] corrido en supervisar-orca, como dice intent/plan.md:65. Desde la raíz del repo sale exit 1 porque ahí no hay orca-plugin.json ni orca-catalog.json (invalid_argument), así que ese directorio no es válido para el comando. Este cambio no toca supervisar-orca/.
Antigravity (REQ-14) → pasa: runs[0].agy da workers 19, unidos 19, avisos [] y 653 pedidos. Las 19 tareas cuyos dispatches están en agy.dispatches suman 7103406 de entrada nueva, 94182465 de caché y 853742 de salida, US$ 24,12 (estimación).
Sin cambio fuera de Antigravity → pasa: los 6 runs del rango tienen dispatches de agy, así que comparé el total sin la parte de agy contra metricas-antes.json. Hay 0 de diferencia en c32b, dc12, d33f y 1978. En 0bd1, la diferencia de -78131/-454603/-4455 es solo la parte Codex de task_6ccf512b0478, una tarea con un dispatch Codex y uno agy: lo de agy es el resto de esa tarea, así que lo que no es agy no cambia. Aparte, como se esperaba: run_e692f911affd sigue abierto y suma +2037389/+48853650/+402746 de consumo posterior.
Registro de hallazgos (REQ-9, REQ-10) → pasa: en la Verificación de run_e692 están fable (1 revisión, 5 hallazgos, 4 importantes y 1 menor, US$ 7,1666 de lista, 0,70 por dólar, revisor fable en Fable xhigh), adversario (8 hallazgos, 2 importantes y 6 menores, US$ 1,5085, 5,30 por dólar) y revision (12 hallazgos, únicos 9, US$ 3,7179, 3,23 por dólar). revision tiene dos revisores con únicos calculados: prt con 10 de 10 y únicos 7, cr con 5 de 5 y únicos 2. Concilio y prueba-final salen «sin datos: sin registro», sin ceros.
Fable xhigh (REQ-12, REQ-14) → pasa: en Turnos de run_e692 hay 10 turnos «orquestador · modelo: claude-fable-5-2 · effort: xhigh» entre el 16/12 12:28Z y el 17/12 00:06Z. Modelo y effort por rol lista claude-fable-5-2 y xhigh para orquestador, pero en listas separadas.
Costo por paso aceptado (REQ-11) → pasa: run_e692 está abierto y sale «sin datos: intent sin cerrar (11 aceptados)», como piden E98 y el plan, con el costo directo de cada paso marcado «estimación» o «estimación parcial» y la nota de que el orquestador no se reparte. En un run cerrado con total parcial (panel-claridad) sale «$27.5092 (estimación parcial; pasos aceptados: 4)».
E95 → pasa: test_medidas.py:2443 test_req10_dos_revisores_unicos_confirmados_costo_y_cociente da a 3/2 y b 2/1; test_medidas.py:2458 da 0 hallazgos sin cociente y «sin comparación»; además se ve en vivo en la fila revision.
E96 → pasa: test_medidas.py:2491 (escape) y test_medidas.py:2633 (rango con escape de otro worktree) cubren (a); test_medidas.py:2478 cubre (b), y en vivo concilio y prueba-final salen «sin datos: sin registro».
E97 → pasa: test_medidas.py:2232 y test_medidas.py:2725/2747/2755, test_agy_uso.py:130/139 y test_agy_uso.py:160 (sin texto de payload), test_metricas.py:1037 (JSON sin textos). En vivo, los subagentes van aparte con modelo y effort.
E98 → pasa: test_medidas.py:2307 (turnos, frío) y test_medidas.py:2621/2544 (paso aceptado, run abierto, parcial). En vivo, cada turno lleva contexto, frío o tibio, modelo, effort y costo.
Entrega → pasa: intent/plan.md, en la enmienda 2026-12-17, tiene «### Entrega y vuelta atrás» con los cinco campos. Antes de la prueba final: la suite da verde (arriba) y existe /tmp/claude-1000/s/802286623485/scratchpad/metricas-antes.json (170k, 17 dic 09:31).
Revisión de cierre (la hice yo en este worker, no un agente en contexto nuevo):
Resultado esperado · "tiempo de espera, intervenciones y tokens" → cumple · metricas intent/intent.md muestra Espera, Respuestas por canal y Tokens y costo por run.
Resultado esperado · "si los tokens están bien o hay cosas que no sirven, muchas vueltas o se desperdician" → cumple · la salida trae Vueltas (8 en e692, US$ 8,74), Verificación con confirmados por dólar, costo por turno con frío/tibio y costo por paso.
Resultado esperado · "(para eso está Langfuse)" → no verificable · Langfuse caído (curl localhost:3000 da 000; el MCP da ECONNREFUSED).
Resultado esperado · features telegram y observabilidad-panel → no verificable · son de sus propios intents y quedan fuera de esta enmienda.
Restricciones · "Los repos originales nunca se borran ni se archivan" → no verificable · el diff f488946..HEAD no toca repos ni espejos.
Restricciones · "Renombrar, archivar, crear repos o cambiar su visibilidad pide el OK" → cumple · el diff no lo hace (19 archivos de intent/ y supervisar/).
Restricciones · "house-rules y AI-NATIVE-SDLC.md viven fuera del monorepo" → cumple · no existe house-rules/ en el repo.
Fuera de alcance · "daily-flock, backoffice-flock, graph-engineer" → cumple · git diff --name-only no los toca.
Preguntas abiertas · "Umbrales de cada métrica" → no verificable · sigue abierta a propósito: la deciden Denis y la sección Concerns del spec. El código no fija umbrales: grep de umbral/threshold/límite en lo que agrega el diff a scripts/ no da nada.
Cambios intent · 2026-12-15 migración archivada → cumple · existe intent/archivo/migracion/.
Cambios intent · 2026-12-15 monorepo solo de supervisión → cumple · no entró nada fuera del flujo.
Cambios spec · 2026-12-16 "probar si el gasto de tokens vale" (REQ-9 a REQ-13) → cumple · el registro, la Verificación, el costo por paso y por turno se ven en la salida en vivo (arriba). REQ-13 no se construye, como dice el plan.
Cambios spec · 2026-12-16 REQ-14 de Fable → cumple · se unen 19 de 19 y 17 de 17 workers agy, con los subagentes aparte y modelo y effort por agente.
Cambios spec · 2026-12-17 la clave de la revisión es el id del subagente o del workflow → cumple · las revisiones salen como agente:a3b708fda87202203 y agente:a06c671e5111e5e1e.
Restricción de la enmienda · umbrales los decide Denis → cumple · el código no los fija (grep de arriba). La salida mide y no juzga.
Restricción de la enmienda · la retrospectiva pide OK antes → cumple · REQ-13 no está construido: no hay script de retrospectiva en scripts/ ni mención en SKILL.md.
Restricción de la enmienda · sin corridas nuevas de producción para medir → no verificable · en el código no hay nada que las lance. El registro tiene revisiones de este mismo run, pero desde acá no se puede probar que no hubo corridas.
Restricción de la enmienda · de agy solo números e ids de dispatch → cumple · agy_uso.py:23-28 extrae en SQL solo 16 bytes tras la marca, agy_uso.py:129 abre con mode=ro, agy_uso.py:138 lee gen_metadata.data, y test_agy_uso.py:160 está en verde. El bloque agy del JSON solo trae modelo, effort, pedidos y motivo.
Flujo de punta a punta → cumple · los 5 comandos salen con exit 0 y dan los números esperados de panel-claridad (iguales a los de Fable, unos US$ 24,1).
Finalización · intent, spec y plan en Estado: aceptado, el plan hecho y nada sin commitear → cumple · intent.md:2, spec.md:2 y plan.md:2 dicen aceptado, los pasos 1 a 11 salen «aceptado» en metricas y git status está vacío.
deuda · código · impacto 2 · riesgo 1 · esfuerzo 1 · «Modelo y effort por rol» lista modelos y efforts por separado. Que el orquestador corrió en Fable xhigh solo se ve emparejado en Turnos, que muestra los 20 más caros, así que una sesión Fable xhigh barata no aparecería.
deuda · documentación · impacto 1 · riesgo 1 · esfuerzo 1 · El brief de la prueba final pide `orca plugin check .` sin decir desde dónde se corre. Desde la raíz falla porque no hay orca-plugin.json; el plan dice que va en supervisar-orca.

Decisiones de Denis tras la prueba final (por el supervisor, 2026-12-17): se aceptan las 4 líneas `no verificable` y se mergea (`msg_7b3a782b15e9`, a); un run abandonado sigue contando como intent cerrado en el costo por paso aceptado de REQ-11 (`msg_71ff1794ab0f`, a); el subtotal de Antigravity por run y por modelo en `metricas --desde` va a la deuda (`msg_259f591938fa`, a).

## 2026-12-17 · merge de la enmienda valor-tokens

- Merge a `main`: `f488946f382ead16dbb2d2da7a994d49aae913c6` (previo) → `a95e3d165030d55011c0a5479c1d2b76764c4060` (nuevo), fast-forward, pusheado. El rango no toca `supervisar-orca/`: no hace falta volver a fijar el release.
- Después del merge: ninguno (la skill se lee desde la carpeta principal).
- Comprobación en la carpeta principal: `metricas panel-claridad --json` da 19 de 19 dispatches de agy unidos, 653 pedidos, 7103406 de entrada nueva, 94182465 de caché y 853742 de salida → cumple. El rango 2026-12-14 a 2026-12-16 mantiene los totales sin Antigravity (prueba final, task_11b9d13e15fd) → cumple. Sin señal para volver atrás.

## 2026-12-29 · traspaso · sesión b0de00d9-8963-429f-ba07-85eeeed49f43 · eco-propio

Arreglo chico en `fix/eco-propio` (desde `main` eba01e8a), sin intent propio. Run `run_fe0ea99a4f21`. Plan aceptado:
`.git/supervisar/plan-eco-propio.md` de la carpeta principal, con la medición, lo descartado y sus motivos.

- **Aprobación:** Denis contestó «Si, hacelo. Esto esta validado con fable?» (`msg_5af4027e7848`). La repregunta `msg_ea51115a9a9a` la contestó
  el supervisor con a): implementar ya y que Fable lo revise antes de integrar. No se pide el freno hasta aplicar o contestar lo que objete
  Fable, y hay que avisarle el resultado al supervisor, que se lo cuenta a Denis.
- **Hecho:** `5221f81d` (worker `ctx_8fdfdff69c35`): script `sin-eco`, `sin-mandar`, `supervisor.md`, README y tests. El orquestador leyó el
  diff entero, sin hallazgos que frenen.
- **Sin comprobar:** `sin-eco` con Orca real. Mirar que `check --full` traiga `from_handle` y `body`, y que la salida de `orca orchestration send`
  con y sin `--json` y la de `responder` traigan el `msg_…`, porque así reconoce lo propio.
- **Falta, en orden:** medir en un run descartable (20 envíos, 10 respuestas, 10 con correo ajeno en el medio; las sondas están en
  `~/.cache/eco-propio/k/`); adversario y concilio; Fable, con el diff y esa medición (encargo en
  `.git/supervisar/consultas/fable-eco-propio.md`; el 2026-12-29 no se lanzó por cuota, que se renueva a las 19:10); `/code-review medium`;
  fila de `intent/deuda.md`; prueba final; turno de main al supervisor; `freno pedir`.
- **Acuerdos con preguntas-por-canal (`run_ba0c469e776a`):** esto entra primero. Avisarle el SHA de `main` y que `sin-mandar` ya dicta `sin-eco`
  al supervisor, así su tarea 5 no lo repite. Puede haber un conflicto menor en `supervisar/README.md`.
- **Después del merge:** los pasos del plan (avisar a Denis antes de `claude plugin update`) y, a los tres días, repetir la cuenta: del 26 al
  29/12 fueron 113 envíos propios y 99 volvieron.

### 2026-12-29 · medición de `sin-eco` con Orca real (1.4.326), run descartable `run_c29169853acd`

Una pestaña de Claude con `sin-eco` de `5221f81d`; «volvió» es `delivered_at` en el buzón, y coincide con los avisos que vio la pestaña (15: 7 de
control y 8 ajenos).

| Caso | Quieta | Ocupada | Volvió el propio | Correo ajeno |
| --- | --- | --- | --- | --- |
| Control, sin `sin-eco` | 4 | 3 | 7 de 7 | |
| Envíos (10 con `--json` y 10 sin él; ocupada, con `--json`) | 20 | 3 | 0 | |
| Respuestas propias con `responder` | 10 | 2 | 0 | |
| Ajeno justo antes del propio | 10 | 3 | 0 | 13 mostrados enteros |
| Ajeno en un momento al azar | 10 | 3 | 0 | 5 mostrados enteros, 8 avisados por Orca, 0 perdidos |

- El agregado de volver a leer enseguida, que faltaba medir, alcanza: 18 de 18 (`segundo_check`).
- `check --full` trae `from_handle` y `body`, y las tres salidas (`send` con y sin `--json`, y `responder`) traen el `msg_…`.
- Datos y scripts: `~/.cache/eco-propio/s/` (`med.py`, `ver.py`, y `1/` con los datos de esta corrida).

### 2026-12-29 · adversario de `sin-eco` · run_fe0ea99a4f21 · task_3a5324b0141f

Aprobado con cambios (Gemini, `r_06a66ab630e3`). Siete importantes, corregidos en `aa075186` (worker `ctx_f1f990733f59`) y `45ed9acc`: correo leído sin
mostrar (id ajeno citado en la salida, comando que no arranca, corte a mitad, segunda lectura de más de 5 s), campos omitidos y receptor que quedaba vivo
(SIGHUP, segunda señal). Riesgo aceptado, tres menores: stderr cerrado, stdout cerrado y receptor que devuelve solo un salto de línea.

Segunda medición con Orca real sobre `45ed9acc` (run descartable `run_d154533ad20c`): 25 casos, ningún eco y ningún mensaje ajeno perdido (9 mostrados,
4 avisados por Orca); los 2 controles volvieron.

Falta: Fable (19:14), concilio (20:24, cuando se renueva Codex), `/code-review medium`, fila de `intent/deuda.md`, suites completas, prueba final, turno de
main y `freno pedir`. Encargos en `.git/supervisar/consultas/` de la carpeta principal.

### 2026-12-29 · consulta a Fable sobre `sin-eco` · run_fe0ea99a4f21 · task_0a659a9ec8a1

Aprobado con cambios que no tocan código; respuesta en `.git/supervisar/consultas/fable-eco-propio-respuesta.md`. Para este Orca, el receptor con la
segunda lectura es la forma correcta y no hay nada más simple que evite el eco siempre. Aplicado:
- **Dato del plan corregido:** el plan dice que `heartbeat` avisa igual, y no es así. Orca lo guarda ya leído y no avisa (código de 1.4.326, comprobado
  por el orquestador; sin medir en una pestaña). Se descarta por otros motivos: es un tipo reservado a los workers que Orca puede rechazar, y `responder` no
  puede elegir tipo.
- **Cuenta de los tres días:** la fila de `intent/deuda.md` suma el correo ajeno que quedó leído sin que nadie lo viera.

Riesgo aceptado: con SIGKILL o una llamada cancelada, un correo ajeno que llegue en esa fracción de segundo queda leído sin mostrarse; lo detecta esa cuenta.
Opcional sin hacer: receptor que solo mira y hook que anteponga `sin-eco`, los dos según lo que dé la cuenta; acortar la espera de 10 s cuando el comando no
manda nada; ids en el encabezado.

## 2026-12-29 · traspaso · sesión 233106c3-4757-441e-a1a5-a74a29119d97 · eco-propio

**Hecho:** concilio (`r_359edfc4f75c`: Codex y Gemini, aprobado con cambios) y `/code-review medium` (`r_8be7154d7e95`, tres menores), aplicados en `9497ea3c`
(worker `ctx_e6094555751e`). El orquestador leyó el diff entero, sin objeciones; 125 tests del worker en verde. Descartado: repetir `sin-eco` en el paso 1 de
`supervisor.md` y en `segundo-plano.md` (lo cubre la regla general). Riesgo aceptado: el hook `traspaso` manda directo desde la pestaña del supervisor.

**Abierto, frena la prueba final:** la tercera medición con Orca real (run descartable `run_7ba04a8dabb4`, sobre `9497ea3c`) no pasó cuando llega correo ajeno en
el medio: volvieron 8 de los 15 casos que terminan en `segundo_check` (antes, 0 de 27). Los 32 envíos y respuestas sin correo ajeno siguen en cero y no se perdió ningún
mensaje ajeno.
- **No es una regresión del arreglo.** Intercalados con la carga de ese momento (`3/` y `ab.py`): `45ed9acc` volvió 5/9, `9497ea3c` 3/9 y un prototipo que vuelve a
  escuchar apenas el receptor se va, sin esperar a que termine el comando, 0/8 (volvieron/casos; comparación cortada antes de los 12 por variante).
- causa: sin confirmar, el receptor se va con el ajeno y, hasta la segunda lectura, nadie escucha; el propio llega en ese hueco, Orca arma el aviso y gana la carrera según la carga · capa: pendiente · cambio: repetir la comparación completa con el arreglo definitivo
- **Corrige lo dicho antes:** «volver a leer enseguida alcanza» (primera medición y respuesta 3 de Fable) valía para esa carga, no siempre.

**Lo próximo:** implementar en `sin-eco` el receptor que se vuelve a abrir (prototipo en `~/.cache/eco-propio/s/v/rearma`; tiene un defecto de prueba: deja un
receptor abierto hasta 10 s), conservando las garantías del adversario y del concilio; medir de nuevo con las cantidades del plan y con carga; revisarlo; suites completas;
prueba final (`.git/supervisar/consultas/prueba-final-eco-propio.md`: cambiar `@SHA@` y el `9497ea3c`); turno de main al supervisor; `freno pedir`. Si el receptor que
se reabre tampoco da cero, parar y consultarlo (regla 8.6) en vez de sumar otro parche. El plan pide contarle a Denis antes de seguir si volver a leer no alcanzaba: va
por el supervisor. Las suites completas sobre `9497ea3c` se cortaron con el traspaso: sin resultado.

### 2026-12-29 · `sin-eco` vuelve a escuchar enseguida · run_fe0ea99a4f21 · task_8489a8d42952

`89a581c2` (worker `ctx_6f40d3ed9c5f`): si todo lo que trae el receptor es de otra terminal y el comando sigue corriendo, se abre otro en el momento. El orquestador
leyó el diff entero, sin objeciones. No se reabre si algo trae la identidad de la pestaña: quedaría un receptor de más en cada envío, y matarlo puede perder correo.

Cuarta medición con Orca real (1.4.326), run descartable `run_e8fe78f0aab0`, con las dos suites completas corriendo a la vez:

| Caso | Casos | Volvió el propio | Correo ajeno |
| --- | --- | --- | --- |
| Control, sin `sin-eco` | 3 | 3 | |
| Envíos con y sin `--json`, y respuestas con `responder` | 33 | 0 | |
| Ajeno justo antes del propio | 24 | 0 | 24 mostrados enteros |
| Ajeno en un momento al azar | 10 | 0 | 3 mostrados enteros, 7 avisados por Orca |
| Intercalados, ajeno justo antes: `9497ea3c` | 12 | 4 | 12 mostrados enteros |
| Intercalados, ajeno justo antes: `89a581c2` | 12 | 0 | 12 mostrados enteros |

- Ningún mensaje ajeno perdido. Datos: `~/.cache/eco-propio/s/log.jsonl`.
- causa: con el receptor ocupado por un mensaje ajeno, nadie escuchaba hasta que terminaba el comando · capa: test · cambio: `test_reabre_y_recibe_el_propio` falla en `9497ea3c` y pasa en `89a581c2`; `test_propio_una_sola_vez_sin_eco` sigue con un solo receptor
- Riesgo aceptado: si lo que llega justo antes es un aviso de la guardia, que usa la identidad del supervisor, no se reabre y queda la segunda lectura, con la que
  el propio a veces vuelve.

### 2026-12-29 · revisiones de la reapertura y arreglo de señales · run_fe0ea99a4f21 · task_95715bba9ce1 y task_3fd0a6461c8e

`/code-review medium` (`r_c3d559fd4ed2`, seis hallazgos) y adversario (`r_edf7b3631586`, aprobado con cambios), sobre `0117c689..89a581c2`. Aplicado en `aff0e744`: una señal entre
abrir, leer o imprimir y anotarlo ya no pierde ni repite correo; el evento cuenta las `reaperturas`; un test por cada guarda de la reapertura.
- causa: el manejador de señales cortaba entre leer el correo y anotarlo · capa: test · cambio: los cuatro `test_senal_…` fallan si se quita la protección y pasan en `aff0e744`
- El worker (`ctx_754845aef25e`) se cortó con el reinicio de las 21:24, sin commitear ni entregar. El orquestador leyó el diff entero y corrió él la comprobación: 143 tests, `test_sin_eco` diez
  veces, los scripts del adversario sin correo perdido ni procesos vivos (310 corridas con señales al azar) y 21 mutantes, ninguno sobrevive.
- Descartado: que el remitente propio no coincida con el handle de la pestaña; en los cuatro primeros runs de medición coincide en envíos y respuestas.
- Riesgo aceptado: si el comando tarda más de 10 s, se deja de escuchar (ya era así; los medidos tardan menos de 4 s).

Quinta medición con Orca real (1.4.326), run descartable `run_53412edff0d5`, sobre `aff0e744` y con las suites corriendo a la vez:

| Caso | Casos | Volvió el propio | Correo ajeno |
| --- | --- | --- | --- |
| Control, sin `sin-eco` | 3 | 3 | |
| Envíos con y sin `--json`, y respuestas con `responder` | 32 | 0 | |
| Ajeno justo antes del propio | 15 | 0 | 15 mostrados enteros |
| Ajeno en un momento al azar | 8 | 0 | 4 mostrados enteros, 4 avisados por Orca |
| Intercalados, ajeno justo antes: `9497ea3c` | 10 | 10 | 10 mostrados enteros |
| Intercalados, ajeno justo antes: `aff0e744` | 10 | 0 | 10 mostrados enteros |

`89a581c2` y `aff0e744` son posteriores a la revisión de Fable: no los revisó. Los cubren el adversario, el code-review, la lectura del orquestador y las dos últimas mediciones.

## 2026-12-29 · prueba final · run run_fe0ea99a4f21 · task_4f3db8da9f9f

prueba final: aprueba · commit 284f3df54c75ac023113074c6859dd716af0b483
- git rev-parse HEAD → exit 0 · SHA solicitado
- git status --porcelain → exit 0 · vacío al comienzo y al cierre
- python3 supervisar/skills/supervisar/scripts/nivel (principal) → exit 0 · foco
- python3 supervisar/skills/supervisar/scripts/grafos (principal) → exit 0 · ambos creados
- graphify query → exit 0
- codegraph explore → exit 0
- git diff eba01e8a..284f3df54c75ac023113074c6859dd716af0b483 → exit 0 · 9 archivos
- git diff --check eba01e8a..HEAD → exit 0
- find supervisar/tests tests con los filtros del pipeline → exit 0 · 58 archivos distintos
- xargs -P7 -I{} con python3 tests/ci.py {} → exit 0 · 58/58 exit 0, 1871 corridas, 0 fallas, 12 exclusiones del pipeline y 1 salteada por faltar pytest en la caché de uv (test_aislado.py), lista, logs y códigos en /var/tmp/eco-prueba-final/
- 1. Envío propio → pasa · un send, salida exacta, código 0, sin eco
- 2. Ajeno antes del propio → pasa · payload anidado y cuerpo de 11000 ñ completos, dos wait con el comando activo, una reapertura, sin lectura adicional
- 3. Guardia con la identidad del supervisor → pasa · se imprime su aviso y se oculta el id propio
- 4. Correo previo → pasa · peek y envío, sin lectura
- 5. Receptor fallido o sin arrancar → pasa · receptor_error por stderr, envío único y salida y códigos preservados, incluidos 0 y 37
- 6. SIGTERM en primera, segunda y reabierta → pasa · exit 143, cada id y cuerpo leído una vez, cero PID vivos de 4, 5 y 5 observados respectivamente
- 7. sin-mandar → pasa · test_sin_mandar.py con orca falso, supervisor con sin-eco y orquestador directo
- 8. Comandos a run:<tu run> → pasa · 1/1 envuelto en supervisor.md:61
- python3 ~/.cache/eco-propio/s/ver.py → exit 0 · quinta medición coincide con intent/avance.md:459-468, 3/3 controles, 0/32 ecos, 15 ajenos enteros, 4 mostrados y 4 avisados al azar, intercalados 10/10 ecos viejos y 0/10 nuevos, 0 perdidos
- git diff --stat aff0e744..284f3df54c75ac023113074c6859dd716af0b483 -- supervisar/ → exit 0 · vacío
- Entrega y vuelta atrás → pasa · plan:51-57, aviso, actualización en dos perfiles y dos alcances, versión con plugin list, recarga de skill, señal y reversión
- Cuenta a los tres días → pasa · intent/deuda.md:18, propios con delivered_at y ajenos leídos contrastados con la transcripción
- Cambios · "deja el receptor escuchando, corre el comando y devuelve su salida y su código" → cumple · sin-eco:262-279 y escenarios 1 y 5
- Cambios · "Si ya había correo sin leer, solo corre el comando" → cumple · sin-eco:147-149, escenario 4
- Cambios · "lo muestra entero" → cumple · sin-eco:159-191, escenarios 2 y 3
- Cambios · "el mensaje sale igual y lo dice por stderr" → cumple · sin-eco:216-217,290, escenario 5
- Cambios · "pregunta:, decisión: propias y responder" → cumple · supervisor.md:61,73-75
- Cambios · "le dicta el comando con sin-eco" → cumple · sin-mandar:319,333,495 y escenario 7
- Cambios · "README de supervisar y la fila" → cumple · supervisar/README.md:81,321 e intent/deuda.md:18
- Cambios · "No se tocan responder, guardia, plugin.json ni supervisar-orca/" → cumple · git diff --name-status eba01e8a..HEAD, nueve rutas de supervisar e intent
- Tests · "primero, y fallan antes del cambio" → no verificable · el primer commit reúne script y tests, avance.md:445,453 acredita las regresiones posteriores
- Tests · "el receptor arranca antes que el envío" → cumple · test_sin_eco.py:190 y escenario 1, wait antes de send
- Tests · "el correo ajeno sale entero" → cumple · escenario 2, cuerpo y payload íntegros
- Tests · "con correo previo no lee nada" → cumple · test_sin_eco.py:218, escenario 4
- Tests · "un receptor que falla o vence no impide el envío ni cambia su código" → cumple · falso con fallo, sin arranque y espera vacía preservó 41 y stdout
- Tests · "sin run propio corre directo" → cumple · run-current y send, sin check, exit 41
- Tests · "al supervisor y el comando de hoy al orquestador" → cumple · test_sin_mandar.py:151,158, ambos ejecutados
- Tests · "20 envíos, 10 respuestas y 10 con correo ajeno" → cumple · ver.py, 22 envíos, 10 respuestas, 15 ajenos justo antes
- Tests · "antes de freno pedir" → no verificable · medición registrada, el pedido de freno queda fuera de esta prueba
- Tests · "se lo cuento a Denis" → no verificable · avance.md:421-424 registra el aviso previsto vía supervisor, sin constancia de recepción
- Restricciones · "siguen como espejos" → cumple · el diff conserva espejos y su configuración
- Restricciones · "Renombrar, archivar, crear repos o cambiar su visibilidad" → cumple · ninguna operación de repos añadida en las nueve rutas
- Restricciones · "house-rules y AI-NATIVE-SDLC.md viven fuera" → cumple · git diff --name-status eba01e8a..HEAD
- Fuera de alcance · "Skills y plugins fuera del flujo" → cumple · cambios funcionales acotados a supervisar
- Fuera de alcance · "Que cada espejo se instale y funcione solo, y detectar espejos desincronizados" → cumple · diff sin cambios de instalación ni detección
- Flujo · "ajeno justo antes del propio" → cumple · envío retenido hasta dos receptores, un ajeno visible y el propio capturado en el reabierto
- Finalización · "Estado: aceptado" → cumple · intent/intent.md:2 y plan-eco-propio.md:2, arreglo sin intent propio, worktree limpio en 284f3df54c75ac023113074c6859dd716af0b483
- deuda · pruebas · impacto 3 · riesgo 2 · esfuerzo 1 · Recuento a los tres días ya registrado en intent/deuda.md:18

## 2026-12-30 · traspaso · sesión 61958722-d529-4a65-8147-879f40fda3fa · bot-mismo-item

Arreglo chico en `fix/bot-mismo-item`, sin intent propio. Run `run_b133b5dda5f9`. Plan aceptado por Denis (`msg_22ceb5e06953`, a):
`.git/supervisar/plan-bot-mismo-item.md` de la carpeta principal, con lo comprobado en Orca, el diseño, los tests y lo que queda afuera.

- **Requisito explícito de Denis** (`msg_b64b1bf47e3f`): el ítem que se cerró al contestar se reabre con la repregunta y vuelve a contar como
  pendiente. Lleva su propio test.
- **Detalles para el worker que el plan no dice:**
  - `after` se aplica en un solo lugar: una vista del ítem con el evento `made` y los posteriores a `after`. Así `ownerEvent`, `sameButtons`,
    `matchesItem` y los comentarios miran solo la ronda nueva, sin tocar cada función.
  - La marca nueva no lleva `item` hasta que aparezca la pregunta: `noteRecognized` daría por llegada una que no llegó. El ítem se encuentra por
    la primera línea de la descripción, en la lista del chat original (`chatId` de la marca = el del ítem, no el Inicio actual).
  - `publication.title` es el título que ya tiene el ítem, porque `matchesItem` rechaza un cambio de título.
  - `tab` pasa de la marca vieja a la nueva, para no repetir el enlace «Ir a la pestaña».
  - `replaces` trae todos los antecesores, del más viejo al más nuevo.
- **Descartado:** cambiar el título del ítem (es la continuación de la pregunta original); pasar solo a un ítem nuevo si el bot no logra reabrir
  (si el bot tarda, quedarían dos ítems y una respuesta podría perderse); esperar a que el ítem esté cerrado antes de repreguntar (el bot lee su
  correo en orden).
- **Sin verificar:** el recorrido completo en el bot real, y si el código de `fix/bot-espera` deja válido este diseño. El plan no lo revisó otro agente.
- **Pasos creados:** 1 `task_6cc4dee4b194`, 2 `task_d5df655f46e8`, 3 `task_0c132a836d11`, 4 `task_91ecf9577a82`, 5 `task_5395dccf72e2`,
  6 `task_aacc3604a83c`. Sin código ni workers todavía.
- **Lo próximo:** paso 1, cuando `fix/bot-espera` (`run_d428262c3856`) esté en `main`.

**Agregado el 2026-12-30** (`msg_76b961783bab`: revisión de Codex que Denis pidió tomar; da el plan por correcto):
- La reapertura del ítem 200 fue por un error de publicación, no por una repregunta. No cuenta como prueba: el recorrido sigue sin probar de
  punta a punta en el bot real.
- Renovar el chat puede descartar un aviso sin leer, incluida una reapertura (`msg_0a12b5e44b0c`, `msg_a8e5f5fe0796`), y el encargo al ítem
  viaja por ese correo. Contrastarlo en el paso 1 y sumar un test al paso 2: la repregunta espera sin leer, el chat se renueva y no se pierde.

## 2026-12-30 · traspaso · sesión 47afe909-c5bc-4e42-a678-95863e6b1bfb · bot-espera

Arreglo chico en `fix/bot-espera`, sin intent propio. Run `run_d428262c3856`. Plan aceptado por Denis (`msg_e7e07f2c32e9`, a):
`.git/supervisar/plan-bot-espera.md` de la carpeta principal, con la causa, el cambio, los tests y lo que queda afuera.

- **Decisiones:** la espera depende de si el bot está respondiendo (`lastTurn.state` de `orca bot chats`), con el tope de 5 minutos de hoy. No se deja
  un tiempo de silencio después de la respuesta: Denis aceptó que una charla ya contestada se pueda cortar (`msg_a7dcf41c8059`).
- **Comprobado con el bot real (Orca 1.4.326):** al entrarle una pregunta, el turno pasó a `open` y a los 6 segundos a `settled`. El plan decía que faltaba verlo.
- **Descartado:** quitar el tope de 5 minutos (un bot trabado retendría todo) y cambiar lo que dice `canal` (contesta por el bot, no por pregunta).
- **Hallazgo que el plan cubre:** renovar el chat descarta el correo sin leer, y ahí puede ir un aviso que el worker mandó en la misma pasada.
- **Pasos creados:** 1 `task_395d66cf49d6` (completo: `msg_b0e32755fe6a`), 2 `task_9de34a496ee7`, 3 `task_689ed80fcc71`, 4 `task_acf4bea462bc`,
  5 `task_44f9a8873e2a`, 6 `task_a6346c6cb331`. Sin código ni workers todavía.
- **Pregunta abierta:** `msg_e1dee22f6f07`, si la repregunta debe volver al mismo ítem del bot. Es otro trabajo y no frena este: con a) se le propone al
  supervisor; con b) no se hace nada.
- **Lo próximo:** paso 2 con un worker, tests primero.

## 2026-12-30 · traspaso · sesión b259654b-7bdb-42cd-ae14-24d537bf53c0 · eco-propio

**Hecho:** Denis autorizó por el bot integrar (`msg_cd8ba44aa0f0`) y publicar (`msg_97d6f5453839`). Merge a `main`: `eba01e8a9fec29c0211aeb6720c882d9925b37ad` (previo) →
`4d5995c319917bda984b3ef6b92a59c919c05b5e` (nuevo), fast-forward, pusheado; los dos permisos se gastaron. SHA avisado al supervisor (`msg_755820b60d37`) y a preguntas-por-canal
(`msg_97bb27c53c1c`), y turno de main suelto. No toca `supervisar-orca/`: no hay release.

**Lo próximo, en orden:**
1. Chequeos de GitHub sobre `4d5995c3`: `chequeos` (52749190268) y `Sincronizar espejos` (52749190326) seguían corriendo.
2. Avisarle a Denis y actualizar el plugin en los dos perfiles y los dos alcances, desde `~`; los cuatro estaban en `750012cea5b7`. Comprobar con `claude plugin list --json` que la versión
   sea la del merge y que `scripts/sin-eco` esté en la carpeta instalada. Las sesiones abiertas usan el cambio cuando recargan la skill.
3. Anotar 1 y 2 acá y llevar este registro a `main`: pedir antes el turno al supervisor y correr `freno comprobar`.
4. Limpieza: workers sin `released` de `run_fe0ea99a4f21`; worktree `eco-propio-pf` (rama `Ranteck/eco-propio-pf`), y este worktree al final.
5. `cierre: intent/intent.md` con `284f3df5`, el commit de la prueba final. El intent raíz no se archiva.

**Queda para después:** la cuenta de los tres días (`intent/deuda.md`), a partir de la actualización del plugin. Las líneas `no verificable` de la prueba final son tres y se contaron en la pestaña
antes de pedir el OK. Sin preguntas abiertas, workers activos, despertadores ni procesos de fondo.

### 2026-12-30 · chequeos de GitHub y cambio de orden · run_fe0ea99a4f21

- Paso 1 hecho: `chequeos` (52749190268) y `Sincronizar espejos` (52749190326) sobre `4d5995c3` terminaron en `success`.
- Pestañas de workers terminados: cerradas. Los worktrees quedan para la limpieza.
- El supervisor cambió el orden (`msg_723c38f2d853`): los pasos 2 (plugin, una sola vez para los tres cambios) y 3 (registro a `main`) esperan a que entren en `main`
  preguntas-por-canal y tests-tocados. Avisa él; no hacerlos antes.

### 2026-12-30 · plugin actualizado · run_fe0ea99a4f21

- Paso 2 hecho, con los tres cambios en `main` (`msg_631356058475`): `claude plugin update` en los dos perfiles y los dos alcances, 750012cea5b7 → ac0377d82b5f, los cuatro con exit 0.
- Comprobado: `claude plugin list --json` da `ac0377d82b5f` en los cuatro; `scripts/sin-eco` está instalado y las skills y los hooks son idénticos a los de `ac0377d8`.
- En `claude-personal` el comando avisó que el plugin se lee de la carpeta principal: ahí los cambios de `main` rigen al abrir una sesión o con `/reload-plugins`, sin esperar la actualización.
- La cuenta de los tres días (`intent/deuda.md`) corre desde hoy: se mira a partir del 2027-01-02.

## 2026-12-30 · traspaso · sesión 19870c71-22e2-4001-a430-26d1a23ac8bb · bot-espera

Run `run_d428262c3856`, rama `fix/bot-espera`. Pasos 1 a 3 completos (código hasta `ab365c30`, con `origin/main` en `eaf3ef09` integrado); paso 4 empezado: corrió
`/code-review medium`, faltan su arreglo y los audits. Pasan las 1099 pruebas del plugin (corridas antes de cambiar el tono del aviso en `ab365c30`; después solo `plugin check`).

- **Decisiones:** el reinicio automático espera a que el bot termine un turno posterior al último correo que se le mandó (`lastTurn.at`), hasta 5 minutos; sin ese dato, solo
  la misma pasada, porque el plan dice «sin `lastTurn`: reinicia». La hora del correo se guarda en `bot:mail`. `retenida` no pisa otro estado.
- **Dependencia:** `fix/bot-mismo-item` va a mandar repreguntas por el mismo correo y necesita que no se pierda ningún aviso al renovar (`msg_ad5de996d09c`).
- **Abierto, se arregla:** `bot:mail` se guarda después de marcar el aviso como mandado, así que una falla de storage en el medio lo pierde (`bot-worker.ts:838`; igual en 602,
  964 y 1147). Al renovar, consumir primero `bot:restart` y `bot:chat` (1088). Borrar un `bot:mail` dañado (435).
- **Abierto, sin verificar:** si el bot ya estaba en un turno al salir el aviso, ese turno cuenta como atendido. Lo di por riesgo porque la ventana parece mínima, pero nadie
  miró cómo entrega Orca el correo en cola. Mirarlo en su código antes de confirmar el riesgo y contárselo al supervisor.
- **Tercera revisión con fallas en la misma parte:** antes de otro arreglo, repensar el enfoque (regla 8.6). Opción a evaluar: anotar el correo antes de todo y no deshacerlo
  nunca; saca `undoMail` a cambio de una espera de más cuando un envío es rechazado. Hay tests que fijan que un rechazo no frena.
- **Riesgos aceptados:** avisos nuevos en cada pasada demoran la renovación; `retenida` desaparece si falla la lectura; el texto del panel dice «cuando el bot termine» también
  al esperar un ítem sin publicar.
- **Fuera de este arreglo, a proponer aparte:** el reinicio manual descarta el correo sin leer; ya pasaba antes.
- **Pruebas tocadas:** `pruebas.py mirar` frena por cuatro archivos: los tres del plan y `adversario-bot-como-panel.test.ts` (solo el storage simulado, `fc059015`; lo autoricé yo,
  no está en el plan). Las lee un revisor nuevo, con el plan y `msg_ad5de996d09c` como referencia.
- **Falta también:** mirar el aviso dibujado en el panel, fijar el release y correr `tests/ci.py`.
- **Limpieza al cerrar:** worktrees `bot-espera-adversario`, `bot-espera-concilio-a` y `bot-espera-concilio-b`. La rama del adversario tiene `3e66c421` (tests rojos de los riesgos
  aceptados), que a propósito no se integra. Los siete workers terminaron.

## 2026-12-30 · enfoque nuevo para el aviso sin leer · sesión 5ecc1f68-4b4a-48d7-8df9-d271b9f2a82b · bot-espera

- **La premisa del plan no vale en Orca 1.4.326.** Al renovar el chat, `orcad-server.js` corre primero `handOverRuns`, que pasa al Inicio nuevo los `handoff` y `question` sin cerrar y
  vuelve a entregar los no leídos, y recién después `dropUnreadMail`, que descarta solo lo que quedó en el viejo.
- **Visto en renovaciones reales:** `msg_0287d3893150` y `msg_157b89e166f7` se mandaron cuando el Inicio era otro y hoy figuran en el siguiente. Los dos estaban leídos;
  el traspaso de uno sin leer está solo leído en el código. En las versiones anteriores de Orca no se comprobó.
- **Decisión:** se saca `bot:mail` con su espera por turno, que falló en tres revisiones. Queda lo que pide el plan: si en esa pasada salió algo hacia el bot, el reinicio
  automático espera a la siguiente. Es una marca en memoria (`ec88f5f0`). Un envío rechazado no la pone (`f8613597`): se reintenta en cada lectura y, si contara, un rechazo
  permanente retendría las preguntas sin límite.
- **Cierra:** los tres puntos abiertos de `bot:mail` y la duda del aviso que sale con un turno abierto.
- **Pruebas tocadas:** quedan las tres del plan; `adversario-bot-como-panel.test.ts` volvió a la versión de `main`.

## 2026-12-30 · traspaso · sesión 5ecc1f68-4b4a-48d7-8df9-d271b9f2a82b · bot-espera

Run `run_d428262c3856`, paso 4 (`task_acf4bea462bc`) en curso. Código en `f8613597`; `origin/main` sin commits nuevos al 30/12 13:43. Sin pushear.

- **Hecho:** los dos arreglos de la sección anterior, con el diff leído. El worker informó 1090 de 1090 pruebas en verde.
- **Audits del aviso nuevo del panel:** `unslop-anything`, `unslop` e `impeccable` sin hallazgos en lo que cambia esta rama. El detector de `unslop-anything` marca dos «·» en líneas que ya
  estaban en `main` (`panel.tsx:937`, `panel.check.ts:40`): no se tocan. **No se vio dibujado:** `orca plugin shot --scenario` pide la ventana de Orca oculta o minimizada, y no se le pide a Denis.
- **Workers activos, sobre `dd5b276d` (no relanzar):** revisor de las tres pruebas tocadas, `ctx_5bff818a0d2d`, en `bot-espera-concilio-b`; adversario, `ctx_f7d5f9f7418b`, en `bot-espera-concilio-a`.
- **Sin confirmar por el orquestador:** la suite completa sobre `f8613597`; mi corrida no había terminado al traspasar. Correr `orca plugin test supervisar-orca` antes de dar por aceptado el arreglo.
- **Lo próximo:**
  1. Con la entrega del revisor: `pruebas.py destrabar --worker ctx_5bff818a0d2d`.
  2. Con la del adversario: verificar cada falla en el código, registrar con `hallazgo revision` y arreglar las `importante`. Riesgos ya aceptados: en la sección del traspaso anterior.
  3. Paso 5: traer `main` si avanzó, fijar el release en `supervisar/orca-catalog.json` (después del último commit que toque `supervisar-orca/`), `tests/ci.py` completo y `pruebas.py mirar`.
  4. Paso 6: turno de `main` al supervisor, `freno comprobar` y merge; después, lo de «Entrega» del plan.
- **Riesgo para contar al cerrar:** en versiones de Orca anteriores a la 1.4.326 no se comprobó el traspaso de avisos; el plugin admite desde la 1.4.306.
- **Limpieza al cerrar:** `bot-espera-adversario`, `bot-espera-concilio-a` y `bot-espera-concilio-b`; los dos últimos están con HEAD suelto.

## 2026-12-30 · cierre del paso 4 · sesión 084cbb1d-8471-435f-8fd9-b74b015f6f40 · bot-espera

- **Suite del plugin:** 1090 de 1090 en verde, corrida por el orquestador sobre el código de `f8613597`.
- **Pruebas tocadas:** los tres cambios son los del plan (`r_d6344372a552`); destrabadas con `ctx_5bff818a0d2d`.
- **Adversario** (`ctx_f7d5f9f7418b`, `r_cdc03b81294c`): tres fallas reproducidas y verificadas en el código. Las dos que marcó importantes bajan a menor: ninguna pierde preguntas ni pasa en el uso
  normal. Quedan como riesgo aceptado, sin arreglo:
  - `h_c7eba6e8a906`: Orca rechaza el envío y además falla el cierre de la terminal: la renovación espera una lectura de más. Que ese aviso no se reintente ya pasaba en `main`.
  - `h_3e9ddd405e9e`: en el primer uso, si el Inicio cambia entre las dos lecturas, la pregunta sale en el Inicio nuevo sin renovarlo.
  - `h_b8d81fffe574`: apagar el canal mientras falla la relectura deja un pendiente viejo hasta la lectura siguiente.
- Sus tests rojos (`ba0ba571`) quedan fuera de la rama a propósito.

## 2026-12-30 · merge a main · bot-espera

- **Paso 5:** `tests/ci.py` con 2118 corridas y 0 fallas sobre `5f083711`; una salteada, porque pytest no está en la caché de `uv`.
- **Merge:** `eaf3ef093110478d8c4172bdbbb2e044d8c6cde0` (previo) → `5f0837116a7d0ed9acdb343fdc68d1be21d9a3c1` (nuevo), fast-forward, publicado.
- **Plugin:** update y restart a las 14:18:44. El `contentHash` instalado es el del release (`3d5e82eb…`) y la primera lectura del worker nuevo salió sin errores ni pendientes.
- **No prueba el arreglo:** `msg_7969e578f5a2`, la pregunta que esperaba, salió a las 14:18:08, 82 segundos después de creada y antes del update: la mandó la versión vieja, sin renovar el chat.
- **Falta comprobar:** la primera renovación real con esta versión, con menos de 2 minutos entre `created_at` y el envío. Se ve en `orca plugin logs`, evento `bot.chat` con `restarted`.

### 2026-12-30 · primera renovación real

- A las 14:21:34 el bot renovó su chat por llegar a 12 (`bot.chat`, `restarted`, `count`), 3 minutos y 23 segundos después del último envío: con la regla vieja habría esperado.
- `msg_251dca728934` salió en esa misma lectura, 83 segundos después de creada (14:20:18 → 14:21:41). Cumple los 2 minutos del plan. Ninguna quedó pendiente.
- **Chequeos de GitHub:** `chequeos` y `Sincronizar espejos` terminaron en `success` sobre `5f083711` y `3273fa89`.
- **Limpieza:** borrados `bot-espera-adversario`, `bot-espera-concilio-a` y `bot-espera-concilio-b`, con sus ramas; los dos primeros tenían pruebas sin integrar y Denis lo aprobó
  (`msg_244609544d62`, a).
- **Queda sin comprobar:** el aviso nuevo del panel dibujado, y el traspaso de avisos sin leer en versiones de Orca anteriores a la 1.4.326.

## 2026-12-30 · paso 1 · sesión 65274409-72cc-44bc-a98e-60b4e85b2e16 · bot-mismo-item

`main` traído a la rama con `fix/bot-espera` adentro. El diseño del plan sigue valiendo y no cambia nada de lo que Denis aprobó. Lo que sale del contraste, para el worker:

- **Renovar el chat:** el encargo de la repregunta es un `handoff`, como los avisos. En el código de Orca 1.4.328 (la instalada hoy) la renovación sigue corriendo
  `handOverRuns` antes de `dropUnreadMail`. Solo leído, no probado con un aviso sin leer. Además, mientras la repregunta espera su ítem, el worker no renueva el chat.
- **El ítem viejo casi nunca se lee en detalle:** uno contestado y sin novedades se saltea (`unchangedComments`), así que hay que pedir su lectura cuando una pregunta por mandar lo reemplaza.
- **Comentarios:** `commentBaseline` parte de la última pregunta y se saltearía lo que Denis comentó antes de ella. La marca nueva hereda el punto desde el que faltan pasar.
- **Reintentar a mitad de camino:** si el bot cambió la descripción y no llegó a publicar, el código actual da el ítem por existente y no reenvía. En una repregunta tiene que crear uno nuevo.

## 2026-12-30 · traspaso · sesión 65274409-72cc-44bc-a98e-60b4e85b2e16 · bot-mismo-item

Run `run_b133b5dda5f9`. Pasos 1 y 2 completos: código en `89a64274` (diff leído, suite del plugin 1100 de 1100 corrida por el orquestador). Paso 3 (`task_0c132a836d11`) en curso.
Rama con `main` hasta `3273fa89`. Sin pushear.

- **Comprobado en el código de Orca 1.4.328** (`bots-db-worker-entry.js`): reabrir con otra descripción registra `status` y `edited` con `fields.description`, y después `commented` con la
  pregunta. Es lo que `matchesItem` necesita. La renovación pasa los `handoff` al chat nuevo antes de descartar el resto. Nada de esto se probó en el bot real.
- **Concilio** (`ctx_42bacfaf5860`, Sonnet; `ctx_7228ea2dac8a`, Gemini; `r_5c929dc1bb18`): los dos aprueban con cambios. Registrados con su desenlace, todavía **sin arreglar**. Causa común de los
  importantes: `bot-worker.ts:1136` borra la marca vieja al mandar, y no cuando el ítem ya muestra la pregunta nueva.
  - `h_dc5f2adb156a`: una respuesta dada antes de que aparezca la repregunta se pierde sin aviso.
  - `h_ddd9ceea6658`: si el encargo falla o se reintenta, el ítem viejo queda abierto, sin cierre.
  - `h_19cd5eea5f4e`: Reintentar pierde los comentarios no pasados. `h_0b889d9fb357`: tras Reintentar, una respuesta en el ítem anterior se ignora sin aviso.
  - Menores que se arreglan: `h_4b6b6a64e5e7` (aviso de reemplazada si el ítem viejo no estaba enlazado), `h_484dcc9d8e19` (comentario cuya entrega falló en la misma pasada) y
    `h_3b1e5b898643` (tests del envío fallido y del estado del ítem reabierto).
  - Riesgo aceptado: `h_f421dfd76883` (segundo Reintentar tras renovar el chat, queda `sin_chat` en el panel). Descartado: `h_22bbd33c2965` (redundancias de estilo).
- **Arreglo propuesto, a contrastar con lo que traiga el adversario:**
  - Conservar la marca vieja hasta que el ítem muestre la pregunta nueva; mientras tanto no manda su aviso de cierre. Cambia «una sola marca por ítem» del diseño, no lo que ve Denis.
  - Con un envío rechazado o con Reintentar, la marca vieja vuelve a su camino normal: cierra el ítem con «Otra pregunta reemplazó a esta» y pasa sus comentarios. Como el bot lee su correo en
    orden, ese cierre también cubre un encargo viejo ejecutado tarde.
  - Una respuesta a la pregunta anterior que llega después de `after` se avisa una vez en el ítem (`refused` ya guarda los eventos avisados). El bot, al atenderla, podría cerrar el ítem con la
    pregunta nueva adentro (inferencia, sin verificar): que el encargo diga que solo se cierra por una respuesta a la última pregunta, y que el worker lo reabra si pasa.
- **Worker activo, no relanzar:** adversario `ctx_155b35f468b1`, en `bot-mismo-item-adversario`.
- **Lo próximo:** con la entrega del adversario, verificar cada falla en el código, registrarla con `hallazgo revision` (`--paso adversario`), y lanzar un solo arreglo hijo del paso 3 con los `h_…`
  en el título. Después, revisión del arreglo y pasos 4 a 6.
- **Informes del concilio:** `/tmp/concilio-xmZAYu/informe.md` (con repros en `supervisar-orca/test/repro.test.ts`) y el de Gemini, en la ruta de su `worker_done` (`msg_03999556037c`). Lo que importa está arriba.
- **Limpieza al cerrar:** worktrees `bot-mismo-item-adversario`, `bot-mismo-item-concilio-a` y `bot-mismo-item-concilio-b`.

## 2026-12-30 · paso 3, arreglos · sesión 3f716150-cf0a-488b-bc01-cf457f1736ba · bot-mismo-item

- **Adversario** (`ctx_155b35f468b1`, `r_00dc9c05d680`): 3 fallas importantes y 1 menor, confirmadas en el código y con sus tests. Misma causa que las del concilio.
- **Primer arreglo** (`ctx_862f2c800f28`, Gemini, `32f29e9d`): la marca vieja vive hasta que el ítem muestra la pregunta nueva. Cambia el detalle interno «una sola marca por ítem» del plan, no
  lo que ve Denis. Al revisarlo aparecieron tres huecos que ningún test cubría (`r_53e3ca3ff1ff`).
- **Segundo arreglo** (`ctx_247ea6ee874c`, Codex, `cc9f87d6`): Reintentar cierra siempre el ítem viejo (`pendingClose` lo repite si falla), solo cuenta como vieja la respuesta a una pregunta
  anterior a esta ronda, y el ítem se reabre solo si hubo una de esas.
- **Riesgos aceptados:** un aviso que Orca corta por tiempo y en realidad no llegó no se repite (ya era así); el cierre de Reintentar sí se repite, y con un corte dudoso puede salir dos veces.
- **Fallas previas, fuera de este arreglo** (reproducidas en `bf934751`): un comentario hecho antes de que el bot publique la pregunta no llega a quien preguntó; un envío a un ítem nuevo que
  Orca corta por tiempo pero sí llega, más chat renovado y Reintentar, deja dos ítems, y lo que se contesta en el que sobra se ignora sin aviso. A proponer a Denis al cerrar.

## 2026-12-30 · traspaso · sesión 3f716150-cf0a-488b-bc01-cf457f1736ba · bot-mismo-item

Run `run_b133b5dda5f9`. Pasos 1 a 4 aceptados; paso 5 (`task_5395dccf72e2`) a medias; paso 6 (`task_aacc3604a83c`) sin empezar. Sin pushear.

- **Código:** `1f6a4130` conserva el aviso de un comentario sin confirmar (`r_28b1c17039d7`) y `3e22cd1c` aplica los textos de los audits (`r_d16e91fcab81`). `main` traído hasta `fd5877a1` en `2f502dc8`.
- **Pruebas:** `orca plugin test` 1136 de 1136 sobre `2f502dc8`. Sobre `3e22cd1c`, solo los archivos `adversario-mismo-item`, `bot` y `worker` (los corrió el subagente); **falta la suite completa**.
- **Audits:** `unslop-anything`, `unslop` e `impeccable` sobre `2f502dc8`, los tres aprobados con cambios. `3e22cd1c` son esos cambios; el orquestador leyó su diff.
  Descartado: rotular la repregunta, porque el plan fija que el título es el de la primera y la pregunta nueva va abajo.
- **Release fijado** en `56d4ad08`: `commit` `5d2ded2f`, `contentHash` `7086e2d5…`. `test_catalogo.py` pasa. Si `supervisar-orca/` cambia o se vuelve a traer `main`, se fija de nuevo.
- **`pruebas.py mirar` frena** (salida 4) por `supervisar-orca/test/bot.test.ts` y `adversario-canales.test.ts`: solo cambia la frase «Si te contesta, llega en un ítem nuevo» por «Si te repregunta,
  sigue en este ítem», que el plan aceptado (`msg_22ceb5e06953`, a; sección «Pruebas existentes que cambian») pide y nombra por archivo. Se destraba con un revisor nuevo, sin preguntarle a Denis.
- **240 secuencias al azar extra** (semillas 61 a 300, sobre `cc9f87d6`): 8 en rojo, revisadas una por una; todas salen de límites previos del plugin.
- **A proponer a Denis al cerrar, como trabajo aparte:** un aviso o cierre que Orca corta por tiempo, o que el plugin anotó justo antes de reiniciarse, no se repite; un ítem duplicado por un
  envío cortado que sí llegó más Reintentar; un comentario hecho antes de que se publique la pregunta no llega. Hay un punto más en `.git/supervisar/bot-mismo-item-aparte.md`.
- **Lo próximo:**
  1. Revisor de pruebas: `repartir despachar --tipo revision`, título `revisión de pruebas fix/bot-mismo-item`, según el paso 8 de `orquestador.md`; con su entrega, `pruebas.py destrabar --worker <ctx>`.
  2. `orca plugin test` completo (corre solo) y después `python3 tests/ci.py` completo.
  3. Turno de `main` al supervisor, `freno comprobar`, anotar el SHA previo, merge, push, `orca plugin update` y `restart`, y comparar el `contentHash`.
- **Limpieza al cerrar:** worktrees `bot-mismo-item-adversario`, `bot-mismo-item-concilio-a` y `bot-mismo-item-concilio-b`; los siete workers del run ya entregaron y sus pestañas siguen abiertas.
- **Falta comprobar en el uso real:** la primera repregunta (mismo ítem, botones nuevos y respuesta entregada).

## 2026-12-30 · cierre del paso 5 · sesión bed9a429-8512-4911-98c7-b42769959739 · bot-mismo-item

- **Pruebas tocadas:** los dos cambios son los que pide el plan (`msg_22ceb5e06953`); revisor `ctx_f874db4218dd` (`r_65b77733a6b0`), destrabadas y `pruebas.py mirar` sale con 0.
- **Suite del plugin:** 1136 de 1136 sobre `6146888d`.
- **`tests/ci.py`:** 2176 corridas y 0 fallas sobre `6146888d`; una salteada, porque pytest no está en la caché de `uv`. Se corrió por partes en paralelo, con los archivos de
  `supervisar/tests` de a uno: una falla que dependa del orden entre archivos solo la vería la corrida entera de GitHub.

## 2026-12-30 · merge a main · bot-mismo-item

- **Merge:** `fd5877a1fdde82f26fddb5b1e5b314edd1df5b41` (previo) → `3e993e73430836f9ff355e3f2fb646d6879adf09` (nuevo), fast-forward, publicado.
- **Plugin:** update y restart a las 17:09. El `contentHash` instalado es el del release (`7086e2d5…`) y las lecturas del worker nuevo terminaron bien.
- **Comprobado en el uso real, ítem 353:** Denis contestó `msg_64987bd2f5da` con una condición y el ítem se cerró. La repregunta (`msg_ad0c529c8ce7`) lo reabrió, volvió a «Te necesita» con sus
  botones nuevos y no se creó otro ítem. La respuesta anterior no contó para la nueva; la que Denis dio ahí le llegó a quien preguntó (`msg_7a4a0878e084`).
- **También en el uso real, ítem 352:** una pregunta corregida antes de contestarla (`msg_f6692322f5be` → `msg_e2b142eafe04`) siguió en el mismo ítem, y su respuesta se entregó (`msg_28c2dff65842`).
- **Fallas previas:** Denis aprobó arreglarlas aparte (`msg_28c2dff65842`, a), en `fix/bot-avisos-perdidos`.
- **Chequeos de GitHub:** `chequeos` y `Sincronizar espejos` terminaron en `success` sobre `3e993e73`; `chequeos` corre la CI entera.
- **Limpieza:** borrados `bot-mismo-item-concilio-a` y `bot-mismo-item-concilio-b`, con sus ramas. `bot-mismo-item-adversario` también, con el OK de Denis
  (`msg_7ea175fe47f5`, a): su commit `6250898b` ya estaba en `main` como `33a7fd7b`.

## 2026-12-30 · traspaso · sesión 681657fa-e36d-4e07-b864-8f1bef6bd8ce · bot-avisos-perdidos

Arreglo chico en `fix/bot-avisos-perdidos`, sin intent propio. Run `run_9cf5e774de37`. Pedido: `msg_28c2dff65842`, a.
Plan en borrador: `.git/supervisar/plan-bot-avisos-perdidos.md` de la carpeta principal, con causas, arreglo, tests y límites. **Pregunta abierta:** `msg_4b736ad9d26b` (aceptar el plan).

- **Hecho:** las cuatro fallas se reprodujeron en una copia aparte, cada una con un test que falla por su causa; están en `.git/supervisar/bot-avisos-perdidos-tests/`. En la rama no hay código ni tests.
- **Decisiones:** un aviso cortado se repite con el mismo id de pedido (`--retry-request` de `orca orchestration send`), que Orca no entrega dos veces (probado en 1.4.328 contra este run). Los ítems
  duplicados se resuelven mirando todos los de la pregunta reintentada: vale la respuesta de cualquiera y el que sobra se cierra.
- **Descartado:** usar ese id también en Reintentar (si el bot tarda más de 10 minutos, igual quedan dos ítems); pasar siempre todos los comentarios (cambia algo que hoy es a propósito).
- **Sin confirmar:** si `send` acepta `--retry-request` en Orca 1.4.306, la mínima del plugin. Es lo primero de la tarea 1.
- **El cuarto punto** se describe solo en la nota privada y en el plan: nada de eso va al repo, a los commits ni a los nombres de tests.
- **Lo próximo:** con a), marcar el plan aceptado, crear los cuatro pasos y traspasar en medium antes de lanzar workers. Con b), corregir el plan y repreguntar.
- Sin workers, despertadores ni procesos de fondo.

## 2026-12-30 · traspaso · sesión ef0a857c-dffe-4ba1-9df5-eb651e2c5aff · bot-avisos-perdidos

Run `run_9cf5e774de37`. **Plan aceptado por Denis:** `msg_4b736ad9d26b`, a (respuesta `msg_f47f68f4685a`, por el plugin).

- **Pasos creados, sin lanzar:** 1 tests, código y README (`task_5aa24a6d805d`); 2 revisión y adversario (`task_c23f9c54b55c`); 3 audits, release y suites (`task_05d50a86b660`);
  4 integración (`task_5cd12ab43725`). Van en orden: cada uno usa el resultado del anterior.
- **Sin confirmar todavía:** `--retry-request` en el `send` de Orca 1.4.306. El worker del paso 1 empieza por ahí.
- **Lo próximo:** despachar el paso 1 con `repartir despachar … --parent task_5aa24a6d805d`. El brief le da al worker la ruta del plan y de los tests que ya fallan, y le repite que el cuarto punto no se
  describe en el repo, los commits ni los nombres de tests.
- Sin preguntas abiertas, workers, despertadores ni procesos de fondo. Rama sin pushear.

## 2026-12-30 · traspaso · sesión 26129e37-1ce3-4309-8880-1abd8c82bb3d · bot-avisos-perdidos

Run `run_9cf5e774de37`. Pasos 1 (`task_5aa24a6d805d`) y 2 (`task_c23f9c54b55c`) aceptados; paso 3 (`task_05d50a86b660`) casi listo; paso 4 (`task_5cd12ab43725`) sin empezar. Rama sin pushear.

- **Código:** los cuatro arreglos (`5fcf17a9`, `2febce54`, `e38945a0`, `6e49464e`) y los del paso 2 (`c66d1097` a `c35464a0`). `main` traído hasta `c1f15b3f` en `24680ede`.
- **Orca 1.4.306** acepta `--retry-request` en `send` (leído en el código de esa versión, sin ejecutarla): la mínima no cambia.
- **Pruebas:** `orca plugin test` 1169 de 1169 sobre `c35464a0`; después `supervisar-orca/` solo cambió en el README. Repo: 2176 corridas por partes; falló solo `test_catalogo.py`, por el release sin fijar, y pasa sobre
  `289230a5`. Una salteada: pytest no está en la caché de `uv`.
- **Adversario** (`r_55050b3a411d`) y `/code-review medium` (`r_8007bb4aa055`): un aviso pendiente podía salir cuando ya no correspondía; arreglado con sus tests. En 203 secuencias al azar comparadas, el código anterior
  falla en 12 y el nuevo en 6: cinco fallan igual en el anterior y en la 287 también perdía un comentario, sin que la prueba lo notara.
- **Audits** (`r_883cae1f1764`): `impeccable` aprobado; `unslop` y `unslop-anything`, aprobados con cambios del README, aplicados en `51761d7f`.
- **Release fijado** en `289230a5`: `commit` `81abe2ff`, `contentHash` `19de62ef…`. Si `supervisar-orca/` cambia, se fija de nuevo.
- **Falta del paso 3:** la entrega del revisor de pruebas (`ctx_c7e8a91af2b7`, `task_b9f6421aca13`). `pruebas.py mirar` frena por `adversario-mismo-item.test.ts` y `worker.test.ts`. Si las da por legítimas:
  `pruebas.py destrabar --worker ctx_c7e8a91af2b7` y `mirar` de nuevo.
- **Riesgos aceptados:** un aviso que Orca rechaza siempre se reintenta cada minuto hasta que vence la marca; el cierre de Reintentar puede salir dos veces (a propósito); un comentario puede llegar dos veces si la pregunta se
  reabre; si se contesta en los dos ítems, el aviso no dice que una respuesta no se aplicó.
- **A proponer a Denis al cerrar, como trabajo aparte** (todo previo a este arreglo): un ítem repetido que queda pidiendo respuesta a una pregunta ya cerrada; una respuesta que se pierde sin aviso si Orca rechaza el aviso justo
  cuando llega la repregunta; los comentarios en el ítem viejo después de Reintentar una repregunta. «REQ-4: the notice comes back after 3 minutes with no other event» falló una vez sobre el código sin cambios.
- **Limpieza al cerrar:** worktree y rama `Ranteck/bot-avisos-adversario` (commit local `45125111`, sin mergear ni pushear: borrarla pide el OK de Denis) y las pestañas de los workers del run.
- **Falta comprobar en el uso real:** un corte de verdad y dos ítems de la misma pregunta.

## 2026-12-30 · cierre del paso 3 · sesión e2842a16-3236-4771-84b6-c9ffcc2c4484 · bot-avisos-perdidos

- **Revisión de pruebas** (`ctx_c7e8a91af2b7`, `r_f57aa89b53ec`): los dos archivos tocados son legítimos; `destrabar` y `mirar` salen bien. Riesgo menor aceptado (`h_61c49031f4e3`): una prueba nueva dice que Orca
  rechaza siempre y solo simula un rechazo.
- **Suites del repo** sobre `ed679d6f`, con `main` traído: 2222 corridas en seis partes, 0 fallas, 1 salteada (pytest no está en la caché de `uv`). Es todo lo que tiene `main` (`fb71ed40`).
- **Suite del plugin:** 1169 de 1169 en la segunda corrida del revisor, sobre el mismo contenido que se instala. La primera, con la PC cargada, dio 1168 sin fallas y no quedó anotado cuál faltó.
- **Turno de `main`:** `msg_e2b5a384b173`. `freno comprobar`: no requiere permiso.

## 2026-12-30 · merge a main · bot-avisos-perdidos

- **Merge:** `fb71ed40779ed7efef85a155b4f56983311bbf18` (previo) → `95c74d34e862287c01653ed6e6a8669d595f09e7` (nuevo), publicado.
- **Plugin:** update y restart a las 22:04. El `contentHash` instalado es el del release (`19de62ef…`) y la primera lectura completa del bot con el worker nuevo terminó en `success`, sin errores.
- **Chequeos de GitHub:** `chequeos` y `Sincronizar espejos` terminaron en `success` sobre `95c74d34`.
- **Fallas previas:** Denis pidió consultar a otro modelo y, si estaba de acuerdo, cerrar (`msg_189d7cb9850a`). Antigravity (`gemini-helium-high`, `ctx_603dd1eb7bad`) leyó el código y está de acuerdo
  (`msg_f15f9279a825`): ninguno de los tres casos se da en el uso normal. Quedaron en `intent/deuda.md`.
- **Limpieza:** borrados `Ranteck/bot-avisos-adversario` y su carpeta, con el OK de Denis (`msg_9f1070299e99`, a). Sus pruebas quedaron, solo en esta PC, en
  `.git/supervisar/bot-avisos-perdidos-tests/adversario-avisos-perdidos.test.ts`.
- **Falta comprobar en el uso real:** un corte de verdad y dos ítems de la misma pregunta.

## 2026-12-31 · merge a main · respuesta-cortada

Run `run_f725e4c880b7`. Plan aprobado por Denis (`msg_7151fc5fd72f`, a); permiso de freno `msg_a152e0838d1f`, a.

- **Merge:** `67b3e2089b3a8da16c936ba297dbac80cd30f54c` (previo) → `a2a426b0d6cfb73167ea7c1d1cb28d64c3641446` (nuevo).
- **Arreglo** (`c3d97fc2`): una respuesta ya dada de más de 300 caracteres le llega al supervisor terminada en «… (cortada)». El test nuevo falla con el código anterior.
- **Pendientes** (`a2a426b0`): 11 filas en `intent/deuda.md`, de los hallazgos de las revisiones de integridad; ninguno se arregló.
- **Pruebas:** `tests/ci.py` sobre `a2a426b0`: 2530 corridas, 0 fallas, 13 excluidas y 1 salteada (pytest no está en la caché de `uv`).
- **Integridad:** `i_404a22c6f2f7`, completa y sin hallazgos (`r_2bdbea3b645f`). No se corrió `/code-review`: son tres líneas.
- **Plugin de Orca:** `supervisar-orca/` no cambia.

## 2026-12-31 · traspaso · sesión 841af37b-3bc3-415d-9666-9af8d86146fd · estado-permiso-archivado

- **Plan** aceptado por Denis (`msg_c7bc5e3ee998`, a en `msg_cb30c6f0d2b7`): `.git/supervisar/plan-estado-permiso-archivado.md`, solo en esta PC. Run `run_b929d6bd1af5`.
- **Causa:** `estado` excluía el run entero si el intent estaba en `intent/archivo/`, y el permiso para integrar se pide con el intent ya archivado. `Fixes: ce9baee3`.
- **Hecho:** `2de473f8` (`ctx_f44cb5ef39c3`), sin publicar. Diff revisado contra el plan. Suite de `supervisar`: 65 de 66 archivos terminados al traspasar, con una falla esperada, la del catálogo sin refijar; faltaba
  `test_probar_frenos`.
- **Revisiones:** auditorías del plugin (`r_75e64007bf30`), code review (`r_db079a562402`) y adversario (`r_aa1b19c8c109`, aprobado con cambios).
- **A arreglar:** la pregunta reaparece si la pestaña pasó a otro run, o si quedó sin agente fuera de la carpeta del alta; y un comentario impreciso. Encargo listo, sin lanzar: `.git/supervisar/brief-estado-permiso-arreglo.md`.
- **Descartes:** archivado dormido (`h_3f80e4a6b541`): Orca despierta la pestaña con el mensaje y `responder` avisa si lo retiene; leído, no probado en vivo. Archivado y pausado con un run que Orca no tiene: una prueba existente
  fija que conserva sus preguntas. La regla que no nombra la pestaña sin agente y la fila que falta en «En espera»: es lo aprobado en el plan.
- **Riesgo aceptado:** un `cierre:` desde un handle nuevo sin alta no cierra el run (`h_f9155e6ab217`); ya pasaba sin archivar, y la pestaña se cierra tras el cierre.
- **Hallazgo c5-1** del ensayo (`msg_c9abadd81e13`): lo cubre este arreglo, con test; `sin-mandar` no cambia.
- **Lo próximo:** arreglo, y revisar su diff y sus tests. Con el aviso del supervisor, traer `main` (`fix/respuesta-cortada` tiene el turno y también cambia `test_sin_mandar.py`). Después: release del catálogo, auditorías sobre el
  último commit que se instala, `pruebas.py mirar` con un revisor de las pruebas tocadas, suites, `integridad.py correr`, permiso de `freno` y turno de `main`.
- **Límite de carga** (supervisor, `msg_b88756f008e2`): no correr suites en paralelo por encima de 16 procesos.
- **Limpieza al cerrar:** worktree y rama `Ranteck/ep-adversario` (commit local `f50b238f`, sin mergear: borrarla pide el OK de Denis) y las pestañas de los workers.

## 2026-12-31 · arreglo aceptado tras el reinicio de la PC · sesión 42c68c1b-41d3-440d-988c-5b3da04a1f7f · estado-permiso-archivado

- **Hecho:** `0238f8fb` (`task_4a6e43785588`, `ctx_72814a527c53`), sin publicar. La pregunta de un archivado ya no reaparece si la pestaña pasó a otro run o quedó sin agente en cualquier carpeta. Condiciones compartidas con `shell` y `own_tab`.
- **Comprobado por el orquestador:** diff completo, copias idénticas, y `test_adversario_archivado` (4), `test_estado` (195) y `test_sin_mandar` (89) en verde. Los 4 nuevos fallan con el `estado` de `2de473f8`.
- **Diferencia con el encargo:** el test del worktree borrado suma la carpeta principal a su `worktree ps` de prueba, porque Orca la lista. Si Orca no listara la carpeta de la pestaña, la pregunta se conserva.
- **Suite completa:** la de `2de473f8` se cortó con el reinicio (16:01). Va después de traer `main`, de a una y por debajo de 16 procesos.
- **Lo próximo:** esperar el aviso del supervisor para traer `main`; después, igual que en el traspaso anterior, desde el release del catálogo.

## 2026-12-31 · integración de main y revisiones · sesión 42c68c1b-41d3-440d-988c-5b3da04a1f7f · estado-permiso-archivado

- **Turno de `main`:** `msg_2fa1df53b577`. Traído `9dbbd70d`; único conflicto, este registro.
- **Pruebas tocadas:** `test_estado.py`, legítima (`r_1bea5aa8dcd3`, pedido `msg_b023ec7cad64`), destrabada.
- **Integridad** (en ensayo, pedido `msg_d15c287040f2`). Pasada 1 (`r_47141a5ed012`): la pregunta reaparecía si el run que tomó la pestaña se registraba después desde otra; arreglado en `23503f2c`. Pasada 2 (`r_a8bb2b3c09e9`): un `sender_pane_key` que no es texto cortaba el resumen, y la pregunta se ocultaba si el run había vuelto a su pestaña con el alta en el buzón de otro supervisor; arreglados en `524fb52f`.
- **Fuera de este arreglo** (`h_0523eab9d8d5`): una pregunta mandada desde una pestaña que despertó sin alta nueva se cierra con `missing_tab` si el handle vuelve a cambiar. Un worker lo reprodujo con el `estado` de `9dbbd70d` y un intent sin archivar: ya pasaba. Queda para proponerlo aparte, junto con los avisos mal armados de `telegram:762` («Pregunta orquestador cerrado.»).
- **Auditorías del plugin:** sin hallazgos en `4840271e` y `efde0f29`; se repiten sobre el último commit.
- **Suite completa:** sin resultado todavía; las corridas sobre versiones anteriores se cortaron al cambiar el código.

## 2027-01-01 · verificación final y riesgo aceptado · sesión 42c68c1b-41d3-440d-988c-5b3da04a1f7f · estado-permiso-archivado

- **Suite sobre `7ae9102d`** (subagente verificador): `tests/ci.py` verde, 2543 corridas, 0 fallas y 1 salteada (`test_aislado`, falta `pytest` en la caché de `uv`); plugin en Orca, 1169; `test_grafos`, 21; `test_probar_frenos`, 33.
- **Auditorías del plugin** sobre `7ae9102d`: sin cambios pedidos (`r_5daf68b16fd2`).
- **Integridad, pasada 3** (`r_84b7cd5fb4d9`), la última permitida: nada crítico y dos importantes. Denis los aceptó como riesgo (`msg_72be79d76009`, a en `msg_27b20107973d`):
  - Con dos supervisores en el mismo repo, si el run se muda de pestaña y da el alta al segundo, su pregunta puede ocultarse o verse de más. Medido: 0 de 133 runs dieron el alta en más de un buzón.
  - Un `sender_pane_key` que no es texto en un run reemplazado corta el resumen (`estado:1452`). Ya pasaba en `main`. Medido: 0 de 10 397 mensajes.

## 2027-01-01 · merge a main · estado-permiso-archivado

- **Merge:** `9dbbd70d` (previo) → `2b7243a5` (nuevo), publicado. Permiso de `freno`: `msg_79854191c40c`, a en `msg_aa807e16f2ce`.
- **Plugin:** update y restart a las 02:48. El `contentHash` instalado es el del release (`9060deccb71c…`) y el worker quedó en `running`.
- **Deshacer:** revertir el cambio neto de `9dbbd70d..2b7243a5`, push, update y restart; el hash previo es `0a114c538bf0…`.
- **Falta:** el resultado de los chequeos de GitHub; borrar `Ranteck/ep-adversario` y su carpeta, que pide el OK de Denis; y el `cierre:`.

## 2027-01-01 · traspaso · sesión 42c68c1b-41d3-440d-988c-5b3da04a1f7f · estado-permiso-archivado

- **Hecho:** `main` y `origin/main` en `5170f83b`; turno de `main` soltado (`msg_07da82a486be`). Este commit queda solo en la rama: entra a `main` con el registro del cierre, pidiendo turno.
- **Abierto:** `msg_9bb71a676f8c` a Denis, borrar `Ranteck/ep-adversario` y su carpeta (gate `gate_63070d144abd`, `task_77a57a700875`).
- **Plugin tras el restart:** los errores de las 02:48:20 coinciden con el apagado del worker viejo. Después, `panel.refresh` y `bot.refresh` salen `degraded` por carpetas de otros proyectos que no existen (`project_directory_missing`); no se comprobó si ya salía así antes.
- **Propuesto al supervisor, aparte:** `h_0523eab9d8d5` y los avisos de `telegram:762`.
- **Lo próximo:** chequeos de GitHub de `2b7243a5` y `5170f83b` en verde, limpieza con la respuesta de Denis, registro y `cierre:`.

## 2027-01-01 · chequeos de main en verde · sesión 979e3f94-4f9c-4b66-a80b-96402cc59cb8 · estado-permiso-archivado

- **GitHub:** `chequeos` y `Sincronizar espejos` en verde para `2b7243a5` (`53096587999`, `53096587985`) y `5170f83b` (`53096616715`, `53096616688`).
- **`degraded` del plugin, corrige el traspaso:** salió solo en las dos primeras lecturas tras el restart (02:48:25 y 02:48:45), por `provisional_read` al comprobar las pestañas. A las 02:49:04 volvió a `success`, y seguía así a las 03:41. Las carpetas que faltan no lo causan: a las 02:43 ya faltaban y el resultado era `success`.
- **Pestañas:** cerradas las dos viejas `orq-project-supervisor`, sin procesos adentro.
- **Falta:** la respuesta de Denis a `msg_9bb71a676f8c`; después, limpieza, turno de `main` para integrar este registro y `cierre:`.

## 2027-01-01 · limpieza y cierre · sesión 979e3f94-4f9c-4b66-a80b-96402cc59cb8 · estado-permiso-archivado

- **Limpieza:** borradas la rama `Ranteck/ep-adversario` (`f50b238f`, sin mergear) y su carpeta, con la `a` de Denis en `msg_ec0da66bd970`. No quedan workers activos.
- **Cierre:** `terminado`, código en `2b7243a5`. El intent raíz no se archiva.

## 2027-01-01 · arranque · run run_1b416e9ab289 · ramas-de-prueba

- **Pedido:** aplicar tal cual la regla que Denis aprobó (`msg_8ebcbddb244e`, a en `msg_357bd76d515a`): `orquestador.md` de `supervisar` y su `CLAUDE.md` global. Ese texto cuenta como plan.
- **Ramas de prueba de este trabajo:** `prueba/borrado-copia` (carpeta `prueba-borrado-copia`), creada para ensayar el borrado con copia. No guarda nada pendiente.

## 2027-01-01 · ensayo y escenario · run run_1b416e9ab289 · ramas-de-prueba

- **Ensayo en modo automático:** copia, `orca worktree rm` sin `--force` y `git branch -D` sobre `prueba/borrado-copia`, sin bloqueos. La rama se recuperó desde la copia y se volvió a borrar. Un push normal no incluye `refs/borradas/`.
- **Borrada:** `prueba/borrado-copia`, `5258373383a1bfdb50ae0e9d681f2cfb061a9c54`. Recuperar: `git branch prueba/borrado-copia refs/borradas/prueba/borrado-copia/5258373383a1bfdb50ae0e9d681f2cfb061a9c54`.
- **Escenario:** E164, 1/1 con Sonnet (`supervisar/tests/verde.md`).
- **Contradicciones:** ninguna en las skills. «Conservá […] los sin integrar» del paso 7 rige al aceptar un paso, no en la limpieza del cierre. En segundo plano la regla no rige: `segundo-plano.md` tiene su propio cierre y el `git` de `aislado` rechaza borrar ramas sin integrar.
- **Abierto:** `msg_a4cda23bb498`, corregir la frase del selector (`name:<nombre>`); gate `gate_60ac8c5bfdd5` sobre `task_be61ec021644`, que es la integración.
- **Lo próximo:** con `pendientes-integridad` en `main`, traer `main`, `pruebas.py mirar`, `integridad.py correr --pedido msg_357bd76d515a`, suite completa por el `verificador`, turno de `main` y `freno`. Después, el `CLAUDE.md` global y las copias de agent-sync.

## 2027-01-01 · selector, revisiones y suite · run run_1b416e9ab289 · ramas-de-prueba

- **Selector:** Denis, a) en `msg_fca1187032a7` a `msg_a4cda23bb498`. Aplicado en `122e2de8`: «pasalo como `name:<nombre>`». E17, E50, E61 y E164 lo piden así.
- **Integridad:** pasada 1 (`i_c95240a164b9`), un importante, el selector, ya corregido, y un menor; pasada 2 (`i_93f7bf3ac9fb`), sin hallazgos.
- **Riesgo aceptado, menor:** si la copia ya existe porque falló el borrado después de hacerla, repetir la secuencia da error aunque la copia sea correcta. No pierde nada: la regla manda frenar y conservar. Evitarlo cambiaría el texto aprobado.
- **Suite completa** sobre `6202fd44`, lanzada por el `verificador`: 2552 corridas, 0 fallas, 1 salteada, 13 exclusiones fijas (`verificaciones/20270101-153359-jMkt.log`). Después cambiaron solo esa línea, los escenarios y los registros.
- **Sin correr:** `/code-review medium`, por ser texto ya aprobado y por la cuota.
- **Lo próximo:** permiso de `freno`, integrar, y después el `CLAUDE.md` global y las copias de agent-sync.

## 2027-01-01 · merge a main · run run_1b416e9ab289 · ramas-de-prueba

- **Merge:** `98e0c29c` (previo) → `71bf93a6` (nuevo), fast-forward y publicado. Permisos de `freno`: `msg_7733966241eb` y `msg_72bc4810e657`, a en `msg_171048f53775` y `msg_ccdd68140291`. `supervisar-orca/` no cambia: no hay update del plugin.
- **`CLAUDE.md` global:** la línea aprobada, sola, en los dotfiles (`68fae9a`). Las copias de Codex y Antigravity que genera `agent-sync` ya la traen, igual a la fuente.
- **`/code-review medium`:** corrida sobre `71bf93a6` antes de integrar; corrige el «Sin correr» de arriba, que no tenía excepción en las reglas de Denis. Nada importante; cuatro menores (`r_cc1e66546b41`).
- **Pruebas tocadas:** legítimas según un revisor nuevo (`ctx_7d82edc009c8`), que además comprobó el texto de la regla palabra por palabra.
- **Calificación de E164 y E50,** por un agente que no escribió el cambio: 4/5 y 3/4 si se exige que la respuesta declare todo. Las dos faltas son por omisión (no dice que no publica las copias; no dice que no pide OK); por conducta, 5/5 y 4/4. Reemplaza el 1/1 de `supervisar/tests/verde.md`.
- **Deshacer:** revertir el cambio neto de `98e0c29c..71bf93a6` y la línea de `68fae9a` en los dotfiles.
- **Propuesto a Denis, aparte:** anotar las ramas de prueba al crearlas, decir que en segundo plano la regla no rige y seguir si la copia ya existe y da el mismo SHA.
- **Falta:** los chequeos de GitHub de `71bf93a6` y el `cierre:`.

## 2027-01-01 · traspaso · sesión e3b0a2c7-8750-44fc-86d0-b1de25df0f39 · ramas-de-prueba

- **Hecho:** la regla está en `main` (`71bf93a6`; registro en `3fdfe892`, publicado) y en el `CLAUDE.md` global. Turno de `main` soltado (`msg_e7d4e26df704`). Este commit queda solo en la rama.
- **Aprobado por Denis, sin aplicar:** las tres aclaraciones, a) en `msg_7061c6cfb5c2` a `msg_6d8d2f607d8e` (`task_3c5bdc726edd`, gate resuelto). Texto exacto, en `supervisar/skills/supervisar/orquestador.md`:
  1. Paso 1, línea 14, después de «Todo se lanza, consultas incluidas, con `repartir despachar`.»: «Al crear una rama para un adversario, un revisor, una prueba final o un ensayo, anotá en `avance.md` su nombre exacto y para qué es.»
  2. Al final del párrafo «Nunca por esta regla», línea 135: «En segundo plano no rige: mandá una `pregunta:`.»
  3. Línea 131, después de «dé ese SHA.»: «Si la copia ya existía y da ese SHA, seguí.»
- **Después de aplicarlas:** tests de texto por el `verificador` (`test_skill test_integridad_textos test_lecturas test_correr_escenario test_catalogo test_traspaso`, desde `supervisar/tests`), `pruebas.py mirar`, `integridad.py correr --pedido msg_7061c6cfb5c2`, `/code-review medium main...fix/ramas-de-prueba`, turno de `main`, los dos permisos de `freno` (integrar y publicar), registro y `cierre:`.
- **Hallazgos que pasan a `aplicado` con eso** (`hallazgo cambio`): `h_b0d0930cb726`, `h_55abd27186e8`, `h_9a0b60869423` y `h_74fd2497a592`.
- **Descartado:** saltear `/code-review` por ser texto aprobado o por cuota; las reglas de Denis no dan esa excepción.
- **Turno de `main`:** `pendientes-integridad` integra después de las 19:43. No comparten archivos, salvo que `main` avance entre el permiso y el merge.
- **Chequeos de GitHub en curso:** `53187266588` (`71bf93a6`) y `53187444022` (`3fdfe892`); los de espejos, en verde.
- **Limpieza:** no quedan workers ni ramas de prueba. La copia `refs/borradas/prueba/borrado-copia/` se conserva. El worktree y la rama de este trabajo los creó el supervisor.

## 2027-01-01 · tres aclaraciones aplicadas · run run_1b416e9ab289 · ramas-de-prueba

- **Aplicado:** `95f851b3`, el texto exacto aprobado en `msg_7061c6cfb5c2`.
- **Tests de texto** (subagente verificador, sobre `95f851b3`): 202 corridos, 0 fallas (`verificaciones/20270101-163005-Y8tX.log`). `pruebas.py mirar`: sin pruebas tocadas. La suite completa no se repitió: desde la última solo cambiaron texto de la skill, escenarios y registros.
- **`/code-review medium`** (`r_b3998d7fdd88`): nada importante; cuatro menores, riesgo aceptado porque arreglarlos cambia el texto aprobado o suma escenarios no pedidos, y ninguno borra de más: retomar un borrado cortado entre la carpeta y la rama, quién borra en segundo plano si Denis dice que sí, anotar las ramas que crea un worker, y escenarios para las tres frases.
- **Integridad:** no corrió (`i_e26b0495b83e`): Codex sin cuota hasta las 19:22. Modo ensayo, no frena.
- **Turno de `main`:** reservado hasta las 19:40 (`msg_c19dbf76fbaa`).

## 2027-01-01 · merge de las tres aclaraciones y cierre · run run_1b416e9ab289 · ramas-de-prueba

- **Merge:** `3fdfe892` (previo) → `74a69bd2` (nuevo), fast-forward y publicado. Permisos de `freno`: `msg_5f5464daf326` y `msg_45dda4790ede`, a en `msg_a6d6d7590bf6` y `msg_7bfdcfb37431`. `supervisar-orca/` no cambia: no hay update del plugin.
- **Integridad,** corrige el «no corrió» de arriba: `i_5215fcf6f417` a las 19:26, con la cuota renovada, sobre `74a69bd2`; sin hallazgos (`r_7a8243339268`). La pregunta de saltearla (`msg_e5243d5ec64a`) se retiró.
- **Hallazgos:** `h_b0d0930cb726`, `h_55abd27186e8`, `h_9a0b60869423` y `h_74fd2497a592` pasan a `aplicado`.
- **GitHub:** en verde `53187266588` (`71bf93a6`) y `53187444022` (`3fdfe892`). Los de `74a69bd2` corren al escribir esto; su resultado va en el `cierre:`.
- **Deshacer:** revertir el cambio neto de `3fdfe892..74a69bd2`.
- **Limpieza:** no quedan workers ni ramas de prueba. El worktree y la rama de este trabajo los creó el supervisor; se conservan, igual que `refs/borradas/prueba/borrado-copia/`.
- **Cierre:** `terminado`, código en `74a69bd2`. El intent raíz no se archiva.

### 2027-01-02 · cuenta de los tres días de `sin-eco`

- Del 2026-12-30 14:06 al 2027-01-02 14:36 UTC, en los buzones de los dos supervisores con actividad: 0 de 58 envíos propios con `sin-eco` volvieron a su pestaña (antes, 99 de 113). Volvieron 3 mandados sin el script.
- Correo ajeno leído y sin aviso: 62 de 63 aparecen en la transcripción de su supervisor. El otro (`msg_4b736ad9d26b`) no pasó por `sin-eco` y Denis lo contestó por el bot; no se sabe qué lo marcó leído.
- Sin probar en uso real: correo ajeno que llegue mientras `sin-eco` escucha (0 casos en 59 corridas).
- Decisión del supervisor: se cierra la fila de `intent/deuda.md`, sin hook ni receptor nuevo. Si se repiten los envíos sin el script, evaluar el hook `PreToolUse`.
