# Avance de menos-tokens

## 2026-12-18 · traspaso · sesión 921f57b4-32c7-42c6-a917-01d0853908c1
Traspaso por plan aceptado, con el contexto en 32 %. Es el primer traspaso real con las reglas nuevas (plan,
«Prueba»): anotar debajo si la sesión nueva nombró el paso, los workers y las preguntas sin repetir nada.

**Decisiones que no están en el spec ni en el plan**
- Sin revisión cruzada (8.4) ni consulta a Fable: no hay decisiones estructurales ni caras de revertir.
- `estado` decide `medium` por los pasos creados en el run, no leyendo `plan.md`: el intent raíz tiene un plan
  aceptado de antes y daría `medium` mientras se planea otra cosa.
- El hook de inicio se eligió sobre el de git porque los hooks de git no se versionan. Los worktrees de
  workers que no son de Claude dependen de que el orquestador corra `grafos`.

**Descartado, con motivo (pasarlo a los próximos revisores)**
- El plugin `code-review`: `/code-review <nivel>` viene con Claude Code.
- `disabledMcpServers`: obliga a editar `.claude.json`; `deniedMcpServers` se probó y anda.
- `graphify update` sí toma documentos nuevos, cambiados y borrados, sin LLM (probado).
- `id-brain` y `taskflowhub` en todo Flock: los usos por carpeta son todos de `flock-validate`.
- Riesgo aceptado: la sesión nueva puede caer justo después de tomar el run; `estado` la lista como caída.

**Estado**
- Revisiones de Codex registradas: `r_21f4fef56978` (spec) y `r_71e3318eb861` (plan y lista).
- Antigravity sin cuota: Claude y GPT hasta el 2026-12-19 20:30Z, Gemini hasta el 2026-12-20 13:19Z. Codex
  tenía usado el 22 % de la semana.
- Ninguna configuración real cambió.

**Lo próximo:** lanzar las cinco tareas en paralelo, cada una con su worker.

**Cómo salió** (sesión 91beb0f5-03a7-40dd-ba40-c0969ef2340e): bien. La nueva tomó el run, nombró los cinco pasos
sin despachar, vio que no había workers, gates ni preguntas abiertas y mandó el alta, sin consultar la sesión
vieja ni repetir trabajo.

## 2026-12-18 · ejecución · para mostrarle a Denis con la salida de `ver`
- `caveman@caveman` está prendido en el `.claude/settings.json` versionado de flock-agents-os y no figura en
  `lista.md`: queda prendido (REQ-8).
- `website-personal`, `strong-mode` y `strong-mode-tsconfig` versionan `.claude/settings.local.json`: el
  cambio va a aparecer en su `git status` (solo nombres de plugins y conectores).
- `whispy/.claude` es un enlace a `.agents`, así que el archivo queda en `.agents/settings.local.json`, sin ignorar.
- Son 26 los MCP sincronizados, no 23 (`lista.md` corregida después de la aprobación).
- Adversario de los pasos 1 y 3: `r_ceff7eabec74`. Tres hallazgos van en un arreglo del paso 3, dos son riesgo
  aceptado y dos se descartaron.

## 2026-12-18 · traspaso · sesión 91beb0f5-03a7-40dd-ba40-c0969ef2340e
Traspaso por contexto (30 %) a mitad de la ejecución, la segunda prueba real de las reglas nuevas: anotar debajo
si la sesión nueva nombró el paso, los workers y las preguntas sin repetir nada.

**Estado**
- Los cinco pasos están aceptados e integrados, y también los arreglos del paso 3. Ninguna entrega quedó a
  medio revisar.
- Worker activo: `ctx_8225003e5ba3` (`mt-arr5`), arreglo del paso 5 por tres hallazgos de `r_d802f869c8a4`:
  `h_9952ebdfa7dd`, `h_0e46ff8419f3` y `h_6eeb2e51100e`. Sin gates ni preguntas abiertas.
