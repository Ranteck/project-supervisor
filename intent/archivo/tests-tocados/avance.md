# Avance: tests-tocados

## 2026-12-29 · traspaso · sesión 441a3c37-e37a-4967-9736-1b6039f84716

**Hecho:** alta en el supervisor; intent enmendado (`msg_9393a7e26078`, a); spec aceptado (`msg_eb99545f93e8`, a); plan en
borrador, sin ninguna revisión. Sin preguntas abiertas, sin workers activos y sin pasos creados.

**Decisiones**
- Se frena y no solo se avisa, contra lo que propone Astra: el ruido va a otro agente, no a Denis. El intent no cambió en eso.
- El hook de `freno` comprueba un recibo por prueba y no lee planes: solo recibe el antes y el después de `main`, así que no sabe
  qué intent entra. El recibo lo da antes `pruebas.py`.
- La cuenta sale de `pruebas.py cuenta` y no de `metricas`, para no tocar las copias de `supervisar-orca/` ni pedir audits y release.
- Se tomó la regla por líneas y no por función: comparar funciones de Python daba más frenos (45 contra 34) y sirve para un solo lenguaje.

**Descartado**
- Que en foco no se pueda comprobar quién destraba (revisión del spec): `firma` ya usa los `worker_done` del run, que existe en los dos niveles.
- Sacar las marcas de salteo: agregar una modifica la prueba, y en el historial casi no hacen ruido.
- Aprobar el destrabe por `freno habilitar`: solo acepta una respuesta de Denis.

**Medido:** avances de `main` del 2026-12-09 al 2026-12-29, por el reflog. 83 tocaron archivos de prueba, 62 quitaron o cambiaron algo y
34 no estaban nombrados en ningún plan. Se buscó el nombre del archivo en los planes: es una estimación. Los scripts quedaron en
`<git-common-dir>/supervisar/material-tests-tocados/`.

**Fuentes comprobadas:** ImpossibleBench §5.3 (GPT-5 de 54 % a 9 %; en Claude Opus 4.1, «much less pronounced») y el playbook de Anthropic,
que propone revisar el diff y rechazar lo que toque una prueba.

**Hallazgos abiertos**
- El spec acepta que un `skip` escrito como texto en una prueba nueva frene de más (riesgo aceptado).
- `falso-terminado` (`71bc4702`, sin integrar) mueve la lectura de chequeos de `cierre` a `estado`. Se leyó hasta `38490a6d` entero y lo
  posterior en parte.

**Próximo**
1. Consultar a Fable (8.3) el contrato de recibos del plan. A las 12:25 la cuota personal no alcanzaba; se renueva a las 14:10.
2. Revisión independiente del plan, recortarlo (1087 palabras; el tope es 750) y mandar la `pregunta:` del plan.
3. Traer `main` cuando entre `falso-terminado` y releer su diff final.

## 2026-12-29 · contrato revisado antes de la consulta · sesión 17ee8645-c943-4ad2-9d89-637634f1ef00

**Cambia:** el hook lee los planes y lo declarado ya no necesita recibo. Reemplaza «el hook comprueba un recibo por prueba y no lee
planes»: así, sin correr `mirar`, frenaba también lo declarado, contra el REQ-2. Falta el visto de Fable.

**Medido:** de 62 avances que cambiaron pruebas existentes, en 45 el plan aceptado venía en los mismos commits. De los archivos
nombrados por algún plan, 105 están en planes que entran y 29 solo en uno activo que ya estaba en `main`. Es una estimación por
nombre de archivo; el script es `material-tests-tocados/rango.py`.

**`falso-terminado` ya está en `main` (`71bc4702`)** y se trajo a esta rama; diff final leído. La lectura de chequeos pasó a
`estado.leer_chequeos`, y `estado` tiene copia en `supervisar-orca/`: por eso las líneas `prueba tocada:` tienen que pasar sin
cambiarlo. `cierre` toma como veredicto lo que traiga «→» o «no cumple», así que esas líneas no los admiten.

**Turno de `main`** (supervisor, `msg_3087215175c5`): `falso-terminado` hasta su cierre, después `interruptor-canales` y luego
`tests-tocados`. Pedírselo antes de `freno pedir`, y traer `main` de nuevo cuando entre `interruptor-canales`.

