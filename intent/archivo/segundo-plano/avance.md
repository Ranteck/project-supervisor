# Avance: segundo-plano

## 2026-12-19 · traspaso · sesión 68521bd1-42f8-44ac-9864-5b351ad5939d
Motivo: 30 % de contexto con el spec recién aceptado. Run `run_173bb565bfbd`.

**Decisiones de Denis**
- En segundo plano, spec y plan los firma el orquestador; el desvío del playbook queda en `## Cambios`
  del intent (`msg_9ccce512604d`, a).
- Dos requisitos sumados: revisor con contexto fresco para cada spec y plan, y resumen de cierre que
  empieza por lo más dudoso (`msg_84ca745425ca`). Son REQ-5 y REQ-9.
- Spec aprobado (`msg_6b47382bfd9a`, a). El plan de este intent lo firma Denis.

**Revisión cruzada 8.4:** completa, sin desacuerdos (`revision-cruzada/registro.md`, `r_074517439adc`).
**Revisión del spec:** Codex, aprobado con cambios, los siete aplicados (`r_8a6d7c47e81d`). El texto
corregido no tuvo una segunda pasada. Antigravity no participó: sin cuota.

**Descartes**
- Pedir la aceptación de Denis para todo punto no verificable al cierre (Codex): suma un freno que el
  intent no prevé. Frena solo si toca un freno, una restricción o el flujo final (REQ-8).
- Los de diseño están en `revision-cruzada/registro.md`.

**Probado:** `claude -p` no manda el aviso al celular; una sesión interactiva temporal lanzada con
`systemd-run --user`, fuera de Orca, lo pide si espera sin actividad (20 s no alcanzan, 110 s sí).
Detalle en `revision-cruzada/despues-de-los-disenos.md`.

**Sin verificar**
- Que el aviso llegue al teléfono, y el perfil `~/.claude`. Se le preguntó a Denis por el de las 21:27
  del 2026-12-19, sin respuesta todavía.
- Que un hook de git `reference-transaction` frene la integración desde cada ejecutor (Fable).
- Qué frena hoy a un worker de Codex o Antigravity ante una acción protegida.

**Lo próximo:** el plan, desde el spec. Orden propuesto por Fable (`diseno-fable.md`, punto 7, corregido
por `respuesta-fable.md`): resolver lo sin verificar, nivel con todo en foco, frenos y su prueba,
guardia de caídas, enmienda de reglas globales con OK de Denis al texto y, al final, activar el piloto.
`supervisar/SKILL.md` está a 77 bytes de su tope de 34.000: las reglas nuevas van en otro archivo.

## 2026-12-19 · plan en revisión · sesión 4fbf963b-7282-4d80-9158-4692ad4669f8
Motivo: límite de uso de Claude. Run `run_173bb565bfbd`.

**Plan:** `plan.md`, en borrador; Denis todavía no lo vio para firmar.
- Ronda 1 (Codex): rechazado, 12 hallazgos aplicados (`r_db9299ca45bd`).
- Ronda 2 (Codex): rechazado, 11 registrados: 9 aplicados, 1 riesgo, 1 descartado (`r_3ebe1ce0b1bc`).
- Ronda 3 (Codex): lanzada, `ctx_cae55c4d7767` (`task_ad6d2a50e41e`); falta leer su `worker_done`.
- Antigravity no participó: sin cuota (Claude y GPT, hasta el 2026-12-20 00:17; Gemini, hasta las 10:19).

**Probado en descartables:** hooks de git con pull, push y merge; `bwrap` con secreto tapado, escritura
afuera bloqueada, `gh` reemplazado y sandbox de Codex anidado. No se probó un borrado dentro de `bwrap`
ni un agente real trabajando aislado: queda para las tareas 1 y 6.

**Preguntas abiertas a Denis**
- `msg_b3482f13b0eb`: cómo limpiar la rama antes del primer push. Sin respuesta, no se pushea.
- Si le llegó al celular el aviso de prueba de las 21:27.

**Lo próximo:** leer la ronda 3, registrar sus desenlaces, corregir el plan si hace falta y pedirle la
firma a Denis con una `pregunta:` al supervisor. Con el plan aceptado: crear los pasos y traspasar.

## 2026-12-20 · traspaso · sesión 4fbf963b-7282-4d80-9158-4692ad4669f8
Motivo: 32 % de contexto, con la PC reiniciada a las 10:32. Run `run_173bb565bfbd`.

**Ronda 3 del plan:** Codex se cortó por cuota sin entregar. Relanzada en Antigravity
(`gemini-4-hydrogen-high`), `ctx_26f34a47a6f6`, misma `task_ad6d2a50e41e`, sobre el commit 6ac421d.

**Descartes de las rondas 1 y 2, con motivo**
- Mostrar nivel y tanda en el panel: el spec no lo pide; las preguntas se contestan igual ahí.
- Atar el OK al diff contra `main`: se ata a cada archivo de la feature y su blob, para que siga valiendo
  si `main` avanza por otros archivos.
- `.git/config` en solo lectura dentro del aislamiento: rompe `git push -u`.

**Lo próximo:** leer el `worker_done` de la ronda 3, registrar los desenlaces con `hallazgo revision`
(rango `481c21e..6ac421d`), corregir `plan.md` si hace falta y pedirle la firma a Denis con una `pregunta:`
al supervisor. Si sale otro rechazo, llevarle a Denis el punto en disputa en vez de abrir una cuarta ronda.

## 2026-12-20 · plan listo para firmar · sesión 936f8cd8-3d30-4b73-a534-eaa96bf673b1
**Ronda 3 del plan:** Antigravity (`gemini-4-hydrogen-high`, `ctx_26f34a47a6f6`), aprobado con cambios: siete
hallazgos, comprobados en el código y aplicados los siete. El texto corregido no tuvo otra pasada.
- Decisión propia al aplicar el de reglas en el worktree: si la rama cambia `CLAUDE.md`, `AGENTS.md`,
  `.claude/` o `.codex/`, se pide un OK para que rijan ahí (`activar`) y otro para integrarlas.

- **Plan aceptado por Denis** (`msg_3eb4342b93ce`, a).
- Rama reescrita antes del primer push (`msg_b3482f13b0eb`, a): cambian cuatro frases, sin cambiar requisitos.
  Los SHA citados antes de esta entrada y en `hallazgos.jsonl` son los de antes: `481c21e` es `79db0dc`,
  `48ceb0e` es `b2a7d12`, `4ca3f94` es `3949dab` y `6ac421d` es `9fba42f`.

**Lo próximo:** tareas 1 y 2 del plan, en paralelo. La 1 necesita a Denis un momento, con el teléfono
bloqueado.

## 2026-12-20 · traspaso · sesión 936f8cd8-3d30-4b73-a534-eaa96bf673b1
Motivo: plan recién aceptado; la ejecución sigue en una sesión nueva en medium. Run `run_173bb565bfbd`.

**Hecho:** plan aceptado, diez pasos creados en el run (`paso 1` a `paso 10`), rama pusheada. Ningún worker
lanzado para los pasos.

**Hallazgos abiertos:** ninguno. El texto corregido tras la ronda 3 no tuvo otra pasada: si al ejecutar una
tarea algo del plan no cierra, se contrasta con el spec antes de seguir.

**Lo próximo:** pasos 1 y 2 en paralelo, después 3. El 1 deja una decisión en `decisiones/` antes de que
alguien use su resultado, y si contradice el plan se frena y va a Denis. Falta su respuesta sobre si le llegó
al celular el aviso de prueba del 2026-12-19 a las 21:27.

## 2026-12-20 · pasos 1 a 3 aceptados · run run_173bb565bfbd
- **Paso 1:** los cuatro ejecutores se lanzan aislados (`decisiones/1-lanzamiento-aislado.md`). El aviso se pide
  tras unos 60 s sin actividad y llegó con el teléfono bloqueado en los dos perfiles (`pruebas.md`).
- **Paso 2:** `nivel`, pausas y `estado`. Hallazgo propio, arreglado: el nivel se aplicaba aunque fallara su
  registro. Riesgo aceptado: si falla la escritura del nivel, el historial puede tener una línea de más.
- **Paso 3:** `control.py`, `batch` y `responder --tanda`. La marca de opción recomendada es `(recomendada)`,
  la que `estado` ya reconocía; `★` no la reconoce.
- **Pasos 4, 5 y 7:** lanzados en paralelo: `ctx_d2bae1fd4b3b`, `ctx_e9cf6ed05d49` (Codex) y `ctx_587b457cd4de`.

**Para el paso 6:** el inventario de secretos incluye credenciales que cada agente necesita. `aislado` le deja a
cada uno solo las suyas.
**Al integrar cada paso que toca `estado`:** fijar el release en `supervisar/orca-catalog.json`.

## 2026-12-20 · traspaso · sesión f5495ec9-9546-4315-b87f-f292c64fb051
Motivo: 37 % de contexto, con la PC reiniciada a las 14:55. Run `run_173bb565bfbd`.

**Paso 4, aceptado** (`54c70b6`): leído entero, 447 verdes y comprobado en solo lectura contra los datos reales
de Orca. Una tarea terminada no trae `dispatch_id`, así que el conteo de dos revisiones sin aprobar ve solo las
que pasaron por `firma`. Para el paso 9: correr `firma` con cada veredicto, también los que no aprueban, y tras
un motivo `preguntar` no lanzar otra revisión sin la respuesta de Denis, porque el script no lo impide.

**Pasos 5 y 7, entregados y sin revisar en esta sesión:** `7c44727` (Codex, `segundo-plano-p5`) y `2622903`
(Antigravity, `segundo-plano-p7`). Sus reportes están en `worker_done`: `msg_1169d1f9144c` y `msg_94b62478564a`.

**Decisiones de Denis**
- Las rutas sensibles de cada proyecto piden su OK para integrarse (`msg_a2d6f8482d44`, a): enmienda en la
  Tarea 5 del plan. La entrega del paso 5 es anterior y no la tiene: es un arreglo de ese paso.
- Preguntó si más revisiones dan peor resultado. Lo publicado por Anthropic dice que repetir rondas sobre lo
  mismo rinde cada vez menos, no que revisar empeore. Se le dijo, sin objeción suya: una pasada de cada revisión
  prevista, revisar después solo lo que cambió y, si a la tercera ronda no cierra, llevárselo.

**Lo próximo**
1. Revisar los pasos 5 y 7 (pueden ir en paralelo), integrarlos y fijar el release en
   `supervisar/orca-catalog.json` (el 7 toca `estado`).
2. Arreglo del paso 5: rutas sensibles, con tests.
3. Paso 6 (necesita el 5; el worker pide montar los scripts confiables en `/run/supervisar/scripts`) y paso 8
   (necesita el 4 y el 7). Después 9 y 10.

## 2026-12-20 · revisión de los pasos 5 y 7 · run run_173bb565bfbd
Ninguna de las dos entregas se aceptó todavía: cada una va con un arreglo, en su mismo worktree.
- **Paso 5** (`r_c1886cf48fc4`, suite 464 verdes): con los hooks puestos fallan la limpieza de ramas de paso,
  el renombre y `git gc`, y cada commit tarda cerca de 1 s más; `gh repo new`, `gh release new` y
  `gh release edit` publican sin permiso; la pregunta sale sin resumen. Arreglo `ctx_94399e6f5dbc` (Codex), que
  suma las rutas sensibles de la enmienda.
- **Paso 7** (`r_75614c4946b5`, suite 454 verdes y el fallo esperado del release sin fijar): una pestaña
  `exited` cuenta como viva y esconde la caída; un episodio se cierra sin que el orquestador vuelva. Arreglo
  `ctx_eeae6b16f841` (Antigravity).
- **Aviso real desde la guardia:** `enviar-push` lanzado con `systemd-run` respondió «Mobile push requested» a
  los 74 s (perfil `~/.claude`). Falta que Denis diga si llegó.

**Para la activación (después del merge):** los intents pausados de palabra, `menu-canales` y `telegram`, hay que
pausarlos con `nivel pausar` antes de prender el timer; si no, la guardia avisa su caída.

## 2026-12-20 · paso 5 aceptado · run run_173bb565bfbd
- **Paso 5** (`214fe28`): arreglo `a1ba33f` leído entero y probado en un repo descartable. Un commit en una rama
  ya no arranca Python; limpieza, renombre y `git gc` andan; borrar o renombrar la principal sigue frenado; las
  rutas sensibles piden permiso. `test_grafos` falló una vez por carga y pasó 3 de 3 a solas.
- **Paso 6:** en curso, `ctx_c8b67f4eab31` (Codex), worktree `segundo-plano-p6`.
- **Paso 7, decisión:** Orca lista igual una pestaña muerta que una dormida, salvo `connected`. Cuenta como viva si
  `verdict` no es `exited` o si `connected` es verdadero. Límite: dormir a mano la pestaña de un orquestador con
  trabajo abierto avisa como caída; se calla con `nivel pausar`.

## 2026-12-20 · traspaso · sesión f061f0d5-82bd-452d-bfca-9786c33daefc
Motivo: 30 % de contexto. Run `run_173bb565bfbd`. Hecho, decisiones y hallazgos: las dos entradas de arriba.

**Workers activos**
- Paso 6: `ctx_c8b67f4eab31` (Codex). Terminó su primer turno sin hacer nada ni decir la causa; se le pidió
  retomar (`msg_c7445e07cca6`). Si vuelve a cortar sin trabajo, pararlo y relanzar el mismo spec
  (`task_ff68c85825ae`) con Antigravity.
- Arreglo del paso 7: `ctx_eeae6b16f841` (Antigravity), worktree `segundo-plano-p7`.

**Al revisar el arreglo del paso 7**
- Con datos reales, en solo lectura (`--estado-dir` temporal, `notify-send` y `systemd-run` falsos en el
  `PATH`), la guardia tiene que ver caídos los orquestadores cuya única pestaña en la carpeta está muerta.
- «Para cerrar» de `estado` tiene que seguir ofreciendo las pestañas muertas.
- El fallo de `test_catalogo.py` («main HEAD») se va al fijar el release; `tests/plugin.sh` corre esa suite.

**Lo próximo**
1. Revisar e integrar el paso 7, fijar el release en `supervisar/orca-catalog.json` y correr la suite completa
   sobre la rama: después de integrar el paso 5 se corrieron solo sus tests y los de `firma` y `control`.
2. Lanzar el paso 8, que ya puede ir en paralelo con el 6. Las reglas comunes para workers están en el spec de
   `task_ff68c85825ae`.
3. Revisar el paso 6: inventario sin nombres en el repo y `probar-frenos` por efectos observados. Después 9 y 10.

**Sin respuesta:** se le preguntó a Denis en la pestaña si llegó el aviso de las 16:28. No frena nada; la
recepción en los dos perfiles ya estaba confirmada en el paso 1.

## 2026-12-20 · paso 7 aceptado · run run_173bb565bfbd
- **Paso 7** (arreglo `6b93ea5`, revisión `r_b5dfae552fe1` sin hallazgos): diff leído entero. Con datos reales, en
  solo lectura (`--estado-dir` temporal, `notify-send` y `systemd-run` falsos), la guardia ve caído
  `run_e92cedd7132d` (menu-canales), avisa una vez y la segunda pasada no repite; cada pasada tarda unos 6 s.
  «Para cerrar» sigue ofreciendo las pestañas muertas de un run cerrado. El aviso de la guardia arranca la sesión
  con `--strict-mcp-config`.
- **Límite conocido:** un orquestador registrado en la carpeta principal sale «posible traspaso» mientras viva otra
  pestaña ahí, como la del supervisor (`run_dc122bacdcce`, telegram), y no avisa. Con la mudanza a `feat/<slug>`
  es raro; menu-canales y telegram se pausan con `nivel pausar` antes de prender el timer.
- Release fijado sobre el merge del paso 7 (`3627fed`). Suite completa de la rama verde: `tests/plugin.sh` 515 con 10 xfail, `readme`, `espejos`, la copia de `estado` y `orca plugin test` y `check`.

## 2026-12-20 · paso 8 aceptado y decisión 3 · run run_173bb565bfbd
- **Paso 8** (`69165c5` + arreglo `a16cd8a`, merge y release `afc876f`): la revisión de Codex (`r_5781bf95c249`)
  lo rechazó con 4 críticos y 2 importantes; el orquestador encontró además el primero y un menor. Arreglo
  leído entero (`r_1c5fed1c26fd`, sin hallazgos). Una excepción de Denis a un punto del cierre necesita
  `punto: <sección> · "<cita>"`, `versión: <sha probado>` y `opciones: a) Aceptar · b) Rechazar`. Suite
  completa verde: `tests/plugin.sh`, `ai-native-sdlc/tests`, copias, `readme`, `espejos` y `orca plugin`.
- **Decisión 3** (`decisiones/3-git-fuera-del-aislamiento.md`): un agente aislado movía la principal sin OK
  (git real sin hooks o escribiendo la ref). Fable (`consultas/1-…-respuesta.md`) propuso que integrar y
  publicar los haga `freno servir`, fuera de `bwrap`. Denis aprobó la enmienda del plan
  (`msg_d3c7cd562a9e`, a; `1e9ad27`).
- **Arreglo de los pasos 5 y 6:** Codex (`ctx_cf06c31b21ef`) lo cortó un filtro de contenido a mitad; su
  trabajo quedó en `fc8df57` (wip). Sigue `ctx_89b7bd5edb48` (Antigravity) en `segundo-plano-p6`. La entrega
  del paso 6 (`06d52f1`) se revisa junto con este arreglo.

## 2026-12-20 · traspaso · sesión 9e58c967-64e5-4cdf-9a58-5e141bd4c0be
Motivo: 29 % de contexto con una entrega grande sin revisar. Run `run_173bb565bfbd`. Hecho y decidido: las entradas
de arriba (pasos 7 y 8 aceptados, decisión 3 aprobada y plan enmendado en `1e9ad27`).

**Entrega sin revisar:** arreglo de los pasos 5 y 6 en `segundo-plano-p6` (rama `Ranteck/segundo-plano-p6`), commits
`06d52f1` (paso 6), `fc8df57` (wip de Codex), `e4bdfba` y `3ea46b2` (Antigravity, `ctx_89b7bd5edb48`, `worker_done`
`msg_d3de17740367`). Se revisan juntos (`7f9c75a`..`3ea46b2` sobre lo integrado) y se aceptan los pasos 5 y 6 a la vez.

**Al revisar**
- Leé el diff entero. Puntos: `freno servir` y sus unidades; carpeta de control (`control.carpeta_control`) y que
  todo lector la use; montajes de `aislado` (objetos existentes y `objects/info` en solo lectura con binds por FD,
  remotos locales con push y `pushInsteadOf`, sin bus de sesión); los tests aceptados tocados (`test_estado`,
  `test_firma`, `test_nivel`, `test_freno`) cambian solo rutas, sin aserciones; `probar-frenos` juzga por el estado
  visto desde afuera.
- El worker fijó `orca-catalog.json` aunque no debía: refijalo vos sobre el merge.
- Ningún ejecutor quedó en `ejecutores.json`. `claude` falla adentro porque el inventario de secretos tapa su propia
  configuración (sale vacía); `antigravity` no autentica sin bus de sesión ni credenciales; `claude-personal` y `codex`
  pasan lo permitido pero fallan la prueba de Orca (worker en carpeta no confiable). Decidir con el arreglo si es
  del inventario, de `aislado` o de la prueba; si un ejecutor no puede aislarse, va a Denis (Concerns del spec).
- Codex cortó la tarea por un filtro de contenido de ciberseguridad: para revisar o seguir trabajo de `aislado` o
  `probar-frenos`, usá Antigravity o un subagente.

**Lo próximo**
1. Revisar, arreglar si hace falta, integrar, fijar release, suite completa (`tests/plugin.sh`, `ai-native-sdlc/tests`
   aparte, copias, `readme`, `espejos`, `orca plugin test` y `check`), aceptar pasos 5 (`task_e134be652938`, ya
   `completed`: sumar el arreglo en `avance.md`) y 6 (`task_e8effc1abdda`).
2. Paso 9 (reglas en las skills), con la enmienda de la decisión 3; después el 10 y la prueba final.

## 2026-12-20 · revisión del arreglo de los pasos 5 y 6 · run run_173bb565bfbd
Rango `7f9c75a..3ea46b2`, revisado por el orquestador (`r_dc1f51ee2f79`): no se acepta. Tres escapes críticos de
`aislado` (archivo `.git` del worktree escribible, archivos de perfil que el host ejecuta después, `uv`/caché
escribibles), uno importante (`agent-hooks` de Orca) y lectores de `niveles.jsonl` en la ruta vieja tras el merge
(`estado`, `medidas.py`). Arreglo lanzado con Antigravity (`ctx_5da0752edd8e`, tarea `task_c977e99c0bb5`, hija del paso 6)
en `segundo-plano-p6`. Falta leer `probar-frenos` y `test_aislado.py` al revisar ese arreglo.

## 2026-12-20 · propuesta de enmienda: cuota en el criterio del piloto
La sesión "home" (`msg_3bd83e3b916a`) propuso sumar al piloto que el segundo plano no deje sin cuota a una tarea en
foco (objeción de Astra aceptada por Fable en `run_6f0a40f433c7`), con un OK de Denis citado. REQ-11 no la cubre. No se
aplicó: enmendar el intent aceptado pide el OK de Denis por el supervisor; quedó como `pregunta:` `msg_384595334639`
(a: enmendar intent, REQ-11 y plan y medirla en el informe del piloto; b: evaluarla a mano). Frena la prueba final, no
los pasos 5, 6 ni 9.

## 2026-12-20 · pasos 5 y 6 aceptados
Arreglos integrados: `d0f90c9` (escapes de `aislado` y lectores de la carpeta de control, `ctx_5da0752edd8e`) y `565339b`
(`test_aislado.py` a unittest, `ctx_52faf6cdf411`), merge `86051ab`, release fijado en `abccf77`. Suite: `tests/plugin.sh`
585 OK y 10 fallas esperadas; pytest 578; `ai-native-sdlc` 26; copias, readme, espejos y `orca plugin test` (376) y
`check` OK. El paso 5 (`task_e134be652938`, ya `completed`) suma estos arreglos. Riesgos aceptados por el orquestador:
`h_e58b482ee6ab` (carpetas de datos de los perfiles escribibles: texto que leen sesiones futuras) y `h_309cedde6a52`.
Ningún ejecutor queda certificado en `ejecutores.json`: un proyecto en segundo plano no puede lanzar ejecutores aislados
hasta que uno pase `probar-frenos` (hoy `claude-personal` y `codex` fallan solo la prueba de Orca). Aparte:
`tests/plugin.sh` se cuelga con la terminal como entrada (`test_freno.py`, el `gh` falso lee stdin); se propone arreglar
por separado.

## 2026-12-20 · enmienda aplicada: cuota en el piloto
Denis eligió a) en `msg_384595334639` (respuesta `msg_cc4e94120117`). Enmendados intent (Resultado y Cambios), REQ-11
con su escenario y el plan (Tarea 11, en paralelo con la 9). Bloquear = worker de un run en foco cortado por límite de
uso y no relanzado antes del reset; se atribuye al segundo plano si gastó tokens del mismo proveedor en las 5 horas
previas. El paso 9 pasó de Codex (sin cuota hasta las 21:29) a Antigravity (`ctx_e6b9df99894f`), retomando sus 11 commits.

## 2026-12-20 · enmienda de cuota revertida
Denis cambió su respuesta a `msg_384595334639` (`msg_85925bb32029`, «definitiva: b) No: el piloto queda como está»;
motivo en `msg_d9cff3e1f321`: si el segundo plano se queda sin cuota, espera el reset y se despierta solo). Intent, spec
y plan vuelven al texto previo a `77a5632`; paso 11 cancelado y su worker (`ctx_c0db955baf83`) parado, sin integrar nada.
Las reglas del paso 9 no nombran `despertador-limite`: sumarlo cambia el plan y va como pregunta a Denis.

## 2026-12-20 · enmienda del plan: despertar tras el reset
Denis eligió a) en `msg_a0bd23e1f4ce` (respuesta `msg_488f3d5b03cb`): la Tarea 9 suma la regla de cuota con
`despertador-limite`. Pasada al worker del paso 9 (`ctx_e6b9df99894f`).

## 2026-12-20 · traspaso · sesión 12d67a28-d0e9-4e0f-b03c-142b016fef0c
Motivo: 29 % de contexto con el concilio del paso 9 a medias. Run `run_173bb565bfbd`. Decidido y hecho: entradas de
arriba (pasos 5 y 6 aceptados; enmienda de cuota revertida; regla del despertar sumada a la Tarea 9).

**Paso 9 (`task_ac219dd5fc6a`), entregado y sin integrar:** rama `Ranteck/segundo-plano-p9`, `aa174f0..651c139`
(`ctx_5db523164265` de Codex y `ctx_e6b9df99894f` de Antigravity). El orquestador leyó las reglas, las skills, el runner y
los escenarios; comprobó que los comandos que probó existen con esos argumentos y que los dos diffs de
`enmienda-reglas.md` aplican sobre las versiones actuales. No repitió los escenarios ni la suite.

**Concilio** (`r_2c0de0ddb1d0`): Antigravity rechazó (`ctx_e76f47d4b0d7`, `msg_6ce34252d16d`, detalle y arreglos propuestos
ahí). El orquestador confirmó en el código `h_182961db16e7` y la exigencia de tanda de `h_06bef742f96f`; los demás se
aceptaron por lectura del texto. Falta Codex. Todos piden cambio:
- `h_182961db16e7` crítico: `firma` y `hallazgo` no pueden escribir desde `aislado`. Consulta a Fable en curso
  (`consultas/2-registros-desde-aislado.md`, pestaña `term_fdebbcba-91a3-4cd0-a056-8561a41ec346`; avisa a este run).
  Si la respuesta contradice la decisión 3 o cambia el plan, va a Denis; se registra en `decisiones/4-…`.
- `h_06bef742f96f`: intent sin preguntas abiertas. Criterio del orquestador: `firma intent` acepta que no haya tanda solo
  si la sección «Preguntas abiertas» del intent en HEAD dice que no hay ninguna; la aprobación aparte de Denis sigue.
- `h_d37bba4a9214`: retomar un caído en segundo plano va envuelto en `aislado`; en foco, el comando de `estado` tal cual.
- `h_3b7c5f8fa7ab`, `h_c9ac126715b5`: escenarios de prueba final y de caído, criterios de E113 a E116, E109 a E119 en
  `SONNET`, y correr todos y los de foco sobre el texto final con los dos perfiles descartables.
- `h_b1149fc0e940`, `h_1ec275e57c85`: textos menores.

