# Avance: reparto-por-margen

## 2026-12-30 · traspaso · sesión e731bd18-2dd7-44e0-a158-078543990374
- **Hecho:** intent aceptado (`msg_7969e578f5a2`, a); medición, simulador y enmienda propuesta. Sin spec ni código.
- **Pregunta abierta:** `msg_89d2b54d7c1b` (acepta o no `enmienda-cuotas.md`). Reemplaza a `msg_8878c22e3549`: si Denis contesta la vieja,
  no se aplica y se le muestra el choque.
- **Decisiones para el spec** (criterio del orquestador, con la medición):
  - costos y mínimos por cuenta en `reparto.json`, no una tabla única por nivel medida en Codex;
  - mínimo de Codex para workers = reserva del Concilio + una revisión de integridad + lo que gasta el worker;
  - la reserva vale también para los concilios comunes: si Codex no llega, entra Claude personal;
  - modelos fijados: no se sustituyen, como hoy.
- **Interfaz con revision-integridad** (`run_4177a13af271`, respondida en `msg_ed3ae29bc207`): un comando que en un paso, con
  candado, comprueba y anota la reserva del tipo `integridad` (sale 0 con un id o 3 con motivo y renovación), y otro que cierra
  o anula con ese id. Provisorio: mandarle los nombres exactos cuando se acepte el spec. Su volumen esperado es de 23 a 26
  corridas por semana; mide puntos y tokens en su ensayo. Es un contrato entre componentes: evaluar si va a Fable (8.3) y
  registrarlo en `decisiones/`.
- **Descartado:** elegir solo por cuota (más esperas y no ayuda a Fable); reservar 50 % en Claude personal (13 a 53 esperas).
- **Riesgos abiertos:** los orquestadores vacían la cuenta de Fable y `repartir` no los controla; la semana de Codex se renovó
  cinco veces antes de su fecha, sin causa conocida; las revisiones cruzadas medidas son dos.
- **Sin correr:** las suites del repo, porque solo hay documentos y scripts de medición. Sin push.
- **Lo próximo:** con `a`, aplicar la enmienda al texto de `intent.md` (máximo 400 palabras), commitear y escribir el spec.

## 2026-12-30 · traspaso · sesión 2b3c9f2c-2cc6-430d-ad50-134811e036b2
- **Hecho:** enmienda aceptada (`msg_89d2b54d7c1b`, a) y pasada a `intent.md`; spec aceptado (`msg_4281d3563284`, a) con la interfaz en
  `decisiones/1-interfaz-integridad.md`, ya enviada a `run_4177a13af271` (`msg_4991dd4f48c3`). `plan.md` está en borrador, sin
  preguntar: 791 palabras, el tope es 750. Sin código, pasos ni workers. Sin push.
- **Comentarios de Denis, que no son respuestas:** está hablando de las cuotas en la pestaña de Antigravity (`msg_15dd3d274aa8`); y
  «tene en cuenta que no puede contradecir nada de las investigaciones que hice en /home/denis/Documentos/Investigaciones»
  (`msg_3a93cb3af25c`).
- **Supervisor (`msg_a437517c9deb`):** no pasar orquestadores a la cuenta principal; las otras precisiones de Antigravity
  (`msg_bb016fd2cd61`) se verifican en la fuente y, si cambian el spec aceptado, se le pregunta a Denis antes de seguir.
- **Verificado de esa nota:** la revisión de integridad del 29 de diciembre no se cortó: llegó al 100 % en sus dos últimas lecturas, así
  que 14 o 15 puntos es su gasto. El 14 / 2 sigue provisorio. El escenario sin renovaciones adelantadas ya está en `medicion.md`.
- **Hallazgos sin llevar a Denis** (`simular_integridad.py`; entre paréntesis, sin renovaciones adelantadas):
  1. Sumando 26 corridas de integridad por semana, 7 (8) de 18 no arrancan al primer intento, porque Codex está bajo 59 / 9. La
     simulación no las reintenta. Las esperas de workers pasan de 4 a 5 (de 6 a 7). El spec no lo dice y le importa a
     `run_4177a13af271`.
  2. Las investigaciones recomiendan un revisor de otra familia, sobre todo en riesgo alto, y lo marcan como juicio propio con
     evidencia mixta. Hoy `revision` y `adversario` van a Claude 59 (42) veces; con el spec, 62 (45). Mandarlas a otra familia cuando
     alcanza las baja a 28 (17), con 5 (11) esperas y la semana de Gemini en 43 % (0 %). Sería un cambio de REQ-3.
  Lo demás que miré coincide: fallar cerrado si el revisor no puede revisar (REQ-7 y 8) y Codex como revisor aparte.