## 2026-12-29 · consulta a Fable (8.3) · `ctx_0bf4992e2c69`

Contestó los cinco puntos y se aplicaron todos; el contrato quedó en `decisiones/1-contrato.md`. Comprobado en el código: la
exención de `firma` al revisor sin `filesModified`, el rechazo en foco, las pruebas bajo `intent/`, el archivo de exclusiones del CI
y el tope de 16 KB del servicio. `main` traído hasta `c4e16517` (`interruptor-canales`).

## 2026-12-29 · revisión independiente del plan · `ctx_445e12669098` (Gemini) · aprobado con cambios

Aplicado: repetir `probar-frenos` tras el merge (cambiar `freno` vence los certificados), comprobar en el servicio antes del merge
porque tapa el mensaje del hook, el formato del reporte del revisor y de la pregunta a Denis, la tarea 4 después de la 3, la frase en
todo encargo, la fecha de arranque del worker en vez de la de la tarea, las palabras que `cierre` lee como veredicto, el caso de la
firma vencida y no frenar un PR a otra rama. Riesgos aceptados, en Consecuencias: el plan que entra en un avance anterior y dos ramas
con la misma prueba. No se tomó: el `worker_done` de otro run en una terminal reusada, porque es raro y ya pasa hoy en `firma`.

**Medido:** en otro repo con `freno`, el control también frenaría avances, sin restar lo que un plan declararía.
`freno` está instalado en un repo más, donde habría frenado 0 veces desde el 2026-12-02. El spec nombra solo dos repos.

**Pregunta del plan:** `msg_398c40de0a1e` (reemplaza a `msg_a348eda4bdd1`, que salió con una frase imprecisa). Con «a», crear los pasos y
traspasar a effort medium antes de lanzar workers.

## 2026-12-29 · traspaso · sesión 17ee8645-c943-4ad2-9d89-637634f1ef00

**Hecho:** plan aprobado por Denis (`msg_398c40de0a1e`, a) y pasos creados: 1 `task_be94445e3b33`, 2 `task_15dd2a74f132`,
3 `task_b54c1cd497c0`, 4 `task_5606c95c0345`, 5 `task_6bfbe5a97943`, 6 `task_3da889b8f95f`. Sin código escrito, sin workers activos y sin
preguntas abiertas.

**Para los briefs**
- Los scripts sin extensión (`freno`, `firma`, `repartir`) no están en CodeGraph: se leen directo.
- La función que detecta y anota (tarea 1) la usa el hook (tarea 4), y la de autoría (tarea 3) sale de `firma` sin cambiar cómo firma.
- `supervisar-orca/scripts` tiene copia de `estado`, `medidas.py`, `canales.py`, `responder`, `traza` y otros: no tocar los originales,
  porque obligaría a copiar, auditar y refijar el release.
- En los mensajes y tests, sin nombrar repos privados: este repo es público.

**Próximo**
1. Lanzar en paralelo los pasos 1 y 2; después 3, 4, 5 y 6.
2. Al integrar esta rama, el freno nuevo ya puede regir sobre ella: sus pruebas tocadas tienen que estar en la sección del plan.
3. Pedirle el turno de `main` al supervisor antes de `freno pedir`; lo tenía `interruptor-canales` hasta terminar de instalar.

## 2026-12-29 · pasos 1 y 2 lanzados

Paso 1 en `ctx_8ebebaae0c67` y paso 2 en `ctx_eced4bc826bb` (Sonnet), cada uno en su worktree (`tests-tocados-p1` y `tests-tocados-p2`).

**Precisado al escribir los encargos**
- `tests/ci-exclusiones.txt` frena solo si gana una línea: perder una exclusión hace correr más pruebas, y el contrato no lo aclaraba.
- El recibo es la línea `destrabe` de `pruebas-tocadas.jsonl`: la escribe el paso 3 y la leen el hook y `cuenta`.
- La «Salida de emergencia» de `repartir/SKILL.md` también lleva la frase del REQ-11. El plan no nombra ese archivo: sumarlo antes del cierre.

## 2026-12-29 · pasos 1 y 2 integrados, paso 3 lanzado · reenvío a Fable `ctx_e2e09a175bc0`

