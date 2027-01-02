# Avance: guardia-celular

## 2026-12-27 · diagnóstico · run run_ebb645020610

Pedido del supervisor (`msg_8300297df470`, con OK de Denis en `msg_5548baecdf37`, a): una prueba
de `guardia enviar-push` de las 17:35 figuró como enviada y no llegó al celular.

**Qué hace hoy:** `guardia` lanza con `systemd-run` una sesión temporal de `claude` con
`PushNotification` y toma «Mobile push requested» como entregado (`_enviar_push`).

**Evidencia:**
- En el binario de Claude Code (2.1.352 y 2.1.358) hay dos resultados: «Mobile push not sent
  (Remote Control inactive)» y «Mobile push requested». El segundo dice solo que la sesión tenía
  Remote Control y pidió el envío; no confirma la recepción. Los dos perfiles tienen
  `remoteControlAtStartup` y `agentPushNotifEnabled`.
- El 20/12 y el 22/12 este camino llegó al celular (`intent/archivo/segundo-plano/pruebas.md` y
  `avance.md`, `msg_94b69dce8ac4`).
- 27/12, todas con «Mobile push requested»; llegó solo E:
  - 10:29, aviso real de reinicio (cuenta principal).
  - 17:35, prueba desde otro proyecto (cuenta personal).
  - 17:59, A (personal) y B (principal): captura de Denis de las 18:02 solo con notificaciones
    de Orca.
  - 18:07, D (personal, sesión abierta 30 s después del pedido): «d) Ninguna» (`msg_a0304bbde5c3`),
    con Denis atento a la app de Claude.
  - 18:09, E (personal, como la guardia): salió después de su respuesta. Después Denis escribió
    «Llego E» y «Solo llego 1», en conflicto con «d) Ninguna»; repreguntado, «a) Solo E»
    (`msg_9702b01b67da`). Llegó una de siete.
- Versión que corrió cada sesión (transcripciones): 10:29, 17:35 y D en 2.1.358; A, B y E en
  2.1.352. La versión no separa las que llegaron de las que no.
- Denis: app de Claude con la cuenta personal y notificaciones prendidas (`msg_7a02965422c2`, a);
  tiene las dos cuentas abiertas en la app y cree que la app no recibe.

**Descartado:** cuenta equivocada (fallan las dos), cierre rápido de la sesión (D, abierta 30 s,
no llegó; E, cerrada enseguida, sí), versión de Claude Code (ver arriba), permisos del teléfono
(a). Hipótesis de Denis «el error fue mío»: no se sostiene con D, que miró sabiendo qué buscar.

**Causa:** el push de Claude llega a veces (1 de 7) aunque la PC lo pide bien; la falla está
después de la PC, fuera del repo, y la PC no puede verla. La de la guardia: toma un pedido como entrega y no tiene otro camino al
celular. Sin un cambio de comportamiento no hay arreglo en el repo → `intent.md`.

**Hallazgo aparte:** las sesiones de la guardia corren `claude` sin `DISABLE_AUTOUPDATER` y el
perfil personal usa el canal `stable`; el enlace `~/.local/bin/claude` cambió a 2.1.352 a las
17:34 y a las 18:08, y a 2.1.358 a las 17:59. Cada aviso puede cambiar la versión de todas las
sesiones nuevas.

## 2026-12-27 · intent y spec aceptados · run run_ebb645020610
- Intent aceptado (`msg_365544876218`, «a) Apruebo el intent»); spec aceptado (`msg_29fb805176c9`,
  «a) Apruebo el spec»).
- **Envío desde systemd, comprobado:** con Orca 1.4.323, `orca orchestration send` desde una unidad
  de `systemd-run --user` lo acepta Orca sin `--from` (lo atribuye a una pestaña cualquiera) y con
  `--from` de una pestaña viva, una `exited` o un handle inexistente (`msg_5e110600ee77`,
  `msg_4875d39b7664`, `msg_be21829b3b6a`, `msg_e25a21a810a6`, todos a este run). El supervisor
  había avisado (`msg_eebbd740e57d`) que falla sin pestaña; con esta versión no se repite. El plan
  reusa `_enviar_al_supervisor` con el handle del supervisor.
- Plan aceptado (`msg_011e514a946d`, «a) Apruebo el plan»), después de dos correcciones del
  supervisor: `estado` oculta preguntas sin pestaña (`msg_0152964648c7`, decisión 1) y el panel y
  el bot usan la copia del plugin (`msg_c567f21073a2`).

## 2026-12-27 · traspaso · sesión 79a36db4-d680-4a3f-83e3-e1b20c5127a5
Motivo: plan recién aceptado; la ejecución sigue en medium.
- Paso en Orca: `task_e7dc139e0593` («paso 1: aviso de caída por Orca, visible sin pestaña»), sin
  workers lanzados.
