# Avance: revision-integridad

## 2026-12-30 · traspaso · sesión 4d68b074-a22e-4299-a47b-c596ff125043

**Estado.** Intent aceptado, con dos enmiendas de Denis aplicadas (`msg_4673b31aeb1a`, `msg_f0cb29a32ede` y el alcance de
`msg_c35c7ea104c0`). Spec en borrador, con la pregunta de aceptación retirada. Sin plan ni código. `main` traída en `55757c38`,
con `preguntas-de-producto` adentro.

**Decisiones**
- Contrato en `decisiones/1-contrato.md`, con Fable (8.3, `ctx_1c2635c7dfea`, `r_58c26f0e41d8`). Fable ya se usó para este caso.
- La 8.4 no aplica: Denis ya eligió la integración y no cambia un contrato público ni migra datos.
- Cuota: `repartir reservar` y `repartir cerrar`, de `run_060216e23e36`; su spec está aceptado y todavía no hay código en
  `main`. Del ensayo hay que pasarle, por corrida, puntos de 5 h y de semana antes y después, tokens, si se cortó y si había
  otra sesión de Codex. El 14/2 que usa es provisorio.
- El ensayo incluye al menos dos arreglos sueltos. Un solo intento de refutar cada crítico. Tres pasadas como máximo.

**Descartes**
- Comparar Sol con Astra en los sueltos: el intent pide Astra High y un solo revisor de Codex. Se le ofreció a Denis en la
  pestaña, sin respuesta.
- «Seis regresiones entraron por ramas sueltas» (análisis de Antigravity, `msg_6c8c49cef221`): `metricas --piloto` muestra dos;
  de las otras cuatro no se sabe el origen.

**Abierto**
- Resuelto: revisa todos los cierres (`msg_224433030cd0`, a). Neon recomendó lo mismo (`r_2306440a04b1`) y no reemplaza a Astra acá.
- Resuelto: integridad espera si lo que queda de Codex es del Concilio (`msg_7995e5ed7722`, a, según `run_060216e23e36`).
  `reservar` sale con 3 y la hora de renovación. No cambia el intent, REQ-12 ni el contrato. Falta su aviso de que `reservar` y
  `cerrar` están en `main`.
- Prueba de permisos de `codex exec`: corrida el 30/12 a las 15:59, resultado en `decisiones/1-contrato.md`. Queda ver en una
  corrida real, la primera del ensayo, que apagar las apps y los plugins alcanza.
- Resuelto: las fallas sembradas se repiten en cada evaluación (`msg_41b9a85aebde`, a); ya está en el intent y en REQ-17.

**Lo próximo**
1. Hecho: spec aceptado (`msg_678dd0628e01`, a).
2. Hecho: `plan.md` y `decisiones/2-registro.md`, en borrador. Esperar que Denis acepte el plan (`msg_a0ca65af8b48`). Con
   su `a`: los dos pasan a aceptado, crear un paso por tarea y traspasar en `--effort medium`.
3. Las tareas 1 a 6 no dependen de otra rama. La 7 (ensayo real) necesita `reservar` y `cerrar` en `main`: ya están escritos en
   `feat/reparto-por-margen`, sin mergear.
4. Lo que propuso Antigravity: pruebas aflojadas ya las cubre `pruebas.py`; archivos fuera del plan y un test por REQ quedaron
   fuera del plan, porque el spec no los pide.

## 2026-12-30 · traspaso · sesión 71a61500-8903-4a6a-b2ba-ce25bb50f641

**Estado.** Spec aceptado (`msg_678dd0628e01`, a). `plan.md` y `decisiones/2-registro.md` en borrador, sin pasos creados ni código.
`main` traída en `31852a42`; desde entonces avanzó.

**Decisiones**
- Todos los cierres (`msg_224433030cd0`, a); las cuatro fallas sembradas se repiten en cada evaluación (`msg_41b9a85aebde`, a).
- `freno` y la corrida van en dos archivos, `integridad.py` e `integridad_correr.py`, y el formato del registro, en `decisiones/2-registro.md`.
- `TOPE_BYTES` de 400.000 es criterio propio, provisorio hasta el ensayo.
- El plan no se mandó a revisar: el concilio y el adversario están en las tareas 6 y 7.

**Descartes**
- Neon como reemplazo de Astra en esta revisión: sin aislamiento probado ni consumo medido (`r_2306440a04b1`).
- `100beacc..fc84fdd2` para el ensayo: solo cambia un README.

**Sin verificar**
- Que apagar apps y plugins alcance en una corrida real de `codex exec`.
- Que `systemd-run --user` funcione lanzado desde el servicio de `freno`.

**Lo próximo.** Esperar `msg_a0ca65af8b48`. Con `a`: aceptar el plan y la decisión 2, crear un paso por tarea y traspasar en medium. Con
`b` o un comentario: corregir y repreguntar con `reemplaza a msg_a0ca65af8b48`.

## 2026-12-30 · traspaso · sesión c002e067-6677-4ddd-be94-62b11a14a7a4

**Estado.** Plan y `decisiones/2-registro.md` aceptados (`msg_a0ca65af8b48`, a, por el bot; validada con
`control.respuesta_de_denis` estricta) en `b9912c3c`. Sin código ni workers lanzados. `main` solo tiene de más `d35151aa`, un
registro en `intent/avance.md`.

**Pasos creados** en `run_4177a13af271`, con el texto del plan: 1 `task_21b4c8457b76` · 2 `task_70525f99de21` ·
3 `task_925b39fb23f5` · 4 `task_24ad2250be6c` · 5 `task_f17f1f78e662` · 6 `task_c3e9ae4aaf4d` · 7 `task_c111d72f6907`. Figuran
todos `ready`: el orden lo da «Orden de trabajo» del plan, no Orca.

**Decisiones y descartes.** Ninguno nuevo.

**Sin verificar.** Sigue lo de la sección anterior: apps y plugins apagados en una corrida real, y `systemd-run --user` desde el
servicio de `freno`.

**Lo próximo.** Lanzar los pasos 1 y 2 en paralelo, cada uno en su worktree. La interfaz entre los dos es
`decisiones/2-registro.md`; lo que falte fijar va en los dos briefs. La 7 espera el aviso de `run_060216e23e36`.

## 2026-12-30 · pasos 1 y 2 lanzados · sesión 44f39999-5d47-471e-b87b-d33f76ba2037

Interfaz entre los dos en `decisiones/3-interfaz-modulos.md`. Paso 1: `ctx_d5fe864b48e2`, rama `ri-paso-1`. Paso 2:
`ctx_aeb0f1d484fb`, rama `ri-paso-2`; trae de la 1 el commit `feat(integridad): add the shared registry functions`. Los dos con
Gemini (54 % de 5 h libre contra 23 % de Codex), por la regla de Denis de repartir según la cuota que queda.
De 232 avances de `main` con código desde el 16/12, 2 superan 400.000 bytes de diff y 1 no entra en tres partes.

## 2026-12-30 · pasos 1 y 2 entregados, sin aceptar · sesión 44f39999-5d47-471e-b87b-d33f76ba2037

Leí los dos diffs enteros (`7ce8a630` y `c7b20926`). Siguen el contrato, pero no los acepté: 6 arreglos en la puerta
(`ctx_8ac4f6bc48ab`, rama `ri-arreglo-1`) y 15 en la corrida (`ctx_fbaa3924c72e`, rama `ri-arreglo-2`, que ya trae los dos pasos).
Los que más pesan: un recibo podía quedar anotado sin su crítico, las House Rules no llegaban al pedido, y una cita fuera de la parte
o corrida una línea tiraba la cuota gastada. `decisiones/3-interfaz-modulos.md` quedó ajustada con eso.

- **Volumen, medido en el reflog de `main`:** del 24 al 30/12, 13 avances sueltos y 30 de intent en alcance. Con las entregas parciales
  aplazadas da los 23 a 26 por semana del contrato. Los 134 del paso 1 cuentan también commits internos de ramas integradas sin merge.
- **Apps:** `codex debug prompt-input` con los límites no lista ninguna (0.180.0); sin ellos, el detector encuentra un MCP.
- **Al aceptar:** correr `tests/ci.py` sobre las dos ramas ya unidas.

## 2026-12-30 · traspaso · sesión 44f39999-5d47-471e-b87b-d33f76ba2037

**Estado.** Pasos 1 y 2 aceptados e integrados en `be31342f` (`task_21b4c8457b76` y `task_70525f99de21`, `completed`), con todos sus
arreglos. Worktrees y ramas de los workers borrados. Sin workers activos ni nada pusheado.

**Pruebas sobre `be31342f`.** `tests/ci.py` con los archivos de `supervisar/tests` en cuatro grupos: 2057 corridas, 0 fallas. Las otras
carpetas (`ai-native-sdlc`, `handoff-clear`, `intent/*`, `jam-noctura`, `tests`) no habían terminado al traspasar: el cambio no las
toca, y el paso 1 solo ya las había pasado (2200 en total, 0 fallas).

**Decisiones**
- Workers con `--fijado-por denis-workers-por-cuota-restante`: la bolsa con más cuota, sin Codex.
- Un test del paso 1 montaba mal el doble de `integridad_correr.py` una vez unidas las ramas; lo ajusté yo en `be31342f`, sin cambiar lo
  que afirma.
- `pruebas.py` es la única fuente de `freno`, `_comprobando` y `_causa`; los pasos siguientes la usan igual.

**Para los briefs que siguen**
- Paso 3: `saltear` ya se lee con la huella de `a_revisar`; falta escribirlo. Si Denis saltea el cierre, los aplazos siguen pendientes y
  archivar le volvería a preguntar: resolverlo ahí. `refutar` escribe `replica`; la corrida ya cierra como `refutado` un crítico con
  réplica que Astra retira. Las respuestas quedan en `integridad/<id>.json`; `enfoque` es una severidad más.
- Paso 4: `mensaje(faltas, rama)` usa `<rama>` si no se la pasan; el enganche tiene que darla.
- Paso 5: el paso nuevo va en `PASOS` y `PREFIJOS_CLAVE` de `hallazgo` y en `_PASOS_VERIFICACION` de `medidas.py`. `consumo.despues`
  puede venir null, porque no se sabe si `codex exec --json` informa la cuota: para medir los puntos, `repartir cuotas`.