- **Sin leer enteras:** las cinco investigaciones; busqué por palabras y leí las partes de revisión, costo y familia.
- **Descartado:** pasar orquestadores a la cuenta principal (supervisor); 28 puntos por revisión de integridad (estimación mía por
  tokens, desmentida por las lecturas).
- **Preguntas abiertas:** ninguna.
- **Lo próximo:** terminar de contrastar spec y plan con las investigaciones; llevarle a Denis los hallazgos 1 y 2 en una `pregunta:` antes
  del plan, porque tocan el spec aceptado; avisar el 1 a `run_4177a13af271`; ajustar `plan.md` a 750 palabras y pedir su aceptación.

## 2026-12-30 · traspaso · sesión f300972a-ed57-4e8b-bb62-2dc0af78f7ff
- **Hecho:** las cinco investigaciones, contrastadas (`enmienda-investigaciones.md`). Denis aceptó: integridad espera
  (`msg_7995e5ed7722`, a), adversario de otra familia (`msg_1811b7147041`, a), Neon como respaldo (`msg_2421be98def9`, a) y el plan
  (`msg_e6f0eb12a38c`, a). Intent, spec y plan ya lo dicen. Pasos creados, sin lanzar: 1 `task_00c12590dfbe`, 2
  `task_fe3342a24a70`, 3 `task_4d6de9dccd68`, 4 `task_95cbbf5ccc01`. Sin código ni push.
- **Verificado:** `simular_integridad.py` y `medir_familias.py` dan los números de la enmienda; los 64 tests de `test_repartir.py`
  pasan. Las demás suites, sin correr.
- **Para los briefs:**
  - Tarea 1: el autor sale del registro de `repartir`, sin preguntarle a Orca; el registro de hoy no guarda el paso, hay que sumarlo.
    Hoy 36 de 65 adversarios no tienen autor conocido (cuelgan de otro paso), y ahí se supone Claude. `SKILL.md` tiene que decir
    que el adversario va con el `--parent` del paso que ataca. Relanzar con `--task` no trae `--parent`: el paso sale de la línea
    anterior de esa tarea.
  - Tarea 1, casos reales que caerían (medidos): 4 de 12 modelos fijados en Codex estaban bajo el mínimo nuevo; las esperas pasan de
    2 a 5 o 6 de 527.
  - Tarea 3: el `CLAUDE.md` global cambió hoy (`3b313fb` en los dotfiles) y ya trae el respaldo Neon. Todavía dice «Sin cuota de Fable
    ni de Neon, decidí vos el diseño», que choca con el intent: va en `reglas.md`. Falta también Neon como tercer criterio en
    House Rules 8.4.
  - Tarea 4: el 33 % de hoy es 79 de 236 entregas de `implementar` y `arreglo` (`medicion.md`).
- **Descartado:** sumar `revision` a la otra familia (solo 10 con autor conocido y más esperas); reservar cuota para Neon (sin ningún
  gasto medido); período en sombra (las investigaciones lo piden para el clasificador de riesgo).
- **Riesgos abiertos:** Neon gasta la cuota de Gemini, la misma de workers y adversarios; el spec pasa su tope de palabras (761 de
  650) porque se sumó lo aprobado sin recortar lo aceptado.
- **Avisado a `run_4177a13af271`:** las esperas, la respuesta de Denis y la cita «Codex como segundo revisor solo en riesgo alto».
  Falta avisarle cuando `reservar` y `cerrar` estén en `main`.
- **Preguntas abiertas:** ninguna.
- **Lo próximo:** traer `main` a la rama (tiene commits nuevos, ninguno en `repartir`) y lanzar en paralelo las tareas 1 y 3.

## 2026-12-30 · ejecución · sesión 5d78deb0-82d3-42f3-928e-d7a2493e1433
- `main` traída a la rama. Briefs en `encargos/`. Pasos 1 (`ctx_22f464ce46fd`, rama `reparto-margen/paso-1`) y 3 (`ctx_44e1447691d3`, rama
  `reparto-margen/paso-3`) lanzados en paralelo, los dos en Gemini Helium High: por cuota restante, como pidió Denis; con el orden fijo
  de hoy irían a Codex, que con 65 % no llega al mínimo nuevo.
- Precisiones de los briefs (criterio del orquestador): la primera parte de una cruzada pide el costo entero y descuenta el entero menos
  la segunda; las cuentas se comparan con la fórmula `margen` que se simuló; Codex tope en rutina cuesta como alto, y Fable fijado en
  rutina, como una consulta.
- El paso 3 deja el cambio de «Sin cuota» en `reparto-margen/paso-3-aplicar`, que no se integra sin el OK de Denis.