- Decisiones: envío con `_enviar_al_supervisor` y `--from` = handle del archivo `terminal` del
  supervisor (sin `--from`, Orca lo atribuye a una pestaña cualquiera); visibilidad por la decisión
  1; sin cambios en `fuentes.ts` (no oculta por su cuenta, acepta `terminal: null`).
- Descartados: pestaña corta que manda y se cierra (queda oculta al cerrarse); mandar directo al bot
  (saltea `estado` y depende del canal bot); excepción por remitente = supervisor (deja abiertas
  preguntas propias de un supervisor muerto).
- Hallazgo abierto, fuera de alcance: las sesiones de la guardia actualizan Claude Code (sin
  `DISABLE_AUTOUPDATER`, canal `stable` en el perfil personal) y cambian la versión de todas.
- Lo próximo: despachar el paso 1 con `repartir`, revisar la entrega (8.2), prueba final, pedir al
  supervisor el turno de `main` (bot-como-panel también cambia el plugin), `/code-review` y
  `review-pr`, merge, entrega del plan y prueba real con Denis.

## 2026-12-27 · paso 1 aceptado · run run_ebb645020610
- Commits `77ce6df1` (implementación), `1dcfcfb0` (arreglos) y `67890bcd` (lectura simple del run en `responder`).
- **Cambios frente al plan, sin tocar el alcance:** entran las dos copias de `responder` y `test_responder.py` (decisión 1,
  Cambios); el evento suma `push_avisos` (REQ-6); el run del supervisor se lee del disco y no de la lista de Orca, para
  avisar también a un proyecto que Orca todavía no lista tras un reinicio; sin archivo `terminal` válido, el remitente es
  un handle fijo inexistente, porque sin `--from` Orca atribuye el mensaje a una pestaña cualquiera y podía quedar oculto.
- **Comprobado con Orca real:** contestar a un remitente que coordinó un run llega a ese run aunque su pestaña esté cerrada
  (`msg_c069ade8a572`); a uno inexistente o que nunca tomó un run da `terminal_not_found`.
- **Revisiones** sobre `833ce376..77ce6df1`: `/code-review medium` y `review-pr` (`r_119a553dd9da`), adversario
  (`r_0d805da6401e`: 625 pasadas al azar y 30 mutaciones). Los importantes están arreglados, salvo los dos riesgos
  aceptados de abajo. Los arreglos (`77ce6df1..67890bcd`) los revisó el orquestador.
- **Pruebas en `67890bcd`:** Python, 1720 tests con una sola falla, `test_catalogo` (release sin refijar); plugin, 880 sin
  fallas. `test_estado` falló 8 tests en una corrida que cruzó las 00:00 UTC y pasó al repetirla: causa sin confirmar.
- **Audits sobre `67890bcd`:** `supervisar-orca/src` no cambia respecto de `main`. Impeccable `detect`: sin hallazgos.
  `unslop-anything`: dos menores previos (puntos medios en `panel.tsx:943` y en un fixture). `unslop` sobre el texto del aviso: sin
  hallazgos. Si cambia `supervisar-orca/`, se repiten.
- **Riesgos aceptados:** un envío que vence por tiempo puede duplicar la pregunta; dos reinicios seguidos descartan el aviso
  pendiente de un proyecto que ya no tiene trabajo abierto; unos 96 envíos vencidos pasarían los 90 s de la unidad; al
  volver a la versión anterior, un reinicio guardado como `requested` queda sin retirar hasta el próximo.
- **Previo a este cambio, sin tocar:** si tras un reinicio Orca pasa a listar otro worktree del mismo repo, la supresión por
  ruta se pierde y puede haber avisos repetidos.
- Al instalarse se reabre una pregunta vieja de prueba de otro proyecto (`msg_bcff3120d4e7`): es lo esperado.

## 2026-12-27 · traspaso · sesión 4085ccd0-85ee-40b2-9b47-b1a36f48b8ee
Motivo: umbral de contexto. Paso 1 aceptado; sin workers activos ni preguntas abiertas.
- Lo próximo: (1) una corrida por archivo deja `supervisar/skills/supervisar/scripts/__pycache__/` sin versionar: ubicar el
  test que lo crea y evitarlo; (2) refijar el release en `supervisar/orca-catalog.json` y ver `test_catalogo` en verde;
  (3) prueba final con caída simulada y `--estado-dir` descartable, que además conteste `a) Visto` con `responder` y vea la
  pregunta cerrada; (4) turno de `main` al supervisor antes del freno (bot-como-panel cambia el plugin; el segundo en
  mergear refija el release); (5) merge, update y restart del plugin, comprobación y prueba real con Denis.
