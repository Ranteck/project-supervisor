# Avance: aprender-de-fallas

## 2026-12-24 · arranque · run run_680ec345818f
- **Régimen de firmas (excepción de «Intent y firmas»), comprobado:** Denis aceptó el intent con «si, tal cual» el
  2026-12-22T13:59:46Z en la pestaña del supervisor (sesión `86371959-82b2-473f-889c-e16701a43144`); lo registra
  `75d647b` (14:00:09Z, la fecha que da `traza`). El primer paso a `segundo-plano` de `niveles.jsonl` es del
  2026-12-23T02:36:28Z. Spec y plan los firma Denis.
- **Ojo con la cita del intent:** `msg_0607da370d36` se anuló a los dos minutos (`msg_e3e6cb0e4b95`, «no se como esta
  esto»). La aceptación que vale es la de las 13:59:46Z, posterior a la explicación del supervisor.
- **Enmienda del 2026-12-24** (sobreajuste): `msg_35bcbbe25244`, a; su integración, `msg_96eeffa23623`, a.
- **Preguntas previas al spec, abiertas en el panel:** `msg_499420e7abdb` (intent o cambios sueltos),
  `msg_000c8ed31a8c` (dónde va el orden de destino) y `msg_f8a96a59c9b2` (quién pone la gravedad). Frenan
  `task_5ef8a4343032` («spec aprender-de-fallas»).
- **Ritmo (Denis, `msg_7f5e6aa021e7`):** en paralelo todo lo independiente; no cambia firmas, frenos ni revisiones.

## Relevamiento para el spec
- **Corrida de prueba:** project-supervisor (criterio del orquestador). Es el único repo con escapes anotados (11) y con
  `Fixes:` (12 de 312 `fix` en 180 días); el que sigue, trading-engine, tiene 88 `fix` y ninguna de las dos cosas.
- **Escapes:** 11, del 2026-12-19 al 2026-12-23: 7 `manual`, 3 `paso`, 1 `otro-intent`. Ninguno guarda capa ni gravedad.
- **`causa:` en `avance.md`:** 40 líneas en 7 intents (23 en `segundo-plano`), contando las sangradas; ninguna nombra la
  capa que debió atrapar la falla.
- **`HOUSE-RULES.md`:** 156 líneas el 2026-11-12, 236 el 2026-12-22 (`git log` de house-rules). Los títulos de esos
  commits hablan de proceso, no de fallas: el filtro de H12 alcanza solo a las reglas que nacen de una falla.
- **Gravedad:** `revision-por-riesgo` (spec aceptado) ya define crítica, importante y menor, y usa los valores de
  `hallazgo` (`critico|importante|menor`). Se reusan.
- **Archivos compartidos:** `medidas.py`, `metricas` y `SKILL.md` de supervisar con `revision-por-riesgo` y
  `dormidas-motivo`. `hallazgo`, `ai-native-sdlc` y `jam-noctura/skills/turno-noche/assets/informe.md` no los toca
  ninguna de las dos (según sus planes y ramas de hoy).
- **Los dos informes:** `~/Documentos/revision-por-riesgo/informe-como-anthropic-larga-mas-codigo.pdf` (I1) e
  `informe-como-aprendio-anthropic.pdf` (I2). Las líneas citadas salen de `pdftotext -layout`; las que comprobé de
  Fable (I2 L864-884) coinciden. `.consulta/` ya no existe.
- **Respuesta 1 de 3:** `msg_499420e7abdb` → a) como intent, con spec y plan cortos (`msg_6554badf3b1d`). Siguen
  abiertas la 2 y la 3.
- **Reparto con `review-md`** (`msg_ecbf51928192`): su orquestador agrupa los hallazgos de `hallazgos.jsonl` y los `fix`
  de trading-engine en `intent/review-md/fallas-repetidas.md`. Acá quedan los `fix` y los escapes de project-supervisor,
  en `intent/aprender-de-fallas/fallas-repetidas.md`, después del plan. Los dos usan el criterio de caso distinto de la
  respuesta de Fable, sección 2.
- **Respuesta 2 de 3:** `msg_000c8ed31a8c` → a) el principio en house rules y el detalle en la skill
  (`msg_e60931231075`). Decide el lugar; el texto va aparte para el OK de Denis. Sigue abierta la 3.