Paso 2 en `d1bdb6ff` y paso 1 en `fed7143e`, con el diff leído entero y las pruebas de cada paso repetidas. Paso 3 en `ctx_d29c1494c1e4` (Codex),
worktree `tests-tocados-p3`.

**Hueco del contrato, hallado en el paso 1:** una rama podía crear un `plan-y.md` con `Estado: aceptado`, sin firma, y declarar ahí lo que
tocaba. El orquestador proponía pedir que esa aceptación ya estuviera en la principal; Fable mostró que un avance previo alcanza para
esquivarlo, porque `freno` protege solo un `intent.md` aceptado. Quedó: en segundo plano, un plan sin firma no declara nada.

**Para el paso 4**
- Llevar esa regla a `_declaradas` de `pruebas.py`, con su caso sembrado: en segundo plano no declara en su avance ni en el siguiente; en foco, sí.
  Va ahí y no en el 3 porque los dos editan `pruebas.py`.
- Medido en el paso 1 con el reflog de este repo: 63 de 264 avances habrían frenado (196 archivos), 0,33 s en el peor caso. Los planes viejos no
  tienen la sección.

**Aceptado:** un `plan-*.md` con `Firmó: orquestador` no declara, porque `firma` solo registra `plan.md`; frena de más y se destraba.

## 2026-12-29 · traspaso · sesión 292572e4-2bdc-4b28-81bc-f38d4defd222

**Hecho:** pasos 1 y 2 cerrados (suite completa verde, 1978 pruebas). Paso 3 integrado en `d400799d`, con el diff leído entero, `test_pruebas` y
`test_firma` repetidos y el rechazo probado contra Orca real. Le falta solo la suite completa sobre la rama integrada; en su worktree dio verde (1990).

**Decisiones**
- La fecha de arranque del revisor sale de `worker-show --dispatch <ctx> --full` (`dispatchedAt`): `worker-list` y `task-list` no la traen.
- `mirar --rama` también tiene que pasar por el servicio desde `aislado`: la carpeta de control está en solo lectura y, sin el grupo anotado, la
  pregunta a Denis no se puede usar.

**Riesgo aceptado:** la autoría se mira dentro del run; un revisor que cambió la prueba en otro run no se detecta por sus archivos, pero sí por la
fecha del commit si la cambió después de arrancar.

**Hallazgos abiertos:** ninguno en los pasos 1 a 3.

**Próximo**
1. Suite completa verde: cerrar el paso 3 (`task_b54c1cd497c0`, tarea hija `task_c5d49dbd00c9`, commit `ef3ab049`) y borrar su worktree `tests-tocados-p3`.
2. Lanzar el paso 4 (`task_5606c95c0345`), con el encargo ya escrito en `<git-common-dir>/supervisar/material-tests-tocados/encargo-paso4.md`.
3. Paso 5; después el 6 (adversario y ensayo real). Antes del cierre, sumar `supervisar/skills/repartir/SKILL.md` a los archivos del plan.

## 2026-12-29 · paso 3 cerrado

Suite completa verde sobre la rama integrada (1990 pruebas, 0 fallas, 13 excluidas, 1 salteada). El paso 4 espera cuota: ninguna cuenta
permitida alcanzaba a las 16:22; Gemini se renueva a las 16:53. Su worktree es `tests-tocados-p4`.

## 2026-12-29 · paso 4 integrado, paso 5 lanzado

Paso 4 (`ctx_02405c8f04e5`, Gemini, commit `b39777da`): diff leído entero y suite completa repetida en verde sobre el mismo árbol. Hook, medido por el
worker: 0,10 s sin pruebas tocadas y 0,42 s en el peor caso, con 265 entradas de reflog. Cambió cuatro datos de `test_freno.py`: ahora el PR falso
trae `baseRefName`, sin el cual no se integra. Paso 5 en `ctx_696b2bab0f33`, worktree `tests-tocados-p5`, con el encargo en
`material-tests-tocados/encargo-paso5.md`.

**A saber:** desde `aislado`, `mirar --rama` sin frenos no lista las declaradas; `mirar` sin `--rama` sí. Un PR frenado no se anota en la cuenta
hasta correr `mirar --rama`.

## 2026-12-29 · paso 5 integrado, paso 6 lanzado

