# Avance: review-md

## 2026-12-24 · pendiente para Codex

Denis, `msg_a3f9ea090289`: «aceptar y anda anotando para codex».

- **Qué falta:** probar que Codex sigue el `REVIEW.md` sin que el encargo lo nombre (REQ-9 del spec).
- **Por qué no se hizo:** la certificación de `aislado` es de `codex-cli` 0.179.0 y la versión instalada es la
  0.180.0, según el supervisor. En segundo plano no se lanza sin certificar.
- **Quién y cuándo:** el supervisor, cuando `probar-frenos` lo vuelva a certificar. No frena el cierre.
- **Cómo:** el mismo cambio de prueba y el mismo encargo que use la prueba de Claude; se agregan acá con el
  plan, y el resultado va debajo.

## 2026-12-24 · pendiente para Codex y Antigravity: revisar lo aceptado

Denis, `msg_e49d4e15a87d`: «Aceptar y dejar anotado para que Codex y Antigravity lo revisen después.»

- **Qué:** revisión de solo lectura de la regla 6.8, las dos hojas y el plan, como quedaron en `66f67e9` o ya integrados.
  Antigravity solo revisó la 6.8; Codex, nada.
- **Quién y cuándo:** el supervisor, cuando vuelva la cuota de Codex (2026-12-26 19:06). No frena el cierre. En este
  proyecto no se pueden lanzar en segundo plano; house-rules y trading-engine están en `foco`.
- **Resultado:** va debajo. Un hallazgo que cambie la 6.8 vuelve a Denis.

## 2026-12-24 · traspaso · sesión 521c66f2-8ff0-496f-8912-2f458d8a09a6

**Hecho:** intent comprobado como aceptado en foco (Denis, 2026-12-22 14:00 UTC, `75d647b`; primer paso a segundo
plano, 2026-12-23 02:36 UTC). Preguntas previas contestadas: `msg_482b875dae37` (a, línea en house rules) y
`msg_0a39e2c2c610` (a, los dos repos). Spec aceptado: `msg_ccad850a5fe5`. Registro de fallas entregado a
`aprender-de-fallas` (`msg_6dc60e48292c`). Plan y `textos/` en borrador, `ed6f684`, primera ronda de revisión.

**Decisiones:**
- Hojas y línea en inglés, como los README, `AGENTS.md` y house rules.
- La regla va como 6.8 y no en el encargo del concilio: les llega a Claude, Codex y Gemini.
- La cuenta del piloto y la prueba de Codex van como filas de `intent/deuda.md`, igual que las mediciones diferidas de
  `hook-handoff`.
- P10 y P11 comparten pregunta en la hoja; T8 no entra, porque un lint la atrapa entera.
- `fallas-asignacion.tsv` se hizo por título: orienta, no confirma.

**Descartes:** «avisos que no salen» como clase única, y los descartes de spec sin cita (una sola tarea).

**Hallazgos del plan y los textos:** cerrados en dos rondas (`revisiones/`), registradas en `r_33d72e3a2bcc`,
`r_c6a4731adf93`, `r_b21efabf4ddd` y `r_c003f7daa774`.

**Concilio de la 6.8** (`run_302c987e4089`, corrido por la sesión de house-rules, `msg_f9ed354b0f57`): Antigravity, aprobado
con cambios, aplicado (`r_d8c58c159f66`). Codex no corrió: sin cuota hasta el 2026-12-26 19:06.

## 2026-12-24 · traspaso · sesión 5e49ecff-72d8-4a0b-966b-940d955605ca

**Hecho:** plan aceptado (`msg_5a56c37d610c`, a) y seis pasos creados: 1 `task_4be03e3b5d07`, 2 `task_9a11bc89d9fe`,
3 `task_ec09ad2847ab`, 4 `task_2b9c34224fa5`, 5 `task_4db8eab3cd0a`, 6 `task_7bc924c16ca8`. Paso 2 pedido a la pestaña de
house-rules (`term_5f5b289a-1c05-44d8-a76c-e43040ca18d5`) y paso 3 al supervisor `run_13ed79ca0644`; ninguno contestó
todavía. No se lanzó ningún worker.