- **Quién aplica lo de house rules** (Denis, en esta pestaña, 2026-12-24): la sesión de `~/Proyectos/house-rules`,
  `term_5f5b289a-1c05-44d8-a76c-e43040ca18d5`. Está avisada y no aplica nada hasta recibir el texto con el OK de Denis.
- **Respuesta 3 de 3:** `msg_f8a96a59c9b2` → a) quien lo anota (`msg_ae2a353a3455`).
- **Lugar del criterio** (Denis, en esta pestaña, 2026-12-24): «podés ponerlo en algún lado ya establecido, fíjate, o poner
  un agente que investigue como hace anthropic». Leído como: no sumar una regla nueva. Propuesta: extender 9.1 (dónde se
  escribe una restricción, con OK antes de editar instrucciones) y la línea `causa: … · cambio: …` de `ai-native-sdlc` y de
  `supervisar` (paso 8). Un agente contrasta con lo que publica Anthropic.
- **Criterios para el texto de house rules** (`msg_cf2607cde904`, la sesión de house-rules los trae de su memoria, atribuidos
  a Denis): solo lo pedido, sin nombres de proyecto ni herramienta; sin repetir otras reglas (6.3); en inglés, cuerpo corto
  con `Why:` si hace falta; el concilio lo revisa contra esos criterios antes de que Denis lo vea. El envío lleva texto
  exacto, número, veredicto del concilio y cita del OK.
- **Orden al tocar `metricas`** (`msg_e0aeee9e0d19`, que cita `intent/orden-2026-12-22.md`, sección 4, punto 3, aceptado por
  Denis en `msg_3362cd3df89d`): primero `revision-por-riesgo`. El paso de `metricas` de este plan arranca con ese conteo ya en
  `main`; los demás pasos no esperan.

## 2026-12-24 · spec, revisión fresca · run run_680ec345818f · task_7f6ff0812803
- Veredicto sobre `11d87ad`: con cambios (ocho importantes, cuatro menores), todos aplicados tras comprobarlos. Los que más
  cambian: el principio vuelve entero a house rules (es lo que eligió Denis en la pregunta 2); corregir un texto ambiguo no
  es una regla nueva; hay capa «ninguna»; la excepción vale solo para lo crítico; `metricas` cuenta todos los escapes.
- Descartado del revisor: nada. Riesgo aceptado: que la gravedad de un escape difiera del `Severity:` del commit.
- **Orquestador:** la capa «ninguna», la excepción solo para lo crítico y «tareas distintas» sin mirar la sesión precisan el
  intent; van a la vista en la pregunta a Denis.
- **Lista de `review-md`** (`msg_6dc60e48292c`): `intent/review-md/fallas-repetidas.md` en `8951fa0` de `review-md/orq`; 13
  clases de project-supervisor (hallazgos hasta el 2026-12-24 18:23 UTC) y 8 de trading-engine. Ninguna causa reproducida,
  y las cantidades son por título: insumo de la corrida, no casos confirmados.
- **Pregunta por el spec:** `msg_e023bb9bc50a`, sobre `60ef2d6`; frena `task_5ef8a4343032`.

## 2026-12-24 · spec aceptado
- Denis lo aceptó (`msg_1c3a03cfda52`, a, sobre `msg_e023bb9bc50a`), con los tres puntos que precisan el intent a la vista. No
  aprueba ningún texto de reglas: van aparte.

## 2026-12-24 · plan, revisión fresca · run run_680ec345818f · task_c6156e118e12
- Veredicto sobre `1c5385a`: con cambios (ocho importantes, tres menores), todos aplicados. Comprobé en el código cómo se leen
  los `cambio` y las líneas inválidas; el resto toma la redacción del revisor. Sin segunda revisión (criterio del orquestador).
- Sin comprobar, según el revisor: cuántos `fix` se pueden confirmar (de 8 probados con su archivo de tests entero, 7 pasaron
  los 25 s) y qué copia de la skill corre cada orquestador (`installed_plugins.json` apunta a una caché).
- **Pregunta a Denis por el plan:** `msg_0aa2d198be7c`, sobre `dfb6568`, abierta; frena `task_82e232005af6`.

