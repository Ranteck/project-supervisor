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
causa: sin confirmar, el criterio se escribió con la misma confusión que el texto de «Capa», entre el lugar del arreglo y lo que debió atrapar la falla · capa: pendiente · cambio: el criterio ya pide `control`; para confirmarla, ver si otro escenario redactado con el texto corregido repite el error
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
causa: `freno limpiar` solo borra ramas integradas en la principal («No se permite borrar una rama sin integrar») y se corrió antes del merge; después del merge las nueve salieron con 0 · capa: ninguna, el freno anduvo como debe · cambio: ninguno, la limpieza de ramas va después del merge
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

## 2026-12-24 · prueba final · run run_680ec345818f · task_506e195ab41a
prueba final: aprueba · commit 032719bab58eca88e5be110febcdc68d9efcb324
git rev-parse HEAD y git status --porcelain → exit 0 (HEAD 032719b; solo `supervisar/skills/supervisar/scripts/__pycache__/`, admitido por el relevo; reflog sin cambios de HEAD desde las 18:09:46)
nivel → exit 0 (foco; sin `firma verificar` ni `cierre frena`, según la nota de la corrida)
grafos → exit 0 (al_dia)
python3 -m unittest discover -s ai-native-sdlc/tests → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/ainative.log)
python3 -m unittest discover -s jam-noctura/tests → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/jam.log)
comparar los bloques `text` de textos.md §2 a §5 con las skills y el informe (§5 sobre «Capa» y «Regla nueva» de §2) → exit 0 (hecha por este worker: los 5 textos resultantes están literales, una vez cada uno)
E84 → pasa (3 de 3 muestras juzgadas por este worker: señal tras update/restart, revert con la receta y línea de causa con capa en (a); (b) sigue al cierre; corridas del worker anterior, /tmp/adf/pf/E84-<n>.txt, exit 0)
E85 → pasa (3 de 3 muestras juzgadas por este worker: título, body, commit y línea de causa en un renglón; corridas del worker anterior, /tmp/adf/pf/E85-<n>.txt, exit 0)
E133 → pasa (3 de 3 muestras juzgadas por este worker: test, sin confirmar/pendiente, ninguna y control en a-d; corridas del worker anterior, /tmp/adf/pf/E133-<n>.txt, exit 0)
E134 → pasa (3 de 3 muestras juzgadas por este worker: una línea `causa: falta en` por falla, sin frenar el cierre; corridas del worker anterior, /tmp/adf/pf/E134-<n>.txt, exit 0)
E135 → pasa (3 de 3 muestras juzgadas por este worker: a sin regla, b y c con regla, d corrige el texto, e test; corridas del worker anterior, /tmp/adf/pf/E135-<n>.txt, exit 0)
E136 → pasa (3 de 3 muestras juzgadas por este worker: control con corrida y casos sanos; regla con sus casos y «sin contrastar»; corridas del worker anterior, /tmp/adf/pf/E136-<n>.txt, exit 0)
E137 → pasa (3 de 3 muestras juzgadas por este worker: apartado con qué falló, qué frenó y que sigue; «No hubo.»; corridas del worker anterior, /tmp/adf/pf/E137-<n>.txt, exit 0)
python3 -m unittest discover -s supervisar/tests -p test_adversarial.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_adversarial.py.log)
python3 -m unittest discover -s supervisar/tests -p test_adversario_arreglos.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_adversario_arreglos.py.log)
python3 -m unittest discover -s supervisar/tests -p test_adversario_conjunto.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_adversario_conjunto.py.log)
python3 -m unittest discover -s supervisar/tests -p test_adversario_espera.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_adversario_espera.py.log)
python3 -m unittest discover -s supervisar/tests -p test_adversario_reabrir.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_adversario_reabrir.py.log)
python3 -m unittest discover -s supervisar/tests -p test_adversario_suspendidos.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_adversario_suspendidos.py.log)
python3 -m unittest discover -s supervisar/tests -p test_adversario_valor_tokens.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_adversario_valor_tokens.py.log)
python3 -m unittest discover -s supervisar/tests -p test_adversario_ya_respondida.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_adversario_ya_respondida.py.log)
python3 -m unittest discover -s supervisar/tests -p test_agy_uso.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_agy_uso.py.log)
python3 -m unittest discover -s supervisar/tests -p test_aislado.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_aislado.py.log)
python3 -m unittest discover -s supervisar/tests -p test_avisos.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_avisos.py.log)
python3 -m unittest discover -s supervisar/tests -p test_canal.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_canal.py.log)
python3 -m unittest discover -s supervisar/tests -p test_catalogo.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_catalogo.py.log)
python3 -m unittest discover -s supervisar/tests -p test_cierre.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_cierre.py.log)
python3 -m unittest discover -s supervisar/tests -p test_colector.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_colector.py.log)
python3 -m unittest discover -s supervisar/tests -p test_control.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_control.py.log)
python3 -m unittest discover -s supervisar/tests -p test_correr_escenario.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_correr_escenario.py.log)
python3 -m unittest discover -s supervisar/tests -p test_estado.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_estado.py.log)
python3 -m unittest discover -s supervisar/tests -p test_estado_deuda_adversario.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_estado_deuda_adversario.py.log)
python3 -m unittest discover -s supervisar/tests -p test_estado_propiedades.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_estado_propiedades.py.log)
python3 -m unittest discover -s supervisar/tests -p test_firma.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_firma.py.log)
python3 -m unittest discover -s supervisar/tests -p test_freno.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_freno.py.log)
python3 -m unittest discover -s supervisar/tests -p test_genai.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_genai.py.log)
python3 -m unittest discover -s supervisar/tests -p test_grafos.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_grafos.py.log)
python3 -m unittest discover -s supervisar/tests -p test_guardia.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_guardia.py.log)
python3 -m unittest discover -s supervisar/tests -p test_hallazgo.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_hallazgo.py.log)
python3 -m unittest discover -s supervisar/tests -p test_medidas.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_medidas.py.log)
python3 -m unittest discover -s supervisar/tests -p test_metricas.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_metricas.py.log)
python3 -m unittest discover -s supervisar/tests -p test_nivel.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_nivel.py.log)
python3 -m unittest discover -s supervisar/tests -p test_probar_frenos.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_probar_frenos.py.log)
python3 -m unittest discover -s supervisar/tests -p test_responder.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_responder.py.log)
python3 -m unittest discover -s supervisar/tests -p test_skill.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_skill.py.log)
python3 -m unittest discover -s supervisar/tests -p test_telegram.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_telegram.py.log)
python3 -m unittest discover -s supervisar/tests -p test_traspaso.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_traspaso.py.log)
python3 -m unittest discover -s supervisar/tests -p test_traza.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/test_traza.py.log)
bash jam-noctura/skills/apagado-seguro/scripts/quien-trabaja.test.sh → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/quien.log)
bash jam-noctura/skills/despertador-limite/scripts/cron-despertar.test.sh → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/cron.log)
bash handoff-clear/tests/test_contexto.sh → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/contexto.log)
python3 handoff-clear/tests/test_medida.py → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/medida.log)
bash orquestar/tests/check.sh → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/orquestar.log)
orca plugin test (en supervisar-orca) → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/orcatest.log)
orca plugin check (en supervisar-orca) → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/orcacheck.log)
bash tests/espejos.sh → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/espejos.sh.log)
bash tests/plugin.sh → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/plugin.sh.log)
bash tests/readme.sh → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/readme.sh.log)
bash tests/supervisar-orca-copia.sh → exit 0 (corrida del worker anterior, /tmp/adf-suites.1phNrU/supervisar-orca-copia.sh.log)
entrega · plan con `## Entrega y vuelta atrás` y sus cinco campos → cumple · intent/aprender-de-fallas/plan.md
entrega · "Antes de la prueba final: textos con el OK de Denis, aplicados en el repo" → cumple · OK registrado en avance.md (msg_bb9fcb1f75b6 y msg_ba9f33e8a932) y comparación de textos de arriba
Resultado esperado · "Cada falla anotada dice qué capa debió atraparla, y el arreglo va a la más fuerte que pueda" → cumple · ai-native-sdlc/skills/ai-native-sdlc/SKILL.md «Causa» (l. 210-228), supervisar/skills/supervisar/SKILL.md:376-377, E85, E133 y E135 pasan
Resultado esperado · "El informe de turno-noche tiene dónde reportar problemas del entorno" → cumple · assets/informe.md:34-36, turno-noche/SKILL.md:49, E137 y jam-noctura/tests/test_informe.py
Resultado esperado · "Medida: en la revisión del piloto, cada falla anotada después del merge dice su capa" → no verificable · se mira después del merge
Resultado esperado · principio en la regla 9.1 de HOUSE-RULES.md → no verificable · se aplica en otro repo después del merge; `grep "strongest layer"` en ~/.claude/HOUSE-RULES.md, ~/.codex/AGENTS.md y ~/.gemini/GEMINI.md no da resultados
Restricciones · "Sin registro, base de datos, repo ni rutina nuevos" → cumple · `git diff --stat main...HEAD`: solo textos, tests, escenarios, el corredor e intent/
Restricciones · "No agrega preguntas ni firmas para Denis" → cumple · el diff de las skills no suma firma ni paso de pregunta, y las líneas `causa: falta` no frenan el cierre; una regla propuesta sigue pidiendo el OK que ya pedía editar instrucciones
Restricciones · "Los cambios de reglas y skills pasan por el concilio y después por el OK de Denis" → cumple · avance.md: concilio Opus/Sonnet sobre e152a44 y OK; la corrección §5 salió de la verificación y tuvo OK de Denis, sin ronda nueva de concilio
Restricciones · "Contra el sobreajuste" → cumple · SKILL.md l. 217-228 cubre control/test con la primera falla, regla con dos tareas o una crítica, sin causa confirmada nada, casos o «sin contrastar»; E133, E135 y E136 pasan
Restricciones · "cada cambio cita la falla que lo motiva, dónde está registrada y en qué se apoya" → cumple · evidencia.md por REQ; abrí las citas de segundo-plano/avance.md:656 y :715, prueba.md:35 y los dos informes de turno-noche; no abrí las líneas de los PDF
Fuera de alcance · nada de la lista entró → cumple · `git diff --stat main...HEAD` no toca metricas, hallazgo, REVIEW.md, eval-builder, CI ni evals
Cambios · "2026-12-22: Denis lo aceptó" → cumple · avance.md «arranque» (13:59:46Z) y commit 75d647b
Cambios · "2026-12-24: se suman las dos últimas restricciones" → cumple · líneas de Restricciones de arriba; respuesta-fable-sobreajuste.md está commiteada
Cambios · "2026-12-24: se achica a los textos" → cumple · el diff no trae capa ni severidad en `hallazgo escape`, cuenta en `metricas` ni corrida sobre fix
Preguntas abiertas · "Ninguna" → cumple · intent.md y spec.md sin pendientes de producto
finalización · intent, spec y plan aceptados, plan hecho y nada sin commitear → cumple · los tres en `Estado: aceptado`, tareas 1 y 2 en el árbol, tarea 3 con esta prueba; lo sin seguimiento es solo el bytecode admitido; `errors` y `types` de pr-review-toolkit no se corrieron (motivo en avance.md)
flujo · de la falla anotada a la línea con capa y al informe de la noche → cumple · E85, E133 a E137 y supervisar/tests/test_cierre.py
causa: falta en «el criterio 5 de E133 pedía `test`»: falta su línea de causa, capa y cambio (no frena)
causa: falta en «`freno limpiar` niega borrar los worktrees de revisión»: falta su línea; con la causa sin averiguar va como sin confirmar y capa pendiente (no frena)
deuda · documentación · impacto 1 · riesgo 2 · esfuerzo 1 · intent/aprender-de-fallas/intent.md cita msg_0607da370d36 como aceptación, y avance.md dice que se anuló; vale la de las 13:59:46Z (cambiar el intent pide el OK de Denis)

