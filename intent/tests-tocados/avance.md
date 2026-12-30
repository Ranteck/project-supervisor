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