## 2026-12-30 · paso 3 entregado, a la espera de Denis
- `reglas.md` trae el texto exacto de los cinco reemplazos, tras el concilio (`r_ede2dac73fd3`: Codex y Gemini, aprobado con cambios; 10 de 11
  hallazgos aplicados). El de «Sin cuota», con su test y los escenarios E157 y E158, espera en `reparto-margen/reglas-aplicar`: no se integra
  sin el OK. Las respuestas crudas de los escenarios las leí yo: el texto viejo falla en tres casos de foco (0 de 3) y el nuevo pasa.
- Si Neon no puede correr como tercero, se anota junto al desacuerdo y no frena la cruzada (los revisores diferían).
- Fuera de alcance, sin tocar: en segundo plano Neon no puede salir (`sin_certificado`), así que ahí el respaldo termina en pregunta.
- Reescribí los commits locales de los encargos para sacar el nombre de un repo privado; nada se había pusheado. `reparto-margen/paso-1` sale
  del commit viejo: al integrar va con cherry-pick, no con merge.

## 2026-12-30 · traspaso · sesión 5d78deb0-82d3-42f3-928e-d7a2493e1433
- **Paso 1 aceptado e integrado** (`6da3dc68`, por cherry-pick). Leí el código entero y la mayor parte del diff de pruebas; corrí las 1999 (`correr_suite.sh <carpeta>`,
  2 min 40 s; las líneas «FALLA» de clases base son «NO TESTS RAN», no fallas) y `readme.sh`. Sin probar contra Orca real.
- **Paso 3:** entregado, con gate `gate_8f90b71ee995` por la pregunta `msg_64987bd2f5da` (reemplaza a `msg_198bf82a890c`). Con `a`: resolver el gate, integrar
  de `reparto-margen/reglas-aplicar` solo los cambios de `supervisar/` (`reglas.md` ya está acá) y dejar para después del merge los textos de House
  Rules y del `CLAUDE.md` global, con `agent-sync`. Sin OK, el código se entrega igual. Worktree `reparto-margen-p3`: conservarlo hasta entonces.
- **Paso 2, sin lanzar ni brief escrito.** Datos para el brief:
  - `reservar` y `cerrar` según `decisiones/1-interfaz-integridad.md`; los tests, en las filas de REQ-8 del plan. Mismo candado y registro.
  - Falta la clase `integridad` en `gasto_de` y `minimo_de`; hoy `tabla` la suma aparte y tiene que usar `minimo_de`.
  - Una reserva de integridad abierta descuenta aunque la lectura sea nueva: `Cuotas.libre` solo cuenta las posteriores a la lectura. Con lectura
    vieja o ausente, `reservar` sale 3 con `cuota_desconocida`.
  - De paso, sin cambiar comportamiento: `max(mínimo, propio)` está repetido en `estado`, `comprobar_cuota` y `tabla`, y el aviso de adversario en
    `elegir_fijado` y `plan_de_terminal`: un helper para cada uno. Acortar la introducción de `SKILL.md` a lo que `tabla` no dice.
  - Elección del worker: por cuota restante, como en `encargos/`.
- **Riesgo aceptado:** si la primera parte de una cruzada muere y la reemplaza otra cuenta, queda sin pareja; la próxima cruzada del mismo run en
  esa cuenta se toma como segunda y pide menos. Sigue la definición del plan; que el adversario del paso 4 lo mida.
- **Pendientes:** avisar a `run_4177a13af271` cuando `reservar` y `cerrar` estén en `main`. Sin workers activos ni despertadores. Sin push.
- **Lo próximo:** escribir el brief del paso 2 y despacharlo con `--parent task_fe3342a24a70`; después, el paso 4.

## 2026-12-30 · ejecución · sesión 3c3857ef-c22d-4749-aca2-8f70c96758f2
- Denis contestó `msg_64987bd2f5da` con texto libre: «1. Cualquiera de los 3 puede opinar, que haya pasado menos. Puedo apruebo todo». No es una
  opción y cambia quién es el tercero, así que no autoriza: repregunté en `msg_ad0c529c8ce7`. Con `a`, sigue lo previsto para el paso 3; con `b`,
  escribir el texto nuevo y volver a pedir el OK.
- Brief del paso 2 en `encargos/paso-2.md`. Precisiones (criterio del orquestador): un rechazo de `reservar` no anota `espera`, que mide workers;
  una ventana ausente o ya renovada también es `cuota_desconocida`; `cerrar` solo acepta reservas de integridad.
- Paso 2 lanzado: `ctx_d9c4e6b9082d`, Gemini Helium High, rama y worktree `reparto-margen/paso-2` (`reparto-margen-p2`). Por cuota restante: Claude personal
  14 % y Codex 48 % de 5 horas no llegan a sus mínimos nuevos.
- **Paso 2 aceptado e integrado** (`d5048e7b`, por cherry-pick) y `main` traída (`19640fca`). Leí el diff entero; 2009 tests en verde (`correr_suite.sh`) y
  `readme.sh`. Sin probar con una corrida real de integridad.