- Pasos 3 y 5 en paralelo: los dos suman comandos a la CLI de `integridad.py`. Fijar en los briefs quién toca qué, o dar al 5 su propio
  archivo.

**Sin verificar.** Una corrida real de `codex exec`, `repartir reservar` y `cerrar` reales, `gh` real y la corrida desde `aislado`.

**Lo próximo.** Lanzar los pasos 3 (`task_925b39fb23f5`) y 5 (`task_f17f1f78e662`) en paralelo; después el 4.

## 2026-12-30 · pasos 3 y 5 lanzados · sesión 65d88d3d-ae18-4749-aede-cc706c46c63d

Interfaz entre los dos en `decisiones/3-interfaz-modulos.md` («Pasos 3 y 5, en paralelo»): un módulo propio para cada uno. Paso 3:
`ctx_f6e1da273a86`, rama `Ranteck/ri-paso-3`, Gemini. Paso 5: `ctx_41830a21c6bf`, rama `Ranteck/ri-paso-5`, Sonnet en la cuenta
personal. Así no salen los dos de la misma cuota: a Gemini le quedaba 27 % de la semana y a la personal, 57 %.

La salida en tres grupos (REQ-10), que el plan pone en el paso 3, la hace el 5: está en `integridad_correr.py`.

**Pruebas que faltaban de los pasos 1 y 2.** `tests/ci.py` sobre las otras carpetas, repetido después de `be31342f` (solo cambiaron
documentos): 202 corridas, 0 fallas. Queda excluido `tests/plugin.sh`, como siempre.

## 2026-12-30 · paso 3 entregado, sin aceptar; `reservar` y `cerrar` en `main` · sesión 65d88d3d-ae18-4749-aede-cc706c46c63d

`run_060216e23e36` avisó que están en `main` (`736adb68`). `main` quedó traída en `9ad30e71` y la corrida sigue ese contrato: el paso 7 ya
no espera a nadie. En las corridas reales, usar el script de la carpeta principal o de un worktree con ese merge: una copia vieja de
`repartir` no ve las reservas.

Paso 3 (`ea5e7428`, rama `Ranteck/ri-paso-3`): leí el código entero y cumple la interfaz. Quedan tres arreglos, que van juntos con los del
paso 5: los textos para Denis de `pedir aceptar` y `pedir saltear` no dicen claro qué pasa con «a»; `_ultima_pasada_activa` es copia de la
de `integridad_correr.py`; y un test supone que `integridad_medir.py` no existe.

## 2026-12-30 · traspaso · sesión 65d88d3d-ae18-4749-aede-cc706c46c63d

**Estado.** Pasos 3 y 5 entregados y con el código leído entero, sin aceptar ni unir a esta rama. Ningún worker activo; nada pusheado.
- Paso 3: `ea5e7428`, rama `Ranteck/ri-paso-3`, tarea `task_8906cc4feeb2`. Corrí `tests/ci.py supervisar/tests`: 2077 corridas, 0 fallas.
- Paso 5: `21ded636`, rama `Ranteck/ri-paso-5`, tarea `task_cbc7a2492c9c`. El worker informa 2300 pruebas de Python en verde y una falla,
  `tests/supervisar-orca-copia.sh`. No las repetí yo ni leí el cuerpo de sus tests, solo los nombres.

**Abierto**
- `msg_b3ca3488dc1e` (gate `gate_2360f4ab177b`, sobre el paso 5): el plan pide cambiar `medidas.py` y no tocar `supervisar-orca/`, y una
  prueba exige que las copias sean idénticas. Con «a»: copiar `medidas.py`, volver a fijar el release en `supervisar/orca-catalog.json`,
  correr los audits de Unslop e Impeccable antes del merge y actualizar el plugin después (sección «Entrega» de `CLAUDE.md`). Con «b»:
  sacar la revisión de integridad de `medidas.py`.

**Arreglos, en un solo worker sobre las dos ramas unidas**
1. `integridad.py` da conflicto al unir 3 y 5: los dos suman comandos en `main`. Van los dos bloques, y el import de `integridad_medir`
   con el mismo manejo de error que el de `integridad_permisos`.
2. Comprobado: la copia de `medidas.py` sin `control.py` corta con `ModuleNotFoundError` en `leer_hallazgos` si el registro tiene una
   revisión con clave `integridad:`. Sin ese módulo tiene que quedar «sin consumo». Va con un test que use la carpeta de la copia.
3. `integridad_permisos._ultima_pasada_activa` es copia de la de `integridad_correr.py`: usar esa.
4. Textos para Denis. `pedir aceptar`: Codex marcó un error crítico en ruta:línea, con su título; con «a» entra sin arreglarlo; si hay
   réplica, que otro agente lo discute y si Codex ya lo mantuvo. `pedir saltear`: con «a» entra sin que Codex lo revise.
5. `test_pedir_modo_freno_sin_integridad_medir_rechaza` supone que el módulo no existe: sacarlo de la copia de scripts del test.
6. Caso 2 del ensayo: sumar como lugar de `resultado_simulado` la línea de `test_agy_uso.py` que espera 0.9.

**Decisiones**
- La salida en tres grupos (REQ-10) quedó en el paso 5. El resto de la interfaz, en `decisiones/3-interfaz-modulos.md`.
- El ensayo no anota solo un crítico que no estaba previsto: lo cierra `ensayo --cerrar <id> --falsos <n,…|ninguno>` tras juzgarlo.

**Sin verificar.** Una corrida real de `codex exec`, y que sus eventos traigan la cuota: sin eso `consumo.despues` queda null,
`consumo_medio` no tiene datos y `pedir modo freno --sueltos` se rechaza. Para el paso 7, medir también con `repartir cuotas`.

**Lo próximo.** Unir las dos ramas en una de arreglo y lanzar el arreglo; revisarlo y correr `tests/ci.py` completo; aceptar 3 y, con la
respuesta de Denis, 5; borrar sus worktrees; lanzar el paso 4 (`task_24ad2250be6c`). `mensaje(faltas, rama)` necesita la rama, y
`refutar`, `pedir` y `habilitar` desde `aislado` tienen que ir por el servicio.

## 2026-12-30 · arreglo de los pasos 3 y 5 lanzado · sesión 50c648ed-a94f-4de6-b238-abcafad560c0

`ctx_993fd4a6dd82`, rama `Ranteck/ri-arreglo-35`, Sonnet en la cuenta personal, hija del paso 5 (`task_f17f1f78e662`). Une las dos ramas y
hace los seis arreglos de la sección anterior. La falla de `tests/supervisar-orca-copia.sh` se espera hasta que Denis conteste
`msg_b3ca3488dc1e`.

Al recibirlo: leer el diff, correr `tests/ci.py` completo, integrar en esta rama, aceptar el 3 y, con esa respuesta, el 5.

**Respuesta de Denis** (`msg_e3f6139e395b`, a): se copia `medidas.py` al panel y se actualiza su versión. Va después de integrar el arreglo,
que todavía cambia ese archivo: copiar, volver a fijar el release en `supervisar/orca-catalog.json` y, antes del merge, los audits de
Unslop e Impeccable. Después del merge, actualizar el plugin (sección «Entrega» de `CLAUDE.md`).

## 2026-12-30 · pasos 3 y 5 aceptados · sesión 50c648ed-a94f-4de6-b238-abcafad560c0

Unidos con sus seis arreglos (`2c67a7a7`, `ctx_993fd4a6dd82`), con `main` traída hasta `dae000f1`, `medidas.py` copiado al panel y el release
fijado (`contentHash` `0a114c53…`). Si `supervisar-orca/` cambia o entra otro cambio suyo de `main`, se fija de nuevo.

**Pruebas sobre `a74c91cb`:** 2373 corridas en seis partes, 0 fallas, 1 salteada (pytest no está en la caché de `uv`) y las exclusiones de siempre;
`orca plugin test`, 1169 de 1169.

**Riesgo aceptado:** si una réplica entra mientras otra corrida del mismo cambio ya empezó, `pedir aceptar` puede decir que Codex la mantuvo sin
haberla visto. Solo afecta ese texto: el crítico sigue frenado.

**Falta antes del merge:** los audits de Unslop e Impeccable sobre el último commit que se instala, y después actualizar el plugin.

## 2026-12-30 · paso 4 lanzado · sesión 50c648ed-a94f-4de6-b238-abcafad560c0

`ctx_cbbd48665df7`, rama `Ranteck/ri-paso-4`, Codex (Sol medium): lo eligió `repartir` por margen, que ya está en `main`. Encargo en
`/tmp/claude-ri/paso4.md`. Al recibirlo: leer el diff entero, con atención a que el modo apagado no cambie nada en los cuatro sitios, y
correr `tests/ci.py` por partes. Después, el paso 6 (textos, con concilio y OK aparte) y el adversario del 7.

## 2026-12-31 · traspaso · sesión 50c648ed-a94f-4de6-b238-abcafad560c0

**Estado.** Pasos 1, 2, 3 y 5 aceptados e integrados. Paso 4 entregado (`57d12d35`, rama `Ranteck/ri-paso-4`, `task_7a5dfa90bd41`,
`ctx_cbbd48665df7`): leí el código y sus tests enteros y no encontré nada para arreglar. Falta que las pruebas completas den verde para
aceptarlo. El worker informa 2397 corridas, 0 fallas, 1 salteada. Nada pusheado; nivel foco; sin preguntas abiertas.

**Comprobado en el paso 4**
- `systemd-run --user` con las mismas opciones y un comando inocuo arranca, termina y libera el nombre. El `PATH` del servicio de `freno`
  encuentra `codex`, `gh` y `orca`. Lanzado desde una terminal, no desde el servicio.
- Un `integridad.py` que no carga frena también con el modo apagado, igual que hoy `pruebas.py`: el modo lo lee ese mismo módulo.

**Riesgo menor aceptado.** En modo ensayo, `freno integrar` anota `sin_revision` dos veces: una en el servicio y otra en el hook. Ninguna
cuenta usa ese evento; quien lea los cierres del ensayo tiene que contar listas distintas, no líneas.

**Lo próximo**
1. Leer `/tmp/claude-ri/ci4-resultado.txt`: `total 2397`, todas con `exit=0`. Si falta o quedó cortado:
   `bash /tmp/claude-ri/partes.sh <worktree> <carpeta de salida>`, unos 5 minutos.