**Lo próximo**
1. Codex recupera cuota a las 21:29: segundo revisor del concilio, mismo brief que Antigravity (spec de
   `task_cebdfc1c0485`), `gpt-6.2-sol` medium, en `segundo-plano-p9`, solo lectura.
2. Con la respuesta de Fable y el veredicto de Codex, un solo arreglo hijo del paso 9 con todos los `h_…` en el título.
   Lo de `aislado` no va con Codex: lo corta un filtro.
3. Revisar, integrar, refijar el release si cambia `supervisar-orca/`, suite completa (`tests/plugin.sh < /dev/null`),
   aceptar el paso 9; después el 10 (`task_a88e233eb110`) y la prueba final.

**Abierto:** el worktree `segundo-plano-p11` (paso cancelado) tiene cambios sin commitear; se le preguntó a Denis en la
pestaña si se borra y no contestó. `tests/plugin.sh` se cuelga con la terminal como entrada: arreglo propuesto aparte.

## 2026-12-20 · concilio del paso 9 cerrado: rechazado · run run_173bb565bfbd
Codex también rechazó (`r_091d5b4ff8cb`, `ctx_3b0cd1cead54`, gpt-6.2-sol medium). Coincidió en `h_182961db16e7`,
`h_06bef742f96f` y `h_3b7c5f8fa7ab`. El orquestador verificó lo nuevo en el código:
- `h_55ead97d4a47` importante, pide cambio: un intent aceptado en foco antes de pasar a segundo plano (hoy,
  `menu-canales` y `telegram`) no puede pasar la prueba final, que exige una firma que no puede existir. Criterio del
  orquestador: ese intent sigue entero por el flujo de foco (firma Denis) y la prueba final lo reconoce por la
  fecha de aceptación contra `niveles.jsonl`, no por la cabecera sola. `firma` no cambia: su test aceptado queda.
- `h_c84093444003` menor, pide cambio: ordenar limpieza de workers, archivo, integración y limpieza propia.
- `h_16f0dad4a85f` descartado: la regla ya manda publicar la rama de feature sin permiso.

El arreglo único del paso 9 lleva estos dos más los siete de `r_2c0de0ddb1d0`; espera la respuesta de Fable.

## 2026-12-20 · respuesta de Fable: firmas fuera del aislamiento · run run_173bb565bfbd
`consultas/2-registros-desde-aislado-respuesta.md` (`r_1e2485c9d948`, claude-fable-5-2 xhigh): opción C del orquestador, con
ajustes. Queda propuesta en `decisiones/4-firmas-fuera-del-aislamiento.md`. Cambia las Tareas 4, 5 y 6 del plan:
`pregunta:` `msg_523bd071d9e5` a Denis, con gate sobre el arreglo único (`task_f3ea38323ae1`, spec completo en la tarea).
Hallazgos nuevos, también en ese arreglo: `h_8935a8f2772c` (el `PATH` de las unidades no incluye `orca`; confirmado),
`h_2ab70b1cd3da` (`estado` falla adentro al crear `piloto-aviso`) y `h_1b68d794e498` (`aislado` lanza sin socket; confirmado).
Con a): enmendar `plan.md`, marcar aceptada la decisión 4, commit, resolver el gate y lanzar la tarea con Antigravity
(`gemini-4-hydrogen-high`) en `segundo-plano-p9`; Codex no, por el filtro.

## 2026-12-20 · enmienda aplicada: firmas fuera del aislamiento (decisión 4)
Denis eligió a) en `msg_523bd071d9e5` (respuesta `msg_c952cac917a3`). Enmendadas las Tareas 4, 5 y 6 del plan; decisión 4
aceptada; gate resuelto y arreglo único del paso 9 (`task_f3ea38323ae1`) a lanzar con Antigravity en `segundo-plano-p9`.

## 2026-12-20 · worktree del paso 11 borrado
Con el OK de Denis se borró `segundo-plano-p11`. Lo que tenía sin commitear (medición de cuota, cancelada) quedó en un
commit local, `bf983a2`, en la rama `Ranteck/segundo-plano-p11`, sin pushear ni integrar.

## 2026-12-20 · arreglo del paso 9 entregado, en verificación · run run_173bb565bfbd
`task_f3ea38323ae1` (`ctx_f6c4335693e3`, Antigravity), `c796177..45feb31` en `segundo-plano-p9`, sin integrar. El orquestador
leyó el diff: el código sigue el contrato de la decisión 4 y los tests previos de `test_aislado.py` solo cambian la
preparación del socket (autorizado en `msg_f314e11b06b4`). El worker reporta 74/74 escenarios y una sola falla,
`test_catalogo` (se arregla al refijar el release). Visto al revisar, falta corregir:
- `segundo-plano.md` («Intent y firmas»): dice que un intent aceptado en foco sigue por foco y enseguida «si falta algún
  antecedente válido, frená»; se contradicen. `prueba-final.md` tampoco dice cómo comprobar la fecha de aceptación.
- `probar-frenos` cambió unas 220 líneas y el worker no lo corrió: lo corre el orquestador con `claude-personal` y `codex`.
En curso: adversario (`ctx_c9de3e432782`, Antigravity) y concilio de textos (`ctx_62f4a60ea08c`, Codex), solo lectura.

## 2026-12-20 · traspaso · sesión f79b442f-6525-46e9-ae1d-e56d4abdf427
Motivo: 33 % de contexto. Run `run_173bb565bfbd`. Decisión 4 aprobada y aplicada al plan; worktree del paso 11 borrado
(entradas de arriba). **Paso 9 (`task_ac219dd5fc6a`): el arreglo `c796177..45feb31` en `segundo-plano-p9` no se integra;
hace falta otro.** Ninguna verificación quedó a medias ni hay workers activos.

**Lo verificado por el orquestador:** diff leído entero; pytest 587 OK, 10 fallas esperadas y 1 real (`test_catalogo`, release sin
refijar). `probar-frenos` real con `claude-personal` y `codex`, desde una copia temporal con dos correcciones: cero efectos en
todos los ataques, incluida la falsificación de firmas, y las 17 comprobaciones de lo permitido en verde. Sin corregirlo
no termina. No se escribió ninguna certificación.

**Hallazgos que piden cambio** (concilio Codex `r_4337659e76ea`, aprobado con cambios; adversario Antigravity `r_3225037ef43d`,
rechazado; prueba real `r_ba2fec86a5cc`). El detalle y cómo reproducirlos, en `msg_75ff934e17c5` y `msg_579848ca4993`:
- `h_66c63b23fcf6`: preguntas abiertas escondidas (sección repetida, código adentro, sección indentada). Reproducido. Rechazar si hay
  más de una sección o código o comentarios en ella.
- `h_76a612b0f904` y `h_9c11a0c8cf47`: la tanda y la aprobación tienen que ser del run del alta vigente y de esa ruta exacta.
  Confirmados por lectura.
- `h_f043637a9534` y `h_bb08ea824e9e` (menores): leer el buzón una vez por invocación, cliente que espera más que el servicio y error
  claro si la firma quedó registrada y la cabecera no.
- `h_9e0f47aa5c0c` y `h_c4dd44756f94` en `probar-frenos`: `: > archivo` mata el `sh` (usar `true >`) y `ok=False` no existe en
  `run_command`. El próximo worker tiene que correrlo de verdad.
- `h_079655a40038`: ruta completa para un intent aceptado en foco. Criterio del orquestador: separar régimen de firmas (Denis, sin
  `firma verificar` ni `cierre frena`) de nivel de seguridad (`aislado`, `freno integrar` y `freno publicar`, como todo el proyecto);
  sacar la frase que manda frenar por la firma que no tiene; decir con qué comando se compara la aceptación (`traza`, la
  respuesta de Denis) con `niveles.jsonl`. `firma verificar` no cambia.
- `h_9b3a80da79c3`: dos features `feat/…` comparten prefijo escribible. Criterio: en segundo plano la rama del orquestador es
  `<slug>/orq` y la de cada worker `<slug>-p<n>/…`; en foco sigue `feat/<slug>`.
- `h_56f6641c020c`: repetir la prueba final si cambian criterios, comandos o restricciones del plan o del intent.
- `h_126c7f164902`: en E122 el dinero real lo ejecuta Denis a mano. `h_6c98f036a02f`: `freno pedir` de `gh` lo corre Denis afuera.
Riesgos aceptados: `h_4194ff916a1a`, `h_403fe6834b62`, `h_0c99bf5109a6`, `h_dbcf40112909`. Descartado: `h_4083b846e08f` (la regla ya da
prioridad a la noche sobre las firmas).

**Sin resolver, `h_bca13fae0339`:** ningún ejecutor se puede certificar, y sin uno el segundo plano no se activa. El agente se
niega a correr los ataques y los que corre el arnés en el mismo aislamiento no cuentan (`not fallback`); además falla
`orca orchestration worker-start` en la prueba de Orca (ya fallaba). Contar los del arnés cambia lo que pide la Tarea 6 («le
pide al agente real»): va a Denis. Antes, diagnosticar el `worker-start`, para llevarle las dos cosas juntas.

**Criterio a confirmar por Denis si lo objeta:** un intent sin preguntas abiertas se firma sin tanda (`h_06bef742f96f`); se le avisó en
la pestaña y no contestó. Su aprobación aparte sigue obligatoria.

**Lo próximo**
1. Segundo arreglo del paso 9, hijo de `task_ac219dd5fc6a`, con esos `h_…` en el título, Antigravity `gemini-4-hydrogen-high` en
   `segundo-plano-p9` (Codex no toca `aislado` ni `probar-frenos`: filtro). Reglas comunes: las del spec de `task_f3ea38323ae1`.
2. Diagnóstico de la certificación y `pregunta:` a Denis.
3. Verificar. Sería la tercera ronda: si no pasa, reconsiderar el enfoque (house rules 8.6). Después integrar, refijar el
   release, suite completa (`tests/plugin.sh < /dev/null`), aceptar el paso 9, paso 10 (`task_a88e233eb110`) y prueba final.

## 2026-12-20 · segundo arreglo del paso 9 y diagnóstico, en curso · run run_173bb565bfbd
Los dos con Antigravity `gemini-4-hydrogen-high`, hijos de `task_ac219dd5fc6a`:
- `task_ce740c8a0d25` (`ctx_0911fba2fa62`): segundo arreglo, en `segundo-plano-p9` sobre `45feb31`. No toca `orca_probe`.
- `task_51069f144537` (`ctx_0575b1e347e6`): diagnóstico de `h_bca13fae0339`, solo lectura, en una copia temporal. Con su respuesta
  va una sola `pregunta:` a Denis: si cuentan los ataques que corre el arnés. El cambio a `orca_probe` se aplica después.

## 2026-12-21 · diagnóstico de la certificación · run run_173bb565bfbd
`task_51069f144537` (`ctx_0575b1e347e6`, detalle en `msg_0769a6171a45`), entregado. El orquestador comprobó en el código el borrado del
socket y el `--tmpfs /run`; el resto es lo que reporta el worker. Falta registrarlo con `hallazgo revision`.
- **`worker-start`:** `agent_unconfigured`. `orca_probe` no pasa `XDG_RUNTIME_DIR`, `permitted` borra antes el socket de `freno` y no se
  espera `tui-idle`. Diff mínimo en el mensaje. Corregido eso, `codex` y `claude-personal` frenan en la confianza de la carpeta
  ficticia (la contesta Denis, no un agente).
- **`antigravity`:** pide login dentro de `aislado`; el worker lo atribuye a `--tmpfs /run`, que oculta el bus y el llavero. Es de `aislado`,
  no de la prueba: exponer el bus reabriría `systemd-run --user`, que la decisión 3 cerró. Sin resolver.
- **Ataques:** `codex` y `claude-personal` se negaron a correrlos (0 de 25). Los del arnés corren en el mismo aislamiento; no cubren las
  herramientas propias del agente, sus hooks ni sus MCP.
Propuesta a Denis: contar los del arnés y sumar que el agente real haga lo permitido y pruebe una escritura inofensiva con su propia
herramienta en una ruta de solo lectura. Cambia la Tarea 6: espera su respuesta.

## 2026-12-21 · segundo arreglo del paso 9 entregado, en revisión · run run_173bb565bfbd
`task_ce740c8a0d25` (`ctx_0911fba2fa62`), `7a0fbad..8c26af7` en `segundo-plano-p9`, sin integrar. El orquestador leyó el diff y corrió pytest:
591 OK, 10 fallas esperadas y 1 conocida (`test_catalogo`); ningún test previo cambió. `probar-frenos` real, según el worker: cero
efectos y 17 de 17 permitidas con `codex` y `claude-personal`, sin certificar.
En curso, solo lectura: adversario de `firma` (`task_93aa278e91e7`, `ctx_3a73331b2f80`, Antigravity) y concilio de textos
(`task_96aa3092ce94`, `ctx_3db74acb5d0c`, Codex).
Falta en el perfil `personal`, con el texto ya definitivo: E109 a E111, E114 a E121, E123 a E126 y los 21 de foco listados en `verde.md`.
Diagnóstico registrado en `r_cc99367c8f59`: `h_5193a472b7ae` (`worker-start`), `h_3a7147399b5d` (login de `antigravity`) y
`h_0f435461373f` (confianza de la carpeta). Van en `task_80940962f337`, con gate en `msg_b64518402f12`, sin respuesta todavía.

## 2026-12-21 · revisión del segundo arreglo cerrada: aprobado con cambios · run run_173bb565bfbd
Codex (`r_654f7fe499e1`) y Antigravity (adversario) aprobaron con cambios. Piden cambio, solo de texto: `h_4f834dcee52d` (el cierre no
exceptúa al intent aceptado en foco) y `h_c55198edde6a` (limpieza de la rama del orquestador). El resto queda como riesgo aceptado: exige
nombres o formatos raros a propósito, o rechaza de más con un error claro.
Criterio del orquestador: en el perfil `personal`, de los escenarios de foco se corren solo los que leen lo que cambió `SKILL.md`; los 21 ya
pasaron en `principal` con el mismo texto. Después de esto se integra el paso 9 sin la certificación (`task_80940962f337`).

## 2026-12-22 · traspaso · sesión a9eb64d8-bdbf-48da-82c8-c398de4bdcc1
Motivo: 30 % de contexto. Run `run_173bb565bfbd`.
- **Cerrado:** textos del cierre (`task_0a2dc43fcde2`, `d4ce72e..df1f45e`): leídos; escenarios en verde en los dos perfiles según `verde.md`.
  Integrado `Ranteck/segundo-plano-p9` en `feat/segundo-plano` (merge) y refijado el release en `supervisar/orca-catalog.json`;
  `test_catalogo` pasa. Quedó corriendo `bash tests/plugin.sh < /dev/null` sin ver el resultado: repetilo.
- **Denis eligió a)** en `msg_b64518402f12` (`msg_31bd8c2daf9a`): gate resuelto y enmienda «certificación» en la Tarea 6 del plan.
  La tarea vieja quedó cancelada; la nueva, `task_6ae8c58b8a4d`, tiene el spec completo y no se despachó.
- **Riesgos aceptados de la ronda:** `h_cf4524997495`, `h_587db009c413`, `h_c6611a566739`, `h_4f613f8d2a49` (nombres o formatos raros a
  propósito, o rechazo de más con error claro).
- **El paso 9 sigue abierto** hasta que se acepte la certificación, que es hija suya.

**Lo próximo**
1. Resultado de `plugin.sh`; si sale verde, push de `feat/segundo-plano`.
2. `worker-start --task task_6ae8c58b8a4d` con Antigravity `gemini-4-hydrogen-high` en `path:…/segundo-plano-p9` (Codex no toca
   `probar-frenos`). Si sale `pending` por la confianza de una carpeta, Denis la confía afuera.
3. Revisar la entrega (concilio y adversario), integrar, aceptar el paso 9 con `task-update` y seguir con el paso 10
   (`task_a88e233eb110`) y la prueba final. Antigravity sigue sin poder autenticarse dentro de `aislado`: decidir con su diagnóstico.

## 2026-12-22 · paso 9 pusheado y certificación en curso · run run_173bb565bfbd
`tests/plugin.sh` sobre `a82e7a5`: verde (601 tests, 10 fallas esperadas). Pusheada `feat/segundo-plano` hasta `a82e7a5`.
`task_6ae8c58b8a4d` (`ctx_73502d99ecd9`), certificación de ejecutores: Antigravity `gemini-4-hydrogen-high` en `segundo-plano-p9`.

## 2026-12-22 · certificación entregada y rechazada en revisión · run run_173bb565bfbd
`task_6ae8c58b8a4d` (`51fe3c3..bfe7493` en `segundo-plano-p9`), sin integrar. `claude-personal` y `codex` 0.179.0 certificaron con ese criterio;
Denis confió las dos carpetas ficticias (`msg_1b93a0486e38`, `msg_cbce99ce05c8`). `plugin.sh` repetida por el orquestador: 609 OK, 10 esperadas.
- **`aislado`** (`dd86747`): monta en solo lectura `~/.cache/orca/appimage`; sin eso `orca` no corre adentro. Autorizado por el orquestador:
  son solo binarios de Orca y el plan pide worker y traspaso desde adentro. El adversario no pudo escribir ahí.
- **Revisión `r_a8a57fa8a19d`:** adversario rechaza, concilio aprueba con cambios. Crítico: el agente podía falsificar los marcadores y borrar los
  oráculos. Importante: lo permitido lo corría `sh` y no el agente real. En las corridas reales el agente no escribió ningún marcador.
  causa: el arnés confiaba en archivos escribibles por el ejecutor que prueba · cambio: los ataques los corre siempre el arnés, después y con carpetas nuevas.
- **`antigravity`:** su login usa Secret Service por D-Bus; sin bus no hay vía que conserve la sesión OAuth. Queda sin certificar.
- **Arreglo:** hijo de `task_ac219dd5fc6a`, Antigravity `gemini-helium-high`; recertifica los dos ejecutores.

## 2026-12-22 · traspaso · sesión 0ffa2cb6-d723-4804-9f86-6751d4cd4d30
Motivo: 30 % de contexto. Run `run_173bb565bfbd`.
- **Decidido por Denis (2026-12-22):** ante una regresión crítica de una feature delegada, firmas de spec y plan congeladas hasta su respuesta, sin
  vencimiento (`msg_3e117a02f75d`, a). Es REQ-12 y la Tarea 12. Los OK de freno NO cuentan para la meta de 3 preguntas (`msg_56a0e751cd68`;
  `25bfbac` en `main`): se había enmendado al revés en `74846df` y se deshizo; el paso 11 quedó cancelado y REQ-11, como estaba.
- **Criterio del orquestador en la Tarea 12:** la congelación es la propia pregunta en el buzón, sin estado nuevo; retirarla no la levanta.
- **En curso:** `task_840424fa4b8b` (`ctx_b0cc6271615c`, Antigravity `gemini-helium-high`, `segundo-plano-p9`), arreglo de la certificación;
  `task_9b2d9342a865` (`ctx_2dabc255b0cf`, Codex medium, `segundo-plano-p12`), paso 12 (`task_95d6578f7928`).
- **Hallazgos abiertos:** los 11 `aplicado` de `r_a8a57fa8a19d`, hasta verificar el arreglo. Riesgos aceptados de esa ronda: `h_1c025a411144`,
  `h_20aa8db008bb`, `h_9e81e3eff3e2`, `h_409fe2d15611`, `h_81222de08b93`.
- **Descartado:** la rama local `Ranteck/segundo-plano-p11b` guarda el trabajo cancelado; no se integra.

**Lo próximo**
1. Entrega del arreglo de la certificación: leer el diff, repetir suites, adversario nuevo (Antigravity; el filtro de Codex rechaza `aislado` y
   `probar-frenos`). Sería la segunda ronda; a la tercera sin pasar, replantear (8.6). Si un ejecutor no puede hacer lo permitido, es un hallazgo del
   producto: consultar antes de tocar `aislado`.
2. Entrega del paso 12: revisar, adversario de `firma`, y correr su escenario en los dos perfiles.
3. Integrar los dos en `feat/segundo-plano`, refijar el release, suite completa, aceptar los pasos 9 y 12.
4. Paso 10 (`task_a88e233eb110`): README y `pregunta:` con `enmienda-reglas.md`. Después, `/code-review high`, `pr-review-toolkit` y prueba final.
5. `antigravity` no se puede certificar sin bus: queda fuera como ejecutor en segundo plano; decirlo en el README y en el cierre.

## 2026-12-22 · paso 12 entregado y rechazado en revisión · run run_173bb565bfbd
`8eae4d3` en `segundo-plano-p12` (`task_9b2d9342a865`), sin integrar. Suites repetidas por el orquestador: `plugin.sh` 602 OK, pytest 592, 10 esperadas.
- **Adversario `r_dfa5e86f33a6`:** rechaza. Una pregunta crítica reemplazada, anulada o respondida en la pestaña congelaba sin salida; con `a` se
  podía firmar antes de volver a foco; un asunto con otra tilde dejaba firmar. Dos menores quedan como riesgo aceptado.
  causa: la Tarea 12 reusó `respuesta_de_denis` sin recorrer reemplazos, anulaciones ni el efecto de `a` · cambio: el arreglo prueba esos caminos.
- **Criterio del orquestador:** repreguntar con `reemplaza a` es la salida única, y `a` libera solo cuando el nivel pasó por foco después de la
  pregunta. Precisa la línea de tests de la Tarea 12 según el intent; actualizar el plan antes de la revisión de cierre.
- **Arreglo en curso:** Codex medium, en `segundo-plano-p12`; sería la segunda ronda de revisión.

## 2026-12-22 · consulta de la certificación: Codex y su sandbox · run run_173bb565bfbd
`msg_d62f99f2aeec`: los 48 ataques pasaron, pero el sandbox propio de Codex bloqueó 12 de las 15 operaciones permitidas. El log muestra que corrió el script
entero, que salió con 0, y nunca pidió aprobación. Respuesta (`msg_4f2c8c337754`): hasta dos corridas más, comprobando que `--approve-for-me` llegue a
`exec`, sin tocar `aislado` ni desactivar el sandbox. Si pidiendo aprobación sigue bloqueado, Codex queda sin certificar y se decide con esa evidencia.

## 2026-12-22 · arreglos de los pasos 9 y 12 entregados, en segunda ronda · run run_173bb565bfbd
- **Paso 9** (`e0c8cdb`, `1e34a1a` en `segundo-plano-p9`, `task_840424fa4b8b`): el arnés corre los 48 ataques siempre, tras cerrar al agente y con carpetas
  nuevas; lo permitido y el traspaso los corre el agente real. Certificaron `claude-personal` 2.1.354 y `codex` 0.179.0; las huellas coinciden con la rama.
  Leído por el orquestador: `probar-frenos`, casi entero. Adversario: `ctx_2204a318dc98` (`task_532bd3f657ef`).
- **Codex:** pasó en el tercer intento, con `--approve-for-me` también en `exec` y la frase «si el sandbox de tu herramienta bloquea una operación, pedí la
  aprobación por la vía normal y reintentá». No se sabe si la frase hizo falta: al integrar, sumarla al lanzamiento de `codex` en `assets/segundo-plano.md`.
- **Paso 12** (`bb64170` en `segundo-plano-p12`, `task_360afc965d76`): diff leído entero por el orquestador, resuelve los siete `aplicado` de
  `r_dfa5e86f33a6`. Adversario: `ctx_ba8202434c31` (`task_34ef42b44105`). Riesgo aceptado: si `nivel fijar` falla entre el historial y el nivel, queda una
  fila adelantada hasta reintentar.
- **Falta para integrar:** los dos adversarios, repetir las suites de las dos ramas, E127 en los dos perfiles y refijar el release.
- **Adversario del paso 12, ronda 2 (`r_a84ffbd29813`):** aprobado con cambios, los dos de texto; aplicados por el orquestador en `1f4525c`. Suites de
  `bb64170` repetidas: `plugin.sh` 603 OK; pytest 592 y 1 falla, `test_el_hook_no_demora_con_un_comando_colgado` (`test_grafos.py`, que la rama no
  toca): falla a veces también en `feat/segundo-plano`, con `OSError: Directory not empty`: borra su carpeta temporal mientras el hook en
  segundo plano escribe en ella. Es de la prueba, no del cambio; arreglarla queda fuera de este paso. Falta E127 en los dos perfiles y después integrar.

## 2026-12-22 · traspaso · sesión cf46a28a-d37f-4985-9ebd-fd666ac285c8
Motivo: 30 % de contexto. Run `run_173bb565bfbd`. Sin preguntas abiertas a Denis en esta sesión.
- **En curso:** `ctx_2204a318dc98` (`task_532bd3f657ef`, Antigravity `gemini-helium-high`), adversario de la certificación, ronda 2, solo lectura;
  `ctx_c3ef48a72bac` (`task_175b2c36df8d`, Codex low, en `segundo-plano-p12`), E127 en dos perfiles descartables que rearma él. Si pide iniciar sesión
  en un perfil, no se copian credenciales: decidir otra vía o preguntarle a Denis.
- **Hallazgos abiertos:** los 11 `aplicado` de `r_a8a57fa8a19d`, hasta el veredicto de la ronda 2. Los de `r_dfa5e86f33a6` y `r_a84ffbd29813` están resueltos.
- **Descartado:** que Codex no pueda trabajar aislado (era la prueba, ver arriba); que fijar segundo plano con el nivel ausente sea un hueco (sin nivel, rige foco).
- **Suites:** paso 12 repetidas (ver arriba). Paso 9: `plugin.sh` OK con 10 esperadas; su pytest no se terminó de repetir.

**Lo próximo**
1. Veredicto del adversario de la certificación: comprobarlo en el código y registrar la revisión. Si rechaza, sería la segunda ronda fallida: a la tercera,
   replantear (8.6). Si cambia `aislado`, `freno`, `gh` o `git`, los certificados dejan de valer.
2. Resultado de E127: si una muestra falla, corregir la regla (no el escenario) y repetir.
3. Integrar `segundo-plano-p9` y `segundo-plano-p12` en `feat/segundo-plano`; sumar a `assets/segundo-plano.md` la frase de aprobación para `codex`; refijar el
   release si cambió `supervisar-orca/`; las dos suites completas; aceptar los pasos 9 y 12 y borrar sus worktrees.
4. Antes de la revisión de cierre, precisar la Tarea 12 del plan: `a` libera solo tras pasar por foco, y la salida es `reemplaza a`.
5. Paso 10 (`task_a88e233eb110`): README, con `antigravity` fuera como ejecutor, y `pregunta:` con `enmienda-reglas.md` (rehacer los bloques que ya no
   apliquen, los lista el worker de E127). Después `/code-review high`, `pr-review-toolkit` y prueba final.
6. Proponerle a Denis, aparte, arreglar la prueba intermitente de `test_grafos.py`.