- Limpieza al cerrar: worktree y rama `Ranteck/guardia-celular-adversario` (`85a7ccda`). Sus tests entraron renombrados y
  recortados en `1dcfcfb0`, así que git no la ve integrada.

## 2026-12-27 · listo para la prueba final · run run_ebb645020610
- `__pycache__` (`7070a263`): lo dejaba `test_aislado.py`, porque `systemd-socket-activate` arranca el `freno` de prueba sin el
  entorno de la corrida; ahora le pasa `PYTHONDONTWRITEBYTECODE=1`. Comprobado en un clon limpio. Ya pasaba antes de esta rama.
- Release refijado (`3865c02e`): `95299db1`, `contentHash` `63f32c3e…`; `test_catalogo` en verde. `supervisar-orca/` no cambió
  desde `67890bcd`, así que valen los audits de ese commit.
- Suite Python por archivo, cada uno en su clon: 1720 tests sin fallas.
- Caída simulada con Orca real, un proyecto descartable y `--from` de una pestaña inexistente: dos episodios (supervisor y
  orquestador), un `send` aceptado por episodio y ninguno en la segunda pasada; abiertas según las dos copias de `estado` y
  cerradas en las dos al contestar `a` con `responder`.

## 2026-12-27 · prueba final · run run_ebb645020610 · task_0d2042bebf9f
prueba final: falla · commit c557d83975c10a5733a2a0fe2d9935cf21a45a4a
git rev-parse HEAD → exit 0
git status --porcelain → exit 0 (inicial vacío)
python3 supervisar/skills/supervisar/scripts/nivel → exit 0 (foco)
python3 supervisar/skills/supervisar/scripts/grafos → exit 0
python3 -m unittest discover -s supervisar/tests -p test_guardia.py → exit 0 (186)
python3 -m unittest discover -s supervisar/tests -p test_estado.py → exit 0 (186)
python3 -m unittest discover -s supervisar/tests -p test_responder.py → exit 0 (55)
python3 -m unittest discover -s supervisar/tests -p test_catalogo.py → exit 0 (2)
cmp supervisar/skills/supervisar/scripts/estado supervisar-orca/scripts/estado → exit 0
cmp supervisar/skills/supervisar/scripts/responder supervisar-orca/scripts/responder → exit 0
/tmp/gc-escenario/caida.sh "$PWD" run_ebb645020610 → exit 0
Caída simulada → pasa · Dos pasadas success con accepted para ambos episodios, 2 sends, 2 notify-send y 2 pushes totales, cero nuevos en la segunda. Ambas copias muestran 2 abiertas con terminal nula y 0 tras responder a.
Control global de tests/ci.py sin reparto → pasa · 70 archivos, 7 carpetas, 28 pruebas externas cubiertas por las exclusiones, sin errores de descubrimiento.
python3 tests/ci.py (6 grupos de 12, 12, 12, 12, 11 y 11 archivos) → exit 0 (70/70, 1872 corridas, 0 fallas, 12 exclusiones del pipeline y 1 salto automático de test_aislado por falta de pytest en la caché aislada de uv)
supervisar-orca/ orca plugin test . --json → exit 1 (primera corrida aislada, causa sin confirmar)
supervisar-orca/ orca plugin test . --json → exit 0 (segunda corrida con HOME vacía, git aislado, PATH mínimo y LANG=C.UTF-8, 880/880)
Entrega y vuelta atrás → pasa · plan.md:45-59 contiene los cinco campos.
Release → pasa · test_catalogo confirma el subtree split, el árbol de 95299db1 coincide con HEAD:supervisar-orca y orca plugin release-entry ./supervisar-orca --json da el contentHash completo del catálogo.
Audits previos → falla · plan.md:47 pide Impeccable audit. avance.md:88-90 registra detect y ambos Unslop sobre 67890bcd. git diff 67890bcd HEAD -- supervisar-orca sale vacío. Falta acreditar audit.
git status --porcelain → exit 0
Worktree limpio tras las suites → falla · ?? supervisar-orca/scripts/__pycache__/canales.cpython-314.pyc. worker.test.ts:4835 ejecuta scripts/canal, que importa canales en canal:22. Reproduje el .pyc con canal --help en una copia temporal aislada. Lo dejé visible en el worktree.
Resultado esperado · "con Orca andando" → cumple · guardia:883-925 y caída simulada con Orca real, preguntas aceptadas y visibles aun con remitente inexistente.
Resultado esperado · "le llega al celular aunque el push de Claude no funcione" → no verificable · plan.md:66-67 reserva la recepción y confirmación del canal para Denis después de instalar.
Resultado esperado · "sin Orca" → cumple · guardia:720-756,1464-1482 y test_guardia.py:2091-2159 muestran aviso local, push requested y reintento pendiente por Orca.
Restricciones · "La guardia sigue avisando aun sin Orca" → cumple · test_guardia.py:526,2091 comprueba los dos avisos alternativos ante indisponibilidad.
Restricciones · "Un aviso por episodio" → cumple · guardia:895,920 y escenario real sin repetición en la segunda pasada. test_guardia.py:2052 comprueba el reintento selectivo.
Restricciones · "los avisos y registros no llevan detalles de fallas de otros proyectos ni de seguridad" → cumple · guardia:113-117,900,1192,1215,1296-1314 y textos observados en la simulación.
Restricciones · "No toca los archivos del bot ni la división" → cumple · git diff 68582f25 HEAD vacío para supervisar-orca/src y supervisar/skills/supervisar/SKILL.md.
Fuera de alcance · "Arreglar el push" → cumple · guardia:1464 registra el pedido, el transporte sigue delegado.
Fuera de alcance · "Configurar Telegram u otro canal" → cumple · git diff --name-only 68582f25 HEAD sin cambios de configuración o bot.
Fuera de alcance · "sesiones temporales" → cumple · el diff de guardia conserva el lanzamiento de la sesión.
Preguntas abiertas · "sin Orca" → cumple · spec.md:48-51 decide PC, push sin confirmar y reintento por Orca.
Preguntas abiertas · "aunque esté dormido" → cumple · spec.md:48-51 y prueba con pestaña inexistente.
Cambios · "Cambios" → cumple · intent.md:44 sin enmiendas.
Flujo · "caída simulada" → cumple · paso de dos preguntas abiertas a cero con a) Visto en las dos copias de estado, responder exit 0 en ambas respuestas.
Finalización · "intent, spec y plan" → cumple · los tres aceptados en línea 2, avance.md:47-48,55.
Finalización · "plan hecho" → no cumple · falta evidencia del audit exigido en plan.md:47 y queda un .pyc al cerrar. La instalación y la recepción real corresponden al posmerge.
Finalización · "nada sin commitear" → no cumple · git status --porcelain muestra ?? supervisar-orca/scripts/__pycache__/.
causa: falta en «push pedido sin recepción»: avance.md:37-39 explica el diagnóstico, falta la línea con capa y cambio.
causa: falta en «test_catalogo»: avance.md:86,111 indica el refijado, falta línea con capa y verificación antes/después.
causa: falta en «test_estado al cruzar medianoche»: avance.md:87, falta hipótesis con capa pendiente y cómo confirmarla.
causa: falta en «__pycache__ de test_aislado»: avance.md:109-110, falta línea con capa y cambio.
deuda · pruebas · impacto 3 · riesgo 2 · esfuerzo 1 · Evitar que el plugin deje bytecode en el árbol al ejecutar scripts/canal con HOME aislada.
deuda · pruebas · impacto 2 · riesgo 2 · esfuerzo 2 · Confirmar la causa de las ocho fallas de test_estado al cruzar medianoche UTC.