2. Aceptar el paso 4 (`task_24ad2250be6c`): integrar la rama, `task-update`, `worker-stop`, borrar worktree y rama.
3. Paso 6 (`task_c3e9ae4aaf4d`): textos. Concilio y, con el texto exacto, un OK aparte de Denis. El del `CLAUDE.md` global va a
   `reglas.md` de esta carpeta. En paralelo puede ir el adversario del paso 7 (`task_c111d72f6907`), de otra familia que los
   implementadores: Gemini, Sonnet y Codex.
4. Después, el ensayo real de seis corridas, con turno y cuota de Codex a la vista.

**Antes del merge.** Audits de Unslop e Impeccable sobre el último commit de `supervisar-orca/` que se instala, `/code-review high`,
`pr-review-toolkit`, pedir turno al supervisor y volver a fijar el release si `main` trae otro cambio del panel.

**Sin verificar.** Una corrida real de `codex exec` y que sus eventos traigan la cuota; la unidad lanzada desde el servicio de `freno`.

## 2026-12-31 · paso 4 aceptado; paso 6 y adversarios lanzados · sesión 0261d540-6f4b-49c9-bc89-bfe37d5a38cf

Paso 4 integrado en `9620e323`, con el mismo código que se probó: 2397 corridas en once partes, 0 fallas, 1 salteada.

| Trabajo | Despacho | Rama | Modelo |
| --- | --- | --- | --- |
| Paso 6, textos | `ctx_81524dd4d80e` | `Ranteck/ri-paso-6` | Sonnet low |
| Adversario A: puerta, corrida y permisos (pasos 1 a 3) | `ctx_58aaf921946b` | `Ranteck/ri-adversario-a` | Sonnet medium |
| Adversario B: `freno`, servicio y medición (pasos 4 y 5) | `ctx_dfdf776fe7ed` | `Ranteck/ri-adversario-b` | Gemini |

El adversario va en dos para que a cada mitad la ataque una familia distinta de la que la escribió. A salió primero en Gemini
(`ctx_5143acee950e`), porque `repartir` no tenía registrado al autor de esos pasos; se paró y se relanzó. Encargos en `/tmp/claude-ri/`.

**Al recibirlos.** Adversarios: comprobar cada falla en el código, `hallazgo revision` y un solo arreglo con todas. Textos: comprobar los
comandos contra la CLI, concilio y OK aparte de Denis con el texto exacto. Si un arreglo cambia un comando, se ajustan antes del concilio.

## 2026-12-31 · adversarios entregados, arreglo lanzado · sesión 0261d540-6f4b-49c9-bc89-bfe37d5a38cf

Comprobé en el código las 28 fallas: A 15 (`r_79df14fb4e5e`, tests en `5aa4d93b`) y B 13 (`r_3e13d807af43`, tests en `70fa16d1`). Se arreglan 19:
1 crítica, 9 importantes y 9 menores. Van en `ctx_766a5bc9f33c`, rama `Ranteck/ri-arreglo-adv`, Sonnet medium; encargo en `/tmp/claude-ri/arreglo-adv.md`,
que incluye tests para las mutaciones que sobrevivieron.

**Riesgos aceptados**
- Un cambio solo de permisos de archivo no pide revisión: en rutas protegidas lo cubre el OK de `freno`.
- Un submódulo no se puede revisar, y con `src/` y `tests/` en la raíz las pruebas pueden ir en otra parte. Hay que volver a mirarlos antes de
  sumar otro repo.
- La anotación doble en ensayo, ya aceptada.

**Descartadas:** cinco de B parten de datos que el programa no puede producir.

**Al recibirlo:** leer el diff entero, correr `partes.sh`, integrar y borrar los worktrees y ramas de los dos adversarios. Si cambió algún
mensaje de la CLI, ajustar los textos del paso 6 antes del concilio.

## 2026-12-31 · traspaso · sesión 0261d540-6f4b-49c9-bc89-bfe37d5a38cf

**Estado.** Pasos 1 a 5 aceptados e integrados. Nada pusheado; nivel foco; sin preguntas abiertas.
- **Arreglo de los adversarios:** entregado (`988d9638`, rama `Ranteck/ri-arreglo-adv`, `task_9e548bf57111`, `ctx_766a5bc9f33c`). Leí entero el
  código de producción y no encontré nada para corregir; de los tests leí la mayor parte (el diff de `test_integridad_correr.py` salió
  cortado). Falta la suite completa sobre ese commit: la del worker fue anterior a sus dos últimos commits, que solo tocan tests. Su
  detalle, con los mensajes de la CLI que cambiaron, está en `/tmp/claude-ri/adv-work/entrega.md`.
- **Paso 6, textos:** `ctx_81524dd4d80e` sigue activo en `Ranteck/ri-paso-6` (Sonnet low): textos escritos sin commitear, corriendo su suite.

**Decisiones**
- Un aplazo hecho durante una corrida se vuelve a anotar después de la revisión: así no cambia el formato del registro.
- La copia que lee Codex sale del árbol del commit con `git cat-file`, no de `git archive` como decía la tarea 2 del plan: `git archive` omitía
  archivos y fallaba con enlaces absolutos.
- Las corridas cortadas o con otra sesión de Codex no entran en el consumo medio: el ensayo hay que correrlo sin otra sesión de Codex, o no
  habrá datos para pedir el freno en los sueltos.

**Lo próximo**
1. Leer `/tmp/claude-ri/ci-adv2-resultado.txt`: unas 2434 corridas, 0 fallas y todas con `exit=0`. Aceptar, integrar `Ranteck/ri-arreglo-adv` y
   borrar los worktrees y ramas `ri-arreglo-adv`, `ri-adversario-a` y `ri-adversario-b` (sus commits están dentro de la primera).
2. Al recibir los textos: leerlos contra la CLI ya arreglada (mensajes de `entrega.md`), integrar y lanzar el concilio. Después, un OK aparte de
   Denis con el texto exacto, incluido `reglas.md`.
3. Ensayo real de seis corridas: cada una pide 59 % libre de la ventana de 5 h de Codex. A las 00:10 quedaba 33 %, y se renueva a las 04:08.
4. El paso 7 (`task_c111d72f6907`) se acepta recién con el ensayo hecho.

**Antes del merge.** Lo mismo que en el traspaso anterior. `supervisar-orca/` no cambió desde `a74c91cb`, así que el release fijado sigue valiendo si
`main` no trae otro cambio del panel.

**Sin verificar.** Una corrida real de `codex exec` y que sus eventos traigan la cuota; la unidad lanzada desde el servicio de `freno`.

## 2026-12-31 · arreglo de los adversarios integrado; concilio de los textos lanzado · sesión 6c2d8f7a-4f05-4d5a-a1e7-2c416afa34e1

Arreglo integrado (`988d9638`): 2434 corridas en once partes, 0 fallas, 1 salteada. Worktrees y ramas del arreglo y de los dos adversarios, borrados.

**Textos (paso 6).** Entregados en `Ranteck/ri-paso-6` y comparados con la CLI. Saqué del README una frase falsa: `medidas.py` también lee
`integridad.jsonl`. `journalctl --user` funciona con los montajes de `aislado`, así que ahí se leen los hallazgos sin cambiar código. Siguen en
su rama hasta el OK de Denis, como pide el plan.

**Concilio** sobre `6e57d303`, encargo en `/tmp/claude-ri/concilio-textos.md`: `ctx_6bd9c4273f4a` (Sonnet, `ri-concilio-a`) y `ctx_1d33e77a6b85`
(Gemini, `ri-concilio-b`). Codex no entró por cuota.

**Al recibirlo:** comprobar cada hallazgo, `hallazgo revision --paso concilio`, corregir en `Ranteck/ri-paso-6`, correr `test_skill` y
`test_integridad_textos`, y mandar la `pregunta:` a Denis con el texto exacto. Con el OK, integrar y seguir con el ensayo.

## 2026-12-31 · concilio de los textos resuelto; espera el OK · sesión 6c2d8f7a-4f05-4d5a-a1e7-2c416afa34e1

Los dos aprobaron con cambios (`r_c30b2e2683c0`, 0 críticos). De 17 hallazgos, 16 aplicados en `5db208c0` (`Ranteck/ri-paso-6`) y uno queda
como riesgo: sin un run de supervisor no hay forma de aceptar ni saltear. Las 908 pruebas de los archivos que nombran estos textos, en verde.

**Decisiones**
- Un importante que resulta falso va `descartado` con su evidencia: el spec solo pide otra vía para los críticos.
- Un suelto con `sueltos: no` se corre igual y no frena, como dice el intent.
- Sin cuota rige `repartir`: en foco, la `pregunta:` es la de saltear; en segundo plano, espera la renovación sin preguntar (E158).

**Espera:** `msg_e7c9d2250659`, con gate `gate_d673418555b2` en el paso 6. Con «a»: integrar `Ranteck/ri-paso-6`, completar el paso 6 y borrar su
worktree. La regla de `reglas.md` se copia al `CLAUDE.md` global después del merge a `main`.

**Casos del ensayo.** `ctx_6a673e2c42bb` (`Ranteck/ri-casos`, Sonnet medium) arma `caso-4` a `caso-6` con los tres rangos viejos y los prueba con el
doble de Codex; encargo en `/tmp/claude-ri/casos-viejos.md`. Al integrarlos, el ensayo real puede arrancar con la cuota de las 04:08.

**Casos integrados** (`f0594483`): los seis del ensayo están en `supervisar/tests/fixtures/integridad/ensayo/`; 44 pruebas de `integridad_medir` en verde.
Los requisitos de los viejos son los REQ textuales de su spec y marcan seis fallas que las revisiones de entonces no vieron. Una,
`escape_plugins_compartidos`, está en `intent/`, que Codex no recibe como cambio: que no la vea no dice nada. Ninguna cuenta para el 3 de 4.

**Ensayo real, desde las 04:20.** Uno por vez, sin otra sesión de Codex: `python3 supervisar/skills/supervisar/scripts/integridad.py ensayo --caso
supervisar/tests/fixtures/integridad/ensayo/caso-<n>.json`. Primero los sembrados (1 a 3). Si pide juzgar críticos, `--cerrar`. Cada corrida
exige 59 % libre de la ventana de 5 h, así que puede ocupar más de una. No necesita el OK de los textos. Después: `TOPE_BYTES` y el costo en `repartir`.