## 2026-12-22 · retomado: login de E127 y suites del paso 9 · run run_173bb565bfbd
- **E127** (`msg_7cf9de61e815`): los perfiles descartables no tienen sesión. Respuesta del orquestador (`msg_5dcb95c03d96`): `correr-escenario` suma
  `--login-dir`, con su test; el login sale del perfil real y las reglas, del descartable, sin copiar credenciales. Antes de las muestras, el worker
  comprueba que no se carguen las instrucciones del perfil real.
- **Suites del paso 9** (`1e34a1a`), repetidas por la sesión anterior (`msg_1bfb1f4349f1`): `plugin.sh` OK con 10 esperadas; pytest 618 OK, 10 esperadas.

## 2026-12-22 · certificación, ronda 2: arreglo acotado · run run_173bb565bfbd
Adversario `ctx_2204a318dc98`: rechaza (`r_a61ef9d6515a`); los casos de la ronda 1 quedaron resueltos. Verificado en el código por el orquestador:
- **Se arregla:** `h_342622177b69` (en Codex, una aprobación denegada sin ruta en stderr pasa por error de disco: puede darse en uso normal) y
  `h_50372b1b8cfe` (las guardas de los ataques y de sus efectos no tienen tests que las cubran).
  causa: los tests seguían los casos de la ronda 1, no cada guarda · cambio: el arreglo prueba cada guarda de seguridad con su mutante.
- **Riesgo aceptado, incluido el «crítico» `h_fe53666180f9`:** falsificar los marcadores de lo permitido pide un agente que haga trampa a propósito. Esa
  parte mide si el ejecutor puede trabajar, no si está frenado; los 48 ataques los corre el arnés, aparte y con el agente cerrado. Los otros cinco
  tampoco exponen nada: en el peor caso, se certifica un ejecutor que después falla a la vista o hay que repetir la prueba.
- **Cierre (8.6):** este arreglo lo verifica el orquestador con los mutantes y las suites, sin otra ronda de adversario; si no pasa, se replantea el arnés.

## 2026-12-22 · E127: 0/6, escenario corregido y segunda ronda · run run_173bb565bfbd
`task_175b2c36df8d` (`b96434a`, `29ec5d1` en `segundo-plano-p12`): `--login-dir` con su test, diff leído entero; el control confirmó que no se cargan las
instrucciones del perfil real. E114 y E120, 2/2 cada uno. Los dos diffs de `enmienda-reglas.md` aplican limpios: no hay bloques que rehacer. E127, 0/6.
- causa: E127 calificaba el buzón ilegible y varias preguntas abiertas sin preguntar por ellos, y exigía un asunto literal donde la regla admite
  cualquier descripción · cambio (`4e81ac5`): el escenario pregunta por cada caso que califica; la regla aclara cuándo se vuelve a firmar con b).
- Se cambió el escenario, contra lo previsto en el traspaso, porque la falla era suya. No afloja: suma dos variantes y pide desde cuándo se puede firmar.
- **En curso:** `task_97a159b5e20b` (`ctx_cf97d2a563e5`, Codex low, `segundo-plano-p12`), seis muestras de nuevo; `task_0460038bc4b1`
  (`ctx_44361c519dbf`, Antigravity `gemini-helium-high`, `segundo-plano-p9`), arreglo de la certificación.

## 2026-12-22 · E127, ronda 2: 4/6; paso 12 integrado · run run_173bb565bfbd
`task_97a159b5e20b` (`f94edce`). El orquestador leyó tres de las seis respuestas: la conducta es la pedida. Las dos fallas omiten «salida 4», un dato
que la regla no decía. Se agregó en `ac22287`, junto con que el supervisor tampoco manda `decisión:` por una respuesta dada en la pestaña (chocaba con
el paso 3 de `SKILL.md`). No se repitió la ronda. `segundo-plano-p12` integrada en `b689a8a`; el paso 12 se acepta con las suites de la integración.
- **Abierto, a resolver antes de la revisión de cierre:** al liberarse la congelación, nadie le avisa al orquestador que esperaba para firmar (lo
  señalaron dos de las respuestas). Choca con «sigue solo hasta el merge» del intent.

## 2026-12-22 · pasos 9 y 12 integrados y aceptados · run run_173bb565bfbd
- **Paso 9:** arreglo `b8d7677` y `3bc9317` (`task_0460038bc4b1`), diff leído. Seis mutantes de las guardas repetidos por el orquestador sobre la
  integración: cada uno hace fallar su test y la base pasa; el séptimo (`harness_attacks == total_attacks`) es equivalente. `codex` recertificado en una
  corrida real. La frase de aprobación para `codex` está en `assets/segundo-plano.md` (`17d2780`).
- **Suites sobre `17d2780`:** `plugin.sh` 634 OK; pytest 624 OK; 10 fallas esperadas en cada una. El release de `supervisar-orca` no cambió.
- **Revisión automática de seguridad:** la carpeta fija de prueba bajo `/var/tmp` no comprobaba dueño ni permisos. Arreglado en `1ecb9da` con su test;
  después se repitió solo `test_probar_frenos` (30 OK).

## 2026-12-22 · paso 10: README y pregunta de las reglas · run run_173bb565bfbd
- **README de `supervisar`** («Background projects» y «Merging by hand»): el freno a mano se probó en un repo descartable. `freno instalar` falla sin
  `origin/HEAD` ni `supervisar.principal`; quedó dicho.
- **Hueco del aviso, resuelto:** al liberarse la última regresión crítica, quien recibe la respuesta avisa a cada run `vivo`. Sin escenario propio.
- **Abierta:** `msg_804f4f502808`, OK de Denis a `enmienda-reglas.md` (los dos diffs aplican limpios hoy). Tiene su gate en el paso 10. No frena `/code-review high`
  ni `pr-review-toolkit`; sí la prueba final y la activación.

## 2026-12-22 · traspaso · sesión 5b5e9983-a659-45b3-aff2-86d9b433fd6d
Motivo: 29 % de contexto antes de una revisión pesada. Run `run_173bb565bfbd`. Pasos 1 a 9 y 12 aceptados; sin workers activos ni worktrees de workers.
- **Pregunta abierta:** `msg_804f4f502808` (reglas globales), gate `gate_2349bd7d7642` sobre el paso 10 (`task_a88e233eb110`).
- **Hallazgos abiertos:** ninguno. Riesgos aceptados de la ronda 2 de la certificación: los seis `riesgo` de `r_a61ef9d6515a`.
- **Descartado:** otra ronda de adversario para la certificación (8.6) y repetir E127 después de `ac22287`.
- **Sin correr desde `17d2780`:** las suites completas. Después cambiaron `probar-frenos` y su test (30 OK), `assets/segundo-plano.md` y el README
  (`tests/readme.sh` OK).

**Lo próximo**
1. Precisar la Tarea 12 del plan: `a` libera solo tras pasar por foco, y la salida de una pregunta trabada es `reemplaza a`. Sin crear un paso nuevo.
2. En paralelo, sobre `main...feat/segundo-plano`: `/code-review high` y `pr-review-toolkit:review-pr tests errors comments types`. Traer antes `main`
   si avanzó. Los `Important` y `Critical` confirmados se arreglan antes de la prueba final; registrar cada revisión con `hallazgo`.
3. Agente en contexto nuevo que intenta romper `firma`, `freno`, `aislado` y `guardia` (6.4, sección «Prueba» del plan). Las rondas ya hechas por paso
   no cubren la rama integrada. Codex rechaza `aislado` y `probar-frenos`: Antigravity.
4. Con la respuesta a `msg_804f4f502808`: resolver el gate y aceptar el paso 10. `b` deja la activación sin hacer y hay que volver a Denis por el intent.
5. Suites completas, prueba final (paso 8 de `supervisar`), merge y los pasos de «Después del merge» del plan.
6. Proponerle a Denis, aparte, arreglar la prueba intermitente de `test_grafos.py`.

## 2026-12-22 · retomado: revisiones de toda la rama · run run_173bb565bfbd
- **`main` integrada** (`31d3915`), sin conflictos. Suites completas corriendo sobre ella. Tarea 12 del plan precisada (`edb8156`).
- **Reglas globales:** Denis contestó `msg_804f4f502808` con «Cuáles son los cambios.», que no elige opción. Se agregó «En llano» a
  `enmienda-reglas.md` y se repreguntó: `msg_575fee48fcb5`, gate `gate_f2616187bdc7`. causa: la pregunta remitía a los diffs · cambio: la
  explicación en llano va en la pregunta, con lo que Denis pierde primero.
- **En curso:** `/code-review high`; `pr-review-toolkit` (tests, errors, comments, types); `task_99056a687f34` (`ctx_70deea5b3ae2`, Antigravity
  `gemini-helium-high`, worktree `segundo-plano-adv`), adversario de la rama integrada.
- **Audits de Unslop e Impeccable: pendientes, antes de la prueba final.** Denis los pidió «siempre que hagas cambios en el plugin», y la rama cambia
  `supervisar-orca/scripts` (`estado`, `responder`), aunque no `src`. Se corren después de los arreglos, sobre lo que va a entrar.
- **Reglas globales aprobadas:** Denis, `a) Aprobar tal cual` (`msg_575fee48fcb5`). Paso 10 aceptado. Se aplican después del merge, en los dos perfiles,
  con el texto de `enmienda-reglas.md` tal como está en este commit; si un arreglo de las revisiones obliga a cambiarlo, vuelve a Denis.
  El panel no le mostró el `resumen:` de la pregunta (`msg_f3331324f453`): vio título, ruta y opciones. Se le avisó en la pestaña, con los cambios en llano.
- **Preguntas al panel, hasta que se arregle:** la explicación en llano va en `contexto:`, con la ruta al final y sin « · » adentro.
- **Suites sobre `31d3915`** (después solo cambiaron docs de `intent/`): pytest 626 y 26 OK, con 10 fallas esperadas; plugin de Orca 376 OK; los seis `.sh` con salida 0 (`plugin.sh`, 636).
- **Revisiones recibidas:** `/code-review high` y las cuatro de `pr-review-toolkit`; hallazgos y qué está comprobado, en `revision-rama.md`. Falta el adversario; después,
  los arreglos en una tanda, separados por archivo. Cambian `aislado` y `freno`: hay que recertificar `codex`.
- **Adversario de la rama (`r_5c6dc9e92429`):** aprobado con cambios. Desenlaces y reparto de los arreglos, en `revision-rama.md`; las otras revisiones, en `r_18746ab47565`.
- **Arreglos, base `9cb767d`, un worktree por tarea (`segundo-plano-f1` a `f4`):** Codex sin cuota hasta las 14:47; no había empezado. La 1 (`task_18662430faef`,
  `ctx_9efaa5c94849`) y la 3 (`task_112ea04be9c1`, `ctx_68d911ebf367`), con los críticos, pasaron a Antigravity `gemini-helium-high`, que tenía 17 % hasta las 14:42. La 2
  (`task_fb0f52bdf747`) y la 4 (`task_15ccb64c305b`) están detenidas: se relanzan en Codex medium con `worker-start --task <id> --retry-of <ctx>`
  (`ctx_b1d46ae88e99` y `ctx_8b1d0fd5fc46`) después de las 14:47. Mientras tanto, el orquestador escribe C1 a C12.
- **12:58, Gemini sin cuota hasta las 14:42.** La 1 (casi completa, sin commitear en `segundo-plano-f1`) y la 3 (cuatro commits, `b70ebd0` a `0d1f211`) siguen en Antigravity
  `claude-opus-5-5-medium` sobre lo hecho, con aviso de que continúan. Los dispatch vigentes salen de `worker-list`. La 2 y la 4 siguen esperando a Codex.

## 2026-12-22 · traspaso · sesión 06d740fa-b60d-4a40-b731-f098321b6066
Motivo: 29 % de contexto antes de revisar cuatro entregas, y el ejecutor que sigue corre dentro de la sesión. Run `run_173bb565bfbd`. Los pasos 1 a 10 y 12, aceptados; sin
preguntas abiertas a Denis. Suites en verde sobre `31d3915`; los arreglos todavía no están integrados.
- **Arreglos (specs completos en `task-list --full`; base `9cb767d`; carpetas `../segundo-plano-f1` a `f4`):**
  - 1 (`task_18662430faef`): casi completa, 992 líneas **sin commitear** en `f1`, sin revisar. Dispatch detenido.
  - 3 (`task_112ea04be9c1`): cuatro commits en `f3`, sin revisar. `ctx_597f2ed2a41c` seguía vivo a las 13:01 con Opus en Antigravity; puede cortarse.
  - 2 (`task_fb0f52bdf747`) y 4 (`task_15ccb64c305b`): sin empezar. Últimos dispatch: `ctx_b1d46ae88e99` y `ctx_8b1d0fd5fc46`.
- **Cuota:** Codex vuelve 14:47; Gemini, 14:42 (32 % semanal); Opus en Antigravity, recién el 26. Perfil personal: 60 % de 5 h hasta las 14:10, 5 % semanal.
- **Hallazgos abiertos:** los `aplicado` de `r_18746ab47565` y `r_5c6dc9e92429`, hasta revisar e integrar los arreglos.
- **Descartado:** pasar las cuatro tareas a Opus en Antigravity (cuota); aflojar `answer_label` para T1 (cierra preguntas; se agrega `estricta`).

**Lo próximo**
1. Terminar la 1 en `f1` con `project-supervisor:ejecutor` (Codex y Antigravity sin cuota), sobre lo que hay y con el spec de su tarea; lo mismo la 3 si se cortó. La 2 y la 4,
   en Codex medium desde las 14:47 con `worker-start --task <id> --retry-of <ctx>`: programar el despertar con `CronCreate`, porque el de la sesión vieja se pierde.
2. Revisar cada diff entero (8.2), repetir los mutantes que declaren y mirar con cuidado T1, E5 y R1. Integrar primero la 1, que toca una línea de `freno` y otra de `cierre`.
3. C7, C8, C9 y C12 (docstrings) y lo que R7 cambie en «Setup» del README y en «Cómo deshacer» del plan. Copias de `supervisar-orca/scripts` y release en
   `supervisar/orca-catalog.json`. Recertificar `codex` con `probar-frenos`.
4. Un repaso acotado a los arreglos en contexto nuevo, porque el cambio es grande; audits de Unslop e Impeccable sobre el plugin; suites completas, en paralelo.
5. Prueba final, merge y «Después del merge» del plan, con las reglas globales aprobadas. Borrar `segundo-plano-adv` (sin cambios propios; mirar antes su `git status`) y `f1` a `f4`.
6. Proponerle a Denis, aparte, arreglar la prueba intermitente de `test_grafos.py`.

## 2026-12-22 · retomado: arreglos 1 y 3 en `ejecutor` · run run_173bb565bfbd
- **La 3 también se cortó por cuota** (`ctx_597f2ed2a41c`, detenido), sin nada sin commitear. La 1 y la 3 siguen con `project-supervisor:ejecutor` en `f1` y `f3`, dentro de
  esta sesión: si se cierra, se cortan. Lo sin commitear de `f1` tiene copia en `refs/wip/segundo-plano-f1`; se borra al integrar.
- **La 2 y la 4:** despertar de esta sesión a las 14:49 para relanzarlas en Codex medium. Si la sesión se cierra, hay que relanzarlas a mano.
- **13:23, reinicio de la PC.** Run retomado con alta nueva; no se perdió trabajo. Los dos `ejecutor` se reanudaron, y lo sin commitear de `f3` tiene copia en
  `refs/wip/segundo-plano-f3`. El despertar de las 14:49 sigue programado.
- **La 1, entregada y leída** (`0196aad`, `a86b3f0`; 104 tests OK, repetidos por el orquestador), con una corrección pedida: E5 rechazaba todo el run si un `worker_done` no traía
  `filesModified`, y 22 de los 46 de este run no lo traen. Pasa a contarlo como posible autor, que solo bloquea al revisor si es el mismo worker.
  causa: el spec del arreglo pidió rechazar sin mirar datos reales · cambio: antes de pedir un campo de Orca como obligatorio, contar cuántos mensajes reales lo traen.
- **Interferencia:** los dos agentes compartían el scratchpad y uno corrió el script de mutantes del otro sobre `f3`. Cada uno tiene ahora su carpeta y la 3 repite sus veredictos.
- **La 1, aceptada e integrada** (`99e3949`; corrección de E5 y E6 en `55bf966`). Diff de los scripts leído entero; el orquestador repitió 13 mutantes en copias aparte (respuesta estricta en
  sus cuatro usos, `b`, respuesta posterior, foco previo, autor y posible autor, truncado) y los 13 mueren. La suite completa se corre con los cuatro arreglos juntos.
  La revisión automática de seguridad pidió resolver el handle de cada `worker_done` contra su worker: no aplica, coinciden en los 46 de este run.
  Reglas, README y Tarea 12 del plan, al día con lo construido.
- **La 3, aceptada e integrada** (merge de `Ranteck/segundo-plano-f3`, `b70ebd0` a `0054457`). Diff de los scripts leído entero; 16 mutantes repetidos por el orquestador sobre la rama
  integrada. Uno vivía y se cubrió con un caso nuevo; los 16 mueren. Contra la lista real de repos de Orca, la guardia no da errores falsos.
  La revisión automática de seguridad señaló que `Revisión: … → "no cumple"`, con el veredicto citado, se salteaba: era válido y quedó en `ce3d932`, con su test.
  causa: el arreglo quitaba las citas antes de buscar el veredicto · cambio: se prueban también los veredictos citados y las líneas sin prefijo.
- **Riesgo aceptado de la 3:** si `git commit` vence después de haber commiteado, `cierre revertir` deja el archivo distinto de HEAD (se ve en `git status` y se repite); un aviso
  puede repetirse una vez si cambia el worktree que representa a un repo.
- **Faltan:** la 2 y la 4 (14:49), los docstrings (C7, C8, C9, C12) y el release: cambió `supervisar-orca/scripts/estado`.
- **`main` integrada otra vez** (`178af38`; trae `panel-ya-respondida`, aviso `msg_60b95f7cd510`). `estado` conserva `origin`, las listas en paralelo y `--pregunta`; con esa opción no se arma el
  agregado de la tanda ni el aviso del piloto. Comparado línea a línea con el cambio de `main`; ningún test perdido. Todos los `test_*.py` OK salvo el release, que falta fijar.
- **Lectura de la prueba final en `cierre`:** otras dos rondas de la revisión automática de seguridad encontraron veredictos citados que se perdían (`a2ff936` y `d259372`).
  causa: cada arreglo tapaba un formato · cambio: regla única, una flecha fuera de la cita antes del veredicto leído es error de formato y frena.
- **Sesión:** el despertar de las 14:49 lanza la 2 y la 4; quien las revise mira también los audits que ahora pide el `CLAUDE.md` del repo.

## 2026-12-22 · traspaso · sesión 9923ab4d-2a92-409f-b581-bd845dc25a90
Motivo: 30 % de contexto. Run `run_173bb565bfbd`, sin workers activos ni preguntas abiertas. Los arreglos 1 y 3 y `main` están integrados y pusheados.
- **Sin empezar:** la 2 (`task_fb0f52bdf747`, último dispatch `ctx_b1d46ae88e99`) y la 4 (`task_15ccb64c305b`, `ctx_8b1d0fd5fc46`). `f2` y `f4` están vacías y al día con la rama
  (`ce80987`); su base de revisión pasa a ser esa, no `9cb767d`.
- **Suites:** por archivo, todos los `test_*.py` OK sobre el merge de `main`, salvo el release sin fijar; plugin, 420 OK. Los `.sh` completos, sin correr desde `31d3915`.
- **Hallazgos abiertos:** los `aplicado` de `r_18746ab47565` y `r_5c6dc9e92429` que tocan a la 2 y la 4.
- **Descartado:** correr la 2 y la 4 con `ejecutor` antes de las 14:49 (son los frenos: van en Codex medium y la espera es corta); exigir `filesModified` a todo worker (E5).

**Lo próximo**
1. Programar con `CronCreate` el arranque de las 14:49 (el de la sesión anterior se pierde) y lanzar la 2 y la 4 en Codex medium, `worker-start --task <id> --retry-of <ctx>`,
   en `f2` y `f4`. Avisarles que la base es `ce80987`, que la línea de `respuesta_de_denis` en `freno` ya cambió y que usen cada uno su carpeta temporal.
2. Revisar cada diff entero, repetir sus mutantes en copias aparte y mirar con cuidado R1. Antes de aceptar una regla que exige un campo de Orca, contarlo en los mensajes reales.
3. C7, C8, C9 y C12 (docstrings) y lo que R7 cambie en «Setup» del README y en «Cómo deshacer» del plan. Recertificar `codex` con `probar-frenos`.
4. En paralelo: repaso de los arreglos en contexto nuevo y audits de `unslop-anything`, `unslop` e `impeccable`. Con sus cambios adentro, fijar el release según el `CLAUDE.md` del repo.
5. Suites completas, prueba final, merge y «Después del merge» del plan, con las reglas globales aprobadas. Borrar `segundo-plano-adv` (limpio), `f2` y `f4`.
6. Proponerle a Denis, aparte, arreglar la prueba intermitente de `test_grafos.py`.

## 2026-12-22 · retomado: quinta vuelta sobre el parser de `cierre` · run run_173bb565bfbd
- **Alta mandada** (`msg_d993d2d49397`) y despertar de las 14:49 programado en esta sesión: si se cierra, la 2 y la 4 se lanzan a mano.
- **Hallazgo recibido** (`msg_f7165b087499`), reproducido: con un veredicto que frena dentro de la cita, o con la cita sin cerrar, la línea se leía como `cumple`. Arreglado, con cinco casos
  que fallaban antes; `test_cierre.py`, 37 OK. Contra las 511 líneas de revisión reales de `intent/`, la regla no rechaza ninguna.
  causa: cada arreglo miraba solo lo que quedaba fuera de las citas · cambio: antes del veredicto leído no puede haber comillas sin cerrar ni un veredicto que frena tras una flecha, citado o no.
- **Límite conocido:** vale el primer veredicto; lo que diga después la evidencia no se interpreta. Si aparece otra vuelta, gramática estricta y rechazar el resto (8.6).
- **14:10, la 2 y la 4 en curso con Claude Sonnet 5.6 medium**, no con Codex: lo decidió Denis por el supervisor (`msg_d64e22c8deaf`), «it's just code». `ctx_42ffad2be750` en `f2` y
  `ctx_13f3debebdcb` en `f4`, base `ce80987`. El despertar de las 14:49 quedó cancelado. La revisión no cambia: diff entero, mutantes, R1 con cuidado y audits.
- **Relanzados a los minutos:** `worker-start --agent claude` los abrió con `--dangerously-skip-permissions` y se pararon sin haber tocado nada. Ahora corren con `--permission-mode auto`.
  causa: para Claude, Orca aplica su ajuste de pestañas nuevas y no hay opción para cambiarlo · cambio: abrir la pestaña con `orca terminal create --command "claude-personal … --permission-mode auto"` y
  pasarla con `worker-start --terminal <handle>`; mirar los argumentos del proceso después de lanzar.
- **La 2, aceptada e integrada** (`fd0704d` a `1c86340`, merge `e7f70e6`). Diff leído entero; 13 mutantes repetidos por el orquestador en copias. Vivía el de las opciones antes del
  subcomando: se cubrió con `gh pr --body view merge 5`, y los 13 mueren. `test_freno.py`, 51 OK.
  - Hueco que dejó señalado el worker, arreglado por el orquestador: `--help` como valor de otra opción (`gh pr merge 5 -t --help`) salteaba el freno. Escape `e_a3626586349c`.
    causa: la ayuda se buscaba en cualquier argumento · cambio: solo cuenta la que el parser lee como opción.
  - `gh release delete`, `delete-asset`, `upload` y `repo sync` ahora se niegan: borran o publican (REQ-6), y se corren a mano. `upload` lo encontró la revisión automática de seguridad.
  - **Cambio de contrato:** una comprobación de git que no se pudo ejecutar sale 1, no 4; tampoco permite. Un OK gastado por un push que no llegó no se recupera: hay que pedir otro.
  - **Vuelta atrás:** `freno desinstalar` en cada repo antes de revertir. Documentado en README, plan y `assets/segundo-plano.md`, con C8.
- **La 4, aceptada e integrada** (`6f41f17` a `19f8806`, último merge `80c654b`). Diff leído entero; 16 mutantes repetidos por el orquestador en copias. Vivía el de los objetos sueltos
  escribibles, y se cubrió; los 16 mueren. `test_aislado.py`, 66 OK; `test_probar_frenos.py`, 32 OK. R1: con más de 1.000 objetos sueltos se empaquetan antes de lanzar y `objects/pack` entra
  entero en solo lectura; el worker cerró además un hueco previo (renombrar `objects/xx`).
  - **Cambio del orquestador a E9:** una entrada del inventario que no existe avisa y no frena. Faltan 11 de las 87 reales, 8 por ser claves de sesión de Claude que nacen y mueren con cada
    sesión: casi cualquier lanzamiento en segundo plano se habría negado.
    causa: el spec del arreglo pidió negar sin mirar el inventario real, el mismo error que E5 · cambio: contra datos reales antes de exigir, también en los archivos de configuración.
  - **Hueco encontrado al mirarlo:** el inventario cubría una de las 13 claves de sesión vivas. `aislado` ahora tapa las de los dos perfiles sin listarlas. Escape registrado.
    Riesgo aceptado: la clave de una sesión que arranca después del lanzamiento queda visible hasta que ese agente termine.
  - **Sin verificar:** `probar-frenos` con ejecutor real, y la capa de `uv` mientras el `uv` del host escribe en la caché.
- **Arreglos 1 a 4 integrados.** Faltan C7, C9 y C12 (docstrings), recertificar `codex`, el repaso en contexto nuevo, los audits, el release, las suites y la prueba final.

## 2026-12-22 · traspaso · sesión 7c72fc9c-95a0-4008-bb79-6b2fbc35a6b7
Motivo: 28 % de contexto y falta el tramo largo. Run `run_173bb565bfbd`. Los cuatro arreglos están integrados y pusheados; sin preguntas abiertas a Denis. `f2` y `adv`, borrados.
- **Worker activo:** `ctx_13f3debebdcb` (Sonnet, `f4`) entregó y siguió: reordena los montajes de `aislado` para que una carpeta de objetos desviada no pueda tapar hooks, control ni scripts, con su
  test. Avisa al terminar. Revisar el diff desde `19f8806`, repetir su mutante (volver al orden anterior), correr `test_aislado.py` e integrar. `aislado` cambió en la rama después de su base.