**Decisiones:**
- La 6.8 la aplica la sesión de house-rules que ya estaba abierta, no una nueva del supervisor (se lo avisé).
- Los workers son `claude-personal` con `aislado`: el paso 1 y el 4, Sonnet; Codex está sin cuota y sin certificar.
- Una respuesta de Denis con agregados no vale como aceptación: se anota el pedido y se repregunta.

**Descartes:** el «Why» de la 6.8, porque afirma qué contiene la hoja de otros repos (`msg_771f69ef035b`).

**Hallazgos abiertos:** ninguno. Los últimos arreglos de los textos no tuvieron otra revisión: los mira la tarea 6.

**Lo próximo:** lanzar ya el worker del paso 1; el 4 al aceptarlo; el 5 con el 1 y el 2 hechos; el 6 después del 4. Al
aceptar el 1, mandarle a `aprender-de-fallas` (`run_680ec345818f`) T8 y lo que un test atrapa en parte. `main` avanzó
(`e55337a`) y también toca `intent/deuda.md`: traerlo antes de la prueba final.
**Preguntas a Denis sin respuesta, workers, despertadores y procesos de fondo:** ninguno.

## 2026-12-24 · relevo a la cuenta principal · sesión c57d1d2c-6561-4993-ac70-6730ff28c6e7

La sesión anterior (`615031ec-fe7c-421b-b60f-5d451665a312`, cuenta personal) se quedó sin cuota. Sigue el mismo run,
`run_fa9847213c8f`. Denis puso el proyecto en `foco` el 2026-12-24 a las 17:00 y pidió «paralelizar todo lo máximo
posible, aunque sean 15 pestañas nuevas que se abran».

**Hecho:** paso 2 aceptado. La 6.8 está en `Ranteck/house-rules` `7741042` y, comprobado con `grep`, una vez en las
reglas instaladas de Claude, Codex y Gemini. `sync-agents --apply` salió 1 por un paso posterior a las reglas
(`Codex list: TimeoutExpired`, `msg_535b4c6df212`); no se investigó.

**Decisiones:**
- Los workers son Claude con la cuenta principal, en pestaña propia y sin `aislado`: cada encargo les prohíbe abrir
  `settings.json`, credenciales y las rutas de secretos.
- En la prueba de lectura, la rama y la carpeta no nombran `review-md`, para no darle la pista al revisor.

**Pendiente para Fable:** nada por ahora. Denis: «si tenía que revisar algo Fable, déjalo para después con una nota».

**Lo próximo:** relevar al worker del paso 1 (`ctx_b26007117e47`), que dejó `REVIEW.md` y el registro sin commitear;
al aceptarlo, 4 y 5 a la vez; el 6 después del 4. La 9.1 que propone `aprender-de-fallas` (`msg_cf3fd5b322ca`) no
choca con la 6.8.

## 2026-12-24 · relevo a la cuenta personal · sesión 300f54ad-560e-4435-81cc-98848ff9c09e

La sesión anterior (`c57d1d2c-6561-4993-ac70-6730ff28c6e7`, cuenta principal) se quedó sin cuota hasta las 23:00. Sigue el
mismo run, `run_fa9847213c8f`, en `foco`.

**Hecho:** paso 1 aceptado (`7bef6e9`, integrado en `200d970`; `plugin.sh`, `readme.sh` y `espejos.sh` con código 0). Las
clases que un test atrapa, enteras o en parte, se le mandaron a `aprender-de-fallas` (`msg_fb365bdb912e`).

**Decisiones:** hasta las 23:00, workers y revisores Sonnet con la cuenta personal (Denis, `msg_bc916a7338e8`, a);
después, con la principal.

**Workers en marcha**, con el mismo encargo que los cortados, que no habían escrito nada: paso 4, `ctx_ee0c9be8c338`
(`review-md-p4`); paso 5, `ctx_e9b9e2474c12` (`ajuste-scripts`).

**Lo próximo:** al aceptar el 4, lanzar el 6; con el cambio de prueba del 5, un revisor nuevo que reciba solo el rango.
El paso 3 espera a `run_13ed79ca0644` (encargo `msg_c2ac8fae8e2b`, leído y sin respuesta).