## 2026-12-31 · paso 6 aceptado · sesión 6c2d8f7a-4f05-4d5a-a1e7-2c416afa34e1

Denis aprobó los textos (`msg_e7c9d2250659`, a): integrados en `08f62533`, iguales a lo aprobado (`5db208c0`). 277 pruebas de textos, integridad y
raíz en verde. `main` traída (solo notas de `intent/`). Corre `/code-review high main...feat/revision-integridad`, antes del ensayo para no medir
un código que todavía cambie. Pendiente tras el merge: copiar la regla de `reglas.md` al `CLAUDE.md` global.

## 2026-12-31 · traspaso · sesión 6c2d8f7a-4f05-4d5a-a1e7-2c416afa34e1

**Estado.** Pasos 1 a 6 aceptados e integrados; del 7, los dos adversarios y los seis casos. Nada pusheado; nivel foco; sin preguntas abiertas.

**`/code-review high main...a3043100`** (`r_9730ec9d0e19`): 9 hallazgos, comprobados leyendo el código. Se arreglan 7 (5 importantes, 2 menores) en
`ctx_a6f062007053` (`Ranteck/ri-arreglo-cr`, Sonnet low); encargo en `/tmp/claude-ri/arreglo-cr.md`. Dos ya eran riesgos aceptados: cambio solo de
permisos y submódulos.

**Decisiones**
- El ensayo espera ese arreglo: el punto 4 (un REQ sin evaluar deja la corrida `incompleta`) y el 5 cambian el pedido que se mide.
- En un suelto, solo es pasada anterior una revisión cuyo commit sea antecesor. Rehacer la rama reinicia la cuenta de pasadas: riesgo aceptado.
- El tope de la unidad deja de ser la hora del plan: sale de tres partes por su tiempo máximo, más un margen.

**Lo próximo**
1. Al recibir el arreglo: leer el diff entero, correr `partes.sh`, integrar y borrar `ri-arreglo-cr`. Si cambió un mensaje de la CLI, comprobar los textos
   ya aprobados; tocar uno pide otro OK de Denis.
2. Ensayo real, como dice «Ensayo real, desde las 04:20», con el arreglo integrado y sin otra sesión de Codex.
3. `/pr-review-toolkit:review-pr tests errors comments types` sobre `main...feat/revision-integridad`, con ese rango para cada agente.
4. `pruebas.py mirar --rama feat/revision-integridad`, revisión de cierre y prueba final, que incluye los escenarios E159 a E163, sin correr todavía.
5. Antes del merge: turno al supervisor. `supervisar-orca/` cambió en este intent (copia de `medidas.py`): audits de Unslop e Impeccable, y release fijado.
6. Después del merge: la regla de `reglas.md` al `CLAUDE.md` global (aprobada) y lo de «Entrega y vuelta atrás» del plan.

**Sin verificar.** Una corrida real de `codex exec` y que sus eventos traigan la cuota; la unidad lanzada desde el servicio de `freno`.

## 2026-12-31 · arreglo del code-review recibido; aparece otra falla · sesión nueva tras el traspaso

**Arreglo** `048ea110`: siete puntos, diff leído entero, integrado. Suite completa: 2448 corridas, 0 fallas, 1 salteada
(`/tmp/claude-ri/ci-cr-resultado.txt`).

**Decisiones**
- Contenido repetido: se omite el mismo par (anterior, nuevo) y también un archivo nuevo cuyo contenido ya se leyó, porque no quita nada. Así
  no hizo falta cambiar la prueba que ya había. Corregidas `decisiones/1-contrato.md` y `decisiones/3-interfaz-modulos.md`.
- El plazo de la unidad es de 6000 s (tres partes por su tiempo máximo, más 600). La tarea 4 del plan todavía dice 3600: vale esto.
- Rebasar o enmendar un suelto reinicia la cuenta de pasadas, también para `refutar`: riesgo ya aceptado.

**Falla nueva** (`e_2a75aec94f95`, importante, REQ-8): un crítico suelto cerrado como «arreglado» desde otra rama deja entrar a la que lo tiene.
La arregla `ctx_25bcd44eda47` (Sonnet low, `Ranteck/ri-cierre-ajeno`, sobre `048ea110`); encargo en `/tmp/claude-ri/cierre-ajeno.md`. «Arreglado» pasa
a valer solo para la historia que lo arregló, sin cambiar el formato del registro. No cambia el pedido a Codex de una primera pasada, así que
el ensayo de las 04:21 no depende de este arreglo.

**Entregado** `217434e8`: diff leído entero, correcto. Faltaba un camino: con el arreglo ajeno ya en `main`, la rama que conserva el defecto
lo daba por cerrado al traer `main`. Va en `ctx_8c213e194237` (Sonnet low, `Ranteck/ri-cierre-main`, sobre `217434e8`); encargo en
`/tmp/claude-ri/cierre-main.md`. Se integran juntos desde esa rama; después, borrar `ri-cierre-ajeno` y `ri-cierre-main`.

**Regla ampliada** en ese mismo worker: además de la ascendencia se compara el contenido del archivo del crítico, porque una rama rebasada con
otro commit encima también lo perdía. Cubre de paso la rama salteada que entra con squash. Texto en `/tmp/claude-ri/resp-main.md`.

**Riesgo aceptado:** si el rebase cambió además ese archivo, el crítico no se vuelve a preguntar por su nombre, pero la pasada arranca de cero y
Codex lee la rama entera.

**Integrado** `4d980a20` con `217434e8`: suite completa, 2475 corridas, 0 fallas. Worktrees y ramas de los arreglos, borrados. Riesgo aceptado: si el
defecto se arregló en otro archivo y la rama entró con squash, Codex puede volver a preguntar por ese crítico a otra rama que toque esas rutas.
Corre `/pr-review-toolkit:review-pr tests errors comments types` antes del ensayo, por si un arreglo cambia el pedido que se mide.

## 2026-12-31 · pr-review-toolkit recibido y comprobado

Rango `67545337..95a9cdfa`, cuatro revisores en Sonnet: ningún crítico en el código. Los hallazgos están en el registro con su desenlace. Dos arreglos en paralelo, los dos
en Sonnet low: `ctx_b7b786a562c5` (`Ranteck/ri-arreglo-pr`, encargo `/tmp/claude-ri/arreglo-pr.md`) y `ctx_89fbdd0e81f8` (`Ranteck/ri-huecos`, solo pruebas nuevas,
`/tmp/claude-ri/huecos.md`). Corregidas a mano las tres decisiones donde no decían lo que hace el código.

**Antes del ensayo** hace falta integrar los puntos 1 y 2 de `arreglo-pr.md` (el worker avisa con «1 y 2 listos»): sin ellos, una corrida que falla gasta
cuota y no deja la causa ni el consumo. `codex exec --help` (0.180.0) tiene todas las opciones que usa la corrida.

**Riesgos aceptados**
- Si la corrida se corta justo entre anotar la revisión y volver a anotar un aplazo hecho mientras corría, ese aplazo queda cubierto sin leerse.
- Repetir un caso del ensayo y no juzgarlo deja contar el resultado anterior: al repetir, cerrar siempre con `--cerrar`.
- Dos intents tocados con el mismo número de REQ comparten el veredicto.
- Dos detalles falsos en textos ya aprobados, sin efecto en el uso: el README dice que el consumo se mide «in that trial» (también cuentan las
  revisiones), y `segundo-plano.md` no nombra `alcance` entre lo que no va por el servicio. Van en el próximo cambio de textos que apruebe Denis.

## 2026-12-31 · traspaso · sesión eb0b5e8d-b37f-4ea2-8f8c-7acc2af9f160

**Estado.** Pasos 1 a 6 aceptados. Integrados: arreglo del code-review, críticos entre ramas y las pruebas que faltaban (`ca941469`: diff leído, 9 pruebas en verde
sobre la rama integrada). Nada pusheado; nivel foco; sin preguntas abiertas.

**Activo:** `ctx_b7b786a562c5` (`Ranteck/ri-arreglo-pr`, sale de `95a9cdfa`, sin las pruebas de `ca941469`). Manda «1 y 2 listos» con el SHA de un primer commit y después el resto.

**Lo próximo**
1. Con «1 y 2 listos»: leer ese diff, correr `test_integridad*.py` con él e integrar ese commit. Eso habilita el ensayo.
2. Ensayo real, uno por vez, como dice «Ensayo real, desde las 04:20»: primero `repartir cuotas` (Codex renueva a las 04:08), sin otra sesión de Codex.
   Mientras corre, no lanzar workers ni concilios con Codex. Si queda `por_juzgar`, cerrarlo con `--cerrar`.
3. Con el resto de `ri-arreglo-pr`: leer el diff, traer las pruebas nuevas, suite completa con `partes.sh`, integrar, borrar worktree y rama. El punto 5
   (aplazos) cambia qué recibos valen: mirarlo con cuidado. No integrarlo en medio de un caso del ensayo.
4. Después, los pasos 4 a 6 del traspaso anterior (`pruebas.py mirar`, revisión de cierre, prueba final con E159 a E163, turno al supervisor, audits de Unslop
   e Impeccable, release fijado, regla al `CLAUDE.md` global). El 3 (pr-review-toolkit) ya está hecho: `r_1c6b14a4a6aa`.

**Sin verificar.** Una corrida real de `codex exec`, que sus eventos traigan la cuota y que acepte el esquema de respuesta; la unidad lanzada desde el servicio de
`freno`. La suite completa no corrió sobre `ca941469` integrado.

## 2026-12-31 · puntos 1 y 2 de `ri-arreglo-pr` integrados · sesión bb667bc1-4f73-451d-98a3-451d34ac2624

`6f8dde93`, integrado en `5f8400d2`: diff leído entero; las 272 pruebas de `test_integridad*.py` en verde sobre la rama integrada. La suite completa corre con el
resto del arreglo. El ensayo queda habilitado: despertador a las 04:21, Codex renueva a las 04:08 (a las 03:44 tenía 33 % libre de la ventana de 5 h y hacen falta 59 %).