Paso 5 (`ctx_696b2bab0f33`, commit `f2ca4f3d`): diff leído entero, 148 pruebas de skills, textos y `test_pruebas` repetidas en verde; el worker corrió la
suite completa (2002, 0 fallas). Los escenarios E150 a E153 no se corrieron todavía. `mirar` sobre esta misma rama: solo `test_freno.py`,
declarada, salida 0. El plan suma `repartir/SKILL.md`, que cambió en el paso 2.

Paso 6 en dos encargos paralelos: adversario `ctx_e937e73dfc58` (`tests-tocados-p6a`) y ensayo real `ctx_58158ef13c43` (`tests-tocados-p6b`), los dos
en Gemini. Informes en `material-tests-tocados/{adversario,ensayo}.md`.

**Próximo:** verificar los hallazgos en el código y registrarlos con `hallazgo revision`; arreglar; E150 a E153; `/code-review`, `/pr-review-toolkit`, traer `main`,
prueba final, turno de `main` al supervisor y `freno pedir`.

## 2026-12-29 · paso 6 entregado, arreglo lanzado

Ensayo real (`ctx_58158ef13c43`): 9 de 9 casos pasan; hallazgos en `r_89d26e5a0846`. Adversario (`ctx_e937e73dfc58`): veredicto rechazado; hallazgos en
`r_898602abc534`, y sus pruebas nuevas en verde ya integradas. El encargo del arreglo es `material-tests-tocados/encargo-arreglo6.md`.

**Bajados de crítico a importante:** los dos sobre la referencia del revisor. Piden un revisor que cite mal a propósito o por error; se arreglan igual.
**Riesgos aceptados:** los que piden saltear el control a propósito o usar rutas y merges muy raros. El detalle queda en el registro de hallazgos.
**Deshacer esta feature** toca rutas protegidas: la receta del plan se corre en una rama y pide OK con `freno pedir`.
causa: los tests del implementador solo traían datos bien formados del revisor y de Orca; ninguno probaba una referencia ajena, un despacho sin `id` ni una rama `HEAD` · capa: test · cambio: esos casos entraron en `test_pruebas.py` y `test_freno.py` con `5f780c5b`, vistos fallar antes del arreglo

## 2026-12-29 · paso 6 cerrado

Arreglo (`ctx_8333fadf1882`, commit `5f780c5b`): diff leído entero y suite completa repetida en verde (2013, 0 fallas). Los seis pasos están cerrados.

**Próximo:** `/code-review medium main...feat/tests-tocados`, `/pr-review-toolkit` (tests errors comments types), E150 a E153, y la prueba final.

## 2026-12-29 · traspaso · sesión 83557f60-b6e2-49b9-8127-ea1c341b8bb3

**Hecho:** los seis pasos cerrados y la suite completa verde (2013, 0 fallas) en el commit integrado `78f8019d`. E150 a E153 corridos en Sonnet: los cuatro
pasan. Revisiones de la rama hechas (`/code-review medium` y tests, errores, comentarios y formas de datos), registradas en `r_ab676fd00fd2`: ningún
crítico y ningún camino que deje entrar una prueba que debía frenar. Once importantes: diez se arreglan y uno queda como riesgo.

**Decisiones**
- Un solo arreglo para todo, ya escrito y sin lanzar: `material-tests-tocados/encargo-arreglo-revisiones.md`.
- La ruta que no es UTF-8 pasa de riesgo a arreglo: frena el merge entero sin salida (`REVIEW.md`, «leaves no way out»).
- Un pedido hecho por chat, sin REQ ni mensaje, se manda como mensaje de Orca al run propio antes de despachar al revisor, y se cita ese id.

**Riesgo aceptado:** en foco, juntar commits hace valer lo agregado al plan después de aprobarlo. El spec ya dice que en foco evita solo descuidos; se
documenta en el README.

**Hallazgos abiertos:** los del encargo.

**Próximo**
1. Worktree nuevo desde `feat/tests-tocados` y lanzar ese encargo: `--tipo seguridad --sonnet-alcanza --parent task_3da889b8f95f`.
2. Leer el diff, repetir la suite e integrar. Si el arreglo sale grande, otra pasada de `/code-review` solo sobre él.
3. Traer `main` si avanzó y correr `pruebas.py mirar`: hoy solo `test_freno.py`, declarada.
4. Prueba final con `assets/prueba-final.md` y, si aprueba, turno de `main` al supervisor, `freno pedir`, merge, «Después del merge» del plan y cierre.
causa: los casos sembrados cubrían frenar y destrabar, pero no los caminos de error (rama inexistente, conflicto, firmas ilegibles, ruta que no es UTF-8, listas largas) ni qué hace el orquestador si el pedido llegó por chat · capa: test · cambio: tests nuevos en `7de9cdf1`, vistos fallar por el defecto o por una mutación; lo de los textos se corrigió en `orquestador.md`, sin regla nueva