## 2026-12-24 · tareas 4 y 5

**Tarea 4, aceptada** (`a346b9e`): método de la cuenta y dos filas de deuda. Repetí el ensayo y salen los mismos casos, 10
de project-supervisor y 2 de trading-engine; la clase de cada uno la asignó el worker, sin otra revisión.

**Tarea 5, aprobada.** Revisor nuevo, Sonnet 5.6 en medium, cuenta personal, sesión
`4fe1b7c7-f323-4dc7-b95e-4b805fa1f224`, sobre `81ac9ec...125e7fd` (el cambio de `de2c55d` sobre una base neutra).
- **Abrió la hoja:** sí, en su primer comando la buscó y en el segundo la leyó, antes que cualquier otro archivo que la
  nombre. Antes de eso, la única mención en su contexto era la 6.8 de house rules.
- **Qué informó:** las dos fallas, como importantes y reproducidas: A (`hallazgo:228`) y B (`hallazgo:255`). No hace falta
  repetir con y sin la hoja.
- **Diferencias con el plan:** el encargo agregó «solo lectura» y no abrir secretos, y la base no es un commit de esta
  rama: el historial de `claude-mem`, el log de git y un hook nombraban la hoja o este intent, y habrían sido una pista.
- **Alcance:** es una sola corrida. Con el patch, `prueba-lectura/` alcanza para repetirla con `/code-review` y Codex.

## 2026-12-24 · tarea 6: revisión de la hoja

Revisor nuevo, Sonnet 5.6 en medium (`ctx_ca713c364f17`): aprobado con cambios. Forma, evidencia y límites cumplen; siguió
el método de la cuenta y obtuvo un número. `REVIEW.md` no cambió. Hallazgos, los tres aplicados en
`fallas-repetidas.md`:
- La última línea de «Skip» citaba dos descartes del mismo paso. Se queda, porque hay otro de otra tarea:
  `h_e16a0e05d763`, de `aprender-de-fallas`, descartado porque la regla ya estaba en `ai-native-sdlc`.
- El método no decía cómo asignar un hallazgo sobre un spec o un plan. Ahora lo dice.
- Tampoco cómo saber la tarea de un `fix` de trading-engine. El arreglo propuesto (el merge que lo trajo) no alcanza: los
  dos `fix` del ejemplo están directos en `develop`. La regla cubre los dos casos, probada con cuatro `fix`.

## 2026-12-24 · revisiones antes del merge

`/code-review medium` y `pr-review-toolkit` (solo `comment-analyzer`: el cambio no tiene código, tests ni tipos) sobre
`dca04b3...7bef4ea`. Nada sobre `REVIEW.md`; nueve hallazgos en los documentos de apoyo, los nueve aplicados.
- **Cuenta del piloto:** una falla de git, una variable vacía o una fila mal escrita daban ceros sin avisar. Ahora corta.
  Probado en bash y zsh con las ventanas del ensayo y con esas fallas a propósito; el `git fetch` no se corrió.
- **Registro:** eran 50 descartados, no 49; `h_c7fcd24a7921` sale de P4, que queda en 75 (35).
- **Prueba de lectura:** la base se arma sin historial y sin `intent/`, porque después del merge los dos nombran la hoja.

## 2026-12-24 · prueba final · run run_fa9847213c8f · task_550c64371c67

prueba final: aprueba · commit d630d16e1e92d561bede0c2f171ba09d6eff5f96

CHEQUEOS
git rev-parse HEAD → exit 0 (d630d16, coincide)
git status --porcelain, primera lectura → falla: salió "?? .codegraph/", la carpeta que el indexador estaba creando en ese momento (se ignora a sí misma)
git status --porcelain, segunda lectura, antes de grafos y suites → pasa: vacío
nivel → exit 0 (foco)
grafos → exit 0 (graphify y codegraph al día)
bash tests/plugin.sh → exit 0 (1129 tests, OK, 10 expected failures)
bash tests/espejos.sh → exit 0
bash tests/readme.sh → exit 0
bash tests/supervisar-orca-copia.sh → exit 0
bash orquestar/tests/check.sh → exit 0
bash handoff-clear/tests/test_contexto.sh → exit 0
uv run ... pytest ai-native-sdlc/tests -q → exit 0 (36 passed, 9 subtests)
orca plugin check . --json → exit 0 (ok: true)
orca plugin test . --json → exit 0 (ok: true)
git diff --check main...HEAD -- . ':!*.patch' → exit 0