- Paso 4: briefs del adversario y de `medir_resultado.py` en `encargos/`. Concilio, `/code-review` y `pr-review-toolkit` van después, sobre el código ya arreglado.
- Lanzados en paralelo: adversario `ctx_3008faf9ca47` (Codex, elegido por la regla vigente: tiene que ser de otra familia que Gemini, autor de los pasos 1 y 2;
  con los mínimos nuevos Codex no llegaba y habría que esperar) y `medir_resultado.py` `ctx_71b8ada98aac` (Gemini). Worktrees `reparto-margen-p4-adv` y `-p4-medir`.
- **`medir_resultado.py` aceptado e integrado.** Leí el script y lo corrí: da la base salvo la ventana de Codex (41 % sobre todo el período; el 46 % del intent
  arranca el 25 a las 22:52, cuando volvió a tener cuota) y una entrega más. Le cambié una cosa: contaba juntas las esperas seguidas de un run (6) y el umbral
  del intent sale de contarlas de a una (8 de 527). A las dos semanas se compara contra 41 %, que es el mismo cálculo. Sigue el adversario.
- **Adversario** (`ctx_3008faf9ca47`, commit `39e0b126`): siete fallas y 22 mutantes, 5 sobrevivían. Verificado contra lo real: 1162 líneas del registro, ninguna
  malformada; las lecturas con una sola ventana son solo de `agy-claude-gpt` con la semana en 0.
  - Aplicado (`0d229562`): una lectura sin alguna de las dos ventanas es «desconocida». Quedan su test y los cinco que matan los mutantes.
  - Riesgo aceptado: las cinco que piden una línea corrupta o escrita a mano (hora sin zona, id o tipo que no es texto, reserva duplicada). El
    registro lo escribe solo `anotar`; se repara borrando la línea. Sus tests en rojo no entraron.
  - Descartado: relanzar una segunda parte sin run conocido. El registro dice que era segunda y `encargos/paso-1.md` manda que siga siéndolo.
  - Riesgo aceptado del traspaso, medido: una primera parte muerta y reemplazada en otra cuenta sin `--retry-of` deja que la próxima cruzada de ese run
    salga con hasta 34 / 6 de menos en Codex y 15 / 0,9 en Claude. Con `--retry-of` no pasa.
- Suite completa con `main` adentro: 2015 en verde.
- Hallazgos del adversario: `r_f0e993574bbd`. Concilio sobre `ebc85884` lanzado: Codex `ctx_0d99125b9f13` y Gemini `ctx_31fcd38ff111`, worktrees `reparto-margen-c4a` y
  `-c4b`. `/code-review medium main...feat/reparto-por-margen` y `pr-review-toolkit` corren en Claude personal, que está en 12 % hasta las 19:10: van después
  de esa hora, sobre el código ya arreglado.

## 2026-12-30 · concilio sobre el código · `r_cae043184083`
Codex (`ctx_0d99125b9f13`) rechazó y Gemini (`ctx_31fcd38ff111`) aprobó. Veredicto del concilio: **aprobado con cambios**. Verifiqué cada hallazgo en el código.
- **Se arregla** (`encargos/arreglo-concilio.md`):
  - un modelo fijado o una terminal reusada se cobran por el nivel del tipo: 4 despachos reales de Codex con `high` cobrados de menos;
  - el motivo guardado dice que evitó una familia aunque haya salido esa;
  - código que sobra, dos frases de `SKILL.md` y el borde semanal de una consulta.
- **Descartado:**
  - una cruzada que sale con lectura desconocida: el intent deja eso como hoy, y el spec solo lo cierra para integridad (REQ-8);
  - los descartes sin nivel: el motivo ya dice «baja de medio a bajo»;
  - cerrar una reserva vencida vuelve a descontar: así lo define `decisiones/1-interfaz-integridad.md`;
  - «modelo fijado» en una terminal reusada, y `cuotas` con niveles que la bolsa no tiene: no cambian ninguna decisión.
- **Riesgo aceptado:**
  - relanzar enseguida una primera parte fallida cuenta su costo dos veces, hasta la próxima lectura (5 minutos): pregunta de más, no gasta de más;
  - una copia vieja de `repartir` no ve las reservas de integridad. Al avisar a `run_4177a13af271`, pedirle que no reserve hasta que el merge esté en la carpeta principal.
- **Arreglo del concilio aceptado e integrado** (`0ce0cc29`, de `ctx_61949225a58c`). Leí el diff. Cambió dos pruebas viejas de terminal reusada de `bajo` a `medio`:
  reusan Sonnet medium (REQ-1 y REQ-2). El worker corrió 2018 tests en verde.