causa: la suite del plugin corre `scripts/canal` con un entorno sin PYTHONPYCACHEPREFIX y nada ignoraba la caché de Python · capa: control · cambio: `__pycache__/` en el `.gitignore` de la raíz; con un `.pyc` de prueba, `git status` lo listaba antes y no después, y no hay ninguno versionado que quede oculto
causa: el registro de audits anotó `detect` como si fuera el audit de Impeccable que pide el plan · capa: regla · cambio: sin regla, primer caso; se corrió el audit completo, abajo

### Causas que faltaban (fallas de más arriba)
- Push pedido sin recepción:
causa: la guardia anotaba el pedido del push como entrega y no tenía otro camino al celular · capa: test · cambio: el push queda `requested` y el aviso va también por Orca; lo cubren las pruebas de `test_guardia.py`, que fallaban antes de `77ce6df1`
- `test_catalogo` en rojo en `67890bcd`:
causa: cambió `supervisar-orca/scripts` y el release se refija recién al final · capa: test · cambio: ninguno nuevo, `test_catalogo` ya lo atrapó; falla en `67890bcd` y pasa en `3865c02e`
- `test_estado` al cruzar las 00:00 UTC:
causa: `EstadoTest.DAY` (`test_estado.py:2721`) se calcula al importar y el inbox falso fecha al correr; con `DAY` un día atrás fallan 11 casos de los tests de espera, en hora normal ninguno · capa: test · cambio: calcular el día al usarlo; ya pasaba en `main`, va a la deuda
- `__pycache__` de `test_aislado.py`:
causa: `systemd-socket-activate` arranca el `freno` de prueba sin el entorno de la corrida · capa: control · cambio: `7070a263` le pasa `PYTHONDONTWRITEBYTECODE=1` (en un clon limpio la dejaba antes y no después) y el `.gitignore` cubre el resto