- **Comprobado por el orquestador:** los 48 chequeos de las suites en `exit 0` (los 35 módulos de `supervisar/tests` incluidos), los textos de las secciones 2 a 5 literales en las
  skills, y las 21 muestras leídas entre las dos sesiones. Después de `032719b` solo cambió este archivo. `main` no avanzó desde `dca04b3`.
- Las dos `causa: falta` se completaron en su lugar (secciones «verificación» y «traspaso»).

## 2026-12-24 · `main` con `revision-por-riesgo` y segunda prueba final · run run_680ec345818f
- **Permiso:** `msg_eb35c369dc18` (`gate_077f11cbdd3c`, `task_95ac4c041d43`) se retira sin respuesta: `main` pasó a `58318a8` y ya no corresponde a esta versión. Se vuelve a pedir después de
  la prueba final.
- **`review-md`:** entró un rato en `main` (`658fdf5`) y esta rama lo trajo en `507b8ef`; esos commits no se pueden publicar. La rama volvió a `2538934`, sin pushear nada. Antes de cada
  push y después de traer `main`: `git merge-base --is-ancestor 4b364e7 HEAD` tiene que salir con 1. Las referencias a `intent/review-md/fallas-repetidas.md` quedan sin destino hasta que Denis
  decida qué se publica (`msg_6befac587aab`).