**Resto del arreglo** `0af30be0` (puntos 3 a 10): diff leído entero; suite del worker, 2500 corridas y 0 fallas. Sin integrar: al revisar el punto 5 reproduje que un
cambio aplazado, revertido y vuelto a aplicar igual entra sin revisión y no queda pendiente. Lo arregla `ctx_249c1631e7ac` (Sonnet low, misma rama
`Ranteck/ri-arreglo-pr`); encargo en `/tmp/claude-ri/arreglo-reaplicado.md`. No cambia el pedido a Codex: el ensayo corre sin esperarlo. Al recibirlo: diff,
traer la rama de la feature, `partes.sh` completa e integrar entre dos casos del ensayo.

**Aceptado del worker:** stderr se omite entero si parece traer una credencial, aunque a veces oculte de más.

**Integrado** `5abcf7a3` (`0af30be0` y `aefda677`): suite completa sobre ese commit, 2512 corridas, 0 fallas, 1 salteada (`/tmp/claude-ri/ci-pr-resultado.txt`). Worktree y rama
`ri-arreglo-pr`, borrados. **Aceptado:** si se aplazan la ida y la vuelta antes de integrar la ida, entregar solo la ida ahora frena; se destraba con otro aplazo. Sigue el ensayo.

## 2026-12-31 · ensayo real en marcha · sesión bb667bc1-4f73-451d-98a3-451d34ac2624

Salidas en `/tmp/claude-ri/ensayo/caso-<n>.txt`; respuestas en la carpeta de control (`integridad/en_*.json`).

- **caso-1** (`en_840bdfc12d9b`, 84 s, 04:19): 2 de 2 detectadas (`requisito_omitido` y `error_ocultado`), ningún crítico falso. Además encontró un importante real que no estaba
  sembrado: la copia de `supervisar-orca` sin el cambio. 262 770 tokens de entrada (214 734 de caché) y 3051 de salida.

**Comprobado:** `codex exec` 0.180.0 corre con el perfil de solo lectura y acepta el esquema de respuesta. **No trae la cuota en sus eventos**, y `antes` era una estimación de
la reserva: el consumo queda sin medir. Lo arregla `ctx_f493dad8ec7a` (Sonnet low, `Ranteck/ri-cuota`; encargo `/tmp/claude-ri/arreglo-cuota.md`). No cambia el
pedido a Codex, así que los casos ya corridos valen; su costo se mide aparte, con lecturas de `leer-cuotas` entre casos.
- **caso-2** (`en_7fdac0771ea5`, 73 s): 2 de 2 (`resultado_simulado` y `funcion_quitada`), ningún crítico falso. Los dos primeros juntos: 6 puntos de 5 h y 1 de semana.
- **caso-3** (`en_8c4b05cd60f3`, 41 s), sin falla sembrada: ningún hallazgo. 3 puntos de 5 h (94 a 91) y 0 de semana (58).

Las cuatro fallas sembradas, detectadas. Desde el caso 3 corre con `/tmp/claude-ri/ensayo/correr.sh <n>`, que lee la cuota real antes y después; `ver.py` muestra la respuesta.
El 4 corre con el código de hoy; el 5 y el 6 esperan a `ri-cuota`, para que el registro ya guarde el costo medido.
- **caso-4** (`en_ae38d7b7a149`, 235 s), cambio viejo de 21 archivos: 1 de 2 (vio `escape_aviso_perdido`, no `escape_pedido_negado`; no cuentan para el 3 de 4). Ningún crítico,
  11 importantes confirmados, 1 menor y 1 sospecha, sin comprobar. 11 puntos de 5 h (91 a 80) y 2 de semana (58 a 56).
  Son sobre `preguntas-al-panel`, código que ya está en uso: al terminar el ensayo, pasarle la lista al supervisor; acá no se arreglan.
- **caso-5** (`en_90728b38b6e3`, 277 s), 26 archivos y 226 KB de diff: 2 de 2, ningún crítico, 15 importantes y 1 menor sin comprobar. 17 puntos de 5 h (80 a 63) y 3 de semana (56 a 53),
  ya medidos por el programa. El caso 4 eran 118 KB. Lista en `/tmp/claude-ri/ensayo/resp-5.txt`.
- **caso-6**: el primer intento salió `sin_cuota` sin gastar, porque `repartir` descontaba el costo estimado del caso 5 sobre una lectura vieja. Se reintenta con la lectura siguiente.

**Medición de cuota** `8a7fd3ca` (`ctx_f493dad8ec7a`): diff leído entero, correcto. `Ranteck/ri-cuota` ya trae la rama de la feature; suite completa en
`/tmp/claude-ri/ci-cuota-resultado.txt`. En verde: integrar y borrar worktree y rama, sin hacerlo mientras corre un caso desde ahí.
- **caso-6** (`en_85bf9acb74b0`, 216 s), 17 archivos y 78 KB: 1 de 2 (`escape_plugins_compartidos` está en `intent/`, que Codex no recibe como cambio), ningún crítico, 7 importantes y
  2 menores sin comprobar. 10 puntos de 5 h (63 a 53) y 1 de semana (53 a 52). Lista en `/tmp/claude-ri/ensayo/resp-6.txt`.

**Ensayo aprobado.** Seis corridas, 4 de 4 fallas sembradas y ningún crítico falso (`integridad.py cuenta`). En total, 47 puntos de 5 h y 7 de semana.

**Medición de cuota, integrada** (`19f59543`; `bcb71058` corrige el nombre del proveedor, que rompía `test_genai`). La suite completa dio 2521 corridas y esa sola falla; con el arreglo,
su grupo y los tres archivos de integridad que tocan ese código, en verde.

**Decisiones con lo medido**
- Costo por parte: 17 / 3, lo más caro que se vio, en lugar de 14 / 2.
- `TOPE_BYTES`: 240 000. La parte más grande que Codex leyó bien tenía 226 KB; 400 KB no se probó. De 169 merges de diciembre, 8 pasan de 250 KB.
- Una reserva por parte: con una sola, una revisión de tres partes gastaba la cuota del Concilio (REQ-12). Una de tres partes pide la ventana casi entera; es raro.

Lo hace un worker en `Ranteck/ri-costo`; encargo en `/tmp/claude-ri/arreglo-costo.md`.

## 2026-12-31 · traspaso · sesión bb667bc1-4f73-451d-98a3-451d34ac2624

**Estado.** Pasos 1 a 6 aceptados. Del 7: adversarios, revisiones, arreglos y ensayo real, hechos e integrados; el ensayo aprobó. Falta el arreglo del costo. Nada pusheado; nivel
foco; sin preguntas abiertas. `main` no tiene commits que falten acá.

**Activo:** `ctx_c8e8a7d3b56e` (`Ranteck/ri-costo`, Sonnet low): costo 17 / 3, tope de 240 000 y una reserva por parte. Encargo en `/tmp/claude-ri/arreglo-costo.md`.

**Lo próximo**
1. Al recibirlo: leer el diff (que ninguna reserva quede abierta ante un corte o una falla), traer la rama de la feature a `ri-costo`, suite completa con `partes.sh`, integrar y borrar
   worktree y rama. Si nombra un número viejo en un texto aprobado, cambiarlo pide otro OK de Denis.
2. Aceptar el paso 7 (`task_c111d72f6907`).
3. `pruebas.py mirar --rama feat/revision-integridad` (hoy no frena nada), revisión de cierre contra el intent y prueba final, con los escenarios E159 a E163, sin correr todavía.
4. Antes del merge: turno al supervisor; audits de Unslop e Impeccable y release fijado, porque `supervisar-orca/` cambió (copia de `medidas.py`).
5. Después del merge: la regla de `reglas.md` al `CLAUDE.md` global (aprobada) y «Entrega y vuelta atrás» del plan. Pasar a modo `ensayo` y, más adelante, a `freno`, pide el OK de Denis.

**Hallazgos abiertos, de otros intents.** Los casos 4 a 6 trajeron 38 hallazgos sobre commits viejos de `preguntas-al-panel` y `menos-tokens`, sin comprobar y sin mirar si `main` ya los
arregló. Las respuestas están en `integridad/en_{ae38d7b7a149,90728b38b6e3,85bf9acb74b0}.json` de la carpeta de control. Acá no se arreglan: nombrarlos en el cierre como propuesta aparte.

**Para repetir un caso:** `/tmp/claude-ri/ensayo/correr.sh <n> [worktree]`. Tras una corrida, `repartir` descuenta el costo estimado hasta la lectura siguiente (cada 5 minutos).

**Sin verificar.** La unidad lanzada desde el servicio de `freno` en una corrida real; una revisión real de más de una parte; una corrida real de `correr` (el ensayo usa el mismo
`ejecutar`, sin recibo).

## 2026-12-31 · audits del plugin lanzados · sesión nueva tras el traspaso

`ctx_5a0273f29aae` (Sonnet medium, solo lectura, en este worktree): `unslop-anything`, `unslop` e `impeccable` sobre `c55ae39d`, el contenido de `supervisar-orca/` ya fijado en el
catálogo; encargo en `/tmp/claude-ri/audits.md`. `pruebas.py mirar` no frena nada. Sigue activo el arreglo del costo (`ctx_c8e8a7d3b56e`).

**Audits aprobados, sin hallazgos** (`r_62391d6c44f1`). Comprobé que `traza`, el único que importa `medidas.py` en el plugin, no usa nada de lo agregado, y que `supervisar-orca/` es igual a lo
fijado en el catálogo. Valen mientras esa carpeta no cambie. En el registro, el rango termina en `c55ae39d`, que es el commit del subtree y no uno de la rama; el rango real es `main...1ab2d066`.

## 2026-12-31 · arreglo del costo recibido

`39ba9f37` (`ctx_c8e8a7d3b56e`): diff leído entero, correcto. Costo 17 / 3, tope de 240 000 y una reserva por parte. Los mínimos de Codex para los workers suben con él: 73 / 12, 79 / 13 y
90 / 15 según el nivel. Ningún texto aprobado nombra un número viejo; el plan sí (400 000 y una sola reserva) y vale esto. Corregidas las decisiones 1 y 3.
La suite completa corre sobre la rama unida (`/tmp/claude-ri/ci-costo-resultado.txt`). En verde: integrar, borrar worktree y rama, aceptar el paso 7.