### Lo demás de la entrega
- Primera corrida de `orca plugin test` con exit 1: no se repitió en dos corridas con el mismo aislamiento, con y sin `LANG`.
causa: sin confirmar, carga de la PC con las suites en paralelo · capa: pendiente · cambio: guardar la salida completa si vuelve a fallar
- **Audit completo de Impeccable** sobre `supervisar-orca/` (código igual al de `67890bcd`): 16/20, sin P0 ni P1. Accesibilidad 3,
  rendimiento 3, temas 4, ancho 3, integridad 3. `src/` no cambia en esta rama. Sin correr: contraste, foco y vista en el
  celular, que dibuja Orca. Dos P2 y uno P3 que el aviso vuelve alcanzables quedan en la deuda: un texto libre en vez de `a) Visto` saca
  el aviso del panel pero `estado` lo sigue dando por abierto; y los textos del panel suponen que hay una pestaña o alguien que preguntó.

## 2026-12-27 · prueba final · run run_ebb645020610 · task_d2ed925e8988
prueba final: aprueba · commit 65e80e398ec9314fd31f863e061f252c4637eede
git rev-parse HEAD → exit 0
git status --porcelain → exit 0 (inicial vacío)
python3 supervisar/skills/supervisar/scripts/nivel → exit 0 (foco)
python3 supervisar/skills/supervisar/scripts/grafos → exit 0
python3 -m unittest discover -s supervisar/tests -p test_guardia.py → exit 0 (79)
python3 -m unittest discover -s supervisar/tests -p test_estado.py → exit 0 (186)
python3 -m unittest discover -s supervisar/tests -p test_responder.py → exit 0 (55)
python3 -m unittest discover -s supervisar/tests -p test_catalogo.py → exit 0 (2)
cmp supervisar/skills/supervisar/scripts/estado supervisar-orca/scripts/estado → exit 0
cmp supervisar/skills/supervisar/scripts/responder supervisar-orca/scripts/responder → exit 0
/tmp/gc-escenario/caida.sh "$PWD" run_ebb645020610 → exit 0
Caída simulada → pasa · 2 pasadas success, accepted en ambos episodios, 2 sends, 2 notify-send y 2 pushes totales. Ambas copias de estado mostraron 2 abiertas con terminal nula y 0 tras contestar a.
supervisar-orca/ orca plugin test . --json → exit 1 (879/880, test/starve.test.ts:30, agent events every 3 s cannot postpone the read forever, 1 lectura en 3 min simulados, esperaba 2 o 3. Salida completa en /tmp/gc-final2.637LMU/plugin.err y /tmp/gc-final2.637LMU/plugin.json)
supervisar-orca/ orca plugin test . --json → exit 0 (880/880, mismo aislamiento y HOME nueva, /tmp/gc-final2.637LMU/plugin2.err y /tmp/gc-final2.637LMU/plugin2.json)
Entrega y vuelta atrás → pasa · plan.md:45-59 contiene los cinco campos.
Audits previos → pasa · avance.md:88-90 y 181-184 acreditan ambos Unslop y el audit completo de Impeccable, 16/20. git diff 67890bcd HEAD -- supervisar-orca vacío.
orca plugin release-entry supervisar-orca --json → exit 0
Release → pasa · contentHash idéntico a orca-catalog.json:17, test_catalogo verifica el subtree split y git rev-parse HEAD:supervisar-orca 95299db1^{tree} da el mismo árbol.
python3 tests/ci.py (5 grupos de 14, 70/70 archivos, 1872 corridas en total) → exit 0 (0,0,0,0,0)
python3 tests/ci.py → exit 0 (sin reparto, 1872 corridas, 7 carpetas de Python, 0 fallas, 13 exclusiones del pipeline, 1 salto automático en test_aislado por falta de pytest en caché de uv)
git status --porcelain → exit 0 (final vacío)
Worktree limpio después de las suites → pasa · .gitignore:2 ignora __pycache__/.
Resultado esperado · "con Orca andando" → cumple · guardia:883-925 y caída con Orca real, dos preguntas aceptadas y abiertas aunque faltaba la pestaña.
Resultado esperado · "le llega al celular" → no verificable · plan.md:66-67 reserva la confirmación de Denis para después de instalar el plugin.
Resultado esperado · "sin Orca" → cumple · guardia:753-756,831-838,1047-1074,1464-1482 y test_guardia.py:2091 confirman aviso local, push requested y reintento pendiente.
Restricciones · "sigue avisando aun sin Orca" → cumple · guardia:1053-1074 y test_guardia.py:526,2091 ejercitan los dos canales alternativos.
Restricciones · "Un aviso por episodio" → cumple · guardia:895,920,1237-1246 y segunda pasada con cero envíos nuevos. test_guardia.py:2052 cubre reintentar solo Orca.
Restricciones · "avisos y registros" → cumple · guardia:113-117,900,1192,1296-1314, test_guardia.py:2014 y evento simulado con resultados sin cuerpo de la pregunta.
Restricciones · "archivos del bot y división" → cumple · git diff 68582f25 HEAD -- supervisar-orca/src supervisar/skills/supervisar/SKILL.md vacío.
Fuera de alcance · "Arreglar el push" → cumple · guardia:1464-1482 registra la solicitud, el transporte queda delegado.
Fuera de alcance · "Configurar Telegram u otro canal" → cumple · git diff --name-only 68582f25 HEAD sin cambios de bot ni canales.
Fuera de alcance · "sesiones temporales" → cumple · el diff de guardia conserva el lanzamiento y la versión de Claude Code.
Preguntas abiertas · "sin Orca" → cumple · spec.md:48-51 decide aviso local, push sin confirmar y reintento por Orca.
Preguntas abiertas · "aunque esté dormido" → cumple · spec.md:48-51 y escenario con terminal inexistente.
Cambios · "Cambios" → cumple · intent.md:44 sin enmiendas.
Flujo · "caída simulada" → cumple · responder:380-405 registró las dos respuestas en el run con exit 0, estado:446 mostró 2 → 0 en ambas copias.
Finalización · "intent, spec y plan" → cumple · aceptados los tres en línea 2 de cada documento y avance.md:47-48,55.
Finalización · "plan hecho" → cumple · plan.md:25-59 verificado hasta esta puerta. Instalación y recepción real pendientes de posmerge.
Finalización · "nada sin commitear" → cumple · git status --porcelain vacío.
causa: falta en «test/starve.test.ts:30 de esta corrida»: registrar como pendiente la causa de la lectura única. El detalle de la corrida anterior se perdió y la segunda corrida actual pasó.