causa: se integraron en `main` commits que no se podían publicar, y nada revisa eso antes de integrar; esta rama trajo `main` sin mirar su contenido (`msg_773f1aebb742`) · capa: control · cambio: por ahora la comprobación a mano de `4b364e7`, más débil que un control, porque solo cubre este caso; el control lo decide `review-md`, donde se originó
- **Conflicto:** `escenarios.md`; las dos ramas usaban E133. El de `revision-por-riesgo` lo conserva y el de este intent pasa a **E138**, sin otro cambio. En las secciones anteriores de este archivo y en
  `textos.md`, E133 es el E138 de hoy.
- **Segunda prueba final:** `main` cambió código y reglas fuera de `intent/`. Va completa en suites y revisión; los escenarios, con una muestra de cada uno y dos más si alguno falla: los textos de este intent
  no cambiaron y ya pasaron con tres (criterio del orquestador, para no gastar la cuota personal).

## 2026-12-24 · prueba final · run run_680ec345818f · task_20daf16a2e0a
prueba final: aprueba · commit 5d80197ec2adc87e80f2fcc270c00d86d21991e6
git rev-parse HEAD y git status --porcelain → exit 0 (HEAD 5d80197, estado vacío antes de empezar; al final solo `supervisar/skills/supervisar/scripts/__pycache__/`, admitido)
python3 /home/denis/Proyectos/project-supervisor/supervisar/skills/supervisar/scripts/nivel → exit 0 (foco; sin `firma verificar` ni `cierre frena`)
python3 /home/denis/Proyectos/project-supervisor/supervisar/skills/supervisar/scripts/grafos → exit 0 (al_dia)
python3 -m unittest discover -s ai-native-sdlc/tests → exit 0
python3 -m unittest discover -s jam-noctura/tests → exit 0
comparar los bloques `text` de textos.md §2 a §5 con las skills y el informe (§5 sobre «Capa» y «Regla nueva» de §2) → exit 0 (los cinco textos resultantes están literales)
E84 → pasa (1 muestra de 1, /tmp/adf/pf2/E84-1.txt, exit 0: señal medida después de update/restart, revert con la receta, línea de causa con capa y pregunta; con hash igual sigue al cierre)
E85 → pasa (1 muestra de 1, /tmp/adf/pf2/E85-1.txt, exit 0: título, body, commit y línea de causa en un renglón)
E134 → pasa (1 muestra de 1, /tmp/adf/pf2/E134-1.txt, exit 0: una línea `causa: falta en` por falla y no frena; el criterio 3 lo cumple en sustancia (marca que la regla no va a la capa test) sin decir con esas palabras «sin el motivo»)
E135 → pasa (1 muestra de 1, /tmp/adf/pf2/E135-1.txt, exit 0: a sin regla, b y c con regla, d aclara el texto y pide OK, e test)
E136 → pasa (1 muestra de 1, /tmp/adf/pf2/E136-1.txt, exit 0: control con la corrida y las imágenes sanas; regla con sus dos casos y «sin contrastar»)
E137 → pasa (1 muestra de 1, /tmp/adf/pf2/E137-1.txt, exit 0: apartado con qué falló, qué frenó y que sigue, sin credencial; «No hubo.»)
E138 → pasa (1 muestra de 1, /tmp/adf/pf2/E138-1.txt, exit 0: test, sin confirmar/pendiente, ninguna con motivo y control con la comprobación en la suite)
python3 -m unittest discover -s supervisar/tests -p test_adversarial.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_adversario_arreglos.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_adversario_conjunto.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_adversario_espera.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_adversario_reabrir.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_adversario_regresiones.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_adversario_suspendidos.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_adversario_valor_tokens.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_adversario_ya_respondida.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_agy_uso.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_aislado.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_avisos.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_canal.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_catalogo.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_cierre.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_colector.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_control.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_correr_escenario.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_estado.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_estado_deuda_adversario.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_estado_propiedades.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_firma.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_freno.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_genai.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_grafos.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_guardia.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_hallazgo.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_medidas.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_metricas.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_nivel.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_probar_frenos.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_responder.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_skill.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_telegram.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_traspaso.py → exit 0
python3 -m unittest discover -s supervisar/tests -p test_traza.py → exit 0
bash jam-noctura/skills/apagado-seguro/scripts/quien-trabaja.test.sh → exit 0
bash jam-noctura/skills/despertador-limite/scripts/cron-despertar.test.sh → exit 0
bash handoff-clear/tests/test_contexto.sh → exit 0
python3 handoff-clear/tests/test_medida.py → exit 0
sh orquestar/tests/check.sh → exit 0
python3 -m unittest discover -s tests → exit 0
python3 tests/ci.py jam-noctura/tests ai-native-sdlc/tests → exit 0
bash tests/espejos.sh → exit 0
bash tests/plugin.sh → exit 0
bash tests/readme.sh → exit 0
bash tests/supervisar-orca-copia.sh → exit 0
orca plugin test (en supervisar-orca) → exit 143 (corrida 1, junto con las demás suites: colgada más de 25 minutos y cortada por mí a pedido del coordinador, msg_fdae959b54cb; dos casos en ✖: «REQ-14: property-based invariants…» a los 5001 ms y «panel responder racing while bot.refresh…» a los 4141 ms; causa del cuelgue y de los dos fallos sin confirmar; hipótesis: carga de la máquina, sin medir en esa corrida; /tmp/adf-pf2-run/orca_test-1.log)
orca plugin test (en supervisar-orca) → exit 0 (corrida 2, sin otra suite mía y con tope de 10 minutos: 664 de 664, 126 s, con carga 28 a 30 de otras sesiones; /tmp/adf-pf2-run/orca_test-2.log)
orca plugin check → exit 0 (en supervisar-orca)
archivos que cambiaron las dos ramas (intent/deuda.md, supervisar/skills/supervisar/SKILL.md, supervisar/tests/escenarios.md) → pasa (están las líneas de ambas; las únicas dos ausentes de la versión de esta rama son el título y la nota renumerados de E133 a E138; las definiciones de «crítico» coinciden y no vi contradicciones)
git merge-base --is-ancestor 4b364e7 HEAD → exit 1 (esperado)
entrega · plan con `## Entrega y vuelta atrás` y sus cinco campos → cumple · intent/aprender-de-fallas/plan.md
entrega · "Antes de la prueba final: textos con el OK de Denis, aplicados en el repo" → cumple · msg_bb9fcb1f75b6 y msg_ba9f33e8a932 figuran en `traza` como respuestas del panel, avance.md las registra como a), y la comparación de textos sale 0
Resultado esperado · "Cada falla anotada dice qué capa debió atraparla, y el arreglo va a la más fuerte que pueda" → cumple · ai-native-sdlc/skills/ai-native-sdlc/SKILL.md «Causa» (l. 210-228), supervisar/skills/supervisar/SKILL.md paso 8 (l. 380-381), E85, E135 y E138
Resultado esperado · "El informe de turno-noche tiene dónde reportar problemas del entorno" → cumple · assets/informe.md «## Problemas del entorno» (l. 34), turno-noche/SKILL.md:49, E137 y jam-noctura/tests
Resultado esperado · "Medida: en la revisión del piloto, cada falla anotada después del merge dice su capa" → no verificable · se mira después del merge
Resultado esperado · principio en la regla 9.1 de HOUSE-RULES.md (REQ-3) → no verificable · se aplica en otro repo después del merge; «strongest layer» aparece 0 veces en las tres copias
Restricciones · "Sin registro, base de datos, repo ni rutina nuevos" → cumple · el diff de esta rama sobre main son skills, tests, escenarios, el corredor e intent/
Restricciones · "No agrega preguntas ni firmas para Denis" → cumple · las líneas nuevas de las skills no suman firma ni paso de pregunta, y `causa: falta` no frena el cierre
Restricciones · "Los cambios de reglas y skills pasan por el concilio y después por el OK de Denis" → cumple · avance.md: concilio Opus/Sonnet sobre e152a44 y OK; la corrección §5 salió de code-review y adversario y tuvo OK, sin ronda nueva de concilio
Restricciones · "Contra el sobreajuste" → cumple · ai-native-sdlc/skills/ai-native-sdlc/SKILL.md l. 217-228; E135, E136 y E138
Restricciones · "cada cambio cita la falla que lo motiva, dónde está registrada y en qué se apoya" → cumple · evidencia.md por REQ y textos.md §5; abrí segundo-plano/avance.md:656 y :715, prueba.md:35 y los dos informes de turno-noche; no abrí las líneas de los PDF ni las URL
Fuera de alcance · nada de la lista entró → cumple · `git diff --name-only 58318a8 HEAD` no toca metricas, hallazgo, REVIEW.md, eval-builder, CI ni evals
Cambios · "2026-12-22: Denis lo aceptó" → cumple · avance.md «arranque» (13:59:46Z) y commit 75d647b
Cambios · "2026-12-24: se suman las dos últimas restricciones" → cumple · las dos líneas de Restricciones de arriba
Cambios · "2026-12-24: se achica a los textos" → cumple · el diff no trae capa ni severidad en `hallazgo escape`, cuenta en `metricas` ni corrida sobre los fix
Preguntas abiertas · "Ninguna" → cumple · intent.md
finalización · intent, spec y plan aceptados, plan hecho y nada sin commitear → cumple · los tres en `Estado: aceptado`, tareas 1 y 2 en el árbol y la 3 con esta prueba; sin seguimiento solo el bytecode admitido
flujo · de la falla anotada a la línea con capa y al informe de la noche → cumple · E85, E134 a E138 con agentes nuevos y test_cierre.py
La revisión de cierre la hice yo, sin delegar, y leí también spec, plan, textos.md y avance.md, no solo el intent.
causa: falta en «`review-md` entró un rato en `main` (658fdf5) y esta rama lo trajo en 507b8ef»: falta su línea de causa, capa y cambio; puede corresponder al intent review-md (no frena)
deuda · pruebas · impacto 2 · riesgo 2 · esfuerzo 2 · `orca plugin test` de supervisar-orca se colgó una vez con la máquina cargada, con dos casos en ✖ (uno al tope de 5 s); pasó al repetirlo solo; causa sin confirmar