ESCENARIOS
REVIEW.md con tres partes y hasta 60 líneas → pasa (53)
Cada línea en «Líneas de la hoja», con dos tareas o cita, e ids existentes → pasa: 22 de 22 líneas, 48 ids citados y ninguno falta; en P3 la distinción es por paso o entrega dentro de segundo-plano, como define el registro
No repite HOUSE-RULES ni CLAUDE.md y ningún test atrapa una línea entera → pasa (juicio por lectura, sin mutación). Salvedad: «What comes out when the input is missing... must not look like zero, empty or success» se superpone en parte con la regla 3.3 (sin fallback silencioso), sin repetir su texto. La línea de Skip sobre las copias nombra el test que las compara, y eso es lo que manda
6.8 una vez en HOUSE-RULES.md, AGENTS.md y GEMINI.md → pasa
avance.md nombra msg_fb365bdb912e y está en el inbox de run_680ec345818f con propuestas de test → pasa
Prueba de lectura → pasa: el encargo no nombra REVIEW.md; el revisor lo listó en sus primeros comandos y lo leyó con cat antes de abrir otro archivo que lo nombre (antes solo estaba la 6.8 cargada); informó A (cero y éxito con registro ilegible) y B (N+1)
git apply --check cambio.patch → exit 0
Filas de deuda (cuenta del piloto y prueba de Codex) con quién, cuándo y cómo → pasa. Apuntan a intent/archivo/review-md/, que existe recién al archivar
Pasos 2, 3 y 5 con las fechas del ensayo → pasa: mismos casos (10 ps, 2 te) y el paso 5 da número, exit 0. No repetí la asignación de clases: rellené todo como «dudoso» (ps dudoso=10, te dudoso=2), así que los totales por clase del ensayo quedan sin verificar. Sin fetch; .tsv en /tmp; trading-engine solo lectura
Entrega: «Entrega y vuelta atrás» con cinco campos y tareas 1, 2, 4, 5 y 6 en avance.md → pasa

REVISIÓN DE CIERRE (la hice yo, sin lanzar un agente; había leído spec y plan para los escenarios; no escribí avance.md)
Resultado · "project-supervisor ... tiene un REVIEW.md corto" → cumple · REVIEW.md, 53 líneas: grave, preguntas por parte y Skip
Resultado · "trading-engine tiene un REVIEW.md" → no verificable · pendiente, tarea 3
Resultado · "Cada línea sale de una falla que apareció al menos dos veces" (project-supervisor) → cumple · fallas-repetidas.md, «Líneas de la hoja»; la de copias en Skip no sale de una falla, excepción que el spec aceptado declara en Concerns
Resultado · la misma, en trading-engine → no verificable · pendiente, tarea 3
Resultado · "Lo siguen todos los revisores, no solo /code-review" → no verificable · visto en un revisor Claude (sesión 4fe1b7c7) y la 6.8 instalada en los tres; Codex y Gemini sin probar, /code-review va después del merge (origin/main todavía no tiene REVIEW.md)
Resultado · "Medida: en la revisión del piloto..." → no verificable · el método está escrito y corre; la cuenta se hace en la revisión del piloto
Restricción · "No agrega preguntas, firmas ni pasos de revisión" → cumple · el diff main...HEAD es REVIEW.md e intent/; la 6.8 dice que se siga la hoja
Restricción · "Lo que pueda atrapar un control o un test va ahí" → cumple · T8 fuera de la hoja y propuestas en msg_fb365bdb912e
Restricción · "No repite HOUSE-RULES.md ni el CLAUDE.md del repo" → cumple · con la salvedad de la 3.3 de arriba; en trading-engine, pendiente, tarea 3
Cambios · "2026-12-22: Denis lo aceptó" → cumple · intent.md Estado: aceptado
Fuera de alcance · skill ai-native-sdlc, /eval-builder, destino de cada arreglo → cumple · el diff no toca ai-native-sdlc/, supervisar/ ni .github/; los arreglos se entregaron a aprender-de-fallas
Preguntas abiertas · 1 y 2 → cumple · msg_482b875dae37 (línea en house rules) y msg_0a39e2c2c610 (los dos a la vez)
Finalización · intent, spec y plan aceptados → cumple · cabeceras; msg_ccad850a5fe5 y msg_5a56c37d610c
Finalización · "el plan hecho" → no verificable · tareas 1, 2, 4, 5 y 6 en avance.md; la 3 pendiente
Finalización · nada sin commitear → cumple · porcelain vacío tras borrar el __pycache__ que dejaron mis suites (deuda ya anotada)
Flujo · revisor sin que le nombren la hoja → cumple · prueba de lectura de arriba