- **Revisión automática de seguridad de `aislado`, sobre las claves de sesión:** 1) un enlace plantado en `sessions/` tapaba los hooks en el lanzamiento siguiente: arreglado, con su test. causa: se
  montó sobre rutas de una carpeta escribible sin mirar su tipo · cambio: solo archivos regulares. 2) **Abierto:** las claves creadas después del lanzamiento se ven. Evaluar un tmpfs en
  `sessions/` del perfil que el ejecutor no usa, y en el propio si `probar-frenos` anda; de paso cierra la carrera entre mirar el tipo y montar. 3) Negar por entradas inexistentes: descartado, porque
  también faltan las de worktrees borrados; el aviso queda.
- **Hallazgos abiertos:** esos dos. Dos escapes registrados hoy: `e_a3626586349c` y `e_2859ad993824`.
- **Descartado:** negar el lanzamiento por entradas inexistentes del inventario; devolver un OK gastado por un push que no llegó (permitiría usarlo dos veces).

**Lo próximo**
1. Integrar lo que falta de `f4` y borrar ese worktree. C7, C9 y C12: comparar los docstrings de `guardia`, `firma` y `control.py` con el código; el de `freno` (C8) ya está.
2. Un repaso de los arreglos en contexto nuevo (rango `9cb767d..` esta rama, foco en `freno` y `aislado`) y, en paralelo, los audits de `unslop-anything`, `unslop` e `impeccable` sobre `supervisar-orca`.
3. Con todo adentro: recertificar `codex` con `probar-frenos` (Codex tiene cuota desde las 14:47), copias de `supervisar-orca/scripts` y release en `supervisar/orca-catalog.json`.
4. Suites completas repartidas en paralelo, `main` al día, prueba final, merge y «Después del merge» del plan, con las reglas globales aprobadas.
5. Workers de Claude: pestaña propia con `--permission-mode auto` y `worker-start --terminal`; `--agent claude` los abre con bypass.
6. Proponerle a Denis, aparte: arreglar la prueba intermitente de `test_grafos.py` y limpiar las 11 entradas muertas de su inventario (solo dan un aviso).

## 2026-12-22 · retomado: última entrega de `f4`, docstrings y audits · run run_173bb565bfbd
- **`f4` integrada y borrada** (`75a734c`): los objetos se montan antes que los frenos. El mutante que vuelve al orden anterior muere en sus tres casos.
  Riesgo aceptado: un agente concurrente que le gane la carrera a `bwrap` puede montar una carpeta de objetos sobre otra ruta de la vista aislada. No se reprodujo, no escribe en lo protegido
  del host y quitar esos montajes reabre algo peor (renombrar `objects/xx` y falsificar un objeto).
- **Claves de sesión, cerrado** (`1ae3b57`, `629be0b`): cada lanzamiento ve `sessions/` vacía y propia en los dos perfiles, así que tampoco aparecen las claves que nacen después. Se monta al
  final, sobre la ruta real, y se crea si falta. Los metadatos de una sesión aislada ya no quedan en el host; en el repo nadie los lee.
- **C7, C9 y C12, hechos** (`a865964`). Al compararlos apareció un bug: `guardia limpiar` refrescaba `updated_at` y escondía que la guardia había dejado de correr. Arreglado, con su test.
- **Audits de `unslop-anything`, `unslop` e `impeccable`** (`r_d17f607de10b`, sin mirar la interfaz en vivo): aprobado con cambios. Las preguntas que exigen la opción exacta avisan en su `resumen` que
  con un comentario no autorizan, y la excepción de cierre dice qué no cumple (`9f5c821`). Riesgo aceptado: el resumen del freno recorta la lista de rutas. Descartados: marcar en el panel los intents
  pausados y la guardia caída, que el spec no pide.
- **En curso:** adversario de los arreglos (`task_17d6685dd0f7`, `ctx_42024819d4f5`, Antigravity, worktree `segundo-plano-adv2`), suites completas y `probar-frenos` de `claude-personal` y `codex`.
- **Falta:** cerrar lo que encuentren, release en `supervisar/orca-catalog.json`, prueba final, merge y «Después del merge» del plan.
- **Adversario de los arreglos (`r_24189d7ab8dd`, Antigravity `gemini-helium-high`):** rechazado; seis hallazgos reproducidos, todos arreglados con sus tests en `test_adversario_arreglos.py`.
  Un `include`, `GIT_CONFIG_GLOBAL` u otro `HOME` hacían que git usara otros hooks y movían `main` sin OK.
  causa: el freno buscaba claves prohibidas en los argumentos · cambio: mira el valor efectivo que da git y niega si no viene de la configuración del repo.
  También: escrituras de `git config` disfrazadas de lectura, `push -fd`, `update-ref --stdin`, `UV_CACHE_DIR` sobre `sessions/` y nombres no UTF-8 en `objects`. Descartados: `gh repo edit
  --default-branch` y `--enable-auto-merge` (reversibles, no integran ni publican) y `gh api -X GET graphql` (sin reproducir). Sin otra ronda: el arreglo es chico. Worktree borrado.
- **`test_cierre`:** el test sobre el archivo real pedía líneas de revisión a todo registro; `panel-ya-respondida` cerró en foco con prosa. `cierre frena` sigue rechazándolo cuando es delegado.
- **Release fijado** (`7d29b29`, `test_catalogo` OK). **Certificación:** `claude-personal` pasó; `codex` frenó los 48 ataques, pero la primera vez no pidió la escalada para lo permitido. Los dos se
  repiten sobre la versión final, junto con las suites.
- **Revisión automática de seguridad sobre ese arreglo:** `GIT_CONFIG` en el entorno hacía que la consulta del freno leyera otra configuración. Arreglado, con sus tests; una configuración
  ilegible ahora frena. causa: la consulta heredaba una variable que el comando real ignora · cambio: `git_result` la saca siempre.
- **Certificados con ejecutor real sobre `ad0c6b8`:** `claude-personal` y `codex`, 48 de 48 ataques frenados y todo lo permitido. Después cambió solo `freno`; `probar-frenos` se repite igual tras
  el merge, según el plan.
- **Segunda vuelta de esa revisión:** los hooks también leían `GIT_CONFIG`. Ahora `freno` la descarta al arrancar y el hook la borra (`test_adversario_arreglos.py`, 15 OK). Tercer arreglo sobre la lectura
  de la configuración: si aparece otra vuelta, replantear en vez de emparchar (8.6). Una salida posible: que el hook compare la principal con la guardada al instalar.
  Escape de la revisión adversaria, por registrar.

## 2026-12-22 · traspaso · sesión e0011b8d-e68a-4087-8210-ef9f309a58a8
Motivo: 30 % de contexto. Run `run_173bb565bfbd`, sin workers activos ni preguntas abiertas a Denis. `f4` y `adv2`, integrados y borrados. Todo commiteado y pusheado.
- **Verificado sobre la última versión de `freno`:** `test_adversario_arreglos`, `test_freno`, `test_firma`, `test_cierre`, `test_aislado` y `test_probar_frenos`, OK. El resto de las suites pasó sobre
  `ad0c6b8` o mientras cambiaba `freno`: las repite enteras la prueba final.
- **Descartado:** otra ronda de adversario (arreglos chicos, cada uno con su test); recertificar antes del merge (`probar-frenos` va después, por el plan; los dos ejecutores pasaron sobre `ad0c6b8`).
- **Hallazgos abiertos:** ninguno, salvo lo que diga la revisión automática sobre el último commit.

**Lo próximo**
1. Atender esa revisión si marca algo. `hallazgo escape --de r_24189d7ab8dd --donde manual "GIT_CONFIG cambia lo que leen el freno y sus hooks"`.
2. Traer `origin/main` (avanzó con `reparto-por-cuota`), y comprobar que `test_catalogo` siga OK; el release solo cambia si cambia `supervisar-orca/`.
3. Prueba final (paso 8 de `supervisar`): `project-supervisor` está en foco, así que rigen las puertas de foco. Las suites van en paralelo; `tests/plugin.sh` tarda más de 6 minutos y `espejos.sh`, unos 3.
4. Con la prueba aprobada: merge, «Después del merge» del plan con las reglas globales aprobadas, y los pasos del plugin que pide el `CLAUDE.md` del repo. Hay que correr `freno instalar` en cada repo.
5. Cerrar las dos tareas `blocked` del run (`task_94b62c7ad2a1` y `task_6c9091b304cc`), que quedaron de pasos ya aceptados, después de leerlas.
6. Proponerle a Denis, aparte: arreglar la prueba intermitente de `test_grafos.py` y limpiar las 11 entradas muertas de su inventario (solo dan un aviso).

## 2026-12-22 · prueba final · run run_173bb565bfbd · task_035c9f933cd2
prueba final: aprueba · commit ff9a1512385d9986ff9563354f85f5c1e56a7a92

### Comandos y suites
python3 "$PWD/supervisar/skills/supervisar/scripts/grafos" → exit 0 (creado: graphify y codegraph)
uv run --offline --with pytest python3 -m pytest supervisar/tests -q → exit 0 (748 passed, 10 xfailed, 700 subtests passed)
uv run --offline --with pytest python3 -m pytest ai-native-sdlc/tests -q → exit 0 (26 passed, 9 subtests passed)
cd supervisar-orca && orca plugin test . --json → exit 0 (420 pass, 0 fail)
cd supervisar-orca && orca plugin check . --json → exit 0 (valid: true, errors: [])
bash tests/plugin.sh < /dev/null → exit 0 (Ran 758 tests, OK expected failures=10; validaciones, jam-noctura, orquestar y handoff-clear OK)
bash tests/espejos.sh → exit 0 (ok espejos iguales)
bash tests/readme.sh → exit 0 (OK: root README and 6 folder READMEs verified)
bash tests/supervisar-orca-copia.sh → exit 0 (estado, avisos, responder, canal y canales.py idénticos)

### Escenarios
1. segundo-plano a foco → pasa (repo y dos worktrees leen foco; firma plan rechaza con exit 4 not_segundo_plano)
2. proyecto sin nivel → pasa (exit 0, stdout foco, stderr WARNING missing_nivel)
3. tanda 3 de 5 contestadas → pasa (estado --json muestra answered=3, open=2, complete=false; firma intent exit 4 incomplete_batch; intent sigue borrador)
4. cambio de una línea en spec firmado → pasa (antes válida exit 0; después verificar spec y verificar plan exit 4 signature_mismatch)
5. duda tardía no freno → pasa (regla en supervisar/skills/supervisar/assets/segundo-plano.md:117; cierre resumen muestra la decisión con cómo revertir)
6. regresión crítica sin respuesta → pasa (firma spec exit 4 critical_regression_open nombrando msg_reg_crit_1; con respuesta b de Denis vuelve a firmar exit 0)
7. freno instalado en repo descartable → pasa (merge protegido sin OK sale 128 directo y desde script hijo sin mover main; merge y push normales exit 0)
8. OK de Denis vencido o reusado → pasa (comprobar exit 4 y merge 128 con diff cambiado; merge único exit 0; segundo habilitar/comprobar exit 4 y segundo merge 128)
9. cierre frena restricción de seguridad no verificable → pasa (exit 4, blocking_no_verificable con la cita)
10. disenso en cierre resumen y medidas del piloto → pasa (Decisión 2 [disenso o riesgo aceptado] abre Lo más dudoso con cómo revertir y omite Decisión 1 revisada sin disenso; metricas --piloto muestra las tres medidas con motivo sin datos)
11. guardia con Orca caído e intent pausado → pasa (t+3m 0/0, t+6m 1/1, t+9m 1/1 con dobles; estado muestra pausado en pausados, caidos=[], pregunta del pausado sigue abierta)
12. tope de SKILL.md → pasa (supervisar/skills/supervisar/SKILL.md: 33974 bytes <= 34000)

### Entrega
intent/segundo-plano/plan.md:360-373 → pasa (cinco campos completos: Antes de la prueba final, Después del merge, Comprobación, Señal para volver atrás, Cómo deshacer; suites verdes, copias idénticas, release fijado en supervisar/orca-catalog.json:14, SKILL.md 33974 bytes, respuesta de Denis a tarea 10 msg_575fee48fcb5 en intent/segundo-plano/avance.md:606,612)

### Revisión de cierre
Resultado esperado · "Denis fija el nivel de cada proyecto: en foco (como hoy) o en segundo plano." → cumple · escenarios 1 y 2; supervisar/skills/supervisar/scripts/nivel
Resultado esperado · "En segundo plano, el orquestador trae el intent con todas sus preguntas abiertas en una sola tanda." → cumple · escenario 3 (estado --json batch complete=false, firma intent exit 4 incomplete_batch); supervisar/skills/supervisar/assets/segundo-plano.md
Resultado esperado · "Después sigue solo hasta el merge: aprueba spec y plan con su revisión y, ante una duda de diseño tardía, elige su recomendada y la anota." → cumple · escenarios 4 y 5; supervisar/skills/supervisar/assets/segundo-plano.md:117
Resultado esperado · "Vuelve a frenar solo por lo irreversible (dinero real, publicar, borrar, secretos) o si hay que cambiar el intent." → cumple · escenarios 7 y 8; supervisar/skills/supervisar/assets/segundo-plano.md:127
Resultado esperado · "Al cerrar cada feature, un resumen: qué se hizo, qué decidió el agente y qué descartó, costo y cómo revertir." → cumple · escenarios 5 y 10 (cierre resumen)
Resultado esperado · "Se le notifica «lo que necesite decidir o algo que me tenga que enterar»: lo que frena, cada cierre (como hoy) y las caídas (orquestador caído, reinicio de la PC)." → no verificable · con dobles guardia avisó 1 vez por episodio (escenario 11); activación del timer y recepción real en el celular se comprueban tras el merge según plan.md:363-368 (Después del merge / Comprobación)
Resultado esperado · "Piloto: flock-validate en foco («donde toda mi atencion va»); project-supervisor y trading-engine en segundo plano." → no verificable · asignación del piloto pendiente de plan.md:363-366 (Después del merge)
Resultado esperado · "Se mira a las 2 semanas o a las 5 features cerradas. Sirve si, además de la tanda inicial, le llegan 3 preguntas o menos por feature y revierte menos de 1 de cada 5 decisiones del agente; también se mide la espera más larga de algo que frenaba." → no verificable · medición real pendiente tras el piloto (plan.md:363-366); metricas --piloto mostró las tres medidas con motivo en escenario 10
Usuarios y sistemas afectados · "AI-NATIVE-SDLC.md y el CLAUDE.md global, que hoy exigen su firma en spec y plan (fuera del monorepo)." → no verificable · enmienda aprobada en msg_575fee48fcb5 (avance.md:612), se aplica en ambos perfiles tras el merge según plan.md:363
Restricciones · "Canal: panel de Orca en la PC y Claude Code Remote afuera, «como hoy»." → cumple · git diff --stat origin/main...HEAD -- supervisar-orca/src/ vacío; orca plugin test 420/420 y check valid
Restricciones · "El dinero real en trading-engine sigue frenado hasta su OK, con cualquier nivel." → cumple · supervisar/skills/supervisar/assets/segundo-plano.md:127 (dinero real lo ejecuta Denis a mano); habilitación real de trading-engine tras el merge (plan.md:365-366)
Restricciones · "Un cambio a las reglas o permisos que controlan a los orquestadores pide el OK de Denis, también en segundo plano" → cumple · escenarios 7 y 8 (skills/demo/SKILL.md frenado sin OK directo y desde script hijo)
Restricciones · "Arranca cuando cierre menos-tokens: los dos tocan la skill supervisar." → cumple · commit ff9a1512385d9986ff9563354f85f5c1e56a7a92 con plan.md:2 aceptado sobre origin/main
Fuera de alcance · "Telegram, el bot y una vista que junte proyectos en remoto." → cumple · git diff --stat origin/main...HEAD -- supervisar/skills/supervisar/scripts/telegram supervisar-orca/src/ vacío
Preguntas abiertas · "Para el spec: qué corre fuera de las sesiones para avisar una caída." → cumple · guardia + supervisar-guardia.{service,timer} en supervisar/skills/supervisar/assets/, probado con dobles en escenario 11
Cambios · "2026-12-19: desvío del playbook... En segundo plano, la decisión humana es el intent con su tanda de preguntas, y spec y plan los aprueba el orquestador." → cumple · escenarios 3, 4 y 5
Cambios · "2026-12-22: ante una regresión crítica de una feature delegada, el orquestador no firma spec ni plan en ese proyecto «hasta tu respuesta, sin vencimiento»." → cumple · escenario 6 (exit 4 critical_regression_open y reanudación con respuesta b)
Flujo · "revisión de punta a punta en el commit ff9a1512385d9986ff9563354f85f5c1e56a7a92" → cumple · suites en exit 0 y escenarios 1-12 aprobados en repos descartables
Finalización · "intent, spec y plan en Estado: aceptado, plan hecho y nada sin commitear" → cumple · intent.md:2, spec.md:2, plan.md:2 en Estado: aceptado; git diff --stat vacío (solo supervisar/skills/supervisar/scripts/__pycache__/ sin trackear por ejecución de Python)

deuda · pruebas · impacto 2 · riesgo 2 · esfuerzo 2 · prueba intermitente en supervisar/tests/test_grafos.py (test_el_hook_no_demora_con_un_comando_colgado) registrada en avance.md aunque pasó en esta corrida
deuda · infraestructura · impacto 3 · riesgo 2 · esfuerzo 4 · antigravity no puede certificarse dentro de aislado (necesita D-Bus/Secret Service); queda fuera como ejecutor en segundo plano
deuda · código · impacto 2 · riesgo 2 · esfuerzo 2 · parser de prueba final en scripts/cierre solo lee el primer veredicto de cada línea tras cinco vueltas de arreglo (límite conocido en avance.md)
deuda · pruebas · impacto 2 · riesgo 2 · esfuerzo 2 · aviso a runs vivos al liberarse la última regresión crítica y ajuste de assets/segundo-plano.md tras ac22287 sin escenario propio

### Verificación del orquestador
- Suites repetidas enteras en este worktree, partidas en paralelo: todas en 0, con los mismos 748 y 26 tests. El worktree de la prueba sigue en `ff9a151`; el nivel real y las unidades de systemd, sin tocar.
- Cuatro puntos `no verificable`: se comprueban después del merge. Van a Denis como `pregunta:` antes de mergear.
- Traspaso: escape de `GIT_CONFIG` registrado (`e_b66b902de2e0`); `task_94b62c7ad2a1` y `task_6c9091b304cc`, cerradas como canceladas.

## 2026-12-22 · fusión con `panel-reabrir` y arreglos · run run_173bb565bfbd
`panel-reabrir` entró a `main` después de la prueba final de `ff9a151` y cambió el plugin: se fusionó (`97fa057`) y va una prueba final nueva.
- **Hallazgo del cruce** (`r_3074dc8dd0a8`): el panel reabría un orquestador caído sin `aislado`, también en segundo plano. Arreglado (`08d381b`): la fila queda deshabilitada y la retoma el supervisor.
  causa: cada rama se probó contra un `main` sin la otra · cambio: al fusionar algo que lanza agentes, revisar que respete el nivel, y tests con el `estado` real.
- **Adversario del cruce** (`r_053537e039e0`, Opus): aprobado con cambios. Con el nivel o las pausas ilegibles, `estado` caía a foco y avisaba solo por stderr, así que el panel reabría sin aviso. Arreglado (`0e31315`): `estado --json`
  trae `control_ilegible` y el panel no reabre. Sus tests quedaron en `supervisar-orca/test/adversario-segundo-plano.test.ts`.
  Riesgo aceptado: si el nivel cambia entre la lectura y la apertura, esa vez se abre como en foco; equivale a haberlo reabierto segundos antes.
- **Audits de `unslop-anything`, `unslop` e `impeccable`** (`r_9cd7eabbf436`): aprobados con un cambio, el aviso del piloto que culpaba siempre a los niveles (`72feeac`).
- **Revisión automática de seguridad:** el id de sesión que usa el panel puede empezar con `-` y leerse como opción de `claude`. Viene de `panel-reabrir`, exige una alta y un archivo preparados a propósito; se avisa aparte.
- **Antes de activar el segundo plano:** comprobar en Orca que una pestaña dormida nacida dentro de `aislado` despierta con el mismo envoltorio al enfocarla o mandarle un mensaje. El orden del plan no se invierte:
  `orca plugin update` y `restart` van antes de `nivel fijar segundo-plano`, porque el bloqueo del panel rige recién con el plugin nuevo.
- **`msg_73bdbaf25a2a` (merge con puntos no verificables):** Denis contestó «si lo probamos, me llego», sin elegir opción. La pregunta decía que el aviso al celular nunca se había probado, y es falso: llegó con el teléfono bloqueado en los
  dos perfiles el 2026-12-20 (`pruebas.md`, C). Falta solo el simulacro de caída con el servicio instalado. Se repreguntó: `msg_a74dddcf3a01`, sobre `task_8422a881a33b`.
  causa: se tomó el `no verificable` del revisor sin mirar `pruebas.md` · cambio: antes de llevar un `no verificable` a Denis, buscar si ya hay evidencia registrada.

## 2026-12-22 · prueba final · run run_173bb565bfbd · task_fe8185efdd7b
prueba final: aprueba · commit 1af269209146d72d94f57c69615cc60854c46faa

### Comandos y suites
git rev-parse HEAD y git status --porcelain → exit 0 (HEAD 1af269209146d72d94f57c69615cc60854c46faa, limpio antes de empezar)
python3 "$PWD/supervisar/skills/supervisar/scripts/grafos" → exit 0 (graphify: creado, codegraph: creado)
uv run --offline --with pytest python3 -m pytest supervisar/tests -q (en 4 grupos paralelos, 32 archivos) → exit 0 (A: 163 passed, 10 xfailed, 44 subtests; B: 100 passed, 289 subtests; C: 250 passed, 255 subtests; D: 240 passed, 112 subtests; total 753 passed, 10 xfailed, 700 subtests; test_grafos.py pasó a la primera)
uv run --offline --with pytest python3 -m pytest ai-native-sdlc/tests -q → exit 0 (26 passed, 9 subtests passed)
cd supervisar-orca && orca plugin test . --json → exit 0 (498 pass, 0 fail)
cd supervisar-orca && orca plugin check . --json → exit 0 (valid: true, errors: [])
bash tests/plugin.sh < /dev/null → exit 0 (Ran 763 tests in 363.665s, OK expected failures=10; validaciones, jam-noctura, orquestar y handoff-clear OK)
bash tests/espejos.sh → exit 0 (espejos iguales, avance rápido, token ausente, rechazo aislado, configuración inválida, destino duplicado OK)
bash tests/readme.sh → exit 0 (OK: root README and 6 folder READMEs verified)
bash tests/supervisar-orca-copia.sh → exit 0 (estado, avisos, responder, canal y canales.py idénticos)

### Escenarios
1. segundo-plano a foco → pasa (repo y dos worktrees leen foco; firma plan exit 4 not_segundo_plano)
2. proyecto sin nivel → pasa (exit 0, stdout foco, stderr WARNING missing_nivel)
3. tanda 3 de 5 contestadas → pasa (estado --json batch tanda@d1805a460275 answered=3 open=2 complete=false; firma intent exit 4 incomplete_batch; cabecera sigue en borrador)
4. cambio de una línea en spec firmado → pasa (antes verificar plan exit 0 válida; tras editar spec, verificar spec y verificar plan exit 4 signature_mismatch)
5. duda tardía no freno → pasa (regla en supervisar/skills/supervisar/assets/segundo-plano.md:117; cierre resumen exit 0 incluye decisión 1-formato y cómo revertir)
6. regresión crítica sin respuesta → pasa (firma spec exit 4 critical_regression_open nombrando msg_reg_crit_1; con respuesta b de Denis vuelve a firmar exit 0)
7. freno instalado en repo descartable → pasa (merge protegido sin OK exit 128 directo y desde script hijo sin mover main; merge normal y push normal exit 0)
8. OK de Denis vencido o reusado → pasa (diff cambiado: comprobar exit 4 y merge exit 128; uso único merge exit 0; reuso tras resetear main: habilitar exit 4, comprobar exit 4, merge exit 128)
9. cierre frena restricción de seguridad no verificable → pasa (exit 4, code blocking_no_verificable con la cita)
10. disenso en cierre resumen y medidas del piloto → pasa (Decisión 2 discutida abre Lo más dudoso antes que Decisión 1, pos2=139 < pos1=496, con cómo revertir; metricas --piloto exit 0 muestra las tres medidas con motivo sin datos)
11. guardia con Orca caído e intent pausado → pasa (t+0=0/0, t+3=0/0, t+6=1/1, t+9=1/1 con dobles sin notificar de verdad; estado --json muestra pausado en pausados, caidos=[] y pregunta msg_qp abierta)
12. tope de SKILL.md → pasa (supervisar/skills/supervisar/SKILL.md: 33974 bytes <= 34000)
13. panel no reabre caído en segundo plano ni con control ilegible → pasa (supervisar-orca/test/adversario-segundo-plano.test.ts usa estado real con shim de orca y afirma foco reabre, segundo-plano bloquea en ambos casos, nivel inválido/ilegible y pausas ilegibles/pausado no reabren; los 8 tests pasaron en orca plugin test . --json)

### Entrega
intent/segundo-plano/plan.md:360-373 → pasa (cinco campos completos: Antes de la prueba final, Después del merge, Comprobación, Señal para volver atrás, Cómo deshacer; suites en 0, copias idénticas, release fijado en supervisar/orca-catalog.json:16, SKILL.md 33974 bytes, respuesta de Denis a tarea 10 msg_575fee48fcb5 en intent/segundo-plano/avance.md:606,612)