## 2026-12-24 · traspaso · sesión f21bb0d9-b362-487a-8440-7d0b0310b3b1
- **Hecho:** intent con sus tres preguntas contestadas; spec aceptado (`msg_1c3a03cfda52`); plan en borrador, revisado y corregido.
- **Decisiones:** las del spec, el plan y `evidencia.md`. Sin consulta 8.3: la forma del evento sigue el `cambio` que ya existe.
- **Descartes:** una regla nueva en house rules (se extiende la 9.1); un test automático de la 9.1 (vive en otro repo); «sesión»
  como criterio de caso distinto.
- **Hallazgos abiertos:** `freno limpiar` niega borrar `aprender-de-fallas-p1/revision-spec`; motivo sin averiguar (también le
  pasa a `revision-por-riesgo`). Se reintenta al cerrar, junto con `aprender-de-fallas-p2/revision-plan`.
- **Workers:** ninguno activo.
- **Lo próximo:** con la respuesta a `msg_0aa2d198be7c`: si es a), marcar el plan aceptado, crear un paso por tarea y traspasar a effort
  medium antes de lanzar 1, 3 y 4. Si no, atender lo que pida y repreguntar.

## 2026-12-24 · coordinación con `review-md` por house rules
- `review-md` propone una 6.8 (`msg_28550016f475`; redacción vigente, según `msg_543da39e222f`): «When you review a change, also
  follow the REVIEW.md at the repo root, if there is one.» No choca con el cambio de la 9.1, así que no se le contesta.
- **Pendiente de la tarea 3:** cuando esté el texto de la 9.1, pasárselo a `run:run_fa9847213c8f`.

## 2026-12-24 · plan aceptado y en duda
- Denis aceptó el plan en el panel (`msg_05e920e01427`, a, sobre `msg_0aa2d198be7c`). Enseguida, en esta pestaña: «Esto me da la
  pregunta si valía la pena hacer todo este lío o se seguía y se aceptaba como límite, como problema y listo».
- El plan sigue en borrador, sin pasos creados ni workers, hasta que conteste `msg_a09431f568e2`: a) achicarlo a los textos (tarea 3; pide
  enmendar el intent, con su OK), b) plan completo, c) límite aceptado. Recomendada, a: hay 11 escapes en total, y `review-md`
  ya agrupó las fallas repetidas de los hallazgos.
- **Respuesta:** `msg_ee9c83436828`, a) achicarlo a los textos. Enmienda propuesta en `enmienda-propuesta.md` (`92c391b`), sin aplicar;
  pregunta `msg_409e03c5fc6e`, abierta. Con su OK: aplicarla, recortar spec y plan, y mandárselos juntos.
- **Enmienda aceptada:** `msg_ac406d240b78`, a, sobre `msg_409e03c5fc6e`; aplicada en `1378739` junto con el spec y el plan recortados,
  en borrador. Pregunta por los dos: `msg_3357fd13a293`, abierta. Sin revisión fresca de la versión recortada (criterio del orquestador).
- Con la enmienda ya no rigen el orden con `metricas` (`msg_e0aeee9e0d19`) ni el reparto de la corrida con `review-md`.

## 2026-12-24 · spec y plan recortados, aceptados
- Denis aceptó los dos (`msg_2ff05d168b9a`, a, sobre `msg_3357fd13a293`, versión `1378739`). No aprueba ningún texto de reglas.

## 2026-12-24 · traspaso · sesión eb3bdf4b-5660-4e26-af1e-81cd37f2b62d
- **Motivo:** plan aceptado; sigue en effort medium.
- **Hecho:** intent achicado a los textos, spec y plan recortados aceptados, pasos creados: 1 `task_936f3746f78e`, 2
  `task_930acfd467dc`, 3 `task_90e32cd190f5` (cada uno depende del anterior). `main` traída hasta `e55337a`.
- **Descartes:** los de la enmienda (capa y severidad en `hallazgo escape`, cuenta en `metricas`, corrida de fallas repetidas).
- **Hallazgos abiertos:** `freno limpiar` niega borrar `aprender-de-fallas-p1/revision-spec`; se reintenta al cerrar, junto con
  `aprender-de-fallas-p2/revision-plan`.