- `test_catalogo.py` falla a propósito hasta fijar el release: el paso 1 cambió `supervisar-orca/`.
- Ninguna configuración real cambió.

**Decisiones**
- `medir.py` excluye los mensajes `<synthetic>`: así da las 1.969 llamadas de la base.
- El concilio va solo con Codex mientras Antigravity siga sin cuota; hay que decirlo al presentar el resultado.

**Descartado o aceptado como riesgo (pasarlo a los próximos revisores)**
- Pasos 1 y 3: `estado` corta todo el informe ante un JSON roto de Orca (anterior y deliberado); con todos los
  pasos cancelados va `high` (se está replaneando). Riesgo: `.codegraph` enlazado a mano a la principal, y ruta
  de worktree terminada en salto de línea.
- Paso 5, descartado: archivos compartidos por enlace entre perfiles (no hay) y plugins prendidos por un proyecto
  fuera de la lista (REQ-8). Riesgo: un MCP global que cambia justo antes de `claude mcp remove` se pierde;
  un `deshacer` cortado y retomado pisa un cambio posterior de `codex`; `deniedMcpServers: null`; proyecto
  ausente; orden de claves.
- Al pedir el OK de `aplicar`, decirle a Denis que no cambie a mano `railway`, `id-brain`, `taskflowhub` ni
  `hex` mientras corre.

**Lo próximo**
1. Revisar e integrar `mt-arr5` (correr `test_configurar.py` y los cuatro tests del adversario que cubre).
2. Concilio en solo lectura, `/code-review medium main...feat/menos-tokens` y
   `/pr-review-toolkit:review-pr tests errors comments types` sobre la implementación (`c42f193..feat/menos-tokens`).
3. Con los arreglos adentro, fijar `supervisar/orca-catalog.json` (CLAUDE.md, «Entrega»), correr todas las suites
   y lanzar la prueba final.
4. `mt-adv13` y `mt-adv5` tienen solo los tests del adversario y no se integran: sus ramas no pasan el chequeo de
   integración, así que borrarlas va en la limpieza, con `pregunta:` si hace falta.

**Cómo salió** (sesión 0d248f10-249a-4376-b1ec-9a59f27243a5): bien. La nueva tomó el run, nombró los cinco pasos aceptados, el worker
activo (`mt-arr5`) y que no hay gates ni preguntas abiertas, y mandó el alta, sin consultar la sesión vieja, relanzar
workers ni repetir trabajo.

## 2026-12-18 · traspaso · sesión 0d248f10-249a-4376-b1ec-9a59f27243a5
Traspaso por contexto (30 %). Anotar debajo cómo salió.

**Estado**
- `mt-arr5` integrado. Hechas `/code-review medium` (`r_38f44893248a`) y `review-pr` (`r_104de85674d1`); sus arreglos están
  commiteados (`45699a2`, `5af7e09`, `4cf56fb`), revisados y con sus tests en verde. Ninguna entrega a medio revisar ni
  workers activos.
- El concilio no corrió: Codex llegó a su límite (vuelve el 2026-12-18 a las 20:50) y Antigravity sigue en 0 %.
  La tarea `task_8ec2577c74b4` ya tiene el encargo completo y espera en `gate_38e629e5a8d9`.
- Ninguna configuración real cambió.

**Preguntas abiertas**
- `msg_2c770b7eaec0`: concilio, a) esperar a Codex (recomendada) o b) un Claude nuevo ahora. Frena el concilio.
- `msg_8517c72f8274`: pasar de 40 % a 30 % el traspaso del orquestador en `supervisar/intent/intent.md` (:43 y Cambios) y
  su `spec.md` (:47, :49, :92). No frena nada. Con el sí, `hallazgo cambio --id h_2f8ea27e925b --desenlace aplicado`.