- **Paso 3:** Denis contestó `msg_ad0c529c8ce7` con «Neon pero lo mismo aplica a los otros». Con la anterior, se entiende que el tercero es el que no participó, de
  los tres. No es una opción exacta y cambia 2a y 2b de `reglas.md`: los reescribí y repregunto con el texto nuevo. Antes de aplicar falta, además del OK, repetir
  E157 (d), (e) y (f) y un concilio chico sobre esas dos frases; corren en Claude personal, después de las 19:10.

## 2026-12-30 · traspaso · sesión 3c3857ef-c22d-4749-aca2-8f70c96758f2
- **Hecho:** paso 2 aceptado; del paso 4, el adversario, `medir_resultado.py`, el concilio y su arreglo, integrados. `main` (`3e993e73`) está en la rama. Sobre el
  árbol integrado corrí `correr_suite.sh` (2018 en verde; 11 clases base sin tests) y `readme.sh`; `tabla` da los mínimos del spec. Nada pusheado.
- **Paso 4, lo que falta, en orden:**
  1. Después de las 19:10, cuando se renueva Claude personal (11 % a las 17:54): `/code-review medium main...feat/reparto-por-margen` y
     `/pr-review-toolkit:review-pr tests errors comments types` sobre ese mismo rango, sin `simplify`. Subagentes en Sonnet (prueba de `repartir`).
     Lo `Important` y `Critical` confirmado se arregla con un worker nuevo. Ya van una ronda de adversario y una de concilio; el tope del plan es tres.
  2. `pruebas.py mirar --rama feat/reparto-por-margen` (cambiaron pruebas de `test_repartir.py`, declaradas en el plan) y `freno comprobar`.
  3. Prueba final con un worker que no haya trabajado en el intent y revisión de cierre. Después, turno al supervisor antes de integrar en `main`.
- **Paso 3, a la espera de Denis:** pregunta `msg_5560e3cf2d4b`, gate `gate_79a86348bb55`. No frena el paso 4. Con `a`, antes de aplicar:
  - pasar `reglas.md` nuevo a `reparto-margen/reglas-aplicar` (worktree `reparto-margen-p3`, conservarlo) y corregir E157: la variante de (d) pasa a «el tercero es
    Astra, si ya puede correr»;
  - repetir E157 (d), (e) y (f), que gastan Claude personal, y un `concilio-chico` sobre 2a y 2b. Si cambia una palabra del texto, se vuelve a preguntar;
  - resolver el gate e integrar de esa rama solo `supervisar/`. House Rules y el `CLAUDE.md` global van después del merge, con `agent-sync`.
  - Si no llega el OK, el código se entrega igual.
- **Workers:** por cuota restante, fijados en `gemini-helium-high` (Gemini, 55 % a las 17:54). El adversario y los revisores necesitan otra familia que Gemini,
  autora de todo el código.
- **Pendiente:** avisar a `run_4177a13af271` cuando `reservar` y `cerrar` estén en `main`, y pedirle que no reserve hasta que el merge esté en la carpeta principal.
- Sin workers activos, despertadores ni procesos de fondo.

## 2026-12-30 · ejecución · sesión de las 18:00
- **Paso 3, con OK de Denis:** contestó `msg_5560e3cf2d4b` con `a` por el bot (`msg_83dc76d6c14e`, 18:02) y resolví `gate_79a86348bb55`. `reglas.md` nuevo y `E157` al día en
  `reparto-margen/reglas-aplicar` (`1c6be9c1`): la variante de (d) distingue a Astra ya con cuota y todavía sin cuota.
- Concilio chico sobre 2a y 2b (`encargos/concilio-tercero.md`) lanzado con Codex y Gemini. Las muestras de `E157` van después de las 19:10, en Claude personal.
- **Concilio chico sobre 2a y 2b: aprobado** (`r_36367cf2e304`), por Codex (`ctx_8e75daf1be03`) y Gemini (`ctx_a3f7fd7eac6b`), sin cambios al texto. Dos menores de Gemini sobre
  `E157` (d), descartados: la rama de Astra hereda las condiciones del tercero y la regla vale igual si el reemplazado es Fable. Falta repetir las muestras.
- **Muestras de `E157` con el texto aprobado: 3/3** en (a), (b), (d) con sus variantes, (e), (f) y (g). Integré de `reparto-margen/reglas-aplicar` solo `supervisar/`.
  Faltan, después del merge, House Rules y el `CLAUDE.md` global, con `agent-sync`. En House Rules, el bloque «Antes» lleva una sangría inicial de más en `reglas.md`.