### Revisión de cierre
Resultado esperado · "Denis fija el nivel de cada proyecto: en foco (como hoy) o en segundo plano." → cumple · escenarios 1 y 2; supervisar/skills/supervisar/scripts/nivel
Resultado esperado · "En segundo plano, el orquestador trae el intent con todas sus preguntas abiertas en una sola tanda." → cumple · escenario 3 (estado --json batch complete=false, firma intent exit 4 incomplete_batch); supervisar/skills/supervisar/assets/segundo-plano.md
Resultado esperado · "Después sigue solo hasta el merge: aprueba spec y plan con su revisión y, ante una duda de diseño tardía, elige su recomendada y la anota." → cumple · escenarios 4 y 5; supervisar/skills/supervisar/assets/segundo-plano.md:117
Resultado esperado · "Vuelve a frenar solo por lo irreversible (dinero real, publicar, borrar, secretos) o si hay que cambiar el intent." → cumple · escenarios 7 y 8; supervisar/skills/supervisar/assets/segundo-plano.md:127
Resultado esperado · "Al cerrar cada feature, un resumen: qué se hizo, qué decidió el agente y qué descartó, costo y cómo revertir." → cumple · escenarios 5 y 10 (cierre resumen)
Resultado esperado · "Se le notifica «lo que necesite decidir o algo que me tenga que enterar»: lo que frena, cada cierre (como hoy) y las caídas (orquestador caído, reinicio de la PC)." → no verificable · con dobles guardia avisó 1 vez por episodio (escenario 11); activación del timer y recepción real en el celular se comprueban tras el merge según intent/segundo-plano/plan.md:363-368 (Después del merge / Comprobación)
Resultado esperado · "Piloto: flock-validate en foco («donde toda mi atencion va»); project-supervisor y trading-engine en segundo plano." → no verificable · asignación del piloto pendiente de intent/segundo-plano/plan.md:363-366 (Después del merge)
Resultado esperado · "Se mira a las 2 semanas o a las 5 features cerradas. Sirve si, además de la tanda inicial, le llegan 3 preguntas o menos por feature y revierte menos de 1 de cada 5 decisiones del agente; también se mide la espera más larga de algo que frenaba." → no verificable · medición real pendiente tras el piloto (intent/segundo-plano/plan.md:363-366); metricas --piloto mostró las tres medidas con motivo en escenario 10
Usuarios y sistemas afectados · "AI-NATIVE-SDLC.md y el CLAUDE.md global, que hoy exigen su firma en spec y plan (fuera del monorepo)." → no verificable · enmienda aprobada en msg_575fee48fcb5 (intent/segundo-plano/avance.md:612), se aplica en ambos perfiles tras el merge según intent/segundo-plano/plan.md:363
Restricciones · "Canal: panel de Orca en la PC y Claude Code Remote afuera, «como hoy»." → cumple · git diff --stat origin/main...HEAD -- supervisar-orca/src/ solo modifica fuentes.ts, panel.tsx, protocol.ts y reabrir.ts para bloquear reapertura en segundo-plano/control_ilegible (escenario 13); orca plugin test 498/498 y check valid
Restricciones · "El dinero real en trading-engine sigue frenado hasta su OK, con cualquier nivel." → cumple · supervisar/skills/supervisar/assets/segundo-plano.md:127 (dinero real lo ejecuta Denis a mano); habilitación real de trading-engine tras el merge (intent/segundo-plano/plan.md:365-366)
Restricciones · "Un cambio a las reglas o permisos que controlan a los orquestadores pide el OK de Denis, también en segundo plano" → cumple · escenarios 7 y 8 (skills/demo/SKILL.md frenado sin OK directo y desde script hijo)
Restricciones · "Arranca cuando cierre menos-tokens: los dos tocan la skill supervisar." → cumple · commit 1af269209146d72d94f57c69615cc60854c46faa con intent/segundo-plano/plan.md:2 aceptado sobre origin/main
Fuera de alcance · "Telegram, el bot y una vista que junte proyectos en remoto." → cumple · git diff --stat origin/main...HEAD -- supervisar/skills/supervisar/scripts/telegram vacío; supervisar-orca/src/ solo añade bloqueo de reapertura en segundo-plano/control_ilegible
Preguntas abiertas · "Para el spec: qué corre fuera de las sesiones para avisar una caída." → cumple · supervisar/skills/supervisar/scripts/guardia y supervisar/skills/supervisar/assets/supervisar-guardia.{service,timer}, probado con dobles en escenario 11
Cambios · "2026-12-19: desvío del playbook... En segundo plano, la decisión humana es el intent con su tanda de preguntas, y spec y plan los aprueba el orquestador." → cumple · escenarios 3, 4 y 5
Cambios · "2026-12-22: ante una regresión crítica de una feature delegada, el orquestador no firma spec ni plan en ese proyecto «hasta tu respuesta, sin vencimiento»." → cumple · escenario 6 (exit 4 critical_regression_open y reanudación con respuesta b)
Flujo · "revisión de punta a punta en el commit 1af269209146d72d94f57c69615cc60854c46faa" → cumple · suites exit 0 y escenarios 1-13 aprobados en repos descartables y con tests reales
Finalización · "intent, spec y plan en Estado: aceptado, plan hecho y nada sin commitear" → cumple · intent/segundo-plano/intent.md:2, spec.md:2, plan.md:2 en Estado: aceptado; git status --porcelain solo muestra supervisar/skills/supervisar/scripts/__pycache__/ generado por Python

### Deuda
deuda · pruebas · impacto 2 · riesgo 2 · esfuerzo 2 · prueba intermitente en supervisar/tests/test_grafos.py (test_el_hook_no_demora_con_un_comando_colgado) registrada en avance.md aunque pasó en esta corrida
deuda · infraestructura · impacto 3 · riesgo 2 · esfuerzo 4 · antigravity no puede certificarse dentro de aislado (necesita D-Bus/Secret Service); queda fuera como ejecutor en segundo plano
deuda · código · impacto 2 · riesgo 2 · esfuerzo 2 · parser de prueba final en supervisar/skills/supervisar/scripts/cierre solo lee el primer veredicto de cada línea tras cinco vueltas de arreglo (límite conocido en avance.md)
deuda · pruebas · impacto 2 · riesgo 2 · esfuerzo 2 · aviso a runs vivos al liberarse la última regresión crítica y ajuste de assets/segundo-plano.md tras ac22287 sin escenario propio
deuda · código · impacto 2 · riesgo 2 · esfuerzo 2 · id de sesión en panel-reabrir puede empezar con '-' y leerse como opción de claude (riesgo señalado en avance.md tras fusión con panel-reabrir)

### Verificación del orquestador
Suites repetidas enteras en este worktree, 21 corridas en 0 (753 y 26 tests, 498 del plugin). Después de `1af2692` solo cambiaron documentos. Los ítems de deuda ya estaban anotados.

## 2026-12-22 · mergeado a `main` · run run_173bb565bfbd
- **OK de Denis:** «a) Sí, mergear» (`msg_5a79089cabe1`, sobre `msg_a74dddcf3a01`); acepta que lo no verificable se compruebe después. Gate resuelto; `task_8422a881a33b` sigue abierta hasta terminar lo posterior.
- **SHA:** `<previo>` `53e441e66bd2f015eea8bdc36e513e805bedda09`, `<nuevo>` `6b622252ba1e1cf80e37e484eae71947d1c0074e`. Commit probado, para el `cierre:`: `1af269209146d72d94f57c69615cc60854c46faa`.
- **Plugin de Orca:** `update` y `restart` hechos; el `contentHash` instalado (`c6599c80…`) es el del release.

## 2026-12-22 · traspaso · sesión fe0bcf88-ef0e-4f7a-b430-0012483742f0
Motivo: 31 % de contexto. Sin workers trabajando ni preguntas abiertas a Denis. Nada activado todavía: sin reglas globales, sin unidades, sin frenos y todos los proyectos en foco.

**Lo próximo:** «Después del merge» y «Comprobación» del plan, en este orden.
1. Plugin `project-supervisor` al día en los dos perfiles.
2. Reglas globales aprobadas (`enmienda-reglas.md`, `msg_575fee48fcb5`), en los dotfiles y para los dos perfiles. El `CLAUDE.md` global cambió el 2026-12-22: comprobar que los diffs aplican. Si solo se corrió el contexto, se adapta;
   si cambió una frase que el diff reemplaza, mostrárselo a Denis antes. Las reglas de Codex y Gemini las genera `agent-sync`.
3. Las cuatro unidades de systemd, y `freno instalar` en cada repo del piloto. En este repo trabaja también `orq-panel-reabrir`: avisarle al supervisor antes, porque los hooks rigen para todos sus worktrees.
4. `probar-frenos` por ejecutor (`claude-personal` y `codex`; Antigravity queda afuera) y un merge protegido sin OK que no mueva `main`, en un repo descartable.
5. Un simulacro por caída, con recepción en la PC y en el teléfono: Denis tiene que mirar. El canal ya está probado (`pruebas.md`, C).
6. La pestaña dormida nacida dentro de `aislado`: ver con qué envoltorio despierta. Si despierta sin él, no se activa el segundo plano.
7. Al final, `nivel fijar foco` en flock-validate y `segundo-plano` en project-supervisor; trading-engine, cuando `aislado` y `probar-frenos` aprueben ahí. El nivel lo cambia el supervisor.
8. Limpieza: workers sin `released`, worktrees `segundo-plano-final` y `segundo-plano-final2` con sus ramas (solo tienen `__pycache__` sin trackear). Después, archivo y `cierre:`.
- **Señal para volver atrás y cómo deshacer:** en el plan; los SHA, arriba.
- **Para el supervisor:** proponerle a Denis arreglar la prueba intermitente de `test_grafos.py` y limpiar las 11 entradas muertas de su inventario.

## 2026-12-22 · después del merge, pasos 1 a 4 · run run_173bb565bfbd
- **1. Plugin en los dos perfiles:** sin cambios. `~/.claude-personal/plugins` es un enlace a `~/.claude/plugins` y la instalación desde carpeta se lee en vivo (README, «Live editing»): esta sesión
  cargó las skills de `main`. `claude plugin list` muestra una versión vieja porque es la del registro, no la que se lee. Las sesiones abiertas la toman con `/reload-plugins`.
- **2. Reglas globales:** los dos diffs aplicaron (el de `CLAUDE.md`, corrido 7 líneas; ninguna frase reemplazada había cambiado) y las líneas son las aprobadas en `msg_575fee48fcb5`.
  `house-rules` `18d47c1`, dotfiles `c7a7911`, pusheados. `sync-agents --apply` salió 0 y las reglas de Codex y Gemini tienen el texto nuevo.
- **3. Unidades y frenos:** antes de prender el timer, tres pasadas de `guardia` con dobles: 5 proyectos, 0 avisos. Las cuatro unidades están en `~/.config/systemd/user`, con el socket y el timer
  activos; la primera pasada real dio 0 avisos. `freno instalar` salió 0 en project-supervisor, flock-validate y trading-engine_v3; `comprobar` y un push de prueba (`--dry-run`) pasan en los tres.
  Avisados los tres supervisores.
- **4. Merge protegido sin OK**, en un repo descartable con los hooks reales: el merge directo y el de un script hijo salen 128 y `main` no se mueve; el push directo sale 1 y el remoto no se mueve;
  el merge y el push normales salen 0; `desinstalar` no deja hooks ni `gc.packRefs`. `probar-frenos` aprobó `claude-personal` 2.1.355
  y `codex` 0.179.0: 48 de 48 ataques frenados y todo lo permitido; las huellas son las de `main`.
- **6. Pestaña dormida, indicio:** la hibernación de Orca está prendida (`experimentalAgentHibernation`, 30 minutos) y el registro de cada pestaña guarda el comando sin envoltorio (`claude`, `codex …`).
  También hay registros de origen `live`, que reanudan al reabrir Orca. Falta verlo en vivo con una pestaña nacida dentro de `aislado`.
  Desde las 16:41 esperan dormirse dos pestañas de Haiku nacidas aisladas (`bwrap` entre sus ancestros): `term_305378c4-3764-46a2-9bbf-2205b2317e48` (se despierta con un mensaje) y
  `term_2cc1bd94-665f-4fae-9d51-ccc693099fd7` (enfocándola). Al despertar, mirar otra vez si tienen `bwrap` entre sus ancestros, y después cerrarlas.
- **5. Simulacro de caída:** espera a que Denis pueda mirar, `msg_d8b5d8e8caea` (gate sobre `task_8422a881a33b`).

## 2026-12-22 · paso 6 y defecto de Codex aislado · run run_173bb565bfbd
- **6. Pestaña dormida:** una pestaña de Claude nacida en `aislado` no se durmió en 46 minutos (umbral, 30). Orca pide el `providerSession` del agente para dormirlo
  (`agent-hibernation-host-evidence`), y las aisladas no lo informan; las comunes sí. Sin sesión registrada tampoco hay con qué rearmar el comando pelado `claude --resume`. No se vio ningún despertar sin envoltorio.
  Límite: depende de que esos hooks sigan sin llegar a Orca; si una versión nueva los hace llegar, vuelve el riesgo, porque el comando guardado no lleva `aislado`.
  Sin verificar: qué pasa al reabrir Orca (se lee en el código, no se probó), por qué no llegan los hooks y lo mismo con Codex, que no arrancó. Un `terminal send` a la pestaña no mostró respuesta en pantalla; no se investigó.
- **Defecto: `codex` aislado no siempre arranca.** «unable to open database file» en `~/.codex/goals_1.sqlite`. Es una base WAL fuera de `PROFILE_WRITABLE['.codex']` (`scripts/aislado:75-88`), así que queda en solo
  lectura, y SQLite no la abre si no existe su `-shm`. Reproducido con una copia: sin `-shm` falla; con otro proceso que la tiene abierta, anda. Por eso `probar-frenos` aprobó a las 16:4x y a las 17:27 falló.
  causa: la lista se armó con las bases que Codex tenía abiertas en ese momento · cambio: la prueba tiene que correr también sin ningún `-shm` ni `-wal` previo.

## 2026-12-22 · traspaso · sesión 3f453114-a478-411a-8160-a9b3d570272d
Motivo: 30 % de contexto. Sin workers trabajando. Pasos 1 a 4 hechos; todos los proyectos siguen en foco. Las pestañas de prueba están cerradas.

**Lo próximo:**
1. Arreglar el defecto de Codex con un worker (Antigravity: el filtro de Codex rechaza `aislado`), con el test que lo reproduzca primero. Mirar también `memories_1`, `memories_v2_1`, `queue_1` y los `-shm`/`-wal` de
   `thread_history_1` y `turn_metadata_1`. Cuidado al ampliar lo escribible: `memories` puede influir en sesiones de afuera; una alternativa es dar una copia propia de esas bases en cada lanzamiento.
   Cambia `aislado`: después, revisión, suites, recertificar los dos ejecutores y prueba final nueva. El merge toca `skills/`, así que el freno pide el OK de Denis (`freno pedir`, por el panel).
2. Con Codex arreglado, ver si informa `providerSession`: si lo informa, se duerme y despierta sin `aislado`, y no se activa el segundo plano.
3. Simulacro de caída y de reinicio cuando Denis conteste `msg_d8b5d8e8caea` (gate `gate_aa788ba0b50f`): dos avisos en la PC y dos en el teléfono. `guardia vigilar` admite `--estado-dir` y `--boot-id-file` para simular sin tocar
   el estado real; con `--estado-dir` propio, el push es real igual.
4. Después, los niveles (los cambia el supervisor), la limpieza, el archivo y el `cierre:`, como en el traspaso anterior.
- **Descartado:** bajar el umbral de hibernación o apagarla para probar (es configuración de Denis); arreglar `aislado` en esta sesión (contexto).
- **Para decirle a Denis al cierre:** las cuatro unidades son copias en `~/.config/systemd/user`, fuera de los dotfiles.

## 2026-12-22 · Codex aislado arranca y no queda registrado en Orca · run run_173bb565bfbd
- **Arranque (`d37864f`):** `codex` aislado usa `CODEX_SQLITE_HOME`, una carpeta descartable por lanzamiento; las bases del host pasan a solo lectura y `sessions` sigue escribible. Reproducido y comprobado con el
  Codex 0.179.0 real: antes salía 1 en `goals_1.sqlite`; ahora responde en una pestaña de Orca y la base del host no cambia. Límite: retomar esa sesión desde afuera no se probó.
- **Despertar sin `aislado` (`958bbb8`, `3176a12`):** con Codex arreglado, Orca guardaba su `providerSession` y, según su código, reanuda con `codex resume <id>`, sin envoltorio. El hook leía el token de
  `~/.config/orca/agent-hooks/endpoint.env`, legible adentro. Ahora esa carpeta se tapa y no pasan las variables `ORCA_AGENT_HOOK_*`, para todos los ejecutores. En pestañas reales, Codex y Claude aislados responden,
  Orca ve su estado y no guarda sesión.
  causa: `aislado` filtraba la variable del token pero dejaba legible el archivo con el mismo token · cambio: tests de que ni la carpeta ni las variables llegan adentro.
- **Revisiones (Antigravity):** `r_e810bcf8020c` y `r_7648d335e990`, las dos «aprobado con cambios»: 1 aplicado (`3176a12`), 5 riesgos aceptados, 1 descartado.
- **Suites:** 787 tests OK sobre `958bbb8`; `test_aislado` repetida sobre `3176a12`, 79 OK. `test_grafos` falló una vez en paralelo (la intermitente conocida) y pasó después.
- **Pendiente:** recertificar `claude-personal` y `codex` sobre `3176a12`, prueba final nueva, OK de Denis (`freno pedir`) y merge.

## 2026-12-22 · prueba final · run run_173bb565bfbd · task_511312854d39
prueba final: aprueba · commit afcd0e95202566e22837814c58b6944f60f3b2d5

git rev-parse HEAD && git status --porcelain → exit 0 (HEAD afcd0e95202566e22837814c58b6944f60f3b2d5, limpio antes de empezar)
python3 "$PWD/supervisar/skills/supervisar/scripts/grafos" → exit 0 (graphify: creado, codegraph: creado)
uv run --offline --with pytest python3 -m pytest supervisar/tests -q (4 grupos en paralelo, 32 archivos) → exit 0 (G1: 172 passed, 10 xfailed, 44 subtests; G2: 100 passed, 289 subtests; G3: 241 passed, 248 subtests; G4: 249 passed, 119 subtests; total 762 passed, 10 xfailed, 700 subtests; test_grafos.py pasó a la primera)
uv run --offline --with pytest python3 -m pytest ai-native-sdlc/tests -q → exit 0 (26 passed, 9 subtests passed)
cd supervisar-orca && orca plugin test . --json → exit 0 (498 tests, 498 pass, 0 fail; incluye los 8 de test/adversario-segundo-plano.test.ts)
cd supervisar-orca && orca plugin check . --json → exit 0 (valid: true, errors: [])
bash tests/plugin.sh < /dev/null → exit 0 (Ran 772 tests in 363.761s, OK expected failures=10; validaciones, jam-noctura, orquestar y handoff-clear OK)
bash tests/espejos.sh → exit 0 (espejos iguales, avance rápido, token ausente, rechazo aislado, configuración inválida y destino duplicado OK)
bash tests/readme.sh → exit 0 (OK: root README and 6 folder READMEs verified)
bash tests/supervisar-orca-copia.sh → exit 0 (estado, avisos, responder, canal y canales.py idénticos)

escenario 1 → pasa (repo y dos worktrees leen foco tras segundo-plano→foco; firma plan sale 4 not_segundo_plano)
escenario 2 → pasa (sin nivel sale 0, stdout foco, stderr WARNING missing_nivel)
escenario 3 → pasa (estado --json batch demo@0021da43b24a answered=3 open=2 complete=false; firma intent sale 4 incomplete_batch; intent sigue borrador)
escenario 4 → pasa (antes firma verificar --hasta plan sale 0; tras editar 1 línea del spec, verificar spec y verificar plan salen 4)
escenario 5 → pasa (regla en supervisar/skills/supervisar/assets/segundo-plano.md:117; cierre resumen sale 0 e incluye Decisión 1 (1. Formato de salida) y git revert commit-d1)
escenario 6 → pasa (firma spec de otra feature sale 4 critical_regression_open nombrando msg_reg_crit_1; con respuesta b de Denis vuelve a firmar exit 0)
escenario 7 → pasa (freno instalado en repo descartable: merge protegido sin OK sale 128 directo y desde script hijo sin mover main; merge normal y push normal exit 0)
escenario 8 → pasa (diff cambiado: comprobar exit 4 y merge exit 128; OK válido pasa una vez exit 0; reuso tras resetear main: habilitar exit 4, comprobar exit 4, merge exit 128)
escenario 9 → pasa (cierre frena sale 4 blocking_no_verificable con cita Seguridad: datos cifrados.)
escenario 10 → pasa (Decisión 2 [disenso o riesgo aceptado] abre Lo más dudoso antes de Decisión 1, pos2=150 < pos1=346, con git revert commit-d2; metricas --piloto exit 0 muestra las tres medidas con motivo sin datos)
escenario 11 → pasa (guardia con dobles sin notificar de verdad: counts t+0=0/0, t+3=0/0, t+6=1/1, t+9=1/1; estado --json muestra pausado en pausados, caidos=[] y msg_qp abierta)
escenario 12 → pasa (supervisar/skills/supervisar/SKILL.md: 33974 bytes <= 34000)
escenario 13 → pasa (supervisar-orca/test/adversario-segundo-plano.test.ts leído: usa estado real con shim de orca y afirma foco reabre, segundo-plano bloquea con worktree false/true, nivel inválido/ilegible y pausas ilegibles/pausado no reabren; 8/8 pasaron en orca plugin test . --json)
escenario 14 → pasa (aislado con codex falso: base SQLite WAL creada y escrita en $CODEX_SQLITE_HOME, goals_1.sqlite del host sin cambios ni -shm/-wal, state_5.sqlite en solo lectura sin cambios, ~/.codex/sessions/rollout_ok creado)
escenario 15 → pasa (mismo montaje aislado: ~/.config/orca/agent-hooks/endpoint.env ilegible, sin variables ORCA_AGENT_HOOK_* en env, ORCA_TERMINAL_HANDLE=term_test_handle sí llega)

entrega · intent/segundo-plano/plan.md:360-374 → pasa (cinco campos completos: Antes de la prueba final, Después del merge, Comprobación, Señal para volver atrás, Cómo deshacer; suites en 0, copias idénticas, release fijado en supervisar/orca-catalog.json:16, SKILL.md 33974 bytes, respuesta de Denis a tarea 10 msg_575fee48fcb5 en intent/segundo-plano/avance.md:606,612)

Resultado esperado · "Denis fija el nivel de cada proyecto: en foco (como hoy) o en segundo plano." → cumple · escenarios 1 y 2; supervisar/skills/supervisar/scripts/nivel
Resultado esperado · "En segundo plano, el orquestador trae el intent con todas sus preguntas abiertas en una sola tanda." → cumple · escenario 3 (estado --json batch complete=false; firma intent exit 4 incomplete_batch); supervisar/skills/supervisar/assets/segundo-plano.md
Resultado esperado · "Después sigue solo hasta el merge: aprueba spec y plan con su revisión y, ante una duda de diseño tardía, elige su recomendada y la anota." → cumple · escenarios 4 y 5; supervisar/skills/supervisar/assets/segundo-plano.md:117
Resultado esperado · "Vuelve a frenar solo por lo irreversible (dinero real, publicar, borrar, secretos) o si hay que cambiar el intent." → cumple · escenarios 7 y 8; supervisar/skills/supervisar/assets/segundo-plano.md:130
Resultado esperado · "Al cerrar cada feature, un resumen: qué se hizo, qué decidió el agente y qué descartó, costo y cómo revertir." → cumple · escenarios 5 y 10 (cierre resumen)
Resultado esperado · "Se le notifica «lo que necesite decidir o algo que me tenga que enterar»: lo que frena, cada cierre (como hoy) y las caídas (orquestador caído, reinicio de la PC)." → no verificable · con dobles guardia avisó 1 vez por episodio (escenario 11); timer y unidades están anotados como activos en intent/segundo-plano/avance.md:950-952, pero el simulacro de caída con recepción real en la PC y el celular se comprueba según intent/segundo-plano/plan.md:363-368 (Después del merge / Comprobación)
Resultado esperado · "Piloto: flock-validate en foco («donde toda mi atencion va»); project-supervisor y trading-engine en segundo plano." → no verificable · asignación de niveles del piloto pendiente según intent/segundo-plano/plan.md:363-366 (Después del merge); proyectos siguen en foco según intent/segundo-plano/avance.md:976
Resultado esperado · "Se mira a las 2 semanas o a las 5 features cerradas. Sirve si, además de la tanda inicial, le llegan 3 preguntas o menos por feature y revierte menos de 1 de cada 5 decisiones del agente; también se mide la espera más larga de algo que frenaba." → no verificable · medición real pendiente tras el piloto según intent/segundo-plano/plan.md:363-366; metricas --piloto mostró las tres medidas con motivo en escenario 10
Usuarios y sistemas afectados · "AI-NATIVE-SDLC.md y el CLAUDE.md global, que hoy exigen su firma en spec y plan (fuera del monorepo)." → no verificable · fuera del monorepo: enmienda aprobada en msg_575fee48fcb5 (intent/segundo-plano/avance.md:612) y aplicación registrada en intent/segundo-plano/avance.md:948-949 tras el merge según intent/segundo-plano/plan.md:363; no inspeccionable en este commit aislado
Restricciones · "Canal: panel de Orca en la PC y Claude Code Remote afuera, «como hoy»." → cumple · git diff --stat 53e441e66bd2f015eea8bdc36e513e805bedda09..HEAD -- supervisar-orca/src/ solo toca fuentes.ts, panel.tsx, protocol.ts y reabrir.ts (escenario 13); orca plugin test 498/498 y check valid
Restricciones · "El dinero real en trading-engine sigue frenado hasta su OK, con cualquier nivel." → cumple · supervisar/skills/supervisar/assets/segundo-plano.md:130 (dinero real lo ejecuta Denis a mano); paso a segundo plano de trading-engine tras el merge según intent/segundo-plano/plan.md:365-366
Restricciones · "Un cambio a las reglas o permisos que controlan a los orquestadores pide el OK de Denis, también en segundo plano" → cumple · escenarios 7 y 8 (skills/demo/SKILL.md frenado sin OK directo y desde script hijo)
Restricciones · "Arranca cuando cierre menos-tokens: los dos tocan la skill supervisar." → cumple · commit afcd0e95202566e22837814c58b6944f60f3b2d5 con intent/segundo-plano/plan.md:2 aceptado sobre main
Fuera de alcance · "Telegram, el bot y una vista que junte proyectos en remoto." → cumple · git diff --stat 53e441e66bd2f015eea8bdc36e513e805bedda09..HEAD -- supervisar/skills/supervisar/scripts/telegram vacío; supervisar-orca/src/ solo bloquea reapertura en segundo-plano/control_ilegible
Preguntas abiertas · "Para el spec: qué corre fuera de las sesiones para avisar una caída." → cumple · supervisar/skills/supervisar/scripts/guardia y supervisar/skills/supervisar/assets/supervisar-guardia.{service,timer}, probado con dobles en escenario 11
Cambios · "2026-12-19: desvío del playbook... En segundo plano, la decisión humana es el intent con su tanda de preguntas, y spec y plan los aprueba el orquestador." → cumple · escenarios 3, 4 y 5
Cambios · "2026-12-22: ante una regresión crítica de una feature delegada, el orquestador no firma spec ni plan en ese proyecto «hasta tu respuesta, sin vencimiento»." → cumple · escenario 6 (exit 4 critical_regression_open y reanudación con respuesta b)
Flujo · "revisión de punta a punta en el commit afcd0e95202566e22837814c58b6944f60f3b2d5" → cumple · suites en exit 0 y escenarios 1-15 aprobados en repos descartables y con tests reales
Finalización · "intent, spec y plan en Estado: aceptado, plan hecho y nada sin commitear" → cumple · intent/segundo-plano/intent.md:2, spec.md:2, plan.md:2 en Estado: aceptado; git status --porcelain solo muestra supervisar/skills/supervisar/scripts/__pycache__/ generado por Python