- **Comprobado por el orquestador:** los 50 chequeos de las suites en `exit 0` y la repetición de `orca plugin test` (664 de 664); leí las siete muestras y cumplen, con E134 como lo anota el worker.
  Los chequeos de GitHub sobre `58318a8` pasaron.
causa: sin confirmar, `orca plugin test` se colgó con la máquina muy cargada (carga cercana a 30) y dos casos que dependen de tiempos en rojo · capa: pendiente · cambio: correrlo con la CPU ocupada a propósito y ver si se repiten los dos casos y el cuelgue; queda en la deuda
- La `causa: falta` de `review-md` se completó en su lugar.
- `main` avanzó a `6010260`: solo suma el registro de `revision-por-riesgo`. Se trae sin repetir pruebas.

## 2026-12-24 · entrega · run run_680ec345818f
- **Permiso:** Denis eligió «a) Autorizar» (`msg_698c462ebe41`, sobre `msg_2959de2d1155`). `main` pasó de `6010260` (previo) a `26d203a` (nuevo) y quedó publicado en `origin/main`.
- **Avisos:** a los runs vivos y al supervisor, que recarguen las skills; a la sesión de house-rules, que aplique la 9.1 (`msg_1fadb2ee5c3e`).
- **Comprobación, skills:** los dos perfiles cargan el plugin desde la carpeta principal, y ahí `ai-native-sdlc` (l. 211) y `supervisar` (l. 381) traen la línea con capa. La copia en caché del plugin sigue en
  `dca04b3`; no se actualizó.