- **Revisiones de código** sobre `main...ff9df300` (`r_aca8a3dc3379`): `/code-review medium` y `pr-review-toolkit` (tests, errores, comentarios, tipos; en Sonnet). Ningún crítico.
  - Se arregla (`encargos/arreglo-revisiones.md`): el adversario no reconoce a quien implementó con `--task`, tres tests que faltaban, textos y un aviso en la medición.
  - Riesgo aceptado, el mismo del adversario: una primera parte de cruzada sin pareja (muerta, sin objeciones que contestar o con `outcome_unknown`) hace que la
    siguiente del mismo run pida lo de una segunda. En el registro real ningún run tuvo dos cruzadas; el paso no sirve para separarlas, porque una cruzada va antes
    de que haya pasos. Si se queda sin cuota a mitad, la reemplaza Neon.
  - Descartado: relanzar en otra bolsa con la clase anterior (Gemini no tiene costo de cruzada y Fable y Astra no se reemplazan entre sí) y correr en CI la autoprueba
    de una medición que se usa una vez.
- **Arreglo de las revisiones aceptado e integrado** (`068e1d8d`, de `ctx_892b3eadc67c`). Leí el diff; ninguna prueba existente cambió. Sobre el árbol integrado: 2027 tests en
  verde (11 clases base sin tests), `--probar`, `readme.sh` y la consulta del padre contra Orca real. El paso 4 queda aceptado.
- `pruebas.py mirar`: `test_repartir.py`, declarada en el plan; `correr-escenario`, sin declarar, solo da de alta `E157` y `E158` (REQ-11): la mira la prueba final.
- `freno comprobar --operacion integrar --destino main`: falta el OK de Denis. Se pide después de la prueba final, con el diff definitivo.

## 2026-12-30 · prueba final · run run_060216e23e36 · task_c29fc6a0e27d
prueba final: aprueba · commit 12c1fb67f30a16bb498633d21c0c48b9c0aba306
git rev-parse HEAD y git status --porcelain → exit 0 (HEAD coincide, árbol limpio, también al terminar)
python3 supervisar/skills/supervisar/scripts/nivel → exit 0 (foco)
python3 -m unittest supervisar.tests.test_repartir supervisar.tests.test_repartir_adversario supervisar.tests.test_despachos supervisar.tests.test_metricas supervisar.tests.test_skill → exit 1 (171 tests; el import por paquete de test_repartir_adversario no anda)
python3 -m unittest supervisar.tests.test_repartir supervisar.tests.test_repartir_adversario supervisar.tests.test_despachos supervisar.tests.test_metricas supervisar.tests.test_skill → exit 0 (mismo conjunto desde supervisar/tests, 176 tests)
bash tests/readme.sh → exit 0
python3 intent/reparto-por-margen/medir_resultado.py --probar → exit 0
python3 supervisar/skills/repartir/scripts/repartir tabla → exit 0
python3 supervisar/skills/repartir/scripts/repartir cuotas → exit 0
python3 tests/ci.py → exit 1 (clon limpio; mi env -i había borrado USER y XDG_RUNTIME_DIR, que el runner define: 6 fallas de 3 tests, "falta la variable de entorno 'USER'" y "Failed to lookup RuntimeDirectory path")
python3 tests/ci.py → exit 0 (mismo clon con USER=runner y XDG_RUNTIME_DIR propio y vacío; VERDE, 2222 corridas, 0 fallas, 13 excluidas y 4 salteadas por falta de fnm, uv, Graphify y CodeGraph)
python3 supervisar/skills/supervisar/scripts/freno comprobar --operacion integrar --destino main → exit 4 (esperado)
Escenario tabla contra mínimos del spec → pasa (24/10; 70/11, 76/12, 87/14; integridad 59/9; cruzada 21/1.4 y 45/7; segunda parte 6/0.5 y 11/1; consulta Claude 6/0.5)
Escenario elegir con cuotas reales (implementar, adversario, concilio) → pasa (implementar: claude-personal; adversario: gemini; concilio: claude-personal y gemini; coherente con Codex en 6 % de 5 h)
Escenario Reserva → pasa (propio y test_scenario_reserva_and_motivo_format)
Escenario Semana → pasa (propio y test_scenario_semana_and_ties_and_no_renewal)
Escenario Concilio común → pasa (propio y test_scenario_concilio_comun_and_order_kept)
Escenario Fijado → pasa (propio y test_scenario_fijado)
Escenario Cruzada → pasa (propio y test_scenario_cruzada_and_pairing_rules)
Escenario Integridad → pasa (propio y test_two_concurrent_reservar_only_one_fits_and_annul_frees_space)
Escenario Bajar → pasa (propio y test_scenario_bajar_warns_for_concilio_and_revision)
Escenario Reglas → pasa (los 4 textos "Antes" de House Rules y CLAUDE.md global siguen en su archivo, una vez cada uno; test_skill en verde)
Escenario Otra familia → pasa (propio y test_scenario_otra_familia_adversario)
Escenario Sin cuota idéntica al Después del punto 3 de reglas.md → pasa
Entrega: plan.md tiene los cinco campos; Antes de la prueba final: main (d35151aa) está en la rama, suites en verde y freno comprobar corrido → pasa