causa: sin confirmar, `test/starve.test.ts` espera 20 `setImmediate` por paso y con la PC cargada una lectura del plugin puede no terminar a tiempo; falló en la primera corrida de esta prueba (879 de 880) y pasó en la segunda, y ni el test ni `src/` cambian en la rama · capa: pendiente · cambio: correrlo en bucle con y sin carga y ver si el fallo sigue a la carga
- La primera corrida del plugin en la prueba final anterior salió con 1 sin detalle guardado; puede ser esta misma prueba, sin confirmar.
- `test_guardia` son 79 pruebas; el 186 de la prueba final anterior es un error de ese reporte.
- «le llega al celular» queda `no verificable` hasta instalar: el plan aceptado (`msg_011e514a946d`) pone esa prueba con Denis después del update.

## 2026-12-27 · entrega · run run_ebb645020610
- Turno de `main` dado por el supervisor (`msg_8363f4b32b66`); integración autorizada por Denis desde el panel (`msg_74e5741fe14a`, «a) Autorizar»).
- Merge en `main`: previo `39e727fb`, nuevo `f441f55d`, pusheado. Plugin actualizado y reiniciado: `contentHash` `63f32c3e…`, igual al del release.
- Primera pasada de la guardia instalada (22:32): `success`, sin episodios nuevos y sin `orca_avisos`, porque no había caídas que avisar.
- El episodio de reinicio de las 10:29, abierto por la versión anterior, sigue activo hasta que se recuperen los runs que agrupa, como antes; no manda aviso por Orca.
- Pendiente: la prueba real. El canal `bot` está apagado desde las 22:07; con solo `panel`, el aviso no llega al celular.

## 2026-12-27 · prueba real · no llegó al celular · run run_ebb645020610
- Con el OK de Denis (`msg_8ced772a93ea`, «a) Prendelo y mandá la prueba») se prendió el canal `bot` a las 22:35; queda prendido.
- Caída simulada hacia el run del supervisor (`msg_5022c8e4557a`): `accepted`, sin repetirse en la segunda pasada; abierta en `estado`;
  pasada al bot a las 22:36:25 y publicada como ítem 141 en «Needs you» a las 22:36:33. No salió push de Claude.