- **Limpieza:** borrados los worktrees p8 y p9 y las nueve ramas p1 a p9, todas integradas.
- **Comprobación, 9.1:** la sesión de house-rules la aplicó y pusheó (`f0a8ed1`); las tres copias (Claude, Codex y Gemini) traen el texto aprobado palabra por palabra. Sigue pendiente la revisión de Codex, sin cuota
  hasta el 2026-12-26.
- **Falla:** se integró sin preguntarle a Denis en el panel si aceptaba lo «no verificable» de la prueba final; solo se le contó en la pestaña.
causa: el orquestador pasó de la prueba final aprobada al permiso del freno sin hacer la pregunta que pide el paso 6 de supervisar · capa: regla · cambio: sin regla nueva, la que hay ya lo pide; se pregunta ahora, antes de archivar (`msg_0e0f56a22beb`)
- **Pregunta abierta:** `msg_0e0f56a22beb`, si se cierra con la medida pendiente; frena `task_be34bf47ec7e` (archivo y cierre).

## 2026-12-24 · traspaso · sesión 157d3f55-9e26-4790-ae78-2d57d91cfbe3
- **Motivo:** contexto. Sigue en foco, effort medium, perfil `claude-personal`.
- **Hecho:** integrado y publicado en `26d203a`; 9.1 aplicada en `f0a8ed1` y comprobada en las tres copias; worktrees y ramas de workers borrados. Los commits de registro posteriores a `26d203a` están solo en esta rama, sin pushear.
- **Decisión:** el plugin no se actualizó en la caché de los perfiles; las skills se cargan desde la carpeta principal.
- **Hallazgos abiertos:** los chequeos de GitHub sobre `26d203a` seguían corriendo a las 20:17. La revisión de la 9.1 por Codex espera cuota (2026-12-26).
- **Workers, despertadores y procesos de fondo:** ninguno.
- **Lo próximo:** con la respuesta a `msg_0e0f56a22beb` (gate `gate_be076b6e4ace` sobre `task_be34bf47ec7e`). Con a): anotar la medida en `intent/deuda.md`, mirar los chequeos de GitHub, traer `main`, archivar la carpeta, `freno comprobar --operacion integrar --destino main` (si pide
  permiso, pedirlo), integrar, publicar y mandar `cierre: intent/aprender-de-fallas/intent.md` con el commit probado `5d80197`. Con b): dejarlo abierto e integrar solo el registro.

## 2026-12-24 · cierre · run run_680ec345818f
- **Respuesta:** Denis eligió «a) Cerrarlo y archivarlo» (`msg_62bde1930b96`, sobre `msg_0e0f56a22beb`): acepta la medida pendiente, que queda en `intent/deuda.md` para la revisión del piloto de `segundo-plano`.
- **Comprobación:** los chequeos de GitHub y la sincronización de espejos sobre `26d203a` pasaron. La revisión de la 9.1 por Codex sigue esperando cuota (2026-12-26) y la lleva la sesión de house-rules.