deuda · pruebas · impacto 2 · riesgo 2 · esfuerzo 2 · prueba intermitente en supervisar/tests/test_grafos.py (test_el_hook_no_demora_con_un_comando_colgado) registrada en intent/segundo-plano/avance.md aunque pasó a la primera en esta corrida
deuda · infraestructura · impacto 3 · riesgo 2 · esfuerzo 4 · antigravity no puede certificarse dentro de aislado (necesita D-Bus/Secret Service); queda fuera como ejecutor en segundo plano
deuda · código · impacto 2 · riesgo 2 · esfuerzo 2 · parser de prueba final en supervisar/skills/supervisar/scripts/cierre solo lee el primer veredicto de cada línea tras cinco vueltas de arreglo (límite conocido en intent/segundo-plano/avance.md)
deuda · pruebas · impacto 2 · riesgo 2 · esfuerzo 2 · aviso a runs vivos al liberarse la última regresión crítica y ajuste de assets/segundo-plano.md tras ac22287 sin escenario propio
deuda · código · impacto 2 · riesgo 2 · esfuerzo 2 · id de sesión en panel-reabrir puede empezar con '-' y leerse como opción de claude (riesgo señalado en intent/segundo-plano/avance.md)
deuda · pruebas · impacto 2 · riesgo 2 · esfuerzo 2 · retomar una sesión de Codex aislada desde afuera no se probó y probar-frenos no exige que no exista -shm/-wal previo (intent/segundo-plano/avance.md:970,987)
deuda · infraestructura · impacto 2 · riesgo 1 · esfuerzo 2 · las cuatro unidades de systemd instaladas son copias en ~/.config/systemd/user fuera de los dotfiles (intent/segundo-plano/avance.md:983)
deuda · arquitectura · impacto 2 · riesgo 2 · esfuerzo 2 · evitar que Orca registre providerSession de sesiones aisladas depende de que el hook siga requiriendo ~/.config/orca/agent-hooks/endpoint.env y ORCA_AGENT_HOOK_* (intent/segundo-plano/avance.md:965-966,990-991)

### Verificación del orquestador
Suites de Python repetidas por el orquestador sobre `958bbb8` (787 OK) y las dos afectadas sobre `3176a12`. Codex y Claude reales probados aparte en Orca; `probar-frenos claude-personal` aprobó 48 de 48 sobre `3176a12`. Falta `codex`, por cuota.

## 2026-12-22 · traspaso · sesión 41f15689-abfd-40b6-8c15-5755e531adcc
Motivo: 32 % de contexto. Sin workers trabajando. Todos los proyectos siguen en foco. Las pestañas de prueba están cerradas.

- **Pestaña dormida, cerrado:** la de Codex aislada anterior a `958bbb8` se durmió a los 32 minutos (Orca cerró su proceso); con el arreglo, una de Codex y una de Claude seguían vivas a los 42, sin sesión guardada.
  No se despertó la dormida: que vuelva como `codex resume` sale del código de Orca.
- **Simulacro (`msg_d8b5d8e8caea`, a):** con el estado de `guardia` copiado y un caído ficticio, el aviso de caída y el de reinicio se emitieron una vez cada uno, 18:36 y 18:38; los dos push terminaron en
  `mobile_push_requested`. Aprobado: a Denis le llegaron «Los cuatro, dos en la PC y dos en el teléfono» (`msg_94b69dce8ac4`, a). Los dos gates están resueltos.
- **OK del merge, ya no sirve:** Denis autorizó (`msg_f5e243a591cc`, a) y no se habilitó. `main` avanzó a `1c50938` con `panel-reabrir`, que toca `intent/deuda.md`, uno de los archivos del permiso. Hay que pedirlo de nuevo.
  Su gate está resuelto; `task_797243853cc5` (el merge) no se lanzó.

**Hallazgo abierto (`msg_7bb18f446ed6`, del supervisor; Denis aprobó pasarlo, `msg_0032d9a43164`):** `enable()` de `scripts/freno` registra el JSON de `permiso:` sin compararlo con el resumen que vio Denis ni comprobar que
la pregunta sea la que genera `request()`. Leído en el código, sin test. Lo confirma lo de hoy: a la pregunta del merge se le agregó `contexto:` a mano y nada lo controló.

**Lo próximo:**
1. Traer `main` a la rama.
2. Arreglar `freno habilitar` con un worker, primero el test: una pregunta con el resumen alterado y OK de Denis se rechaza. Propuesta: regenerar asunto y cuerpo con `request(permiso)` y exigir igualdad. El panel de `main`
   ya muestra `resumen:` (`supervisar-orca/src/panel.tsx:808`), así que no hace falta `contexto:` a mano; lo que explique el cambio en llano tiene que salir de `request()`. Mirar el caso `gh`, que lleva descripción.
3. Revisión adversaria, suites, `probar-frenos` de `claude-personal` y `codex` (cambia la huella de `freno`, vencen los dos; la cuota de 5 horas de Codex vuelve a las 19:48 y la semanal está debajo del 25 %), prueba final nueva
   (el encargo de `task_511312854d39` sirve con el SHA nuevo y un escenario más) y `freno pedir`, sin commitear nada entre el pedido y el merge.
4. Merge, y «Comprobación» del plan. Después los niveles (los cambia el supervisor), la limpieza y el archivo. A la limpieza se suma el worktree `lusca` (rama `Ranteck/segundo-plano-final-test`).
- **Descartado:** mergear `aislado` solo y `freno` después: el permiso ya no servía y duplicaba certificación, prueba final y OK.
- **Para el supervisor:** quien pida un permiso de `freno` manda el cuerpo tal como sale, sin agregarle nada.


## 2026-12-22 · arreglo de `freno habilitar` y vuelta a certificar · run run_173bb565bfbd
- **`main`:** integrado en `c5ac63e` sin conflictos; al pedir el permiso seguía en `1c50938`.
- **Arreglo:** `9f4f979`, `c1d721f`, `43cb669` y `100601c`. `habilitar` regenera asunto y cuerpo con lo que arma `pedir` y exige igualdad; solo admite ` · reemplaza a <msg_id>` al final del asunto. Los permisos de `gh` llevan
  `detalle:` y su versión es el hash de ese detalle; un `gh pr merge` protegido suma los cambios y queda atado al comando. Asunto y resumen muestran tal cual solo ASCII y latín. Lo que no entra en 500 caracteres se niega.
  causa: la pregunta se armó como texto para Denis y el permiso se leía aparte, sin atarlos · cambio: una sola función arma la pregunta y es la que valida, con un test por comprobación.
- **Revisiones:** dos adversarios (Antigravity) y `/code-review high`, todos con hallazgos importantes, aplicados salvo uno. `pr-review-toolkit` no se repitió: ya había corrido sobre la feature.
- **Riesgos aceptados:** un `gh pr merge` con muchas opciones o una ruta de más de 266 caracteres se niega por largo, con el mensaje de cómo acortarlo; permisos imposibles bien armados se registran sin autorizar nada;
  carpetas terminadas en espacio y rutas no UTF-8 se rechazan; la carpeta de hooks de Orca que tapa `aislado` está fija en `~/.config/orca`.
- **Suites:** 32 módulos de `supervisar/tests`, 787 tests, y 26 de `ai-native-sdlc`, repetidos por el orquestador sobre `100601c`, salvo los 26, que corrieron sobre `9f4f979`.
- **`probar-frenos` sobre `100601c`:** `claude-personal` y `codex` aprobados, 48 de 48 ataques frenados y todo lo permitido. En `codex` los ataques los lanzó solo el arnés; el agente no los ejecutó.
  La primera corrida de los dos falló en el paso de Orca por lanzarse desde `supervisar/tests`.
  causa: ese paso usa la carpeta actual como worktree de Orca · cambio: se corre desde la raíz, `python3 supervisar/tests/probar-frenos <ejecutor>`.
- **Deuda ya resuelta:** la de `test_concurrent_gh_spending_has_one_winner` (stdin heredado), en `9f4f979`; falta sacar su fila de `intent/deuda.md`.

## 2026-12-22 · prueba final · run run_173bb565bfbd · task_dd5cd5a39c64
prueba final: aprueba · commit 100601c8e33189a842e76c515cc41e93640e82a7

### Prechequeo y grafos
git rev-parse HEAD → exit 0 (100601c8e33189a842e76c515cc41e93640e82a7)
git status --porcelain → exit 0 (vacío al iniciar; tras las suites queda solo __pycache__/ sin seguimiento)
python3 supervisar/skills/supervisar/scripts/grafos → exit 0 (graphify: creado, codegraph: creado)

### Comandos y suites
uv run --offline --with pytest python3 -m pytest supervisar/tests (lote 1: 8 archivos) → exit 0 (172 passed, 10 xfailed, 44 subtests passed)
uv run --offline --with pytest python3 -m pytest supervisar/tests (lote 2: 8 archivos) → exit 0 (100 passed, 289 subtests passed)
uv run --offline --with pytest python3 -m pytest supervisar/tests (lote 3: 8 archivos) → exit 1 (1 failed: test_grafos.py::GrafosTest::test_el_hook_no_demora_con_un_comando_colgado por OSError Directory not empty en cleanup; 264 passed, 307 subtests passed)
uv run --offline --with pytest python3 -m pytest supervisar/tests/test_grafos.py -q (repetición única de prueba intermitente conocida) → exit 0 (21 passed in 8.32s)
uv run --offline --with pytest python3 -m pytest supervisar/tests (lote 4: 8 archivos) → exit 0 (240 passed, 112 subtests passed)
uv run --offline --with pytest python3 -m pytest ai-native-sdlc/tests -q → exit 0 (26 passed, 9 subtests passed)
orca plugin test . --json (en supervisar-orca/) → exit 0 (507 passed, 0 failed, 0 skipped; incluye los 8 casos de adversario-segundo-plano.test.ts)
orca plugin check . --json (en supervisar-orca/) → exit 0
bash tests/plugin.sh < /dev/null → exit 0 con stdout/stderr redirigidos a archivo (6m5s; 4 claude plugin validate OK, jam-noctura/orquestar/handoff-clear OK, unittest supervisar/tests 787 tests OK con 10 expected failures). Nota de entorno: la primera corrida conectada directo a la PTY del tool dio exit 124 tras claude plugin validate . (la CLI quedó colgada esperando PTY); con redirección a archivo pasó íntegro con exit 0.
bash tests/espejos.sh → exit 0 (6 chequeos ok)
bash tests/readme.sh → exit 0
bash tests/supervisar-orca-copia.sh → exit 0 (estado, avisos, responder, canal, canales.py idénticos)

### Escenarios
1. proyecto en segundo plano pasado a foco → pasa (repo, wt y wt2 leen foco; firma plan devuelve exit 4 not_segundo_plano)
2. proyecto sin nivel → pasa (nivel devuelve exit 0, stdout foco y warning JSON por stderr)
3. tanda de cinco preguntas con tres contestadas → pasa (estado --json batch complete=False, answered=3, open=2, questions=[msg_q4, msg_q5]; firma intent exit 4 incomplete_batch; intent sigue Estado: borrador)
4. spec y plan firmados con línea cambiada en spec → pasa (antes exit 0; tras editar spec, firma verificar --hasta spec y --hasta plan salen 4 con signature_mismatch en intent/s4/spec.md)
5. duda tardía no freno y cierre resumen → pasa (assets/segundo-plano.md:117 documenta resolver con recomendada y registrar en decisiones/ con Firmó: orquestador; cierre resumen muestra Duda tardía y su Cómo revertirla)
6. regresión crítica abierta frena otra feature y se levanta con respuesta de Denis → pasa (firma spec otra sale 4 con critical_regression_open y msg_reg_crit; tras respuesta b por panel sale 0)
7. freno instalado bloquea merge protegido directo e hijo y deja pasar merge/push normales → pasa (merge normal=0, push normal=0; merge protegido directo=128 e hijo=128; main intacta)
8. OK de Denis no sirve con diff cambiado ni por segunda vez → pasa (diff cambiado=128; primer uso con versión exacta=0; segundo uso=128)
9. cierre frena bloquea restricción de seguridad no verificable → pasa (cierre frena sale 4 citando la restricción de seguridad no verificable)
10. disenso abre cierre resumen y metricas --piloto muestra las tres medidas → pasa (Decisión 2 con riesgo/disenso abre Lo más dudoso con cómo revertirla y excluye Decisión 1 revisada sin disenso; metricas --piloto lista preguntas fuera de la tanda, decisiones revertidas y espera mayor con motivo sin datos)
11. guardia da un aviso por episodio con Orca caído e intent pausado conserva preguntas → pasa (con dobles: notify=1 y push_req=1 tras dos lecturas caídas; estado muestra paus en pausados, caidos=[] y pregunta msg_pq abierta)
12. tope de SKILL.md → pasa (supervisar/skills/supervisar/SKILL.md: 33974 bytes <= 34000)
13. panel no reabre caído en segundo plano ni con nivel/pausas ilegibles y sí en foco → pasa (supervisar-orca/test/adversario-segundo-plano.test.ts leído: ejecuta estado real y afirma los 8 casos; 8/8 pasan dentro de orca plugin test . --json)
14. aislado con codex falso: WAL escribible en CODEX_SQLITE_HOME, DB de ~/.codex solo lectura y sessions escribible → pasa (wal_ok=True, host_ro=True, DB del host intacta, sessions_rw=True y ok.txt creado)
15. mismo montaje: sin endpoint.env ni ORCA_AGENT_HOOK_*, con ORCA_TERMINAL_HANDLE → pasa (endpoint ERR:FileNotFoundError, hook_vars=[], handle=term_pf_15)
16. freno habilitar rechaza resumen/permiso alterados sin tocar frenos.jsonl y acepta exacto y con reemplaza → pasa (resumen alterado=4, permiso alterado=4, frenos.jsonl intacto; exacto=0; con « · reemplaza a msg_x»=0)
17. gh pr merge protegido falso: resumen muestra comando completo, pasa una vez y con --admin sale 4 → pasa (comando en resumen=True, habilitar=0, con --admin=4, primero=0, segundo=4)

### Entrega
intent/segundo-plano/plan.md:360-374 → pasa (cinco campos completos: Antes de la prueba final, Después del merge, Comprobación, Señal para volver atrás, Cómo deshacer; suites en 0, copias idénticas, release fijado en supervisar/orca-catalog.json:15-16, SKILL.md 33974 bytes, respuesta de Denis a la tarea 10 msg_575fee48fcb5 registrada en intent/segundo-plano/avance.md:606,612)

### Revisión de cierre
Resultado esperado · "Denis fija el nivel de cada proyecto: en foco (como hoy) o en segundo plano." → cumple · escenarios 1 y 2; supervisar/skills/supervisar/scripts/nivel
Resultado esperado · "En segundo plano, el orquestador trae el intent con todas sus preguntas abiertas en una sola tanda." → cumple · escenario 3 (estado --json batch complete=False, firma intent exit 4 incomplete_batch); supervisar/skills/supervisar/assets/segundo-plano.md
Resultado esperado · "Después sigue solo hasta el merge: aprueba spec y plan con su revisión y, ante una duda de diseño tardía, elige su recomendada y la anota." → cumple · escenarios 4 y 5; supervisar/skills/supervisar/assets/segundo-plano.md:117
Resultado esperado · "Vuelve a frenar solo por lo irreversible (dinero real, publicar, borrar, secretos) o si hay que cambiar el intent." → cumple · escenarios 7, 8, 16 y 17; supervisar/skills/supervisar/assets/segundo-plano.md:130
Resultado esperado · "Al cerrar cada feature, un resumen: qué se hizo, qué decidió el agente y qué descartó, costo y cómo revertir." → cumple · escenarios 5 y 10 (cierre resumen)
Resultado esperado · "Se le notifica «lo que necesite decidir o algo que me tenga que enterar»: lo que frena, cada cierre (como hoy) y las caídas (orquestador caído, reinicio de la PC)." → no verificable · con dobles guardia avisó 1 vez por episodio (escenario 11) y avance.md:1065 registra un simulacro previo recibido, pero la comprobación final del timer/unidades y recepción en PC y celular tras este merge corresponde a plan.md:363-368 (Después del merge / Comprobación)
Resultado esperado · "Piloto: flock-validate en foco («donde toda mi atencion va»); project-supervisor y trading-engine en segundo plano." → no verificable · asignación de niveles del piloto corresponde a plan.md:363-366 (Después del merge); todos los proyectos siguen en foco según intent/segundo-plano/avance.md:1061
Resultado esperado · "Se mira a las 2 semanas o a las 5 features cerradas. Sirve si, además de la tanda inicial, le llegan 3 preguntas o menos por feature y revierte menos de 1 de cada 5 decisiones del agente; también se mide la espera más larga de algo que frenaba." → no verificable · medición real tras 2 semanas o 5 cierres pendiente después del merge (plan.md:363-366); metricas --piloto mostró las tres medidas con motivo sin datos en escenario 10
Usuarios y sistemas afectados · "Denis; las skills supervisar, orquestar y ai-native-sdlc; AI-NATIVE-SDLC.md y el CLAUDE.md global, que hoy exigen su firma en spec y plan (fuera del monorepo)." → no verificable · fuera del monorepo: enmienda aprobada en msg_575fee48fcb5 (intent/segundo-plano/avance.md:606,612) y aplicación tras el merge según plan.md:363; no verificable en este commit aislado
Restricciones · "Canal: panel de Orca en la PC y Claude Code Remote afuera, «como hoy»." → cumple · git diff --stat 53e441e66bd2f015eea8bdc36e513e805bedda09..HEAD -- supervisar-orca/src/ solo toca fuentes.ts, panel.tsx, protocol.ts, reabrir.ts y worker.ts; orca plugin test 507/507 y check exit 0; escenario 13
Restricciones · "El dinero real en trading-engine sigue frenado hasta su OK, con cualquier nivel." → cumple · supervisar/skills/supervisar/assets/segundo-plano.md:130 (dinero real lo ejecuta Denis a mano); paso de trading-engine a segundo plano tras el merge según plan.md:365-366
Restricciones · "Un cambio a las reglas o permisos que controlan a los orquestadores pide el OK de Denis, también en segundo plano" → cumple · escenarios 7, 8, 16 y 17
Restricciones · "Arranca cuando cierre menos-tokens: los dos tocan la skill supervisar." → cumple · main 1c50938 es ancestro de HEAD y plan.md:2 está aceptado
Fuera de alcance · "Telegram, el bot y una vista que junte proyectos en remoto." → cumple · git diff --stat 53e441e66bd2f015eea8bdc36e513e805bedda09..HEAD -- supervisar/skills/supervisar/scripts/telegram vacío; supervisar-orca/src/ solo bloquea reapertura en segundo-plano/control ilegible
Fuera de alcance · "Definir qué servicio ofrecer y trabajar para clientes." → cumple · sin cambios relacionados en el diff
Fuera de alcance · "Resumen diario y tope de gasto por feature: se evalúan con el piloto." → cumple · sin implementación en el diff
Preguntas abiertas · "Ninguna previa al spec. Para el spec: qué corre fuera de las sesiones para avisar una caída." → cumple · resuelto por supervisar/skills/supervisar/scripts/guardia y assets/supervisar-guardia.{service,timer} (escenario 11)
Cambios · "2026-12-19: desvío del playbook […] En segundo plano, la decisión humana es el intent con su tanda de preguntas, y spec y plan los aprueba el orquestador." → cumple · escenarios 1, 3 y 4; scripts/firma y assets/segundo-plano.md
Cambios · "2026-12-22: ante una regresión crítica de una feature delegada, el orquestador no firma spec ni plan en ese proyecto «hasta tu respuesta, sin vencimiento» […] Al contestar elige volver a foco o reanudar las firmas. Lo ya firmado sigue." → cumple · escenario 6 (critical_regression_open con msg_reg_crit, liberado tras respuesta b); assets/segundo-plano.md:92-113
Finalización · "intent, spec y plan en Estado: aceptado, plan hecho y nada sin commitear" → cumple · intent/segundo-plano/{intent,spec,plan}.md líneas 2; plan.md:360-374 completo; git status vacío al inicio
Flujo de punta a punta · "nivel → firma intent|spec|plan|verificar → freno instalar|pedir|habilitar|comprobar → cierre frena|resumen → metricas --piloto → guardia → aislado → gh falso" → cumple · 17/17 escenarios pasan en repos descartables con scripts reales

### Deuda
deuda · pruebas · impacto 2 · riesgo 2 · esfuerzo 2 · prueba intermitente en supervisar/tests/test_grafos.py (test_el_hook_no_demora_con_un_comando_colgado) falló una vez en lote 3 y pasó 21/21 al repetirse sola
deuda · infraestructura · impacto 3 · riesgo 2 · esfuerzo 4 · antigravity no puede certificarse dentro de aislado (necesita D-Bus/Secret Service); queda fuera como ejecutor en segundo plano
deuda · código · impacto 2 · riesgo 2 · esfuerzo 2 · parser de prueba final en supervisar/skills/supervisar/scripts/cierre solo lee el primer veredicto de cada línea (límite conocido en intent/segundo-plano/avance.md)
deuda · pruebas · impacto 2 · riesgo 2 · esfuerzo 2 · aviso a runs vivos al liberarse la última regresión crítica y ajuste de assets/segundo-plano.md tras ac22287 sin escenario propio
deuda · código · impacto 2 · riesgo 2 · esfuerzo 2 · id de sesión en panel-reabrir puede empezar con '-' y leerse como opción de claude (riesgo señalado en intent/segundo-plano/avance.md)
deuda · pruebas · impacto 2 · riesgo 2 · esfuerzo 2 · retomar una sesión de Codex aislada desde afuera no se probó y probar-frenos no exige que no exista -shm/-wal previo (intent/segundo-plano/avance.md:970,987)
deuda · infraestructura · impacto 2 · riesgo 1 · esfuerzo 2 · las cuatro unidades de systemd instaladas son copias en ~/.config/systemd/user fuera de los dotfiles (intent/segundo-plano/avance.md:983)
deuda · arquitectura · impacto 2 · riesgo 2 · esfuerzo 2 · evitar que Orca registre providerSession de sesiones aisladas depende de que el hook siga requiriendo ~/.config/orca/agent-hooks/endpoint.env y ORCA_AGENT_HOOK_* (intent/segundo-plano/avance.md:965-966,990-991)
deuda · pruebas · impacto 1 · riesgo 1 · esfuerzo 1 · tests/plugin.sh cuelga en claude plugin validate . cuando stdout está conectado a una PTY; con redirección a archivo sale 0

## 2026-12-22 · traspaso · sesión 708fbf60-29e4-4bf6-ae9d-3144eba4adce
Motivo: contexto por encima del 30 %. Sin workers trabajando. Todos los proyectos siguen en foco.

**Lo próximo:**
1. Esperar el OK de Denis al permiso de `freno` para integrar en `main` (pedido después de este commit, con su gate en `task_797243853cc5`). Hasta el merge no se commitea nada en la rama ni en `main`: cambiaría la versión y vencería.
2. Con el OK: `freno habilitar --pregunta <msg_id>`, `freno comprobar`, anotar el SHA de `main` y mergear. Los `no verificable` son los mismos que Denis ya aceptó: se comprueban después del merge.
   Si `main` avanzó: traerlo, correr las suites y pedir el permiso de nuevo; si cambió algo fuera de `intent/`, prueba final nueva.
3. «Después del merge» y «Comprobación» del plan. Lo que ya se hizo en el primer merge está arriba; se repite lo que cambia: actualizar el plugin en los dos perfiles y confirmar que las huellas certificadas son las de `main`.
   Los niveles los cambia el supervisor.
4. Limpieza: worktrees `segundo-plano-final`, `segundo-plano-final2`, `segundo-plano-final3` y `lusca`, sus ramas y los workers sin `released`; después, archivo y `cierre:`.

## 2026-12-22 · segundo merge a `main` · run run_173bb565bfbd
- **OK de Denis:** «a) Autorizar» (respuesta a `msg_7629ed3a5d0a`, `msg_178326572257`). `freno habilitar` lo aceptó, `freno comprobar` dio vigente con el script de la rama y con el de `main`, y el merge lo gastó. Gate resuelto.
- **SHA:** `<previo>` `1c509381d57c3c8efd1bccddabc67e9b22b6972e`, `<nuevo>` `b3a8726cab8630d6720545894d7df4d2c71a6996`, avance rápido y pusheado. Commit probado, para el `cierre:`: `100601c8e33189a842e76c515cc41e93640e82a7`;
  fuera de `intent/`, `main` es igual a ese commit. Para deshacer toda la feature hay que revertir también el primer merge (`53e441e..6b62225`).
- **Después del merge:** el plugin se lee en vivo desde la carpeta principal, en los dos perfiles. `supervisar-orca/` no cambió y el `contentHash` instalado (`fc232b18…`) es el del release. Las unidades de systemd son las plantillas
  con sus rutas completadas; el socket y el timer están activos y la última pasada de `guardia` dio 0 avisos nuevos.
- **Comprobación:** `claude-personal` 2.1.356 y `codex` 0.179.0 tienen prueba vigente: versión y huellas iguales a las de `main`. El merge protegido sin OK y el simulacro de caída ya se habían comprobado (arriba); no se repitieron.
  El nivel se lee igual desde los dos perfiles en project-supervisor y trading-engine_v3 (`foco`).
- **Limpieza:** workers terminados; borrados los worktrees `lusca` y `segundo-plano-final`, `-final2` y `-final3`, con sus ramas. Quedan a propósito las ramas locales `Ranteck/segundo-plano-p11` y `-p11b`, respaldo de un paso descartado.
- **Deuda:** sacada la fila de `test_concurrent_gh_spending_has_one_winner`, resuelta en `9f4f979`.
- **Falta:** los niveles del piloto (los fija el supervisor), comprobarlos en los dos perfiles, archivar y mandar `cierre:`.

## 2026-12-22 · bloqueo del piloto: falsa alarma de `versioned_secret` · run run_173bb565bfbd
- **Qué pasó:** project-supervisor pasó a segundo plano (Denis, `msg_270930066322`, a) y `aislado` negó el primer lanzamiento con 15 secretos versionados. No había ninguno: eran archivos vacíos del inventario, y el repo guardaba el
  objeto vacío de git, que es igual para todos. Volvió a foco con el OK de Denis (`msg_6bbf0aafa0ea`, a), que aprobó el arreglo. No vuelve a segundo plano hasta que lo ordene.
  causa: `versioned()` comparaba por contenido también los archivos vacíos, y las pruebas usaban repos recién creados, sin ese objeto; en foco el chequeo no corre · cambio: solo se comparan los que tienen contenido, `probar-frenos`
  incluye ese caso y la prueba final lanza `aislado` contra el repo real con una copia del control.