- Denis la contestó a las 22:43 desde el panel y respondió «c) No llegó al celular» (`msg_5ec42adb6352`).
- Lo que anduvo: guardia → Orca → `estado` → panel y bot. Lo que falta: que Orca avise al celular por ese ítem.
- Datos: `relay-history.json` de Orca da el relé `registered` desde las 22:14:06 (Orca se reinició a las 21:28 y a las 22:13). A la tarde, con
  Denis afuera, los avisos del bot sí le llegaban. En `orcad-server.js` (1.4.323) hay `notifications.reportDesktopPresence`, con un campo
  `away`, y `pushCoverage`; no se leyó qué decide con ellos.
causa: sin confirmar, Orca retendría el aviso al celular mientras Denis está en la PC, o el celular quedó sin conectar tras los reinicios de Orca · capa: pendiente · cambio: leer en `orcad-server.js` qué hace el envío con `away`, y repetir la prueba con Denis lejos de la PC

## 2026-12-27 · traspaso · sesión 759fc2e4-27d3-4c31-8717-ef788f33d2fb
Motivo: umbral de contexto. Merge y plugin instalados; el intent no se cierra hasta resolver la prueba real.
- Decisiones: el arreglo no se revierte, porque ninguna señal para volver atrás del plan se cumplió y el aviso ya se ve en el panel y en el bot.
- Hallazgos abiertos: los de `intent/deuda.md` con origen `intent/guardia-celular/`.
- Lo próximo: (1) confirmar la causa con el código de Orca, sin pedirle a Denis decisiones técnicas; (2) si es la presencia en la PC, repetir
  la prueba con Denis fuera de la PC y preguntarle por el panel; si es otra cosa del repo, arreglo con su test; si es de Orca, `pregunta:` con las
  opciones; (3) con la prueba aprobada: registro, `cierre` según `supervisar`, limpieza, archivo y aviso.
- Limpieza pendiente: worktree y rama `Ranteck/guardia-celular-adversario` (`85a7ccda`): git no la ve integrada, así que borrarla pide el OK de Denis;
  worktree y rama `feat/guardia-celular`. Los workers del run ya están parados.

## 2026-12-27 · causa de la prueba real · run run_ebb645020610
- Leído en Orca 1.4.323 (`app.asar`): un celular con la opción `onlyWhenDesktopAway` recibe el push solo si la PC está bloqueada o lleva 180 s sin
  uso. El celular de Denis tiene esa opción prendida (`pushRegistration.filter` en `orca-devices.json`).
- Orca sí armó el aviso del ítem 141: su uid y su evento e830 están en `mobile-notification-dismissals.db`. A las 22:36 Denis estaba usando la PC.
- No hay registro del envío, así que la causa sale del código y la configuración; la confirma repetir la prueba con la PC bloqueada.
- No es una falla de la guardia ni del plugin: no hay arreglo que hacer en el repo.
- Pendiente de decidir por Denis: pidió apagar el bot al terminar la prueba, y con solo el canal `panel` el aviso de caída no llega al celular por Orca.
causa: la prueba se hizo con Denis en la PC y Orca no manda el push al celular en ese caso · capa: ninguna · cambio: repetir la prueba con la PC bloqueada y sin uso por más de 180 s
- 22:47: Denis dejó la repetición de la prueba para más tarde (`msg_9f3b5cc12d10`, «b)»). El bot queda prendido hasta entonces; después lo apaga el
  supervisor, por decisión de Denis, que ya sabe que sin el bot el aviso no le llega al celular por Orca (`msg_e892175188a0`).
- Para retomar: con Denis lejos y la PC bloqueada por más de 180 s, `real.sh` (sección de traspaso) hacia el run del supervisor.

## 2026-12-28 · aviso real tras un apagado · run run_ebb645020610
- La PC se apagó a las 00:31 y volvió a las 09:16. La primera pasada de la guardia dejó el aviso por Orca pendiente y la siguiente lo mandó
  (`accepted`): `msg_acdab63011be`, 09:21, una sola `pregunta:` con `a) Visto`.
- Salió con el `--from` de la pestaña vieja del supervisor, ya cerrada. El supervisor informó que se vio igual en el panel; «a) Visto» llegó a las 09:23.
- Prueba REQ-2 y REQ-3 con un reinicio real. No prueba que llegue al celular: eso sigue pendiente.
- El script de la caída simulada se perdió con `/tmp`; rehecho en `~/.cache/gc-escenario/real.sh` y ensayado contra este run
  (`msg_5b6689627430`: un aviso, sin repetirse en la segunda pasada).
- La repetición de la prueba la pregunta el supervisor (`msg_f0e9fb46d51e`); con «a)» se lanza a los 6 minutos.