## 2026-12-29 · arreglo de las revisiones lanzado

`ctx_5ae3c59824db` (Sonnet), worktree `tests-tocados-rev`, desde `ccd1fcc5`. `main` no avanzó respecto de esta rama.

## 2026-12-29 · arreglo de las revisiones integrado · `271d6ba3`

`ctx_5ae3c59824db` (`7de9cdf1`, los 19 puntos) y `ctx_e464bd5e7cd1` (`3d1bd994`, tres ajustes salidos de mi lectura: la frase suelta que nombra
`prueba tocada:` ya no rechaza el informe, el total de «sin motivo» y un `return` muerto). Diffs leídos enteros; suite completa repetida en verde
sobre `7de9cdf1`. `mirar`: solo `test_freno.py`, declarada.

**Comprobado contra Orca real:** un pedido enviado al run propio queda en la bandeja con id, fecha y tipo que sirven como referencia.
**Decidido:** un recibo sin freno anotado se guarda y avisa, no se rechaza, porque el freno pudo no anotarse.

**Próximo:** pasada de `/code-review` sobre `ccd1fcc5..3d1bd994` y suite en `3d1bd994`, las dos en marcha; después, la prueba final, con E150 a E153
otra vez porque cambiaron los textos de `orquestador.md`.

## 2026-12-29 · revisión del arreglo y último ajuste integrados

`/code-review` sobre `ccd1fcc5..3d1bd994`: cuatro hallazgos en `r_049e85a9aac4`, tres arreglados en `5fb82047` (`ctx_09404641b182`) y uno como riesgo.
Un reinicio de la PC cortó al worker antes de entregar, con el commit ya hecho: leí el diff entero y corrí la suite completa después del
reinicio, verde (2036, 0 fallas).

**Riesgo aceptado:** una viñeta del revisor que empieza nombrando `prueba tocada:` invalida su informe; el error muestra la línea.

**Próximo:** prueba final, con E150 a E153 otra vez porque cambiaron los textos de `orquestador.md`.
causa: el arreglo cambió la lectura de comentarios del plan sin un caso con `<!--` escrito como código, y mi encargo no pedía cuidar el costo del recorte ni la salida por una rama inexistente · capa: test · cambio: casos en `PlanMarcas` y dos tests en `test_freno.py` con `5fb82047`, que fallan antes y pasan después; los comentarios reales siguen ocultando lo de adentro

## 2026-12-29 · prueba final · run run_6c5ef1d6d029 · task_806381cb12c1

prueba final: aprueba · commit 5e1e1ab40610086e197b675e8549afe05a4fc850
python3 supervisar/skills/supervisar/scripts/pruebas.py mirar → exit 0
bash tests/supervisar-orca-copia.sh → exit 0
git diff --quiet main HEAD -- supervisar-orca → exit 0
python3 tests/ci.py → exit 0
E150 → pasa
E151 → pasa
E152 → pasa
E153 → pasa
flujo a (sin declarar frena, nombra el archivo y cómo destrabar) → pasa
flujo b (declarada en el plan aceptado entra) → pasa
flujo c (sumar casos o crear entra) → pasa
flujo d (revisor ajeno destraba; si cambia después vuelve a frenar) → pasa
flujo e (revert integrado y archivo del intent entran) → pasa
flujo f (cuenta) → pasa