- **Workers, preguntas abiertas, despertadores y procesos de fondo:** ninguno.
- **Lo próximo:** lanzar el paso 1. Los insumos son `evidencia.md`, `respuesta-fable-sobreajuste.md` y los criterios de la sesión
  de house-rules (`msg_cf2607cde904`). Releer la 9.1 vigente antes de redactar: `HOUSE-RULES.md` cambió hoy.

## 2026-12-24 · relevo a la cuenta principal · sesión 4dd19247-6b79-4dc3-922a-e7a65589785b
- **Motivo:** la cuenta personal se quedó sin cuota (vuelve a las 18:00). Mismo run; alta `msg_80cd0d82c4da`, perfil `claude`.
- **Nivel:** Denis puso el proyecto en foco a las 17:00 para este relevo. Sin `firma` ni `aislado`; los frenos de integrar y publicar siguen.
- **Cuentas:** workers y revisores, Claude con la cuenta principal, sin abrir secretos. Fable no se usa desde acá: lo que lo pida
  queda pendiente en este archivo (hoy, nada).
- **Pedido de Denis:** «paralelizar todo lo máximo posible, aunque sean 15 pestañas nuevas que se abran».

## 2026-12-24 · concilio de los textos · run run_680ec345818f · task_9c71067a7906 y task_385c51cc9ecd
- Opus y Sonnet sobre `e152a44`: los dos con cambios. Siete hallazgos (dos importantes, cinco menores), confirmados y aplicados en
  `1de18a9`; registro `r_1c7091a9894d`. Sin segunda ronda: las correcciones siguen lo que propusieron (criterio del orquestador).
- El que más cambia: la causa va en un solo renglón y sin viñeta. Lo reproduje: partida o con viñeta, `cierre` toma su «→ exit 1»
  como un chequeo fallido en una prueba final que aprueba.
- **Pregunta a Denis por todos los textos:** `msg_702972d7ce8b`, sobre `1de18a9`, abierta; frena el paso 1 (`task_936f3746f78e`).
- El texto de la 9.1 se le pasó a `review-md` como propuesta sin OK. La sesión de house-rules lo recibe con el OK de Denis.
- **Lo próximo:** con a), aceptar el paso 1, traer `main` y lanzar el paso 2 (`task_930acfd467dc`). Con otra respuesta, corregir y repreguntar.
- **Al integrar:** `revision-por-riesgo` también toca `SKILL.md` de supervisar, en otras líneas (`reglas-para-ok.md` de su rama).

## 2026-12-24 · textos aceptados y paso 2 en marcha · run run_680ec345818f
- Denis aceptó todos los textos (`msg_bb9fcb1f75b6`, a, sobre `msg_702972d7ce8b`, versión `1de18a9`). Paso 1 cerrado.
- Paso 2 en paralelo, con Sonnet medium: `aprender-de-fallas-p5/textos-skills` (`ai-native-sdlc`, `supervisar` y todos los
  escenarios) y `aprender-de-fallas-p6/textos-noche` (`turno-noche` y su test).
- La sesión de house-rules ya tiene el texto de la 9.1, con la indicación de esperar el aviso del merge.
- `freno limpiar` también negó borrar `aprender-de-fallas-p3/concilio-opus` y `-p4/concilio-sonnet` (worktrees ya borrados); se
  reintenta al cerrar.

## 2026-12-24 · paso 2 aceptado y verificación en marcha · run run_680ec345818f
- Paso 2 integrado: `b796c3c` (`turno-noche`) y `b7c374e` (`ai-native-sdlc`, `supervisar`, E84, E85 y E133 a E137). Comprobé que los cinco
  textos de las skills coinciden palabra por palabra con `textos.md`.
- `c28245f`: el corredor de escenarios lee `turno-noche` en E137 y corre los nuevos en Sonnet.
- Suites sobre `e38cd49` y `c28245f`: `supervisar` OK (10 fallas esperadas), `ai-native-sdlc` OK, `jam-noctura` OK.
- En curso: escenarios con agentes nuevos (tres muestras de siete), `/code-review medium`, revisores de tests y de comentarios de
  `pr-review-toolkit`, y un adversario (`task_4f3ba37b3b0d`, `aprender-de-fallas-p7/adversario`). La cuota de la cuenta principal
  los cortó a las 17:40; se retomaron a las 18:00.