## 2026-12-28 · segunda prueba real · no se lanzó · run run_ebb645020610
- Denis contestó «a)» a las 10:55 (`msg_cdd35aafb45f`) y bloqueó la PC; Orca no despertó a esta sesión y el supervisor la retomó a las 10:56.
- Se esperó a los 180 s sin uso que pide Orca y Denis volvió a las 10:59:17, segundos antes del envío: no salió ningún aviso.
- Ahora la lanza `~/.cache/gc-escenario/armar.sh` (12 h), una sola vez, cuando la PC lleve 185 s seguidos bloqueada y el bot esté activo.
  Pregunta a Denis: `msg_19b20a7c0288`.
- 13:27: la PC quedó bloqueada desde las 13:24:28, pero el canal `bot` estaba apagado y el lanzador cortó sin mandar nada. Se le pidió al supervisor
  prenderlo; el lanzador, rearmado por 12 h, ahora espera al bot en vez de cortar.
- 14:40: Denis dejó el bot apagado por ahora («b) Más tarde, dejalo apagado», `msg_a6a2c4f751da`, informado en `msg_3a16477effb9`). No salió ningún
  aviso de prueba y se retiró la pregunta `msg_19b20a7c0288`. El lanzador vence solo cerca de la 01:28 del 29/12 y no se renueva.
- Para retomar: cuando el supervisor avise que el bot está prendido, correr `armar.sh <repo> <run del supervisor>` y dejar la PC bloqueada 5 minutos.

## 2026-12-29 · prueba real armada de nuevo · run run_ebb645020610
- Denis prendió el bot (`msg_a9ea092561a4`). El lanzador quedó armado a las 09:20 por 12 h; la pregunta con los pasos es `msg_36b6bc1cda6d`.

## 2026-12-29 · prueba real aprobada · run run_ebb645020610
- PC bloqueada a las 09:52:07 y bot activo. La caída simulada salió a las 09:55:15 (`msg_b2ec796c09e5`): `accepted`, una sola `pregunta:`, sin
  repetirse en la segunda pasada. El bot la publicó como ítem 174 a las 09:55:48. La PC se desbloqueó a las 10:03:33.
- Denis: «a) Sí, sonó o me apareció la notificación» (`msg_caec94186b65`, a `msg_aeee9486b664`). Contestó `a) Visto` a las 10:05 (`msg_4d0d226df0e5`).
- El punto «le llega al celular», `no verificable` en la prueba final, pasa a cumple: llegó por el bot de Orca.
- Confirma la causa de la prueba del 27/12: con el celular en «solo lejos de la PC», Orca avisa si la PC está bloqueada o sin uso.
- Límite: el aviso llega al celular por Orca solo con el canal `bot` prendido. Denis lo deja prendido (`msg_ecb9d16b0976`).
- Ninguna señal para volver atrás se cumplió.

## 2026-12-29 · traspaso · sesión de2a9907-da77-496d-aede-33824b49205c
Motivo: umbral de contexto. La prueba real aprobó y el registro está en `main` (`62b3ee07`, pusheado). Falta la limpieza, el archivo y el `cierre:`.
- Hecho: workers del run parados; ningún proceso de fondo ni despertador activo.
- Pregunta abierta: `msg_5b58daa2ad75` (gate `gate_700d88c656ef` en `task_2973cca99b2a`): borrar o no `Ranteck/guardia-celular-adversario`
  (`85a7ccda`, solo local, carpeta limpia, dos archivos de tests; lo útil entró recortado en `1dcfcfb0`).
- Lo próximo, con la respuesta: (1) a) borrar ese worktree sin `--force` y la rama, que necesita `git branch -D` y ese OK la cubre; b) dejarla.
  (2) Archivar en `intent/archivo/guardia-celular/`, commitear, correr todas las pruebas del repo (`python3 tests/ci.py` y el plugin) y pushear `main`.
  (3) `cierre:` terminado con el commit probado `65e80e39`. (4) Cerrar la pestaña; el worktree y la rama propios quedan para el supervisor.
- El `contentHash` instalado no se volvió a leer hoy; el último dato es el del 27/12, igual al del release de entonces.
- Hallazgos abiertos: los de `intent/deuda.md` con origen `intent/guardia-celular/`.
- Pestañas muertas de este intent: `term_72be476a` (orquestador viejo) y `term_4d53d8b2` (adversario).

## 2026-12-29 · limpieza y archivo · run run_ebb645020610
- Denis: «a) Sí, borralas» (`msg_569e734c68e1`, a `msg_5b58daa2ad75`). Se borraron el worktree, sin `--force`, y la rama `Ranteck/guardia-celular-adversario` (`85a7ccda`).
- Comprobación de la entrega: el `contentHash` instalado es igual al del release de `supervisar/orca-catalog.json` (`63f32c3e…`).