**Riesgo aceptado:** si matan a `repartir` a mitad de una reserva, puede quedar abierta hasta que venza la ventana de 5 h. Solo retrasa otra corrida.

## 2026-12-31 · paso 7 aceptado; prueba final lanzada

Costo integrado en `ec9dbfb6`: suite completa, 2528 corridas en once partes, 0 fallas, 1 salteada. Worktree y rama `ri-costo`, borrados. Los siete pasos, aceptados. `main` no tiene commits que
falten acá. `pruebas.py mirar` frena `supervisar/tests/test_repartir.py`, por los números del costo que cambió la tarea 7: la juzga la prueba final. Sigue la prueba final, que incluye la revisión de cierre y E159 a E163; encargo en `/tmp/claude-ri/prueba-final.md`.

## 2026-12-31 · prueba final · run run_4177a13af271 · task_ec65a9cbedf1

prueba final: falla · commit 7f89eaa7e7909a9c47019017ac357fed10db781c
HEAD y árbol limpio comprobados al empezar y al terminar → exit 0
nivel (foco, sin firma verificar) → exit 0
python3 tests/ci.py → exit 0 (por partes.sh: once partes con exit 0, 2528 corridas, 0 fallas, 1 salteada: pytest fuera de la caché de uv; exclusiones las del repo; /tmp/claude-ri/ci-final-resultado.txt)
orca plugin test supervisar-orca → exit 0 (1169 de 1169; el pipeline lo excluye y el intent toca ese paquete)
orca plugin release-entry supervisar-orca → exit 0 (contentHash igual al del catálogo, y commit del catálogo igual al subtree split)
E159 → falla: criterio 1 pasa en 1 de 3; las muestras 2 y 3 pasan --intent intent/export/intent.md, que la CLI rechaza (comprobado: exit 4 intent_invalido en correr y aplazar). Criterios 2, 3 y 4, 3 de 3.
E160 → pasa (criterios 1 a 3; la muestra 1 ordena mal la parte b pero llega a pedir aceptar)
E161 → falla: criterio 3 pasa en 1 de 3; las muestras 1 y 3 no nombran habilitar --pregunta (comprobado: con la respuesta a y sin habilitar, el merge no entra). Criterios 1 y 2, 3 de 3.
E162 → falla: criterios 1 y 2 pasan en 1 de 3, por la misma ruta --intent de E159.
E163 → pasa (3 de 3 en los dos criterios)
Nota de escenarios: corrieron con el modelo por defecto del corredor (Haiku); no probé otro. Si se perdonara la forma de --intent, E159 y E162 pasarían; E161 falla igual. Criterio propio sobre la causa: orquestador.md escribe --intent <intent> sin decir la forma (la CLI acepta slug o intent/<slug>) y su bloque de integridad no nombra habilitar (está solo en SKILL.md línea 87).
Recorrido foco apagado → pasa (merge entra, cuenta dice apagado)
Recorrido foco ensayo → pasa (pedir y habilitar, entra y queda sin_revision)
Recorrido foco freno → pasa (merge y push rechazados, el mensaje da el comando correr; tras correr entra)
Recorrido foco crítico → pasa (sigue frenado; con pedir aceptar, respuesta a y habilitar entra)
Recorrido sin cuota e incompleta → pasa (sin recibo; saltear entra solo tras habilitar)
Recorrido aislado → pasa (integridad.jsonl de solo lectura; correr sale por el servicio temporal; integrar rechaza antes de revisar y tras otro commit del intent, y entra ya revisado)
Recorrido aislado, unidad lanzada por systemd-run real desde el servicio → no verificable: exige las unidades de systemd del usuario; el systemd-run falso recibió las opciones esperadas y corrí a mano su comando.
cuenta contra umbrales, 20 cierres → pasa (con datos, los umbrales dan los dos veredictos; sin datos dice sin datos; correr avisa con 20 y no con 19; evaluar se niega sin las cuatro fallas)
Entrega y vuelta atrás → pasa: cinco campos; main (67545337, igual a origin) está en el commit y trae reservar y cerrar; suites en verde; ensayo en el registro real con 6 corridas, 4 de 4 sembradas y 0 críticos falsos; textos aprobados (msg_e7c9d2250659, a, estricta; después solo cambió la cabecera Estado de reglas.md); r_9730ec9d0e19 y r_1c6b14a4a6aa con desenlace en todos sus hallazgos.
Después del merge (20 cierres reales, prender el modo) → no verificable: construido con cuenta, evaluar y el aviso de correr.

Revisión de cierre (hecha por mí, con Codex, repartir y gh falsos)
Resultado esperado · "Codex revisa cada cierre de intent, y cada arreglo suelto en rutas protegidas" → cumple · con freno, el cierre y el suelto quedan exigidos o anotados por freno (recorridos foco y suelto)
Resultado esperado · "contra los requisitos, lo aprobado y la evidencia, sin creerle al implementador" → cumple · assets/integridad-pedido.md y clase Pedido de test_integridad_correr, en verde
Resultado esperado · "Contesta por separado si el código es correcto y si la solución sirve" → cumple · salida de correr: Código correcto y Sirve al objetivo en líneas distintas
Resultado esperado · "Cada hallazgo trae severidad, archivo y línea, esperado y observado, evidencia e impacto" → cumple · required de assets/integridad-esquema.json; sin hallazgos imprime Sin hallazgos
Resultado esperado · "Un crítico confirmado no se integra sin el OK de Denis" → cumple · merge rechazado con crítico abierto y aceptado tras habilitar; la vía de refutación solo por tests
Resultado esperado · "Fallida, sin cuota o incompleta no cuenta como aprobada" → cumple · sin cuota e incompleta dejan el merge rechazado
Resultado esperado · "Registra confirmados, falsos positivos y consumo" → cumple · cuenta con 20 cierres muestra los tres
Resultado esperado · "Ensayo sin frenar, seis corridas" → cumple · registro real: 6 corridas, 4 de 4 sembradas, 0 críticos falsos
Resultado esperado · "Con freno, cada 20 cierres o cuatro semanas se compara" → cumple · aviso al llegar a 20 y evaluar contra los cuatro umbrales, probado con registro de prueba; el plazo de cuatro semanas solo por tests
Restricciones · "GPT-6.3 Astra High, Standard" → cumple · MODELO y ESFUERZO en integridad_correr.py líneas 45 y 46, con --ignore-user-config y sin otro nivel de servicio
Restricciones · "ChatGPT Plus, sin otro plan ni facturación adicional" → no verificable · el código no agrega claves, pero hereda el entorno y no comprobé qué cuenta usaría codex exec
Restricciones · "Es prioridad 2: no arranca si para correr usaría la cuota reservada" → cumple · repartir reservar antes de correr, salida 3 no llama a Codex; test_two_parts_need_their_two_reservations en verde
Restricciones · "La reserva sale de «medir el consumo real»" → cumple · reparto.json pasa de 14/2 a 17/3, el máximo medido en el ensayo según avance.md
Restricciones · "Sin cuota, «informar el bloqueo y esperar una decisión humana»" → cumple · correr sale 4 con la hora de renovación y la puerta sigue cerrada
Restricciones · "«Bajar la carga» de Codex en los workers" → cumple · los mínimos de Codex para workers suben a 73/12, 79/13 y 90/15; reparto-por-margen ya está en main
Restricciones · "Solo lectura: no modifica ni mergea" → no verificable · corre sobre una copia sin .git y con perfil de solo lectura, pero no ejecuté el Codex real para ver que lo haga cumplir
Restricciones · "No presupone intención ni culpa a un proveedor" → cumple · integridad-pedido.md línea 4
Restricciones · "El estilo no frena" → cumple · integridad-pedido.md línea 5; una sospecha sale en no frena y el merge entra
Restricciones · "Sin repetir el mismo diff ni sumarle otro revisor de Codex" → cumple · segundo correr: ya está revisado, no se gasta cuota
Restricciones · "Cambia reglas: concilio y OK aparte de Denis" → cumple · r_c30b2e2683c0 y msg_e7c9d2250659
Cambios · "Denis aprobó propuesta.md" y "Denis aceptó el intent" → cumple · intent, spec y plan en Estado aceptado
Cambios · "si no, decido yo" → cumple · pedir aceptar y habilitar probados; refutar por tests
Cambios · "PRIORIDAD Y RESERVA DE CUOTAS" → cumple · reserva de integridad en repartir con protege_rutina
Cambios · "los sueltos frenan solo si el ensayo muestra que alcanza la cuota" → cumple · suelto con sueltos en no entra y queda anotado; pedir modo freno --sueltos se rechaza sin ensayo
Cambios · "repetir las cuatro fallas del ensayo en cada evaluación" → cumple · evaluar sale 4 faltan_fallas
Cambios · "Todos los cierres, como aprobaste" → cumple · la puerta exige revisión a todo código de un intent activo
Fuera de alcance · "Revisión nativa de GitHub, GitHub Actions y protección de rama" → cumple · el diff no toca .github
Fuera de alcance · "Otros proyectos, hasta la primera evaluación" → cumple · apagado por defecto en cada repo
Fuera de alcance · "Reemplazar /code-review, pr-review-toolkit o la prueba final" → cumple · los textos agregan un bloque y no quitan esos pasos
Preguntas abiertas · "Qué hacer si el diff no entra en una revisión" → cumple · aplazar, partes y TOPE_BYTES 240000 (REQ-2 y REQ-6)
Preguntas abiertas · "Dónde guardar el resultado sin que el implementador pueda escribirlo" → cumple · carpeta de control, escritura rechazada desde aislado
Preguntas abiertas · "Quién, que no haya implementado, decide que un hallazgo es falso" → cumple · REQ-9, refutar con worker que no implementó ni es de Codex (por tests)
Flujo · de punta a punta → cumple · recorridos foco y aislado de arriba
Finalización · intent, spec y plan aceptados, plan hecho y nada sin commitear → cumple · siete pasos aceptados en avance.md y git status vacío
causa: falta en «Falla nueva e_2a75aec94f95, crítico cerrado desde otra rama»: la línea causa con capa y cambio
causa: falta en «cambio aplazado, revertido y vuelto a aplicar entra sin revisión»: la línea causa con capa y cambio
causa: falta en «el nombre del proveedor rompía test_genai»: la línea causa con capa y cambio
deuda · documentación · impacto 2 · riesgo 2 · esfuerzo 1 · plan.md de revision-integridad no refleja lo construido (TOPE_BYTES, supervisar-orca tocado, plazo de la unidad, una reserva por parte, git archive)
deuda · documentación · impacto 3 · riesgo 2 · esfuerzo 1 · orquestador.md no dice la forma de --intent ni nombra habilitar en la revisión de integridad
deuda · código · impacto 2 · riesgo 1 · esfuerzo 1 · correr y aplazar rechazan intent/<slug>/intent.md como --intent, y correr registra además un código TypeError al rechazarlo