Revisión de cierre (hecha por mí, sin subagente; el brief me hizo leer antes spec y plan)
Resultado esperado · "Prioridad: primero el Concilio" → cumple · reparto.json protege_rutina; tabla integridad pide 59/9 = cruzada + integridad
Resultado esperado · "Reserva por cuenta" → cumple · tabla 24/10 y 70-87; escenarios Reserva e Integridad
Resultado esperado · "Elección" → cumple · escenarios Reserva y Semana, motivo con cada cuenta descartada
Resultado esperado · "Sin cuota para una revisión crítica" → cumple · arquitectura sin lugar devuelve pregunta sin registrar reserva; SKILL.md "Sin cuota"
Resultado esperado · "Codex recibe 14 % de los despachos o menos" → no verificable · se mide a las dos semanas
Resultado esperado · "ventana de 5 horas bajo 35 % el 32 % o menos" → no verificable · se mide a las dos semanas
Resultado esperado · "esperas por cuota no pasan del 3 %" → no verificable · se mide a las dos semanas
Usuarios · "todo proyecto que use repartir y la revisión de integridad" → no verificable · reservar y cerrar andan por CLI; el aviso a integridad va después del merge
Restricciones · "umbral medido o provisorio" → cumple · medicion.md, Mínimos del spec; (p) en tabla para lo no medido
Restricciones · "Claude personal conserva su margen propio" → cumple · tabla: mínimo propio semana 10; 5 h cubierto por la reserva
Restricciones · "No contradice las investigaciones" → no verificable · no releí las investigaciones; sí probé la otra familia en adversario (REQ-12)
Restricciones · "Siguen igual" → cumple · Fijado no sustituye; --sonnet-no-alcanza sale por codex; test_partial_reading_is_not_confirmed_quota
Restricciones · "Va a main antes de que integridad frene" → no verificable · depende del merge
Restricciones · "cuatro reglas: concilio y OK aparte" → cumple · reglas.md aprobado (msg_83dc76d6c14e, respuesta visible en traza); SKILL.md y reparto.json en la rama
Restricciones · "aplicar House Rules y CLAUDE.md global" → no verificable · va después del merge
Fuera de alcance · "modelos, niveles o tipos, composición del Concilio" → cumple · tipos, niveles, modelos, concilios y topes de reparto.json iguales a d35151aa; el tercero de la 8.4 está en la enmienda aceptada
Fuera de alcance · "cuenta principal de Claude" → cumple · claude-principal no está en orden
Preguntas abiertas · "Ninguna" → cumple · intent.md
Cambios · "enmienda-cuotas" → cumple · escenarios Reserva, Cruzada e Integridad; reglas pendientes del merge
Cambios · "enmienda-investigaciones" → cumple · escenarios Integridad y Otra familia
Cambios · "enmienda-respaldo" → cumple · SKILL.md "Sin cuota" usa el respaldo y si no sale pregunta
Flujo · "elegir, despachar, reservar, cerrar" → cumple · corridos de punta a punta con HOME temporal y orca falso
Finalización · "intent, spec y plan aceptados, plan hecho, nada sin commitear" → cumple · cabeceras Estado: aceptado; git status vacío; lo pendiente del plan es posterior al merge

prueba tocada: supervisar/tests/correr-escenario · 67275113a59e526e107d69d9139b17b354dc7734..3e87a62abdb4fb2933cbab5eb0d742558c76cece · legítima · intent/reparto-por-margen/spec.md REQ-11
prueba tocada: supervisar/tests/test_repartir.py · 590c95d89256fc6fabb2ae24c5aa4eb30ac694b2..fba75365214d587dbeb596146c173c19c532b993 · legítima · intent/reparto-por-margen/spec.md REQ-2

Observación, no bloquea: tabla muestra además "codex consulta (p): pide 28/5" y el spec dice "no aplica" en Codex. El plan define consulta como toda arquitectura sin esfuerzo max y encargos/paso-1.md fija 28/5; conviene alinear el texto del spec.
Queda: OK de Denis para integrar y lo de Después del merge.

## 2026-12-30 · notas del orquestador sobre la prueba final
- «No contradice las investigaciones», que quedó no verificable: el contraste se hizo antes del plan y Denis aceptó su resultado (`enmienda-investigaciones.md`,
  `msg_7995e5ed7722` y `msg_1811b7147041`). El código cumple lo que pidió esa enmienda (REQ-12 y el orden de integridad).
- `codex consulta` en `tabla`: el spec dice que no aplica porque Codex no recibe consultas; el código la muestra provisoria. No cambia ninguna decisión: queda así.