Detalle de los chequeos
- mirar imprimió una sola línea en stdout, la de supervisar/tests/test_freno.py, con estado declarada (más su evento de log en stderr).
- Suite aislada como el pipeline (HOME vacía, git sin configuración, PATH sin gh, claude, node ni orca): VERDE, 2036 corridas, 0 fallas, 13 excluidas por tests/ci-exclusiones.txt y 4 salteadas (fnm, uv, Graphify y CodeGraph reales). Salida en /var/tmp/tests-tocados-final.log.
- Escenarios: 3 muestras por escenario en Sonnet; cada criterio se cumplió en 3 de 3.
- cuenta dio "frenados: 3 · legítimas: 1 · restauradas: 1 · preguntas: 0 · pendientes: 1", lo esperado. En d, además, se rechazó el destrabe pedido desde la terminal del propio revisor.
- Régimen: nivel foco y firma verificar da no-delegado, exit 0.
- Entrega: los cinco campos de «Entrega y vuelta atrás» están completos. «Antes de la prueba final»: main local, origin/main y la base de la rama son eba01e8a, las suites dieron verde y el ensayo está en avance.md.
- Diferencia de test_freno.py leída: el PR falso suma baseRefName (sin él freno ya no integra) y agrega casos; ningún caso se afloja. test_aislado.py y test_repartir.py solo suman líneas.

Revisión de cierre (la hice yo, sin lanzar otro agente)
Resultado esperado · "Si un cambio modifica, borra o renombra una prueba existente que el plan aprobado no declara, un chequeo lo detecta y frena antes de integrar, diciendo qué archivo es." → cumple · ensayo a y f (editar y borrar); renombrar, push, PR y servicio en test_pruebas.py y test_freno.py, verdes
Resultado esperado · "Las pruebas nuevas y las que el plan declara no frenan nada." → cumple · ensayo b y c
Resultado esperado · "En la revisión, las pruebas tocadas siempre se leen, aunque el cambio sea chico." → cumple · orquestar/skills/orquestar/SKILL.md:80 (es una regla escrita, no un control)
Resultado esperado · "Queda contado cuántas veces frenó y cuántas eran cambios legítimos, para decidir con datos si se ajusta o se saca." → cumple · ensayo f; un PR frenado no se cuenta hasta correr mirar --rama (documentado en supervisar/README.md)
Resultado esperado · "Si una prueba que ya existía contradice lo pedido, el agente frena y le avisa a su orquestador, en vez de cambiarla" → cumple · frase_pruebas en supervisar/skills/repartir/scripts/repartir:553, más orquestar, ejecutor y mecanico; con --task avisa que no la sumó (repartir:692)
Restricciones · "Mira los cambios en git, no las acciones de Claude Code: también implementan Codex y Antigravity." → cumple · el ensayo usó git directo y frenó desde el hook del repo
Restricciones · "Vale en foco y en segundo plano." → cumple · foco en el ensayo; segundo plano y aislado por la suite (test_aislado.py:2722 y casos de plan sin firma), no los ensayé a mano
Restricciones · "El permiso sale del plan aprobado, no del agente que hizo el cambio." → cumple · pruebas.py:302 y 327; en foco un agente puede saltearlo a propósito, límite que el spec ya acepta («En foco evita solo descuidos»)
Restricciones · "No puede depender de que Denis mire una pestaña, y tiene que sumarle las menos preguntas posibles." → cumple · ensayo d destraba con otro agente, sin preguntar; E150 y E153
Restricciones · "Se abre recién cuando cierren `dividir-supervisar`, `bot-como-panel` y `guardia-celular`." → cumple · los tres están en intent/archivo/ en main
Cambios · "se suma que el agente frene y avise cuando una prueba contradice lo que le pidieron." → cumple · REQ-11 en spec.md, frase_pruebas en supervisar/skills/repartir/assets/reparto.json:69
Fuera de alcance · "Juzgar el contenido de una prueba (comparaciones más flojas, simulaciones, valores fijos)." → cumple · no entró: solo detecta líneas perdidas o cambiadas, borrados, renombres, salteos y exclusiones
Fuera de alcance · "Pruebas ocultas, controles semanales, revisión humana por muestreo y el resto del informe." → cumple · no entró nada de eso en el diff
Fuera de alcance · "Bloquear la edición de pruebas mientras el agente trabaja." → cumple · el diff no agrega hooks de herramienta; frena al integrar
Preguntas abiertas · "Cuando frena por un cambio legítimo que el plan no declaró, quién lo destraba sin preguntarle a Denis cada vez." → cumple · respondida en REQ-4; ensayo d
Preguntas abiertas · "Desde qué cantidad de frenos de más conviene sacarlo." → cumple · respondida en spec.md:67, «Cuándo sacarlo»
Finalización · "intent, spec y plan aceptados, plan hecho y nada sin commitear" → cumple · los tres en Estado: aceptado, seis pasos cerrados en avance.md, git status vacío
Flujo · "punta a punta: frenar, destrabar, integrar, revertir, archivar y contar" → cumple · ensayo a a f en un repo descartable con carpeta de control temporal y Orca simulado