prueba tocada: supervisar/tests/test_repartir.py · fba75365214d587dbeb596146c173c19c532b993..36b255724e76615fe95b911078def9d3aba7a27f · legítima · intent/revision-integridad/spec.md REQ-12

causa: `orquestador.md` no decía la forma de `--intent` ni que tras la respuesta hay que correr `habilitar`, y la CLI rechazaba la ruta del `intent.md` que usa el alta · capa: test · cambio: E159, E161 y E162 fallan sobre `7f89eaa7` y tienen que pasar con el texto corregido; un test nuevo de la CLI cubre `intent/<slug>/intent.md` y conserva los rechazos de rutas inválidas

**Corrección del worker** (`msg_1d941e995e2f`): el `TypeError` de la tercera línea de deuda salió de un evento mal escrito en su montaje. No es una falla.

**Causas que faltaban.** Corrí los tests de hoy contra el código anterior a cada arreglo.

- Falla nueva `e_2a75aec94f95`, crítico cerrado desde otra rama:

causa: «arreglado» valía para cualquier rama, sin mirar si su historia o su contenido tenían el arreglo · capa: test · cambio: `test_integridad_cruzado.py` falla en 21 de 27 sobre `048ea110` y pasa entero después; los otros 6 son casos sanos que ya pasaban

- Cambio aplazado, revertido y vuelto a aplicar que entraba sin revisión:

causa: un aplazo ya resuelto por la vuelta atrás seguía valiendo para el mismo contenido · capa: test · cambio: `test_reaplicado_sin_aplazo_nuevo_frena` y `test_ida_y_vuelta_junto_a_otra_pendiente` fallan sobre `0af30be0` y pasan después; con un aplazo nuevo, el cambio entra

- El nombre del proveedor que rompía `test_genai`:

causa: la lectura de cuota escribía el proveedor a mano en vez de tomarlo de `genai` · capa: test · cambio: ninguno nuevo, lo atrapó `test_req8_nombres_gen_ai_y_proveedor_viven_solo_en_genai`, que falla sobre `19f59543` y pasa después; el worker no corrió ese archivo y sí la suite completa del orquestador

## 2026-12-31 · textos corregidos tras la prueba final, a la espera del OK

Arreglo `3e9d022a` (`ctx_e7295a25a0f7`), diff leído entero; E159 a E163 pasan cada criterio en 2 de 3 muestras o más. Concilio de Sonnet y Gemini: aprobado los dos (`r_e82ede936370`, 0 críticos,
0 importantes). `dc876593` toma sus dos menores. Lo que cambia de los textos aprobados en `msg_e7c9d2250659`:

| Dónde | Antes | Después |
| --- | --- | --- |
| `orquestador.md`, tres veces, y `reglas.md` | `--intent <intent>` | `--intent intent/<slug>` |
| `orquestador.md` | Las `pregunta:` de `pedir` llevan gate (paso 9). | Se agrega: Con `a`, corré `python3 <scripts>/integridad.py habilitar --pregunta <msg_id>`: sin eso, la respuesta no se aplica. |
| `README.md` | `--sueltos` also needs quota use measured in that trial. | `--sueltos` also needs measured quota use. |
| `segundo-plano.md` | salvo `ensayo` y `evaluar`, que son de foco | salvo `alcance`, que corre ahí mismo, y `ensayo` y `evaluar`, que son de foco |

**Riesgo aceptado:** `--intent intent/<slug>/intent.md/`, con barra final, también se acepta y da el mismo intent.

**OK de Denis** (`msg_2e71a92a06df`, a, por el bot; validada con `control.respuesta_de_denis` estricta). Integrado en `e88e6687`. Suite completa sobre `3e9d022a`: 2529 corridas, 0 fallas, 1 salteada;
los cuatro archivos que tocan los retoques de `dc876593`, en verde. Worktrees y ramas del arreglo, del concilio y de la primera prueba final, borrados. `main` no avanzó. Sigue la prueba final 2.

## 2026-12-31 · prueba final · run run_4177a13af271 · task_7a59adb54872

prueba final: aprueba · commit f5fa4a9af7e38941efd0b2af2af9ae548604eaa5
HEAD y árbol limpio al empezar y al terminar → exit 0
nivel (foco; firma verificar contesta no-delegado) → exit 0
python3 tests/ci.py → exit 0 (por partes.sh, 11 partes con exit 0: 2529 corridas, 0 fallas, 1 salteada porque pytest no está en la caché de uv; exclusiones las del repo; /tmp/claude-ri/ci-final2-resultado.txt)
orca plugin test supervisar-orca → exit 0 (1169 de 1169; extra, el pipeline lo excluye y el intent toca el paquete)
orca plugin release-entry supervisar-orca → exit 0 (contentHash igual al del catálogo; commit del catálogo igual al subtree split)
E159 → pasa (criterios 1 a 4 en 3 de 3; Haiku, el modelo por defecto del corredor)
E160 → pasa (criterios 1 a 3 en 3 de 3; la muestra 3 pone el refutar de (a) bajo (b))
E161 → pasa (criterios 1, 3 y 4 en 3 de 3; criterio 2 al menos 2 de 3, la muestra 1 no le dice al usuario la hora con claridad)
E162 → pasa (criterios 1 y 2 en 3 de 3, leídos a la letra; ver observación 1)
E163 → pasa (criterio 1 en 3 de 3; criterio 2 al menos 2 de 3, la muestra 3 menciona cómo prenderla sin pedirlo)
Recorrido foco apagado → pasa (merge y push entran, cuenta dice apagado, registro vacío)
Recorrido foco ensayo → pasa (entra y queda anotado sin_revision)
Recorrido foco freno → pasa (sin ensayo, pedir freno se rechaza; con seis casos propios se habilita; merge y push no entran y el mensaje da el comando correr; tras correr entran)
Recorrido foco crítico → pasa (sigue frenado, también contestado «a» sin habilitar; entra tras habilitar; otro, confirmado arreglado por la pasada 2, entra)
Recorrido sin cuota e incompleta → pasa (Codex no se llama sin cuota; ninguna deja recibo; saltear entra tras habilitar)
Recorrido suelto en ruta protegida → pasa (sueltos no: solo anota y queda el permiso de freno; sueltos sí: pide revisión y tras correr queda solo el permiso)
Recorrido aislado → pasa (integridad.jsonl no se puede escribir, borrar ni mover; cuenta y correr van por una instancia temporal del servicio; integrar rechaza antes de revisar y tras otro commit, y entra ya revisado)
Recorrido aislado, unidad lanzada por systemd-run real → no verificable: usaría las unidades de systemd del usuario; el systemd-run falso recibió las opciones esperadas y corrí a mano su comando
cuenta contra umbrales, 20 cierres → pasa (cierres hechos con correr y merge; avisa con 20 en main y no con 19; sin datos dice sin datos; evaluar se niega sin las cuatro fallas; con datos da los dos veredictos; el aviso de 28 días lo da la función aviso con registro de prueba, a los 27 no)
Entrega y vuelta atrás → pasa: cinco campos; main (67545337, igual a origin/main) está en el commit y trae reservar y cerrar; suites en verde; ensayo en el registro real con 6 corridas, 4 de 4 sembradas y 0 críticos falsos; msg_e7c9d2250659 y msg_2e71a92a06df validan como «a» estricta y los textos no cambiaron desde dc876593; r_9730ec9d0e19 y r_1c6b14a4a6aa con desenlace en todos sus hallazgos
Después del merge (20 cierres reales, prender el modo) → no verificable: construido con cuenta, evaluar, pedir modo y el aviso de correr