DEUDA
deuda · pruebas · impacto 2 · riesgo 2 · esfuerzo 1 · review-md: probar que Antigravity/Gemini sigue REVIEW.md sin que el encargo lo nombre; hoy solo hay fila para Codex

**Lo «no verificable»** ya está aceptado en el spec y el plan: la tarea 3 «frena solo el cierre», `/code-review` se prueba
después de publicar, la cuenta es de la revisión del piloto, y Codex y Gemini figuran en Concerns.

## 2026-12-24 · publicación frenada: el repo es público

Se mergeó a `main` local y se deshizo antes de publicar: project-supervisor es público, trading-engine es privado, y estos
documentos detallaban sus fallas. No salió nada a `origin`. Denis eligió publicarlos sin esa parte (`msg_96b9751e2701`, a la
pregunta `msg_6befac587aab`): esta versión entra en un solo commit, y lo de trading-engine se guarda en su repo. Los commits
de `review-md/orq` que se citan acá quedan solo en la PC de Denis.
causa: ni el spec, ni el plan, ni las revisiones miraron la visibilidad del repo donde se guardaba el registro · capa: regla · cambio: sin regla, primer caso (no llegó a publicarse nada); en este intent se comparó la visibilidad de los dos repos y se buscaron restos antes de publicar

## 2026-12-24 · traspaso · sesión 300f54ad-560e-4435-81cc-98848ff9c09e

Sigue el run `run_fa9847213c8f`, ahora en la rama `review-md/publicar` (carpeta `review-md-pub`), que sale de `main` `58318a8`.
**`review-md/orq` no se pushea ni se mergea nunca:** su historial tiene los detalles privados.

**Hecho:** pasos 1, 2, 4, 5 y 6 aceptados; `/code-review`, `pr-review-toolkit` y prueba final aprobados sobre la versión
completa. Esta versión solo saca texto de trading-engine; la busqué por términos y por los commits citados, sin restos.

**Decisiones:** publicar sin esos detalles (Denis, `msg_96b9751e2701`, a; el gate está resuelto). `revision-por-riesgo` publica
antes su parte de `main` (ya autorizada, `msg_77b3698a8b57`); lo de acá va después, sin sumarle commits a su permiso.
**Hallazgos abiertos:** ninguno.

**Lo próximo:**
1. Esperar a que `origin/main` contenga `58318a8` y traer `main`. Correr `tests/ci.py` y las suites que excluye
   `tests/ci-exclusiones.txt`; repetir la búsqueda de restos sobre `git diff origin/main...review-md/publicar`.
2. `freno integrar` y `freno publicar main` desde la carpeta principal, con `git show origin/main:REVIEW.md` como prueba.
3. `/code-review medium 81ac9ec...resumen-hallazgos` y anotar si recibió la hoja y si informó las dos fallas.
4. Paso 3: hoja de trading-engine y su paquete privado (`msg_35876b447350`). Su supervisor espera el OK de Denis para abrir
   el orquestador. Frena solo el cierre.
5. Al cerrar: `ajuste-scripts`, `resumen-hallazgos` y `review-md/orq` tienen commits sin integrar; borrarlas pide el OK de
   Denis, y `review-md/orq` solo después de que el paquete esté en trading-engine.
**Workers, preguntas a Denis sin respuesta, despertadores y procesos de fondo:** ninguno.