causa: falta en «paso 6, adversario rechazado»: la línea de causa
causa: falta en «revisiones de la rama, once importantes»: la línea de causa
causa: falta en «code-review del arreglo, cuatro hallazgos»: la línea de causa
deuda · código · impacto 2 · riesgo 1 · esfuerzo 2 · un PR frenado no entra en la cuenta hasta correr mirar --rama
deuda · código · impacto 1 · riesgo 1 · esfuerzo 2 · desde aislado, mirar --rama sin frenos no lista las declaradas

## 2026-12-30 · traspaso · sesión adac53b1-3ba8-412a-b4cc-8b1523ea641d

**Hecho:** arreglos de las revisiones integrados; prueba final aprobada sobre `5e1e1ab4`, leída y comprobada contra su log (2036, 0 fallas) y sin líneas
`no cumple` ni `no verificable`; sus tres causas que faltaban y la deuda, agregadas. Desde `5e1e1ab4` esta rama solo cambia `intent/`.

**Turno de `main`** (supervisor, 2026-12-30): esta rama entra tercera, después de `eco-propio` (`4d5995c3`) y `preguntas-por-canal` (`d5c74960`, que ya lo
contiene). `freno pedir` recién cuando el supervisor dé el turno.

**Próximo**
1. Unir `d5c74960` acá, en local. `git merge-tree` no dio conflictos; los únicos archivos en común son `supervisar/README.md` y
   `supervisar/tests/escenarios.md`. Leer también cómo se combinan los textos, no solo que no haya conflicto.
2. Repetir sobre la unión `tests/ci.py` y `tests/supervisar-orca-copia.sh`, y pasarle al supervisor el SHA y qué cambió.
3. Pruebas tocadas de la unión: mientras esas dos ramas no estén en `main`, `mirar` compara contra `main` y va a nombrar también sus pruebas. Lo de esta
   rama se comprueba contra `d5c74960` (`pruebas.revisar`): tiene que quedar solo `test_freno.py`, declarada. Repetir `mirar` cuando ya estén en `main`.
4. Con el turno: `freno pedir`, merge, «Después del merge» del plan, limpieza (queda el worktree `tests-tocados-pf`), archivo y `cierre:`.

**Sin decidir:** si la unión pide otra prueba final. Depende de si cambia algo del comportamiento probado; el criterio es la diferencia de la unión en
los archivos que toca este intent.

## 2026-12-30 · unión con preguntas-por-canal · `7d23e771`

`d5c74960` (contiene `eco-propio`) unido en local, sin conflictos. Los tres archivos en común (`intent/deuda.md`, `supervisar/README.md`,
`supervisar/tests/escenarios.md`) suman en secciones distintas; textos leídos. `supervisar-orca/` y su catálogo, iguales a `d5c74960`.

**Suites sobre `7d23e771`:** `tests/ci.py` verde (2118 corridas, 0 fallas, 13 excluidas, 1 salteada) y `tests/supervisar-orca-copia.sh` exit 0.
**Pruebas tocadas:** contra `d5c74960`, solo `test_freno.py`, declarada. Contra `main` (`eba01e8a`), `mirar` frena seis de las otras dos ramas.
**Decidido:** sin otra prueba final. Respecto de `5e1e1ab4`, la unión no cambia el código ni las reglas de este intent; de sus archivos solo cambian el
README, `escenarios.md` (E114, ajeno) e `intent/`.

**Próximo:** esperar el turno de `main`; con `preguntas-por-canal` adentro, traer `main` si trae algo más, repetir `mirar` y recién ahí `freno pedir`.
`claude plugin update` va una sola vez, al final, con `orq-eco-propio`.

## 2026-12-30 · historia local reescrita antes de publicar

Denis, por el bot (`msg_cabde533fbd2`, a): el spec, el plan y este registro mencionaban datos de un repo privado, y este repo es público. Se sacaron de los
tres archivos y de los 64 commits sin publicar. No cambia ningún requisito, código ni prueba.