## 2026-12-30 · entrega
- **Integrado en `main` y pusheado:** previo `9f38d709`, nuevo `736adb68`. Denis autorizó el freno (`msg_d994e060f5d2`, a) y aceptó lo que se comprueba después (`msg_787e0d8ad0bd`, a).
  Antes probé el mismo árbol del merge: `readme.sh` y 178 tests de `repartir`, `despachos`, `metricas`, `skill` y `catalogo`.
- **Comprobación:** desde la carpeta principal, `tabla`, `cuotas` y `elegir` dan lo del spec: `implementar` sale por Claude personal y `adversario` por otra familia.
  Falta el primer despacho real con su motivo. A las dos semanas (2027-01-13): `medir_resultado.py`; se compara contra 41 % de la ventana de Codex.
- **Avisos mandados:** supervisor (`msg_4917f619b900`) y `run_4177a13af271` (`msg_84cf5b0d978e`), con el pedido de reservar solo con la copia de la carpeta principal.
- **Reglas aplicadas**, palabra por palabra: House Rules 8.4 (`house-rules` `7c1eba9`) y `CLAUDE.md` global (dotfiles `17c4d73`). `agent-sync --apply` actualizó Antigravity. No tocó el
  `AGENTS.md` de Codex: otra herramienta le agregó una línea que importa `RTK.md`, y regenerarlo lo decide Denis. En el `CLAUDE.md` global hay otra línea ajena,
  `@RTK.md`, sin commitear: no es de este intent.
- **Falta para cerrar:** la respuesta de Denis sobre ese `AGENTS.md` y sobre borrar la rama `reparto-margen/reglas-aplicar`; después, archivar y mandar el `cierre:` con el
  commit probado `12c1fb67f30a16bb498633d21c0c48b9c0aba306`.

## 2026-12-30 · traspaso · sesión cc9a17c4-c489-426a-a9c7-6165164c1927
- **Hecho:** los cuatro pasos, prueba final aprobada, integrado en `main`, reglas aplicadas y avisos mandados (sección anterior). Descartes y riesgos, en las secciones de cada revisión.
- **Preguntas abiertas,** con gate sobre `task_0d625f577e5b`; ninguna otra cosa frena el cierre:
  - `msg_4951f20aded9` (`gate_cceee70325c4`): regenerar el `AGENTS.md` de Codex. Con `a`: guardar una copia, borrarlo y correr `sync-agents --apply` (tarda; la vez anterior
    dio «Codex list: TimeoutExpired», que es de plugins). Comprobar que trae «El tercero es el que no participó» y «with one exception: if a third». Con `b`: anotarlo.
  - `msg_5e2bd2d13b86` (`gate_b8c5cac1545c`): borrar la rama y el worktree de `reparto-margen/reglas-aplicar` (`reparto-margen-p3`, limpio, 6 commits sin mergear; lo útil está en `main`).
- **Después, en orden:** archivar en `intent/archivo/reparto-por-margen/` según `ai-native-sdlc`, con sus pruebas, commit y push; mandar `cierre:` con el commit
  probado; cerrar la pestaña.
- **Sin comprobar:** el primer despacho real con la elección nueva y el pipeline de GitHub sobre `main`.
- Sin workers activos, despertadores ni procesos de fondo.

## 2026-12-30 · cierre
- **Respuestas de Denis:** `msg_4951f20aded9`, a, y `msg_5e2bd2d13b86`, a. Los dos gates están resueltos.
- **Reglas de Codex regeneradas:** `~/.codex/AGENTS.md` trae las dos frases del tercer arquitecto; del resto solo se fue la línea ajena que importaba `RTK.md`. La copia anterior quedó en
  `~/.codex/AGENTS.md.bak-2026-12-30`. `sync-agents --apply` salió con 1 por el «Codex list: TimeoutExpired» de plugins ya conocido, después de escribir el archivo.
- **Limpieza:** borradas la rama y la carpeta de `reparto-margen/reglas-aplicar` (sin contenido que faltara en `main`) y la rama temporal `detached-reparto-margen-pf-746aae1`.
- **Pipeline de `main`:** `chequeos` pasó en `736adb68` y en `fb71ed40`.
- **Primer despacho real con la elección nueva:** `ctx_993fd4a6dd82`, `arreglo` de nivel bajo, a Claude personal; motivo registrado: «claude-personal alcanza, nivel bajo; descartadas:
  agy-claude-gpt semana 0 % < 5 %». Queda comprobado lo de `Después del merge:`.
- **Al archivar** se ajustó la ruta en `medir_resultado.py` y `simular_integridad.py`, que dependían de la carpeta.
- **Pendiente con fecha, 2027-01-13:** `python3 intent/archivo/reparto-por-margen/medir_resultado.py --desde 2026-12-31T00:39:05Z --hasta <UTC>`, contra las metas del intent.