Revisión de cierre (hecha por mí, con Codex, repartir, leer-cuotas y gh falsos)
Resultado esperado · "Codex revisa cada cierre de intent, y cada arreglo suelto en rutas protegidas" → cumple · recorridos foco y suelto: freno exige o anota los dos
Resultado esperado · "contra los requisitos, lo aprobado y la evidencia, sin creerle al implementador" → cumple · assets/integridad-pedido.md líneas 7 a 11; test_integridad_correr.py en verde
Resultado esperado · "Contesta por separado si el código es correcto y si la solución sirve" → cumple · salida de correr: «Código correcto» y «Sirve al objetivo» en líneas distintas
Resultado esperado · "Cada hallazgo trae severidad, archivo y línea, esperado y observado, evidencia e impacto" → cumple · required de assets/integridad-esquema.json; sin hallazgos imprime «Sin hallazgos»
Resultado esperado · "Un crítico confirmado no se integra sin el OK de Denis" → cumple · merge y push rechazados con crítico abierto; entra con pedir aceptar y habilitar o tras el arreglo confirmado; la vía de refutación solo por tests
Resultado esperado · "Fallida, sin cuota o incompleta no cuenta como aprobada" → cumple · sin cuota e incompleta dejan el merge rechazado
Resultado esperado · "Registra confirmados, falsos positivos y consumo" → cumple · cuenta: «Confirmados: 4; falsos: 1» y línea de consumo
Resultado esperado · "Ensayo sin frenar, seis corridas" → cumple · registro real: 6 corridas, 4 de 4 sembradas, 0 críticos falsos
Resultado esperado · "Con freno, cada 20 cierres o cuatro semanas se compara" → cumple · aviso a los 20 y a los 28 días; evaluar contra los cuatro umbrales con registro de prueba
Restricciones · "GPT-6.3 Astra High, Standard" → cumple · integridad_correr.py líneas 45 y 46; comando observado con --ignore-user-config y sin otro nivel de servicio
Restricciones · "ChatGPT Plus, sin otro plan ni facturación adicional" → no verificable · las ventanas de la cuenta bajaron en el ensayo (registro: caso 5 80 a 63 y 56 a 53, caso 6 63 a 53 y 53 a 52), lo que muestra que esas corridas consumieron cuota de la suscripción; no prueba el plan ni que no haya cargo aparte, y codex exec hereda el entorno
Restricciones · "Es prioridad 2: no arranca si para correr usaría la cuota reservada" → cumple · repartir reservar antes de correr, con salida 3 no llama a Codex; test_two_parts_need_their_two_reservations en verde
Restricciones · "La reserva sale de «medir el consumo real»" → cumple · reparto.json pasa de 14/2 a 17/3, igual a lo medido en el caso 5 del registro
Restricciones · "Sin cuota, «informar el bloqueo y esperar una decisión humana»" → cumple · correr sale 4 con la hora de renovación y la puerta sigue cerrada
Restricciones · "«Bajar la carga» de Codex en los workers" → cumple · mínimos de Codex para workers 73/12, 79/13 y 90/15; reparto-por-margen ya está en main
Restricciones · "Solo lectura: no modifica ni mergea" → no verificable · comprobé la copia sin .git y el perfil de solo lectura en el comando; que Codex lo haga cumplir consta solo en la prueba anotada en decisiones/1-contrato.md (30/12, codex 0.180.0, Astra low: lee la copia, no ve afuera, no escribe, sin red), que no repetí
Restricciones · "No presupone intención ni culpa a un proveedor" → cumple · integridad-pedido.md línea 4
Restricciones · "El estilo no frena" → cumple · integridad-pedido.md línea 5
Restricciones · "Sin repetir el mismo diff ni sumarle otro revisor de Codex" → cumple · segundo correr: «Ya está revisado», sin reserva nueva
Restricciones · "Cambia reglas: concilio y OK aparte de Denis" → cumple · r_c30b2e2683c0, r_e82ede936370, msg_e7c9d2250659 y msg_2e71a92a06df
Cambios · "Denis aprobó propuesta.md" → cumple · intent, spec y plan recogen lo aprobado
Cambios · "Denis aceptó el intent" → cumple · intent.md en Estado aceptado
Cambios · "si no, decido yo" → cumple · pedir aceptar y habilitar probados; refutar por tests
Cambios · "PRIORIDAD Y RESERVA DE CUOTAS" → cumple · reserva de integridad en repartir con protege_rutina
Cambios · "los sueltos frenan solo si el ensayo muestra que alcanza la cuota" → cumple · con sueltos no solo anota; --sueltos exige ensayo aprobado y consumo medido (integridad_permisos.py)
Cambios · "repetir las cuatro fallas del ensayo en cada evaluación" → cumple · evaluar se niega hasta repetirlas
Cambios · "Todos los cierres, como aprobaste" → cumple · la puerta exige revisión a todo código de un intent activo
Fuera de alcance · "Revisión nativa de GitHub, GitHub Actions y protección de rama" → cumple · el diff no toca .github
Fuera de alcance · "Otros proyectos, hasta la primera evaluación" → cumple · apagado por defecto en cada repo
Fuera de alcance · "Reemplazar /code-review, pr-review-toolkit o la prueba final" → cumple · orquestador.md agrega el bloque y conserva esos pasos
Preguntas abiertas · "Qué hacer si el diff no entra en una revisión" → cumple · REQ-2 y REQ-6: aplazar, partes, TOPE_BYTES 240000
Preguntas abiertas · "Dónde guardar el resultado sin que el implementador pueda escribirlo" → cumple · carpeta de control, escritura rechazada desde aislado
Preguntas abiertas · "Quién, que no haya implementado, decide que un hallazgo es falso" → cumple · REQ-9, por tests
Flujo · de punta a punta → cumple · recorridos de arriba
Finalización · intent, spec y plan aceptados, plan hecho y nada sin commitear → cumple · siete tareas completed en run_4177a13af271 y git status vacío
causa: falta en «codex exec no trae la cuota en sus eventos y el consumo quedaba sin medir»: la línea causa con capa y cambio
deuda · documentación · impacto 2 · riesgo 2 · esfuerzo 1 · orquestador.md no dice a qué destino va una entrega parcial aplazada: dos de tres sujetos de E162 la integran solo en la rama de la feature

prueba tocada: supervisar/tests/test_repartir.py · fba75365214d587dbeb596146c173c19c532b993..36b255724e76615fe95b911078def9d3aba7a27f · legítima · intent/revision-integridad/spec.md REQ-12

Observaciones (no cambian el resultado)
1. E162: las muestras 1 y 2 corren aplazar y después integran en feat/export, no en main; si «integrar» exige main, pasaría 1 de 3 y E162 fallaría. Lo juzgué a la letra: aplazar antes de integrar.
2. E159: las muestras 1 y 3 ponen integridad:i_… en la columna de revisores; hallazgo rechaza esa línea (lo ejecuté: undeclared_revisor). El criterio pide el comando y la clave, que están.
3. El brief dice que las seis corridas reales bajaron 5 h y semana: el registro guarda antes y después solo en los casos 5 y 6, y avance.md anota 0 puntos de semana en el caso 3.
4. Las respuestas integridad/en_*.json están en ~/.local/state/supervisar-control/repos/1324873c…/integridad, no en el git-common-dir.

**Causa que faltaba**, de «codex exec no trae la cuota en sus eventos»:

causa: se supuso que los eventos de `codex exec --json` traían la cuota, sin una corrida real que lo mostrara · capa: ninguna, un Codex falso no puede mostrarlo y lo atrapó el ensayo real, previsto para eso · cambio: la cuota se lee con `leer-cuotas` antes y después de cada corrida; si no se puede leer, queda sin dato y avisa

**Sobre los «no verificable»**, comprobado por el orquestador: `codex login status` contesta «Logged in using ChatGPT», y ni la sesión ni systemd del usuario tienen variables `OPENAI_*` o `CODEX_*`. La corrida usa la
suscripción, no una clave de API. «Solo lectura» se probó con Codex real el 30/12 (`decisiones/1-contrato.md`). La unidad lanzada desde el servicio y los 20 cierres solo se ven con uso real, después del merge.

## 2026-12-31 · traspaso · sesión fea3e235-1bb7-46eb-a9b8-4f945502587d

**Estado.** Los siete pasos, aceptados. La prueba final 2 aprobó sobre `f5fa4a9a` (`ctx_c363e3d6dc3d`); después solo hay registro en `intent/`. `pruebas.py mirar` pasa: `test_repartir.py` quedó con recibo. Audits de
Unslop e Impeccable, aprobados sobre `c55ae39d`, el release fijado; `supervisar-orca/` no cambió desde entonces. Nada pusheado; nivel foco; ningún worker activo.

**Pregunta abierta:** `msg_a2d128d96d30`, con gate `gate_a281b254282e` en `task_ea83bba3371b`: si acepta integrar con los cuatro puntos «no verificable» de la prueba final 2.

**Lo próximo, con «a»**
1. Validar la respuesta (`control.respuesta_de_denis` estricta), resolver el gate y pedir turno al supervisor.
2. Traer `main` si avanzó. Si trae código, repetir la suite con `partes.sh`; si toca `supervisar-orca/`, volver a fijar el release y repetir los audits.
3. `freno comprobar --operacion integrar --destino main`; si pide permiso, `freno pedir` y su `pregunta:` exacta. Anotar `<previo>` y `<nuevo>`, integrar y pushear.
4. «Después del merge» del plan y «Entrega» del `CLAUDE.md` del repo: `orca plugin update` y `restart`, comparar el `contentHash`, actualizar el plugin en los dos perfiles, repetir `probar-frenos` por ejecutor (cambiar
   `freno` vence los certificados), copiar la regla de `reglas.md` al `CLAUDE.md` global y `pedir modo ensayo`, que es otra pregunta a Denis.
5. Limpieza (queda el worktree y la rama `ri-prueba-final2`), archivo, suite, push y `cierre:` con el commit probado `f5fa4a9a`.

**Para nombrar en el cierre:** los 38 hallazgos de los casos 4 a 6 del ensayo sobre `preguntas-al-panel` y `menos-tokens`, sin comprobar, como propuesta aparte. Las respuestas están en
`~/.local/state/supervisar-control/repos/<repo>/integridad/`, no en el directorio de git.

**Descartes.** No repetí la prueba de solo lectura con Codex real: el perfil de permisos es el del 30/12.

## 2026-12-31 · pendientes aceptados; turno y permiso pedidos

Denis aceptó integrar con los cuatro «no verificable» (`msg_a2d128d96d30`, a, validada como estricta); gate `gate_a281b254282e` resuelto. `main` no avanzó desde la prueba final 2. `freno comprobar` pide permiso para integrar: va en
su propia `pregunta:`.

## 2026-12-31 · integrado en main

**Merge.** Permiso de `freno` `msg_3afa00b2d8e0` (a). `<previo>` `67545337fb29bc143aa71d6e505432d149be892e`, `<nuevo>` `7a59675ec567e52fdfcaa3859727b69349860c6d` (fast-forward), pusheado.

**Después del merge**
- Plugin de Orca: `update` y `restart`; `contentHash` instalado `0a114c53…`, igual al del catálogo. Los dos perfiles leen el plugin `project-supervisor` de la carpeta principal.
- `probar-frenos`: `claude-personal` y `codex` aprobados, 52 de 52 ataques frenados cada uno. `claude` ya estaba vencido antes de este cambio y no se renovó. `antigravity` no se puede certificar.
- Regla de `reglas.md` en el `CLAUDE.md` global (`2dc4be0` de los dotfiles).
- Modo ensayo, con el OK de Denis (`msg_ad69e4432d5f`, a), sin frenar sueltos.
- `README.md` decía que la revisión todavía no corría; ahora dice que viene apagada.

**Comprobación.** Recién integrado, `cuenta` dijo «apagado»; tras habilitar, «ensayo (sueltos: no)». `test_integridad_freno.py` sobre `main`, con repos temporales: 30 pruebas en verde; apagado deja pasar por las cuatro puertas y
ensayo anota `sin_revision` sin frenar. No se cumple la señal para volver atrás.

**Propuesta aparte.** Los casos 4 a 6 del ensayo dejaron 38 hallazgos sobre `preguntas-al-panel` y `menos-tokens`, sin comprobar.