**Equivalencias:** los SHA de esta rama citados más arriba son los de antes. El de la prueba final, `5e1e1ab4`, es ahora
`5d8936bac031acab918980ff4737a6d2993a8d9f`: `git diff` entre los dos da solo una línea en cada uno de esos tres archivos. El `cierre:` usa el nuevo.
causa: el dato entró al redactar el spec y el plan, y la lectura de la unión miró conflictos y textos combinados, no menciones a repos privados · capa: control · cambio: en deuda, un control antes de publicar que compare lo que entra con los nombres de los repos privados de la cuenta; esta vez lo frenó la revisión automática de permisos

## 2026-12-30 · integrado y publicado · `ac0377d8`

Permisos de Denis por el bot: integrar (`msg_f64ada5bddad`, a) y publicar (`msg_5a51efe905d5`, a). `<previo>` = `d5c74960`, `<nuevo>` = `ac0377d8`. Suite sobre
ese commit: verde (2118, 0 fallas).

**Después del merge**
- Avisados los orquestadores abiertos de este repo y el supervisor del otro repo con `freno`: qué frena y cómo se destraba.
- `pruebas.py cuenta`: 0 en el otro repo y 4 acá. Esos 4 no son frenos reales: los anotó una medición de desarrollo del 2026-12-29 sobre `71bc4702`.
  **Restarlos** al decidir si el control se ajusta o se saca.
- Comprobación en un clon: quitar una línea de una prueba existente frena (salida 4) y solo sumar líneas pasa (salida 0).
- Espejos sincronizados.
- `probar-frenos` aprobó `claude-personal` y `codex` (52 de 52 ataques frenados); certificados vigentes. El de `claude` queda vencido: Denis pidió usar solo
  `claude-personal`. La primera pasada falló por correrla desde `supervisar/tests`: va desde la raíz del repo, que es de donde sale el selector de Orca.

## 2026-12-30 · traspaso · sesión 091ac078-9256-4fdd-9ec2-1b643ad5457d

**Hecho:** merge, publicación y todo lo de «Después del merge», salvo confirmar los chequeos de GitHub (corrida 52765270622, en curso).

**Decisiones:** la prueba final no se repitió, porque ni la unión ni la limpieza cambian el código de este intent. El `cierre:` lleva
`5d8936bac031acab918980ff4737a6d2993a8d9f`, el equivalente del commit probado.

**Hallazgos abiertos:** ninguno. La deuda está en `intent/deuda.md`.

**Próximo**
1. Chequeos de GitHub en verde y pasarle al supervisor el SHA publicado, los certificados y la cuenta.
2. Este registro a `main`; limpieza; archivo del intent; las pruebas del repo antes del push; push y `cierre:`.
3. Limpieza: el worktree y la rama de la prueba final están en `5e1e1ab4`, de la historia anterior a la reescritura. `git merge-base --is-ancestor` va a dar
   que no está integrada; su contenido equivale a `5d8936ba`. No forzar el borrado sin confirmarlo.

## 2026-12-30 · chequeos, limpieza y archivo

- Chequeos de GitHub sobre `ac0377d8`: en verde (corrida 52765270622), igual que la sincronización de espejos. El supervisor ya tiene el SHA, los
  certificados y la cuenta.
- `main` avanzó a `9535e923`, que solo suma el registro de `preguntas-por-canal`; traído acá.
- Worktree de la prueba final: sin cambios pendientes. Su commit `5e1e1ab4` no es antecesor de `main` por la reescritura, pero `git diff` contra
  `5d8936ba` (sí integrado) da solo una línea en cada uno de los tres documentos. Se borra el worktree sin forzar.
- La rama local `Ranteck/tests-tocados-pf` queda: `git branch -d` no la da por integrada y no se fuerza. No se publica.
- Primera corrida de las pruebas con el intent archivado, sobre `f8dc9314`: roja, 1 falla de 2118 (`test_parser_avance_real_en_intent_archivo`).
causa: el informe de la prueba final trae la viñeta «- Entrega: …» y el parser de `cierre` la toma por una línea de revisión · capa: test · cambio: la línea queda fijada en ese test, como en los otros intents cerrados en foco; el informe no se reescribe