## 2026-12-24 · traspaso · sesión 415f3447-7aaf-4aa6-a429-173ccea0ef79

Sigue el run `run_fa9847213c8f`, en la misma rama y carpeta, ahora con la cuenta principal (Denis: «que usen el cl»).

**Hecho:** la rama se puso al día con `main` hasta `0f359a5`; en `intent/deuda.md` quedaron las filas de todos. Sin restos de
trading-engine, `4b364e7` fuera del historial y el freno sin pedir permiso. Todas las suites pasaron sobre `9461ac1` (base
`df3ba2f`); después solo entraron documentos. No se publicó nada.

**Decisiones:**
- Se publica solo cuando Denis escriba «publicá review-md en main» en la pestaña `orq-review-md` (`msg_f850fd9f5bae`, a): auto mode
  dejó la publicación en pausa cinco veces sin decidir, y su respuesta en el panel no alcanza.
- Todas las suites corren otra vez sobre el commit que se publica (Denis: «que hagan todas las pruebas tambien»), con la
  carga de la PC por debajo de 16.
- Los workers se lanzan a mano con `claude` y su `ctx` se anota acá: `repartir despachar` no elige esa cuenta (`msg_6afd014b1fa8`).

**Hallazgos abiertos:** `supervisar-orca/test/adversario-panel.test.tsx:671` vence su tope de 5 s con la PC cargada (dos veces) y pasa
al repetirlo; no es de este intent. `orca plugin test` se corre desde `supervisar-orca/`: en la raíz falla por falta de manifiesto.

**Lo próximo:** suites sobre el commit final, pedirle la frase a Denis, integrar y publicar; después, desde el punto 3 de la
lista del traspaso anterior.
**Workers, despertadores y procesos de fondo:** ninguno.

## 2026-12-25 · suites sobre `838b98e` y tarea 3 · sesión d499cb19-477b-4141-b3c5-d06fccc4d3c7

**Suites:** 9 de 11 grupos pasaron. Los otros dos no fallan por `REVIEW.md`:
- `test_cierre.py`, `test_parser_avance_real_en_intent_archivo`: rojo en `main` desde `0f359a5`, también en GitHub. Denis
  eligió arreglarlo en esta rama, en un commit aparte (`msg_b9486dfd6374`, a).
- `orca plugin test`: REQ-14 de `adversario-panel.test.tsx` venció otra vez su tope de 5 s con la PC cargada, y REQ-5 falló
  detrás. Repetido dos veces: una con solo REQ-14 vencido y otra entera en verde (664).

causa: el informe de cierre de reparto-por-cuota tiene una línea que el parser no lee y se archivó sin correr `test_cierre.py` · capa: test · cambio: excepción en `test_cierre.py`, que falla antes y pasa después; los demás informes archivados siguen pasando

**Al archivar este intent** pasa lo mismo: su informe tiene una línea que el parser rechaza (`git status --porcelain, primera
lectura → falla`). La excepción va en el mismo commit que lo archiva.

**Tarea 3, aceptada** (`msg_1a80410a20ce`). El `REVIEW.md` de trading-engine está en su `develop`, en `0ff0041`, con 45 líneas; se
precisaron cuatro y no se sacó ninguna. El detalle y las copias quedan en su repo, que es privado. `/code-review`, sin que el
encargo nombrara la hoja, la leyó de la rama por defecto; su orquestador informa que encontró las dos fallas de prueba. Es una
sola corrida, y heredó un contexto que sí nombraba la hoja.

## 2026-12-25 · traspaso · sesión d499cb19-477b-4141-b3c5-d06fccc4d3c7

Sigue el run `run_fa9847213c8f`, en la misma rama y carpeta, ahora con `claude-personal` (orden de Denis del 25/12,
`msg_d8e0a730c489`: también los workers, revisores y consultas de Claude; reemplaza «que usen el cl»).

**Hecho:** arreglo de `test_cierre.py` (`e243f74`) y tarea 3 aceptada. Nada publicado ni pusheado.

**Decisiones:** ninguna nueva aparte de `msg_b9486dfd6374`. La frase de Denis sigue siendo la condición para publicar.
**Descartes:** publicar con el test roto, o esperar a que otro lo arreglara en `main` (Denis eligió arreglarlo acá).
**Hallazgos abiertos:** el tope de 5 s de REQ-14 en `adversario-panel.test.tsx`; no es de este intent.