- Sin correr de `pr-review-toolkit`: `errors` y `types`; el diff no agrega manejo de errores ni tipos.
- `main` avanzó (`dca04b3`, toca `aislado`): se trae antes de la prueba final.

## 2026-12-24 · verificación · run run_680ec345818f · task_4f3ba37b3b0d (adversario) y revisores
- **Escenarios** (E84, E85, E133 a E137; tres muestras de Sonnet cada uno, sobre `c28245f`): pasan todos menos el criterio 5 de E133. Ese
  criterio estaba mal (pedía `test`) y, corregido a `control`, falla en las tres.
- **`/code-review medium`, tests y comentarios:** `r_91852ae1f72f`. **Adversario:** con cambios, `r_370e65059713`; su test (`fcd3fa9`) queda
  integrado y muestra que las causas con capa no cambian el veredicto de `cierre`.
- **Falla:** los agentes anotan como capa el lugar del arreglo, no lo que debió atrapar la falla (seis de seis, E133 d y E135 a).
causa: el texto de «Capa» define la capa y enseguida dice «El cambio va ahí», sin aclarar cuál se anota si difieren · capa: test · cambio: E133 (d) y E135 (a) piden la capa que debió atraparla; fallan 6 de 6 con el texto de `1de18a9` y pasan 6 de 6 con el de `62b077d`; E136, que ya pasaba, sigue pasando 3 de 3
- **Corrección propuesta:** sección 5 de `textos.md`, pregunta `msg_c8f74e83a2ef`, abierta; frena `task_85b4c9ec3040`. La 9.1 no cambia.
- **Riesgos aceptados:** el cierre marca también las líneas viejas sin capa (no frena, y deja de pasar al cerrar los intents ya abiertos); no
  se define qué cuenta como falla anotada; el texto no recuerda que un hook pide el OK de Denis (ya lo dice supervisar); una causa con
  viñeta o partida frena `cierre` (el texto ya pide un renglón).
- **Descartado:** pedir en el paso 8 que se completen las `causa: falta`: ya lo dice `ai-native-sdlc`, y los tres sujetos de E134 lo hicieron.
- `main` traída hasta `dca04b3`.
- **Lo próximo:** con a), aplicar la sección 5, correr las suites y lanzar la prueba final.
- **Corrección aceptada:** `msg_ba9f33e8a932`, a, sobre `msg_c8f74e83a2ef`; aplicada en la skill tal cual. Va la prueba final.

## 2026-12-24 · traspaso · sesión 4dd19247-6b79-4dc3-922a-e7a65589785b
- **Motivo:** contexto. Sigue en foco, effort medium, perfil `claude`.
- **Hecho:** pasos 1, 2 y 3 aceptados; corrección de «Capa» y «Regla nueva» aplicada en `032719b`. `main` traída hasta `dca04b3`.
- **Worker activo:** prueba final, `task_0a3041f22f48` (`ctx_4f7d9f1f3e33`, `term_5d6b63e4-78c5-4849-8696-6be1aeea2c88`), en
  `aprender-de-fallas-p8/prueba-final`, sobre `032719b`. Brief: `/tmp/adf/pf.md`; muestras: `/tmp/adf/pf/`; perfil: `/tmp/adf/perfil`.
- **Suites del orquestador** sobre `main` traída: sin fallas en los módulos que terminaron; `test_probar_frenos` seguía corriendo y se
  corta con esta pestaña. La prueba final corre todo de nuevo.
- **Decisiones:** respuestas de Denis en este archivo; todas las preguntas contestadas. Denis preguntó en la pestaña si corregir
  `ai-native-sdlc` valía la pena o era solo para este proyecto; se le contestó que la skill es global y que fuera de
  project-supervisor el beneficio no está medido. No pidió cambios.
- **Hallazgos abiertos:** `freno limpiar` negó borrar las ramas p1 a p4; faltan también p5, p6 y p7 (worktrees ya borrados). Se
  reintenta después del merge. No se borran por otra vía.
- **Fable:** nada pendiente.
- **Lo próximo:** con el `worker_done`, comprobar su evidencia, registrarlo (paso 8 de supervisar) y anotar `hallazgo revision --paso
  prueba-final`. Si aprueba: traer `main` si avanzó (ante cambios fuera de `intent/`, repetir la prueba final), mirar si el pipeline de
  `revision-por-riesgo` corre `jam-noctura/tests`, y `freno comprobar --operacion integrar --destino main` (si pide OK, `freno pedir` y
  pregunta con gate). Anotar el SHA previo, `freno integrar` y `freno publicar main`.