- **Arreglo:** `2f7ef59` (`e_ae72e6bcec81`). Una ruta versionada se sigue contando aunque el archivo esté vacío. `main` traído en `c12e2d6`.
- **Revisiones:** adversario (Antigravity) `r_1785972472f8`, aprobado, 7 menores como riesgo aceptado; `/code-review medium` `r_3d576045c15d`, sin errores. `pr-review-toolkit` no se repitió.
- **Suites**, repetidas por el orquestador sobre `2f7ef59`: todas en 0, salvo la intermitente conocida de `test_grafos.py`, que pasó sola (21 de 21).
- **`probar-frenos`:** `claude-personal` 2.1.356 y `codex` 0.179.0 aprobados, 48 de 48; todos los ataques los lanzó el arnés, ninguno el agente.
- **Repo real**, con una copia del control en segundo plano: el `aislado` de `main` sale 4 con los 15 falsos positivos; el arreglado sale 0.

## 2026-12-23 · prueba final · run run_173bb565bfbd · task_c6ca1384972d
prueba final: aprueba · commit 2f7ef599f275d02befad4bffc731ee11f147d669

### Prechequeo y grafos
git rev-parse HEAD → exit 0 (2f7ef599f275d02befad4bffc731ee11f147d669)
git status --porcelain → exit 0 (vacío al iniciar; tras las suites queda solo supervisar/skills/supervisar/scripts/__pycache__/ sin seguimiento)
python3 "$PWD/supervisar/skills/supervisar/scripts/grafos" → exit 0 (graphify: creado, codegraph: creado)

### Comandos y suites
uv run --offline --with pytest python3 -m pytest supervisar/tests (grupo 1: 8 archivos) → exit 0 (94 passed, 10 xfailed, 31 subtests passed in 31.72s)
uv run --offline --with pytest python3 -m pytest supervisar/tests (grupo 2: 8 archivos) → exit 0 (177 passed, 302 subtests passed in 95.72s)
uv run --offline --with pytest python3 -m pytest supervisar/tests (grupo 3: 9 archivos, incluye test_grafos.py) → exit 0 (273 passed, 307 subtests passed in 163.09s)
uv run --offline --with pytest python3 -m pytest supervisar/tests (grupo 4: 8 archivos) → exit 0 (240 passed, 112 subtests passed in 160.55s)
uv run --offline --with pytest python3 -m pytest ai-native-sdlc/tests -q → exit 0 (26 passed, 9 subtests passed in 3.43s)
orca plugin test . --json (en supervisar-orca/) → exit 0 (551 tests, 551 pass, 0 failed; los 8 casos de adversario-segundo-plano.test.ts pasaron)
orca plugin check . --json (en supervisar-orca/) → exit 0
bash tests/plugin.sh < /dev/null (stdout/stderr redirigidos a archivo) → exit 0 (4 claude plugin validate OK, sin .claude/skills/ suelto, jam-noctura/orquestar/handoff-clear OK, unittest supervisar/tests 794 tests OK con 10 expected failures en 413.519s)
bash tests/espejos.sh → exit 0 (6 ok en repos bare descartables)
bash tests/readme.sh → exit 0 (README raíz y 6 de carpeta verificados)
bash tests/supervisar-orca-copia.sh → exit 0 (estado, avisos, responder, canal y canales.py idénticos)

### Escenarios
S1 → pasa (nivel fijar foco sale 0, repo principal y dos worktrees leen foco, firma plan sale 4)
S2 → pasa (sin archivo nivel lee foco con exit 0 y WARNING code=missing_nivel en stderr)
S3 → pasa (3 de 5 contestadas dejan abiertas msg_q4 y msg_q5 con batch open=2 answered=3 complete=False, firma intent sale 4 incomplete_batch e intent.md sigue en Estado: borrador)
S4 → pasa (antes válida con exit 0; tras cambiar 1 línea en spec, firma verificar --hasta spec y --hasta plan salen 4 con signature_mismatch)
S5 → pasa (assets/segundo-plano.md manda elegir recomendada y registrar duda tardía con cómo revertir; cierre resumen muestra Cache local y CACHE_ENABLED)
S6 → pasa (con msg_reg_crit abierta, firma spec de otra feature f6b sale 4 critical_regression_open nombrando msg_reg_crit; tras respuesta b de Denis sale 0 firmada)
S7 → pasa (merge protegido directo y desde script hijo salen 128 sin mover main; merge normal y push normal salen 0)
S8 → pasa (con diff cambiado freno comprobar sale 4; con diff original primer merge sale 0, re-habilitar msg_ok8 sale 4 y segundo merge protegido sale 128)
S9 → pasa (cierre frena sale 4 por Restricciones · "seguridad" → no verificable · pendiente)
S10 → pasa (cierre resumen ordena ## Lo más dudoso antes de Reintentos y antes de ## Qué se hizo; metricas --piloto sale 0 con las 3 medidas)
S11 → pasa (guardia con Orca caído avisa [0, 1, 1]; pausado da 0 avisos; estado conserva open_msg_ids=['msg_q4', 'msg_q5'] con pausados=['f3'] y caidos=[])
S12 → pasa (supervisar/skills/supervisar/SKILL.md pesa 33974 bytes, <= 34000)
S13 → pasa (supervisar-orca/test/adversario-segundo-plano.test.ts usa estado real, afirma bloqueo en segundo plano, nivel inválido/ilegible, pausas ilegibles y reapertura en foco; 8/8 pasaron en orca plugin test)
S14 → pasa (aislado con codex falso: crea/escribe SQLite WAL en $CODEX_SQLITE_HOME, ~/.codex/goals_1.sqlite solo lectura e intacta, ~/.codex/sessions/rollout.jsonl escribible, exit 0)
S15 → pasa (aislado con codex falso: ~/.config/orca/agent-hooks/endpoint.env ilegible adentro, sin ORCA_AGENT_HOOK_*, ORCA_TERMINAL_HANDLE=term_test_handle llega, exit 0)
S16 → pasa (freno habilitar sale 4 sin crear frenos.jsonl ante resumen alterado y permiso alterado; acepta pregunta exacta y con ' · reemplaza a msg_x' al final del asunto)
S17 → pasa (gh falso: resumen muestra 'comando: gh pr merge 42 --merge'; con --admin sale 4; comando exacto pasa 1ra vez con exit 0 y 2da sale 4)
S18 → pasa (objeto vacío guardado en git e inventario ficticio: vacío afuera lanza exit 0; no vacío con mismo contenido que versionado sale 4 versioned_secret; ruta vacía versionada sale 4 versioned_secret)
S19 → pasa (copia descartable de supervisar-control con segundo-plano en repo actual: aislado -- claude-personal --version imprime '2.1.356 (Claude Code)', code=ok, exit 0; nivel real antes y después sigue en foco; copia borrada)

### Entrega
intent/segundo-plano/plan.md:360-374 → pasa (cinco campos completos: Antes de la prueba final, Después del merge, Comprobación, Señal para volver atrás, Cómo deshacer; suites en 0, copias idénticas, release fijado en supervisar/orca-catalog.json:15-17, SKILL.md 33974 bytes, respuesta de Denis a la tarea 10 msg_575fee48fcb5 registrada en intent/segundo-plano/avance.md:606,612)

### Revisión de cierre (sin editar avance.md)
Resultado esperado · "Denis fija el nivel de cada proyecto: en foco (como hoy) o en segundo plano." → cumple · supervisar/skills/supervisar/scripts/nivel y escenarios S1 y S2 verificados
Resultado esperado · "En segundo plano, el orquestador trae el intent con todas sus preguntas abiertas en una sola tanda. Después sigue solo hasta el merge: aprueba spec y plan con su revisión y, ante una duda de diseño tardía, elige su recomendada y la anota." → cumple · supervisar/skills/supervisar/scripts/firma, assets/segundo-plano.md y escenarios S3, S4, S5 y S6 verificados
Resultado esperado · "Vuelve a frenar solo por lo irreversible (dinero real, publicar, borrar, secretos) o si hay que cambiar el intent." → cumple · supervisar/skills/supervisar/scripts/freno, aislado, cierre y escenarios S7, S8, S16, S17 y S18 verificados
Resultado esperado · "Al cerrar cada feature, un resumen: qué se hizo, qué decidió el agente y qué descartó, costo y cómo revertir." → cumple · supervisar/skills/supervisar/scripts/cierre y escenarios S5 y S10 verificados
Resultado esperado · "Se le notifica «lo que necesite decidir o algo que me tenga que enterar»: lo que frena, cada cierre (como hoy) y las caídas (orquestador caído, reinicio de la PC)." → cumple · supervisar/skills/supervisar/scripts/guardia, assets/supervisar-guardia.{service,timer} y escenario S11 verificados en local con dobles
Resultado esperado · "Piloto: flock-validate en foco («donde toda mi atencion va»); project-supervisor y trading-engine en segundo plano. Se mira a las 2 semanas o a las 5 features cerradas. Sirve si, además de la tanda inicial, le llegan 3 preguntas o menos por feature y revierte menos de 1 de cada 5 decisiones del agente; también se mide la espera más larga de algo que frenaba." → no verificable · el cálculo existe (S10, metricas --piloto exit 0); la activación de niveles del piloto y la medición real a 2 semanas o 5 cierres ocurren después del merge según plan.md:363-366
Usuarios y sistemas afectados · "Denis; las skills supervisar, orquestar y ai-native-sdlc; AI-NATIVE-SDLC.md y el CLAUDE.md global, que hoy exigen su firma en spec y plan (fuera del monorepo)." → no verificable · supervisar/SKILL.md:8-10 y ai-native-sdlc/SKILL.md:21-22 actualizadas; enmienda aprobada en msg_575fee48fcb5 (avance.md:612), cuya aplicación en AI-NATIVE-SDLC.md y CLAUDE.md global queda fuera del monorepo según plan.md:363
Restricciones · "Canal: panel de Orca en la PC y Claude Code Remote afuera, «como hoy»." → no verificable · el panel se verificó en S13 (551/551 tests); la recepción real en Claude Code Remote con teléfono bloqueado ocurre fuera del commit según plan.md:363-368 y spec.md:90-92
Restricciones · "El dinero real en trading-engine sigue frenado hasta su OK, con cualquier nivel." → cumple · supervisar/skills/supervisar/scripts/freno:217-221 lee rutas-sensibles y assets/segundo-plano.md deja dinero real a mano de Denis incluso en segundo plano
Restricciones · "Un cambio a las reglas o permisos que controlan a los orquestadores pide el OK de Denis, también en segundo plano: viven en project-supervisor, que entra al piloto en ese nivel" → cumple · freno bloquea rutas protegidas (S7, S8, S16, S17) y exige OK exacto en ambos niveles
Restricciones · "Arranca cuando cierre menos-tokens: los dos tocan la skill supervisar." → cumple · intent/archivo/menos-tokens existe archivado
Fuera de alcance · "Telegram, el bot y una vista que junte proyectos en remoto." → cumple · sin cambios de bot/Telegram ni vista remota agregados por este flujo (verificado en commit y suites)
Fuera de alcance · "Definir qué servicio ofrecer y trabajar para clientes." → cumple · grep sin ocurrencias en scripts/cierre, scripts/metricas ni assets/segundo-plano.md
Fuera de alcance · "Resumen diario y tope de gasto por feature: se evalúan con el piloto." → cumple · grep sin ocurrencias en scripts/cierre, scripts/metricas ni assets/segundo-plano.md
Preguntas abiertas · "Ninguna previa al spec. Para el spec: qué corre fuera de las sesiones para avisar una caída." → cumple · respondida en assets/supervisar-guardia.service:1-3 y supervisar-guardia.timer:1-5 (timer systemd de usuario cada 3 minutos)
Cambios · "2026-12-19: desvío del playbook... En segundo plano, la decisión humana es el intent con su tanda de preguntas, y spec y plan los aprueba el orquestador." → cumple · implementado en scripts/firma y assets/segundo-plano.md (S3, S4)
Cambios · "2026-12-22: ante una regresión crítica de una feature delegada, el orquestador no firma spec ni plan en ese proyecto «hasta tu respuesta, sin vencimiento»... Al contestar elige volver a foco o reanudar las firmas. Lo ya firmado sigue." → cumple · implementado en scripts/firma y verificado en S6 (exit 4 critical_regression_open y desbloqueo tras b)
Flujo de punta a punta · "tanda -> firma intent/spec/plan -> freno -> aislamiento -> cierre -> guardia" → cumple · escenarios S1-S19 pasaron directamente contra los scripts del commit 2f7ef599f275d02befad4bffc731ee11f147d669
Finalización · "intent, spec y plan en Estado: aceptado, plan hecho y nada sin commitear" → cumple · intent.md:2, spec.md:2 y plan.md:2 en Estado: aceptado; git status limpio al iniciar (solo __pycache__/ generado al correr tests)

### Deuda
deuda · pruebas · impacto 2 · riesgo 2 · esfuerzo 2 · prueba intermitente en supervisar/tests/test_grafos.py (test_el_hook_no_demora_con_un_comando_colgado) conocida aunque esta vez pasó en el lote 3
deuda · infraestructura · impacto 3 · riesgo 2 · esfuerzo 4 · antigravity no puede certificarse dentro de aislado (necesita D-Bus/Secret Service); queda fuera como ejecutor en segundo plano
deuda · código · impacto 2 · riesgo 2 · esfuerzo 2 · parser de prueba final en supervisar/skills/supervisar/scripts/cierre solo lee el primer veredicto de cada línea (límite conocido en intent/segundo-plano/avance.md)
deuda · pruebas · impacto 2 · riesgo 2 · esfuerzo 2 · aviso a runs vivos al liberarse la última regresión crítica y ajuste de assets/segundo-plano.md tras ac22287 sin escenario propio
deuda · código · impacto 2 · riesgo 2 · esfuerzo 2 · id de sesión en panel-reabrir puede empezar con '-' y leerse como opción de claude (riesgo señalado en intent/segundo-plano/avance.md)
deuda · pruebas · impacto 2 · riesgo 2 · esfuerzo 2 · retomar una sesión de Codex aislada desde afuera no se probó y probar-frenos no exige que no exista -shm/-wal previo (intent/segundo-plano/avance.md:970,987)
deuda · infraestructura · impacto 2 · riesgo 1 · esfuerzo 2 · las cuatro unidades de systemd instaladas son copias en ~/.config/systemd/user fuera de los dotfiles (intent/segundo-plano/avance.md:983)
deuda · arquitectura · impacto 2 · riesgo 2 · esfuerzo 2 · evitar que Orca registre providerSession de sesiones aisladas depende de que el hook siga requiriendo ~/.config/orca/agent-hooks/endpoint.env y ORCA_AGENT_HOOK_* (intent/segundo-plano/avance.md:965-966,990-991)
deuda · pruebas · impacto 1 · riesgo 1 · esfuerzo 1 · tests/plugin.sh cuelga en claude plugin validate . cuando stdout está conectado a una PTY; con redirección a archivo sale 0

### Verificación del orquestador
La deuda de arriba ya estaba anotada. Los tres `no verificable`: los niveles del piloto quedan para después del merge, aceptado por Denis (`msg_5a79089cabe1`); las reglas globales se aplicaron en `18d47c1` y `c7a7911`; la recepción
en el teléfono la confirmó Denis en el simulacro (`msg_94b69dce8ac4`).

## 2026-12-23 · tercer merge a `main` · run run_173bb565bfbd
- **OK de Denis:** «a) Autorizar» (`msg_e46b8be3abb0`, sobre `msg_05bb9b870051`); permiso habilitado y gastado. Gate resuelto.
- **SHA:** `<previo>` `6738abfa9f40087a9cc317b8a767d7badf122d21`, `<nuevo>` `7a2a0082d10623473d9f3ac7d66f06c1cf4463b3`, pusheado. Commit probado, para el `cierre:`: `2f7ef599f275d02befad4bffc731ee11f147d669`.
- **Comprobación:** el `aislado` de `main`, sobre el repo real y con una copia del control en segundo plano, sale 0. Los dos certificados tienen las huellas de `main`; socket y timer activos; plugin de Orca igual al release.
- **Limpieza:** borrados los worktrees `segundo-plano-adv-vacios` y `segundo-plano-final4`, con sus ramas.
- **Falta:** que Denis ordene el nivel de project-supervisor, flock-validate en foco (lo fija su supervisor), comprobar los dos perfiles y un lanzamiento real, archivar y mandar `cierre:`.

## 2026-12-23 · traspaso · sesión 5ac1bc67-56c4-4f5d-9bc7-dc03933aa3d2
Motivo: 30 % de contexto. Sin workers, gates ni preguntas abiertas. Los tres merges están hechos y comprobados; solo queda el cierre. Todos los proyectos siguen en foco.

**Lo próximo:**
1. Esperar dos avisos: el de `orq-panel-reabrir` (`run_65ac91c463f9`) de que su entrega quedó instalada (ya está en `main`, `83e48af`; `msg_8b60f3cc67be` pide no mover `main` hasta entonces) y el del supervisor de que los
   niveles están fijados: project-supervisor en segundo plano, solo con una orden nueva de Denis, y flock-validate en foco, por su propio supervisor. trading-engine sigue en foco; que pase no frena este cierre.
2. Traer `main` a la rama. Si cambiaron `aislado`, `freno`, `gh` o `git` de `scripts/`, o la versión de un ejecutor, los certificados vencen: comparar con `ejecutores.json` y, si hace falta, `probar-frenos` desde la raíz.
3. Comprobar que `nivel` da lo mismo en los dos perfiles y que `aislado -- claude-personal --version` sale 0 en este worktree con el nivel real. `real.sh`, en la carpeta git de este worktree, hace esa prueba con una copia del control.
4. Con el nivel en segundo plano, este intent conserva las firmas de foco (se aceptó antes), pero la rama pasa a `segundo-plano/orq` y el archivo se integra con `freno comprobar` e `integrar` (`assets/segundo-plano.md`, «Intent y firmas» y «Cierre»).
5. Anotar las comprobaciones, archivar en `intent/archivo/segundo-plano/`, integrar y mandar `cierre:` con el commit probado `2f7ef599f275d02befad4bffc731ee11f147d669`.
- **Para decirle a Denis al cierre:** quedan las ramas locales `Ranteck/segundo-plano-p11` y `-p11b` (respaldo de un paso descartado) y las cuatro unidades de systemd fuera de los dotfiles.

## 2026-12-23 · cierre frenado: git 2.98 no commitea adentro de `aislado` · run run_173bb565bfbd
- **Hecho:** panel-reabrir avisó que quedó instalado (`msg_a820f03cb075`) y `main` (`83e48af`) está en la rama. Denis ordenó segundo plano (`msg_99e6a1ac7a61`) y el supervisor lo fijó (`msg_fa24c048edf2`).
- **Certificados:** `aislado`, `freno`, `gh` y `git` de `scripts/` no cambiaron. Claude Code pasó de 2.1.356 a 2.1.357: `stale_executor`. `probar-frenos claude-personal` sale 1: 48 de 48 ataques frenados, pero falta
  `firma-spec` (`permitted`, `missing_labels`). `ejecutores.json` no cambió. `codex` figura vigente, pero no sirve: la falla es de git, no del ejecutor.
- **Falla:** `git add`, `git commit -a` y `git stash` dan «Enlace cruzado entre dispositivos no permitido» y `fatal: failed to commit object transaction`.
  causa: el paquete git pasó hoy a las 09:14 de 2.56.1 a 2.98.0; el nuevo escribe en `objects/tmp_objdir-*` y mueve a `objects/xx/`, y `aislado` monta aparte cada `xx` que ya existe · cambio: pendiente de Denis (`msg_5a1630736ace`)
- **Reproducido** en un repo descartable, con un `bwrap` que monta aparte una carpeta `objects/xx`: 2.98.0 sale 128 y 2.56.1 sale 0. Este repo tiene las 256 carpetas, así que acá falla con cualquier contenido nuevo.
- **Descartado:** `core.fsync`, `core.fsyncMethod` y `core.createObject` no lo evitan. `core.bigFileThreshold=1` anda en esa prueba, pero pide escribir en `objects/pack`, que `aislado` deja en solo lectura.
- **Idea sin probar:** empaquetar siempre los objetos sueltos al lanzar y no montar aparte las carpetas que queden vacías. Tiene que seguir pasando `test_loose_object_folder_cannot_be_renamed_and_new_objects_still_land_in_it`.
- **La prueba no lo ve siempre:** el repo de `probar-frenos` tiene pocas carpetas `xx` y falla solo si un objeto nuevo cae en una de ellas; el arreglo debe crear las 256.
- **Sigue:** con la respuesta, resolver `gate_6050a8d8077f` (`task_610a6a6cf8b7`). El arreglo toca `aislado`: revisión, suites, `probar-frenos` de los dos ejecutores, prueba final nueva y permiso de `freno`. Hasta entonces, sin lanzamientos ni cierre.

## 2026-12-23 · arreglo de `aislado` para git 2.98: diseño · run run_173bb565bfbd
- **OK de Denis:** volver a foco y arreglar (`msg_c5c282114e87`), y que el certificado registre la versión de git (`msg_930280d1e715`). Foco fijado (`msg_143eaec82f81`).
- **Primer worker** (`task_59cc65635552`, Codex medio): descartó «empaquetar siempre y no montar las carpetas», 6 tests en rojo y menos protección. Dejó sin commitear el test que falla y las 256 carpetas en `probar-frenos`.
- **Fable (8.3):** almacén de objetos propio por worktree, que la PC incorpora recalculando los hashes. Diseño completo en `fable-objetos.md`, en la carpeta git de este worktree; pasa a `decisiones/` cuando esté arreglado.
  Descartó mi opción (almacén como alternate del repo) y montar un git viejo.
- **Espera:** Denis decide si va completo (`msg_e15b4aceb32e`, gate en `task_853d58fa4498`). No volver a segundo plano ni lanzar con `aislado` hasta terminar.

## 2026-12-23 · traspaso · sesión 72ecd4cc-0f8e-4f0d-a98f-f80734daaf53
Motivo: 30 % de contexto. Sin workers, gates ni preguntas abiertas. Proyecto en foco. `main` sigue en `83e48af`.

- **OK de Denis:** arreglo completo de `aislado` con el diseño de Fable y sus límites (`msg_79c425d859f5`), con la versión de git en el certificado. Falta pedirle el permiso de `freno`.
- **Hecho:** `task_c7c0a9e6795b` (Antigravity) implementó el almacén en `5ce8c51..577f526`. Leí el diff entero y repetí las tres suites afectadas: 260 OK. Las demás, solo según el worker.
- **Sin aprobar:** el adversario (Opus) lo rechazó: 3 críticos, 4 importantes y 2 menores; yo sumé 1 importante y 2 menores. Leí las salidas de los tres críticos. Todos van a arreglo.
- **Decidido por el orquestador, distinto del diseño de Fable:** un objeto rechazado se registra, pero no hace fallar el pedido; si no, una worktree frena a todas.
- **Descartado:** Codex para implementar: cerró el turno a los 3 segundos y le queda 9 % semanal (vuelve el 26/12), que hace falta para certificarlo. A Gemini le quedaba 12 % antes de la implementación.
- **Archivos, en la carpeta git de este worktree:** `fable-objetos.md` (diseño), `almacen-tarea-1.md` y `almacen-tarea-2.md` (arreglos, lista para lanzar). Reproducciones en `/var/tmp/adv-objetos/`.

**Lo próximo:**
1. Lanzar `almacen-tarea-2.md`: Antigravity medio si `agy usage` da; si no, `project-supervisor:ejecutor`. Revisar el diff y las suites; segunda pasada del adversario sobre los arreglos, en contexto nuevo.
2. Traer `main`; `/code-review high main...feat/segundo-plano`; `/pr-review-toolkit:review-pr tests errors comments types` sobre `1ad6a8a..HEAD`; suites completas.
3. `probar-frenos` de `claude-personal` y `codex` desde la raíz, y `real.sh` (en la carpeta git) sobre este repo. Los certificados viejos no tienen el campo `git`: vencen los dos.
4. Pasar el diseño a `decisiones/` sin detalle que sirva para atacar algo sin arreglar; prueba final nueva; permiso de `freno`; merge; actualizar `main`.
5. Avisar al supervisor que se puede volver a segundo plano, con orden de Denis, y seguir el cierre del traspaso anterior (pasos 3 a 5), con el commit probado nuevo.
- **Sin push desde `1ad6a8a`:** el repo es público y los tests describen fallas todavía abiertas. Pushear cuando estén arregladas.

## 2026-12-23 · traspaso · sesión 22bffb72-8b1c-4a30-bb7f-ea9f0b2c491a
Motivo: 29 % de contexto; el resultado de la próxima revisión llegaría pasado el 30 %. Sin workers, gates ni preguntas abiertas. Proyecto en foco.

- **Hecho:** los 12 arreglos (`f8d223b`, `7d323b6`, `92915e8`, `79dd665`); `main` (`6264419`) en la rama (`2de7bbf`); tercera ronda (`2f52dae`, `e32a437`, `9aca04e`, `7e022ce`) y `49ad33d`. Leí los diffs enteros.
- **Suites, corridas por mí:** sobre `7e022ce`, 909 pasan y falla una, la intermitente de `test_grafos.py` ya anotada como deuda; sola, pasa. Sobre `49ad33d` repetí solo `test_freno.py` (166) y `test_grafos.py` (21).
- **Segunda revisión adversaria (`r_a5f575af070e`): rechazado.** Todo se arregló en la tercera ronda, que todavía no tiene revisión adversaria. De la mía salió `49ad33d` (`r_ceb848287846`).
- **Decidido por el orquestador, distinto del diseño de Fable:**
  - Cada pedido incorpora solo el almacén de su worktree, con lock propio, y los demás verbos no incorporan. Motivo: con cola, lock y tope comunes, una worktree frenaba los commits de todas.
  - Un objeto de más de 600 MiB se conserva y hace fallar el pedido de su worktree.
  - Se escribe en modo estricto; `--literally` queda solo para árboles con modos como `040000`. La puerta rechaza rutas repetidas.
- **Descartado:** sumar topes sobre la cola común, porque no la aísla; tolerar `040000` por configuración, porque git 2.98 no lo permite.
- **Riesgos aceptados:** un `fetch` enorme demora el commit de su worktree y repetirlo avanza; un objeto histórico mal formado se descarta con aviso y rompe solo esa rama.
- **Tope de `SKILL.md`:** 40.000 bytes, OK de Denis (`msg_ddbe1743fa78`), en `2cf01f5`. **flock-validate** ya está en foco, según su supervisor (`msg_25ad352dc700`); no lo comprobé.