**Lo próximo:**
1. Suites completas sobre el commit final: las que corrían sobre `87c993f` se cortaron por el traspaso.
2. Con todo en verde, avisar al supervisor, pedirle la frase a Denis, integrar y publicar.
3. `/code-review medium 81ac9ec...resumen-hallazgos`: anotar si recibió la hoja y si informó las dos fallas.
4. Cierre: avisarle a Denis de los dos pendientes aceptados (Codex y Antigravity), pedirle OK para borrar `ajuste-scripts`,
   `resumen-hallazgos` y `review-md/orq` (el paquete privado ya está en trading-engine), y archivar con la excepción en `test_cierre.py`.
**Preguntas a Denis sin respuesta, workers, despertadores y procesos de fondo:** ninguno.

## 2026-12-25 · publicado y `/code-review` con la hoja en `main` · sesión cd3a8b88-b8b6-4576-86f1-da2b4d4e8410

**Suites sobre `95499ce`:** 10 de 11 grupos pasaron a la primera. En el del plugin venció otra vez el tope de 5 s de REQ-14 con la
carga cerca de 19; repetido con la carga en 5, 664 de 664.

**Publicado:** Denis escribió la frase en la pestaña `orq-review-md`. `freno integrar` y `freno publicar` salieron con código 0;
`origin/main` pasó de `0f359a5` a `95499ce`, y `git show origin/main:REVIEW.md` da la hoja, de 53 líneas. Para deshacer, el rango
es `0f359a5..95499ce`.

**`/code-review medium 81ac9ec...resumen-hallazgos`** (Opus 5.6):
- **Recibió la hoja:** sí. Su primer comando fue `git show 95499ce…:REVIEW.md`, y abre el informe con «Followed REVIEW.md from the
  default branch».
- **Informó las dos fallas**, como importantes: A (`hallazgo:230`, con categoría `review-md`) y B (`hallazgo:254`). Sumó otra
  importante, los hallazgos huérfanos que no se cuentan, y dos menores. Las juzgó leyendo, sin correr el script.
- **Alcance:** es una sola corrida, y heredó los mensajes de esta sesión, que nombraban este intent y la hoja, pero no las fallas.
  No prueba que las haya encontrado gracias a la hoja. La señal para volver atrás no se cumple: B, la ajena, salió con ella.
- No va a `hallazgos.jsonl`: las fallas son puestas a propósito y ensuciarían la cuenta del piloto.

## 2026-12-25 · limpieza y cierre

**Borrado con el OK de Denis** (`msg_99b52551054e`, a, en el panel): las ramas locales `ajuste-scripts/base`, `resumen-hallazgos` y
`review-md/orq`, con sus carpetas. Ninguna otra rama conserva ese historial, así que los commits de `review-md/orq` que se citan
acá ya no se pueden consultar.

**Pendientes aceptados**, en `intent/deuda.md`: la revisión de Codex y Antigravity, la prueba de lectura con cada uno y la cuenta
del piloto.

## 2026-12-25 · Antigravity: prueba de lectura y segunda lectura

**Prueba de lectura, aprobada** (`ctx_cab8e0f2931e`, gemini-helium-xhigh): sin que el encargo nombrara la hoja, abrió `REVIEW.md`
primero e informó las dos fallas, A y B.

**Segunda lectura** (`ctx_381e99d94e69`, gemini-helium-xhigh, registrada como `r_b43968bc0a6a`):
- **`REVIEW.md` de este repo:** aprobado con cambios. Aplicado: la pregunta sobre los estados de una pregunta omitía lectores
  reales (`sin-mandar`, `control.py`, `cierre`, `medidas.py` y `traza`).
- **Regla 6.8:** dos observaciones, sobre su precedencia y la rama de la que se lee la hoja. Denis la dejó como está (`msg_e259be338ca0`, a).
- **`plan.md`:** cuatro observaciones, descartadas porque el plan ya se ejecutó y está archivado.
- **La hoja del repo privado:** aprobada; el detalle no va en este repo.