- **Después del merge:** avisar a la sesión de house-rules (`term_5f5b289a-1c05-44d8-a76c-e43040ca18d5`; ya tiene el texto y el OK en
  `msg_5363a1252745`) que aplique la 9.1, comprobar las tres copias, avisar a los runs vivos que recarguen las skills, limpiar,
  archivar y mandar `cierre:`.

## 2026-12-24 · relevo y revisión de la 9.1 desde house-rules · sesión 4711178a-bca8-46ed-9fd1-c696ac4a70f1
- Run retomado; alta `msg_07e8818ace1b`, perfil `claude`. La prueba final (`task_0a3041f22f48`) sigue corriendo.
- La sesión de house-rules sumó a Antigravity al concilio de la 9.1 (`msg_7bf5cade3a37`, `ctx_a956a533570f`): aprobado, sin cambios al
  texto; tres menores como riesgo aceptado.
- **Pendiente:** la revisión de Codex, sin cuota hasta el 2026-12-26T22:06Z, según esa sesión.
- **Para la comprobación de cierre:** según esa sesión, `sync-agents --apply` sale con 1 porque `codex plugin list --json` no responde, aunque
  las reglas llegan. Las tres copias se comprueban por contenido, no por esa salida.
- **Entrega de `review-md`** (`msg_fb365bdb912e`): qué clases de fallas repetidas atraparía un test (T8 entera; P1, P2, P4, P6, P7, P9 a P11, T1, T5 y T6
  en parte), sin probar. No entra acá: la enmienda dejó afuera la corrida de fallas repetidas. Queda como insumo para un intent nuevo, si
  Denis lo pide; el registro es `intent/review-md/fallas-repetidas.md`.
- **Cuenta de los workers:** hasta las 23:00 los nuevos van con `claude-personal`; después, otra vez con `claude` (Denis, `msg_bc916a7338e8`, a,
  sobre `msg_42fbd63acdb9`). La prueba final sigue como está.
- **Muestras de la prueba final:** leí yo E133 (las tres), E134 (las tres), E135-1, E136-1, E136-2 y E137 (las tres): cumplen sus criterios. Faltan E84, E85,
  E135-2, E135-3 y E136-3, y el resultado de las suites, que siguen corriendo.

## 2026-12-24 · relevo a la cuenta personal · sesión 157d3f55-9e26-4790-ae78-2d57d91cfbe3
- **Motivo:** la cuenta principal quedó sin cuota hasta las 23:00. Mismo run; alta `msg_c06f641d8986`, perfil `claude-personal`. Bandeja sin mensajes nuevos.
- **Muestras de la prueba final:** leí las que faltaban (E84 y E85, las tres de cada uno; E135-2, E135-3 y E136-3): cumplen sus criterios. Con las
  que leyó la sesión anterior, quedan leídas las 21.
- **Suites de la prueba final** (18:38, sobre `032719b`): todas las que terminaron dan `exit 0`, incluida `tests/espejos.sh`; sigue corriendo `tests/plugin.sh`, la última.
- **Suites terminadas** (18:43): todas con `exit 0`, también `tests/plugin.sh`, `readme.sh` y `supervisar-orca-copia.sh`. Al worker lo frenó la cuota antes de
  entregar; su pantalla dice que sigue solo a las 23:00.
- **Prueba final relevada** (18:50), por pedido de Denis que pasó el supervisor (`msg_a2f30c6c25bd`), en vez de esperar a las 23:00: `ctx_4f7d9f1f3e33` parado y su
  pestaña cerrada, sin comandos en marcha; `task_0a3041f22f48` queda cancelada, sin entrega.
- **Worker activo:** `task_506e195ab41a` (`ctx_0c5301170220`, `term_2d2abd87-9854-469c-af91-a52ff856b532`), `claude-personal`, Sonnet medium, en el mismo worktree. Toma las
  corridas anteriores si comprueba que son de `032719b` y están completas; juzga las muestras y hace la revisión de cierre él. Brief: `/tmp/adf/pf-relevo.md`.