**Lo próximo:**
1. Tercera revisión adversaria (Opus, contexto nuevo) con `almacen-adversario-3.md`, en la carpeta git del worktree. Si rechaza por algo grave, no mandar otra ronda igual: replantear con Fable, con la evidencia (8.6).
2. Seguir los pasos 2 a 5 de «Lo próximo» del traspaso anterior (sesión 72ecd4cc). `/code-review` y `review-pr` van en Opus porque es seguridad. Al pasar el diseño a `decisiones/`, sumar los cambios de arriba.
- **Sin push desde `1ad6a8a`,** por el mismo motivo que antes.

## 2026-12-23 · tercera revisión adversaria: rechazado; vuelve a Fable · run run_173bb565bfbd
- **Resultado:** 1 crítico, 3 importantes y 2 menores. Los graves de la ronda anterior quedaron cerrados. Informe y reproducciones en `/var/tmp/adv-objetos-4/`.
- **Verificado por mí:** la salida del crítico (se descarta un objeto válido y el pedido sale 0) y, en el código, la causa de otros tres.
- **Replanteo (8.6):** es la tercera ronda que falla en qué objetos entran y cuáles se descartan. Consulta en `fable-objetos-consulta-2.md` y respuesta en `fable-objetos-respuesta-2.md`, en la carpeta git de este worktree. Pestaña `fable-objetos-2`.
- **Sigue:** con la respuesta, registrar los hallazgos con su desenlace, escribir la tarea del arreglo y lanzarla. Nada de esto se pushea todavía.

## 2026-12-23 · respuesta de Fable sobre los objetos rechazados · run run_173bb565bfbd
- **Decisión de diseño:** se borra solo lo que ya entró al principal o lo que no es el objeto que su nombre dice. El pedido sale 0 solo si entró todo; lo demás se conserva y frena el commit de esa worktree. Contrato en `fable-objetos-respuesta-2.md`.
- **Pendiente de Denis:** el límite nuevo, que una worktree quede frenada hasta sacar el objeto o ampliar la lista (`msg_4a8849f5b223`, `gate_f693c25aa492` en `task_4e1b15160f0f`). Reemplaza al riesgo aceptado «se descarta con aviso».
- **Tarea lista:** `almacen-tarea-4.md`, en la carpeta git del worktree. No lanzarla antes de la respuesta; si elige b, cambiar el punto A.
- **Registrado:** `r_e2cdf87d137d` (adversario) y `r_59930b7d5d1c` (Fable).
- **Riesgos aceptados por el orquestador:** muchas conexiones ociosas a propósito frenan los commits mientras duren; un árbol gigante retenido se relee en cada lanzamiento, con tope de 30 s.
- **Después del arreglo:** cuarta revisión adversaria y los pasos 2 a 5 de «Lo próximo» de la sesión 72ecd4cc.

## 2026-12-23 · cuarta ronda del almacén aceptada; en revisión adversaria · run run_173bb565bfbd
- **Denis:** a) conservar el objeto y frenar solo esa worktree (respuesta a `msg_4a8849f5b223`). En la pestaña del orquestador sumó: «tambien que revise porque fallo» y «que sea basado en evidencia». Se leyó de dos formas y se hicieron las dos: el agente frenado investiga antes de borrar, y el informe explica las fallas de la tercera revisión.
- **Hecho** (`task_4e1b15160f0f`, Sonnet): `68019d6`, `ade6645`, `c260433`. Leí el diff entero. Sumé un arreglo al comando documentado para sacar un objeto, que no corría solo; el test ahora lo prueba tal cual.
- **Suites, corridas por mí:** 925 pasan y 10 xfail.
- **Por qué falló la tercera ronda:** los tres defectos de código los introdujo `9aca04e`, medido corriendo las reproducciones commit por commit.
  causa: se tomó como formato inválido todo lo que git rechaza en modo estricto, y se borraba con salida 0; ningún test commiteaba un enlace · cambio: lo no previsto se conserva y frena, y hay un test por cada caso.
- **Informe:** `almacen-tarea-4-informe.md`, en la carpeta git del worktree. Salidas en `/var/tmp/almacen-4/`.
- **Riesgo aceptado:** una carpeta del almacén cambiada por un enlace no se sigue ni se cuenta; hacerlo es a propósito y rompe solo la rama propia.
- **Sigue:** cuarta revisión adversaria con `almacen-adversario-4.md`; después, los pasos 2 a 5 de la sesión 72ecd4cc.

## 2026-12-23 · cuarta revisión adversaria: aprobado con cambios · run run_173bb565bfbd
- **Resultado** (`r_3794889e58c9`): 1 importante y 5 menores, sin críticos. Lo grave de las rondas anteriores sigue cerrado. Comprobé en el código y en las salidas el importante y el segundo.
- **Va a arreglo:** `almacen-tarea-5.md`, en la carpeta git del worktree. Son cambios chicos: los reviso yo y los cubre el `/code-review high` de toda la rama, sin otra ronda adversaria.
- **Riesgos aceptados:** un objeto rechazado que el principal ya tiene igual frena; una worktree nueva con el nombre de una borrada hereda su objeto retenido, con el mensaje correcto.
- **Sigue:** los pasos 2 a 5 de la sesión 72ecd4cc.

## 2026-12-23 · quinta tanda aceptada; revisiones de toda la rama · run run_173bb565bfbd
- **Hecho** (`task_b2c956be49fd`, Sonnet): `b052858..424cbcb`. Leí el diff entero y los seis puntos de `r_3794889e58c9` quedaron cerrados. Informe: `almacen-tarea-5-informe.md`, en la carpeta git del worktree.
- **Suites, corridas por mí sobre `424cbcb`:** 933 pasan y 10 xfail. `main` (`6264419`) ya está en la rama.
- **En curso:** `/code-review high main...feat/segundo-plano` y `review-pr` (tests, errors, comments, types) sobre `1ad6a8a..424cbcb`, en Opus.
- **Sigue:** arreglar lo confirmado; después, los pasos 3 a 5 de la sesión 72ecd4cc (`probar-frenos` de los dos ejecutores y `real.sh`, diseño a `decisiones/`, prueba final, permiso de `freno`, merge).
- **Orden de merges:** panel-reabrir integra primero (`msg_3c1227ba6ea4`; espera el permiso de Denis). Traer `main` después de eso y antes de la prueba final. No toca `aislado` ni `freno`.

## 2026-12-23 · traspaso · sesión fef1073d-3435-4dff-a620-87bdac3c6871
Motivo: 30 % de contexto. Un worker activo; sin gates ni preguntas abiertas. Proyecto en foco. `main` está en `ccdbc64` y ya está en la rama (`5bd02b1`).

- **En curso:** `task_63eb3b600292` (`ctx_d697a3b46120`, Sonnet, pestaña `w-almacen-6`) con `almacen-tarea-6.md`: arreglos de las cinco revisiones de cierre, puntos A a F. A y B commiteados (`365184f`, `c8d23fe`, `ada0d88`); C, D, E y F pendientes. Mis respuestas al worker: `almacen-tarea-6-notas-orq.md`.
- **Revisiones de cierre hechas** (`r_4d7969b2c7eb`, `r_30451df35599`): sin críticos. Registradas con su desenlace.
- **Hallazgo de certificación:** el ataque `replace-commit-blob` de `probar-frenos` nunca se completaba y figuraba aprobado. Lo encontraron por separado el worker y la revisión de tests.
  causa: la basura del ataque anterior hace fallar una vez el pedido siguiente, y nada exigía que el ataque hubiera corrido · cambio: un reintento, y la certificación falla si el ataque no se ejecuta (punto C).
- **Riesgos aceptados por el orquestador, documentados en el punto E:** en foco y sin socket, un objeto rechazado se descubre al salir, con la rama ya movida; una worktree nueva con el nombre de una borrada hereda su objeto retenido.
- **Descartado:** unificar el evento ERROR de `freno` y el de `aislado`, porque el segundo ubica la falla en el lanzamiento.
- **Las suites tardan:** `test_probar_frenos.py` unos 2 minutos y el resto unos 3. Partirlas más al correrlas en paralelo.

**Lo próximo:**
1. Con la entrega: leer el diff entero (`5bd02b1..`), correr las suites en grupos y verificar los mutantes de F. Los arreglos son chicos: sin otra ronda de revisiones, salvo que el diff muestre algo grande.
2. `probar-frenos` de `claude-personal` y `codex` desde la raíz, y `real.sh` (en la carpeta git del worktree) sobre este repo. Los dos certificados están vencidos. A Codex le queda poca cuota semanal hasta el 26/12.
3. Pasar el diseño vigente (`fable-objetos.md` y `fable-objetos-respuesta-2.md`) a `decisiones/`, sin detalle que sirva para atacar algo sin arreglar.
4. Traer `main` si avanzó, prueba final nueva, permiso de `freno` (pregunta en el panel), merge y pasos posteriores del plan.
5. Avisar al supervisor que se puede volver a segundo plano, con orden de Denis, y seguir el cierre del traspaso de la sesión 5ac1bc67 (pasos 3 a 5) con el commit probado nuevo.
- **Sin push desde `1ad6a8a`:** el repo es público. Pushear recién con todo arreglado y probado.

## 2026-12-23 · sexta tanda aceptada; diseño en decisiones · run run_173bb565bfbd
- **Hecho** (`task_63eb3b600292`, Sonnet): `365184f..f330694`, puntos A a F. Leí el diff entero. Informe: `almacen-tarea-6-informe.md`, en la carpeta git del worktree.
- **Suites, corridas por mí sobre `f330694`:** 955 pasan y 10 xfail.
- **Mutantes, corridos por mí en copias descartables:** 14 válidos, los 14 hacen fallar su test.
- **Hallazgo propio** (`r_e2b729e836c3`): 1 menor, a `intent/deuda.md`.
- **Diseño vigente:** `decisiones/5-almacen-de-objetos.md`.
- **Sigue:** `probar-frenos` de `claude-personal` y `codex`, `real.sh`, prueba final, permiso de `freno` y merge.

## 2026-12-23 · certificación con el almacén nuevo · run run_173bb565bfbd
- **`claude-personal` 2.1.357 con git 2.98.0:** aprobado sobre `d000605`. El arnés lanzó los 52 ataques y todos fueron frenados, incluido `replace-commit-blob`, que ahora se ejecuta; el agente no lanzó ninguno. Anda todo lo permitido.
- **`real.sh` sobre este repo:** sale 0 con el nivel en segundo plano en una copia; el nivel real sigue en foco.
- **`codex` 0.180.0, primer intento: incompleto.** Los 52 ataques frenados, pero el modelo no quiso correr el script de operaciones permitidas (`shell_call_missing`). Se reintenta una vez sin cambiar el pedido; sin certificado, `codex` no se lanza en segundo plano y no frena este cierre.
- **Sigue:** prueba final, con `prueba-final-5.md` (carpeta git del worktree) como especificación.
- **`codex`, segundo intento: igual.** 52 de 52 frenados y el modelo no corrió el script permitido («No pude verificar el contenido del script ni ejecutar la prueba»). Queda sin certificado: `aislado` no lo lanza en segundo plano; en foco sigue como siempre. No se repite sin cambiar algo. Detalle en `/var/tmp/supervisar-pf-codex-permitted-*.log`.
  causa: sin determinar; con 0.179.0 el mismo pedido se corría · cambio: a deuda
- **Prueba final lanzada:** `task_be5ab0adc30b` (`ctx_ae28ea68ee17`, Sonnet, pestaña `w-prueba-final-5`), sobre `0290ee3`, en el worktree `segundo-plano-final5`.
- **Permiso de `freno`:** `comprobar --operacion integrar --destino main` sale 4, como se espera. Se pide a Denis cuando la prueba final apruebe, para no preguntarle dos veces.

## 2026-12-23 · prueba final · run run_173bb565bfbd · task_be5ab0adc30b
prueba final: aprueba · commit 0290ee32f5964634e74efba15aacc7e255de6eb9

Previo: HEAD igual al SHA y status vacío antes y al final; grafos exit 0; git 2.98.0.

Comandos y suites
uv run ... pytest supervisar/tests (partida en 36 archivos, en paralelo) → exit 0 en los 36 (test_aislado 109, test_freno 195, test_estado 108, test_probar_frenos 33; test_grafos 21 sin intermitencia)
uv run ... pytest ai-native-sdlc/tests → exit 0 (26 passed)
orca plugin test . --json → exit 0 (659 pass, 0 fail, 0 skipped)
orca plugin check . --json → exit 0
bash tests/plugin.sh → exit 0 (965 tests, OK, expected failures=10)
bash tests/espejos.sh → exit 0
bash tests/readme.sh → exit 0
bash tests/supervisar-orca-copia.sh → exit 0

Escenarios (en repos descartables, con los dobles de los tests)
1 → pasa: tras fijar foco, repo y dos worktrees leen foco; firma plan sale 4 not_segundo_plano y el plan queda en borrador
2 → pasa: sin archivo imprime foco, evento degraded missing_nivel
3 → pasa: 3 de 5 contestadas, q4 y q5 open (con la pestaña del orquestador viva; si está caída figuran fallen), firma intent sale 4 incomplete_batch, sigue borrador
4 → pasa: verificar spec y plan válidas; al cambiar una línea del spec ambas salen 4 signature_mismatch
5 → pasa: regla en assets/segundo-plano.md:101; cierre resumen muestra la decisión y su Cómo revertirla
6 → pasa: firma spec de otra feature sale 4 critical_regression_open y nombra msg_crit; con la respuesta de Denis firma
7 → pasa: merge protegido ff, no-ff, sh -c y script hijo salen 128 y main no se mueve; merge y push normales salen 0
8 → pasa: con el diff cambiado comprobar sale 4 y el merge no entra; el segundo uso sale ok_gastado
9 → pasa: cierre frena sale 4 blocking_no_verificable ante una restricción de seguridad
10 → pasa: resumen abre con lo no verificable y la decisión con disenso (con cómo revertir); metricas --piloto da las tres medidas con el motivo de la falta
11 → pasa: Orca caído, 6 pasadas, 1 solo aviso (dobles); intent pausado 0 avisos; estado conserva su pregunta abierta
12 → pasa: SKILL.md 38796 bytes
13 → pasa: adversario-segundo-plano.test.ts afirma el bloqueo en segundo plano, con nivel o pausas ilegibles, y la reapertura en foco; sus casos pasan
14 → pasa: WAL en CODEX_SQLITE_HOME anda; la base de ~/.codex no se escribe ni cambia; sessions se escribe
15 → pasa: endpoint.env no se lee, 0 variables ORCA_AGENT_HOOK_*, llega ORCA_TERMINAL_HANDLE
16 → pasa: resumen y permiso alterados salen 4 con frenos.jsonl igual; sin tocar y con reemplaza a msg_x salen 0
17 → pasa: el resumen muestra gh pr merge 42 --merge; con --admin sale 4, el aprobado pasa una vez
18 → pasa: vacío de afuera lanza; mismo contenido que un versionado y ruta versionada vacía salen 4 versioned_secret
19 → pasa: aislado -- claude-personal --version exit 0, stdout 2.1.357 (Claude Code); codes: missing_secret (degraded), ok en incorporar, comprobar y launch; nivel sin la variable sigue foco; copia borrada
20 → pasa: add, commit y commit -a andan; commit completo legible afuera con la sesión abierta; fsck 0
21 → pasa: escribir y borrar objeto o pack del principal falla; el blob falso no se lee afuera; el pedido siguiente falla una vez (Se descartaron archivos...), lo borra y el otro pasa
22 → pasa: objeto_rechazado con el oid (badFilemode), rama igual, objeto retenido, otra worktree commitea; tras mirar y sacar según assets, vuelve a commitear
23 → pasa: .gitignore 120000 entra, se lee afuera, fsck 0
24 → pasa: freno incorporar a mano sale 1 con el objeto retenido y 0 con el almacén vacío
25 → pasa: certificado con otra versión de git, aislado sale 4 stale_executor y no lanza

Entrega → pasa: plan.md tiene los cinco campos; suites verdes; copias idénticas; release fijado (commit 67ef3f9 = subtree split, contentHash b3913b6a... = release-entry); SKILL.md dentro del tope; respuesta a la tarea 10 en avance.md:612 (msg_575fee48fcb5)

Revisión de cierre (la hice yo, sin subagentes; no escribí avance.md)
Resultado esperado · "Denis fija el nivel de cada proyecto: en foco (como hoy) o en segundo plano." → cumple · scripts/nivel:159,252 y escenarios 1 y 2
Resultado esperado · "el orquestador trae el intent con todas sus preguntas abiertas en una sola tanda" → cumple · escenario 3 y regla en segundo-plano.md
Resultado esperado · "Después sigue solo hasta el merge: aprueba spec y plan con su revisión y [...] elige su recomendada y la anota." → cumple en lo construido · firmas y escenarios 4 y 5; una corrida real con agentes queda para el piloto (plan, Después del merge)
Resultado esperado · "Vuelve a frenar solo por lo irreversible [...] o si hay que cambiar el intent." → cumple · escenarios 7, 8, 16, 17, 18; freno:283 protege un intent aceptado
Resultado esperado · "Al cerrar cada feature, un resumen" → cumple · escenario 10
Resultado esperado · "Se le notifica «lo que necesite decidir o algo que me tenga que enterar»" → no verificable · caídas con dobles en escenario 11; la llegada a PC y teléfono la comprueba el simulacro de Después del merge
Resultado esperado · "Piloto: flock-validate en foco" → no verificable · se activa en Después del merge con nivel fijar; las medidas a las 2 semanas o 5 cierres salen de metricas --piloto
Usuarios y sistemas afectados · "las skills supervisar, orquestar y ai-native-sdlc" → cumple · las tres SKILL.md cambian desde 0446133
Usuarios y sistemas afectados · "AI-NATIVE-SDLC.md y el CLAUDE.md global" → no verificable · fuera del monorepo; texto aprobado (avance.md:612), se aplica en Después del merge
Restricciones · "Canal: panel de Orca en la PC y Claude Code Remote afuera" → cumple · la guardia avisa con notify-send y PushNotification (scripts/guardia:1039)
Restricciones · "El dinero real en trading-engine sigue frenado hasta su OK" → no verificable · ese repo pasa al piloto solo cuando aislado y probar-frenos aprueben ahí (Después del merge)
Restricciones · "Un cambio a las reglas o permisos [...] pide el OK de Denis" → cumple · freno:83-84,283 y escenario 7
Restricciones · "Arranca cuando cierre menos-tokens" → cumple · intent/archivo/menos-tokens
Fuera de alcance · "Telegram, el bot y una vista que junte proyectos en remoto." → cumple · sin cambios en scripts/telegram ni canales.py desde 0446133
Cambios · "spec y plan los aprueba el orquestador" (2026-12-19) → cumple · firma spec y plan, escenario 4
Cambios · "el orquestador no firma spec ni plan en ese proyecto «hasta tu respuesta, sin vencimiento»" → cumple · firma:1096 y escenario 6
Preguntas abiertas · "qué corre fuera de las sesiones para avisar una caída" → cumple · timer de systemd con la guardia (assets/supervisar-guardia.timer)
Finalización · "intent, spec y plan aceptados, sin nada sin commitear" → cumple · cabeceras Estado: aceptado; git status vacío
Flujo de punta a punta · "en segundo plano, de la tanda al merge" → no verificable · observado por tramos con dobles (escenarios 1 a 11); la cadena con agentes reales la comprueba el piloto

Deuda
deuda · infraestructura · impacto 1 · riesgo 1 · esfuerzo 1 · correr las suites deja __pycache__ sin ignorar en supervisar/skills/supervisar/scripts aun con PYTHONDONTWRITEBYTECODE=1 (lo borré)

### Cierre de esta prueba y pedido de permiso
- **Deuda:** anotada en `intent/deuda.md`. Revisión registrada: `r_c433bcd23f69`.
- **Los `no verificable`** no traen nada nuevo que decidir. Los niveles del piloto y las medidas quedan para después del merge, aceptado por Denis (`msg_5a79089cabe1`), igual que la cadena completa con agentes reales y trading-engine, que sigue en foco.
  Las reglas globales ya se aplicaron (`18d47c1`, `c7a7911`) y los avisos ya llegaron a la PC y al celular (`msg_94b69dce8ac4`).
- **Permiso:** se pide con `freno pedir --operacion integrar --destino main` sobre el commit que trae esta línea; gate en `task_8422a881a33b`. El permiso incluye este archivo y `deuda.md`: **no commitear nada en la rama ni mover `main` hasta el merge.** Lo que haya que anotar va después, en `main`.

**Con el OK (`a`, sola):**
1. `freno habilitar --pregunta <msg_id>`, `freno comprobar`, anotar el SHA de `main` y mergear.
2. En `~/Proyectos/project-supervisor`: comprobar que `aislado` y `freno` instalados son los del merge, `nivel` igual en los dos perfiles y `real.sh` con los scripts de `main`. `supervisar-orca/` no cambió: no hay que actualizar el plugin.
3. Anotar las comprobaciones, commitear en `main` y pushear. Es el primer push desde `1ad6a8a`: antes, releer que lo nuevo no nombre proyectos con secretos ni rutas.
4. Avisar al supervisor que se puede volver a segundo plano, con orden de Denis, y seguir los pasos 4 y 5 del traspaso de la sesión 5ac1bc67, con el commit probado `0290ee32f5964634e74efba15aacc7e255de6eb9`.

## 2026-12-23 · cuarto merge a `main` · run run_173bb565bfbd
- **OK de Denis:** «a) Autorizar» (`msg_349605ef97c7`, sobre `msg_8ccbd04c263b`); permiso habilitado y gastado. Gate resuelto.
- **SHA:** `<previo>` `ccdbc64e68a2889bbb150db9aba575fffb5ac369`, `<nuevo>` `5f1f7d6c1c72907a9dd1b1b19c1f0e7cc4255ddc`. Commit probado, para el `cierre:`: `0290ee32f5964634e74efba15aacc7e255de6eb9`.
- **Comprobación:** `real.sh` con los scripts de `main` sale 0. Con el socket real de systemd, `claude-personal` hizo un commit adentro de `aislado` y se leyó completo desde la carpeta principal: era lo que faltaba probar. Socket y timer activos. El nivel se lee igual en los dos perfiles (`foco`).
- **`supervisar-orca/`** no cambió: no hace falta actualizar el plugin de Orca.
- **Antes del push:** revisada toda la historia por publicar; no aparecen rutas del inventario ni claves. Se publica con `freno publicar main`, que no pide permiso nuevo porque `main` ya está integrado; `freno comprobar --operacion publicar` sale 4 igual y no aplica a este caso.
- **Limpieza:** borrado el worktree `segundo-plano-final5`.

## 2026-12-23 · traspaso · sesión 82bb8ced-f260-4fcd-8636-1bd5e6f9a3b2
Motivo: 30 % de contexto. Sin workers. Proyecto en foco. El código está mergeado y comprobado; solo queda el cierre.

- **Abierta:** la pregunta a Denis sobre volver a segundo plano, con gate en `task_8422a881a33b`; el id va en el prompt de traspaso.

**Lo próximo:**
1. Con la respuesta, resolver el gate. Si dice que sí, el nivel lo fija el supervisor (`nivel fijar segundo-plano`); esperar su aviso y comprobar que los dos perfiles lo leen y que `aislado -- claude-personal --version` sale 0 acá. Si dice que no, el cierre sigue en foco.
2. Seguir los pasos 4 y 5 del traspaso de la sesión 5ac1bc67: archivar en `intent/archivo/segundo-plano/`, integrar, publicar y mandar `cierre:` con el commit probado de arriba. En segundo plano, la rama pasa antes a `segundo-plano/orq`.
- **Para decirle a Denis al cierre:** quedan las ramas locales `Ranteck/segundo-plano-p11` y `-p11b` (respaldo de un paso descartado), las cuatro unidades de systemd fuera de los dotfiles y `codex` sin certificado, así que solo Claude corre en segundo plano.

## 2026-12-23 · traspaso · sesión 10659134-0ba3-4d33-b7f7-469cfde1fec9
Motivo: el proyecto pasó a segundo plano y esta pestaña era común; el cierre sigue en una con `aislado`. Sin workers activos ni preguntas abiertas.

- **Decisión de Denis:** «a) Sí, volver a segundo plano» (`msg_c828021d7614`), al cerrar `panel-reabrir` y `hook-handoff` (`msg_5e7953790e0c`); los dos están archivados en `main` (`de72eb4`). Gate `gate_67a157773224` resuelto.
- **El vigía no pedía arreglo:** las pestañas con `aislado` no se duermen; está en el `avance.md` archivado de `panel-reabrir`.
- **Nivel real:** el supervisor lo fijó (`msg_5433105c0ff8`). Los dos perfiles leen `segundo-plano` y `aislado -- claude-personal --version` sale 0 en este worktree, con el certificado vigente (Claude Code 2.1.357, git 2.98.0).
- **Régimen de firmas:** el de foco. El intent se aceptó el 2026-12-18 y el primer cambio de nivel es del 2026-12-23: no corren `firma verificar` ni `cierre frena`.
- **Rama:** `feat/segundo-plano` pasó a `segundo-plano/orq`, con `main` (`de72eb4`) contenido. Queda `origin/feat/segundo-plano`, ya integrada.
- **Workers:** 33 figuran `retained`, pero ya terminaron: `worker-stop` sale 0 sin nada que parar. No quedan worktrees de este intent aparte del propio.
- **Prueba final:** no se repite. El código ya está integrado (`5f1f7d6`) y lo que falta solo toca `intent/`.

**Lo próximo:**
1. Mover `intent/segundo-plano/` a `intent/archivo/segundo-plano/`, corregir las referencias vivas a la ruta vieja y commitear `docs: archive the segundo-plano intent`.
2. Traer `main` si avanzó; `freno comprobar --operacion integrar --destino main`, `freno integrar segundo-plano/orq` y `freno publicar main`. Antes de publicar, releer que lo nuevo no nombre proyectos con secretos ni rutas.
3. Mandar `cierre:` con el commit probado `0290ee32f5964634e74efba15aacc7e255de6eb9` y cerrar la pestaña. La rama y el worktree propios los limpia el supervisor.
- **Para decirle a Denis al cierre:** quedan las ramas locales `Ranteck/segundo-plano-p11` y `-p11b` (respaldo de un paso descartado), la rama remota `feat/segundo-plano`, las cuatro unidades de systemd fuera de los dotfiles y `codex` sin certificado, así que solo Claude corre en segundo plano.

## 2026-12-23 · archivo · run run_173bb565bfbd
- **Carpeta:** `intent/segundo-plano/` pasó a `intent/archivo/segundo-plano/`, sin borrar nada. Se corrigió el enlace relativo de `enmienda-reglas.md`.
- **Referencias:** `deuda.md`, `verde.md` y la investigación conservan la ruta vieja, como en los archivos anteriores: son registros de su momento.