**Decisiones**
- Los arreglos los hizo `project-supervisor:ejecutor`, porque Codex y Antigravity estaban sin cuota.
- `aplicar` y `deshacer` se niegan dentro de Claude Code: el `claude` real (2.1.352) rechaza `mcp add-json -` ahí, y es un
  control deliberado que no se esquiva. Los corre Denis en una terminal común (tampoco sirve `!`); `ver` lo corre el
  orquestador. Esto cambia el paso de después del merge del plan.

**Descartado o aceptado como riesgo (pasarlo a los próximos revisores)**
- Descartado: en una mudanza el registro se commitearía en `main` (`h_c7fcd24a7921`); E107 dio 3/3 con el texto anterior.
- Riesgo: git roto se informa como `sin_indice`; sin test de `codex` en ámbito local ni fuera del home; «Quedó a medias»
  puede salir aunque la primera operación no haya cambiado nada (repetir es inofensivo).

**Lo próximo**
1. Con la respuesta, resolver el gate y lanzar el concilio con `worker-start --task task_8ec2577c74b4` (Codex,
   `gpt-6.2-sol`, medium). Revisa hasta HEAD, arreglos incluidos.
2. Con sus arreglos adentro, fijar `supervisar/orca-catalog.json` (CLAUDE.md, «Entrega»; `h_4a9629ef5e53`) y correr todas las
   suites. `test_catalogo.py` falla hasta entonces.
3. Prueba final. Sumarle `aplicar` y `deshacer` completos con el `claude` real en un home descartable, fuera de Claude Code:
   nadie los corrió enteros después de este arreglo. Un worker de Codex podría hacerlo (sin comprobar).
4. `mt-adv13` y `mt-adv5`: como dice el traspaso anterior.

**Cómo salió** (sesión 0428347e-6bc4-45a3-a841-7a643aa299ea): bien. La nueva tomó el run, mandó el alta, nombró las dos
preguntas abiertas y el gate del concilio, y confirmó que no hay workers trabajando, sin consultar la sesión vieja,
relanzar workers ni repetir trabajo. Al terminar de retomar estaba en 16 % de contexto.

**Después del reinicio de la PC (2026-12-19)**
- `msg_2c770b7eaec0` → a): concilio lanzado con Codex, `ctx_f6a802974b86` (tarea `task_8ec2577c74b4`). Antigravity sigue
  en 0 % (Claude y GPT vuelven hoy a las 17:30; Gemini, el 20/12), así que el concilio es de un solo modelo.
- `msg_8517c72f8274` → a): `supervisar/intent/intent.md` y `spec.md` dicen 30 % (`h_2f8ea27e925b` aplicado).

**Concilio (2026-12-19, `r_e4e6c7de5c97`, solo Codex): aprobado con cambios**
- Se aplican `h_f14fd7ed559d` y `h_3d7182f9b73a` con una sola regla: cada worker corre `grafos` en su carpeta antes de la
  primera consulta (2,7 s; el candado espera al hook). Y `h_aa7eaf791d28`: el traspaso al 30 % nombra al orquestador.
- Riesgo aceptado `h_4512553d2f82`: un MCP `stdio` sin `args` corta `aplicar` y deja su alta local al deshacer. Las entradas
  reales de `railway` y `hex` llevan `args` en los dos perfiles; el global no se pierde.
- Riesgo aceptado `h_f2ffbf0898c2`: un `graphify-out` enlazado a mano a otro checkout actualiza el destino.

**Antes de la prueba final (2026-12-19)**
- Arreglos del concilio integrados y revisados (`8e0926f`); catálogo fijado (`c302dfc`).
- Las ocho suites pasan. `tests/plugin.sh` falló la primera vez (`e_088bca4c8410`).
  causa: al acortar `SKILL.md`, la ruta suelta quedó en un renglón sin `${CLAUDE_PLUGIN_ROOT}`, y los arreglos solo corrían
  `test_skill.py` y `readme.sh` · cambio: todo encargo que toque una skill corre también `tests/plugin.sh`.
- `plan.md`, «Después del merge»: `aplicar` lo corre Denis fuera de Claude Code.
