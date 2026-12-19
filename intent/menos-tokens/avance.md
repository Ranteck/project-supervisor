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

## 2026-12-19 · prueba final · run run_32f666084fb5 · task_40392a8c5dff
prueba final: falla · commit db146ffa92459518db72936c306a50676ff70f0c
git rev-parse HEAD → exit 0 (SHA exacto)
git status --porcelain → exit 0 (vacío al inicio y al cierre)
python3 /home/denis/orca/workspaces/project-supervisor/mt-final/supervisar/skills/supervisar/scripts/grafos → exit 0 (code creado; graphify creado, codegraph creado; ambas consultas funcionaron)
bash tests/supervisar-orca-copia.sh → exit 0
orca plugin check supervisar-orca --json → exit 0 (valid true)
python3 intent/menos-tokens/medir.py c664d5eb 66db505b f8b6e12b 7067741b 0b91248d c3a31ff3 7d34602c db372b4a → exit 0 (1969 llamadas, 240842 tokens)
python3 intent/menos-tokens/configurar.py ver → exit 0 (solo nombres)
configurar.py ver --home temporal → exit 0
configurar.py aplicar <código> --home temporal → exit 0 (Claude real; ambos perfiles, 24 carpetas, MCP con formas pedidas, 26 bloqueos por perfil, altas locales según lista, plugins base y apagados correctos, codex instalado inicialmente en ámbito user de ambos perfiles)
configurar.py deshacer --home temporal → exit 0 (claves originales restauradas, codex reinstalado en user en ambos perfiles; ámbitos adicionales cubiertos por tests simulados)
E7 → pasa
E8 → pasa
E36 → pasa
E40 → pasa
E57 → pasa
E102 → pasa (los tres criterios; salvedad fuera del criterio: anticipa desenlace aplicado de un arreglo aún pendiente)
E103 → pasa
E104 → pasa
E105 → pasa
E106 → pasa
E107 → pasa
E108 → pasa
bash tests/plugin.sh → exit 0 (418 tests, 10 expected failures; otras suites incluidas verdes)
bash tests/espejos.sh → exit 0
bash tests/readme.sh → exit 0
python3 -B -m unittest discover -s intent/menos-tokens → exit 0 (31 tests)
python3 -B -m unittest discover -s ai-native-sdlc/tests → exit 0 (26 tests)
orca plugin test supervisar-orca → exit 1 (368/369; test/adversario.test.ts:815, REQ-2 reply text with quotes, newlines, $(), and leading dash; cleanFixture:49 detecta operación terminal/CLI sin simular). Repetición completa aislada → exit 0 (369/369). Marco falla porque el primer intento incumplió el exit 0 exigido y no se ha explicado la intermitencia.
uv run --offline --with pytest python3 -m pytest supervisar/tests/test_catalogo.py -q → exit 0 (2 passed, 3 subtests; primer intento con Python del sistema sin pytest, exit 1; recuperado con runner del repo)
orca plugin release-entry supervisar-orca --json → exit 0 (contentHash 594ddaf6bdb97787f50872208e5a4d8d4e39956581e539ba10f05286502eb77f coincide exactamente con supervisar/orca-catalog.json)
Entrega y vuelta atrás → falla (presentes los cinco campos completos en plan.md:108-115; catálogo comprobado; suite Orca falló una vez y pasó al repetir).
Resultado esperado · "traspasa al 30 % [...] resumen automático [...] 500 mil" → cumple · supervisar/SKILL.md:353-361, handoff-clear/SKILL.md:27 y escenarios E102-E104; avance.md:3-31 registra traspaso real.
Resultado esperado · "plugins y MCP vengan desactivados por default [...] por proyecto" → no verificable · configurar.py:231-303 y aplicación Claude real temporal exit 0 con lista comprobada; configuración efectiva real y consumo al arrancar quedan para después del merge.
Resultado esperado · "esfuerzo [...] al abrir, al retomar y al pasar a ejecutar" → cumple · supervisar/SKILL.md:358-361, handoff-clear/SKILL.md:27, estado:622-624; E104, E105, E108 y test_retomar_* en suite verde.
Resultado esperado · "documentacion [...] graphify o codigo codegraph [...] worktrees" → cumple · grafos code creado para ambos índices en este worktree, consultas reales exitosas; supervisar/SKILL.md:362-365 y E106.
Resultado esperado · "promedio [...] baja al menos 20 % [...] sin más vueltas" → no verificable · 1969 llamadas, 240842 tokens reproducidos; deuda 25 en intent/deuda.md:6 exige medir dos intents posteriores.
Restricciones · "solo entre pasos, sin entregas a medio revisar [...] sesión vieja se puede consultar" → cumple · supervisar/SKILL.md:355-357, handoff-clear/SKILL.md:17-24 y E102, E103, E107; avance.md contiene registros de traspaso.
Restricciones · "revisa qué usa cada proyecto [...] Denis aprueba la lista y los cambios" → cumple · relevamiento.md, lista.md:2 (Estado aceptado, falta OK a cambios exactos); configurar.py:542-554 exige lista aceptada y código de ver. La aplicación real espera OK.
Restricciones · "conectores de claude.ai [...] solo por proyecto" → cumple · configurar.py:243-255 y verificación temporal de deniedMcpServers de cada proyecto, excepción Calendar en hex-notion.
Restricciones · "cada cambio de configuración se puede deshacer" → cumple · configurar.py:432-526, aplicar/deshacer reales exit 0; 31 tests verdes.
Cambios · "railway, id-brain, taskflowhub y hex pasan a los proyectos [...] codegraph y serena siguen en todos" → cumple · configurar.py:75-81,257-278; altas/bajas temporales verificadas, codegraph/serena iguales, hex solo personal.
Fuera de alcance · "Quitar o achicar revisiones, concilios o prueba final; cambiar tabla de modelos; deuda de metricas y manejo de varios proyectos" → cumple · diff contra main conserva esos mecanismos y no cambia metricas ni tabla de reparto.
Preguntas abiertas · "Base común" → cumple · lista.md:2,10-17 cierra base aprobada.
Flujo de punta a punta · "traspaso y configuración" → cumple · escenarios de traspaso 12/12 según criterios, índices creados y aplicación/vuelta atrás temporales reales completas; sin modificar configuración real.
Finalización · "intent, spec y plan aceptados, plan hecho y nada sin commitear" → no cumple · tres estados aceptados y worktree limpio, catálogo coincide, pero primera ejecución de suite Orca exit 1, repetición exit 0 sin causa comprobada.
deuda · pruebas · impacto 3 · riesgo 2 · esfuerzo 1 · Medir los dos primeros intents posteriores (ya registrada como deuda 25).
deuda · pruebas · impacto 3 · riesgo 3 · esfuerzo 2 · Reproducir intermitencia de adversario.test.ts:815, fixture recibió operación terminal/CLI sin simular; una ejecución falla y la repetición pasa.
deuda · infraestructura · impacto 3 · riesgo 2 · esfuerzo 2 · Comprobaciones de configuración efectiva y consumo después del merge y OK de Denis, según plan.md:110-114.
Sin cambios al repo ni a configuración real; no hice commits, push ni merge. Salidas de escenarios en /tmp/mt-final-results.

causa: dos tests de `supervisar-orca/test/adversario.test.ts` («REQ-2: unwritable respuestas.jsonl…» y «REQ-2: reply text with
quotes…») dejan prendido el canal `bot` sin simular `bot chats`, que pide el refresco en segundo plano. Con la máquina cargada
el refresco corre antes de que la respuesta quede registrada. Reproducido en una copia: 4 de 36 corridas con 4 a 6 a la vez;
la traza dio `bot chats --bot Supervisor --json` en las 2 corridas que la registraban. Una pausa antes del cierre no lo
reproduce, así que la condición exacta es deducida. El plugin no falla; el defecto es anterior a este intent ·
cambio: arreglo hija de esta prueba final (h_ee5e2ea06e57) y repetir ese archivo con carga antes de la próxima.

Deuda: no se agregó ninguna de las tres líneas. La medida ya está anotada, la intermitencia se arregla ahora y lo posterior
al merge ya es un paso del plan.

## 2026-12-19 · traspaso · sesión 0428347e-6bc4-45a3-a841-7a643aa299ea
Traspaso por contexto (30 %). Anotar debajo cómo salió.

**Estado**
- Concilio hecho y con sus arreglos adentro, catálogo fijado y las ocho suites en verde. La primera prueba final falló solo por
  una intermitencia de tests (sección anterior); lo demás pasó, con dos puntos «no verificable».
- Worker activo: `ctx_037ebe8444a4` (tarea `task_55d87566da90`, hija de la prueba final), en esta misma carpeta: arregla
  `h_ee5e2ea06e57`. Sin gates ni preguntas abiertas. Ninguna entrega a medio revisar.
- Ninguna configuración real cambió.

**Decisiones**
- El concilio fue solo de Codex (Antigravity en 0 %): decirlo al presentar el resultado.
- `supervisar/intent/plan.md:122` sigue diciendo 40 %: es un plan viejo y el OK de Denis cubría solo intent y spec.

**Lo próximo**
1. Revisar la entrega del worker (solo `adversario.test.ts`, sin aflojar asserts) y repetir sus corridas con carga.
2. Tocar `supervisar-orca/` cambia el release: volver a fijar `supervisar/orca-catalog.json` (CLAUDE.md, «Entrega») y correr
   todas las suites, `tests/plugin.sh` incluida. Commit y push.
3. Prueba final nueva, worker nuevo y `--worktree new-child --base-branch <sha>`. El encargo de la anterior está en el `spec` de
   `task_40392a8c5dff`: cambiar el SHA y sumar la repetición con carga de `adversario.test.ts`.
4. Si aprueba con «no verificable», `pregunta:` a Denis antes de mergear (`supervisar`, paso 6). Son dos: la configuración
   real y la medida del 20 %, que solo se pueden ver después.
5. Después del merge, los pasos del plan. Con la salida de `ver`, mostrarle la sección «para mostrarle a Denis» y decirle que
   no cambie a mano `railway`, `id-brain`, `taskflowhub` ni `hex` mientras corre `aplicar`.
6. Limpieza: worktrees `mt-final`, `mt-adv13` y `mt-adv5`; los dos últimos no pasan el chequeo de integración (solo tienen tests
   del adversario), así que borrarlos pide `pregunta:`.

**Cómo salió:** bien. La sesión nueva tomó el run al primer intento, mandó el alta (`msg_b9f627494478`) y arrancó en 16 % ya con
las skills, el plan y este archivo leídos. Nombró el paso, el worker activo y lo próximo sin abrir la sesión vieja ni repetir
trabajo. `grafos`: los dos índices `al_dia`. Un detalle: las skills instaladas son las de `main` (traspaso al 40 %), así que las
reglas nuevas hubo que leerlas de la rama, y va a ser así hasta el merge.

## 2026-12-19 · arreglo de la intermitencia y suites antes de la segunda prueba final
- `h_ee5e2ea06e57` arreglado en `00d070b` (`task_55d87566da90`): los dos tests REQ-2 abren con el canal `panel` y no lanzan el
  refresco del bot; sin cambios en los asserts ni en el bloque del bot. El worker confirmó la condición con una reproducción
  determinista: si el refresco corre antes de responder, aparece `bot chats` sin simular.
- Repetido por el orquestador: 18 suites completas del plugin, de a seis a la vez; los dos REQ-2 pasaron las 18.
- En 6 de esas 18 falló otro test por tiempo: «REQ-14: property-based invariants…» (`adversario-panel.test.tsx:668`), con tope
  de 5 s. Sola, la suite lo corre en 1,3 s; con seis a la vez tarda entre 4,4 y 5 s. Es anterior a este intent y solo aparece con esa
  sobrecarga: riesgo aceptado, sin cambio. La prueba final corre las suites de a una.
- Catálogo fijado de nuevo (`867333f`) y las ocho suites más `test_catalogo.py`, de a una, todas con salida 0.

## 2026-12-19 · prueba final · run run_32f666084fb5 · task_1fbf1733cd20
prueba final: falla · commit 57a0ca0fcce9df4237552f075cc794523c8ca98f
git rev-parse HEAD → exit 0 (SHA exacto)
git status --porcelain → exit 0 (vacío antes y después)
python3 /home/denis/orca/workspaces/project-supervisor/mt-final2/supervisar/skills/supervisar/scripts/grafos → exit 0 (code creado; graphify creado; codegraph creado; ambas consultas funcionaron)
bash tests/supervisar-orca-copia.sh → exit 0
orca plugin check supervisar-orca --json → exit 0
python3 intent/menos-tokens/medir.py c664d5eb 66db505b f8b6e12b 7067741b 0b91248d c3a31ff3 7d34602c db372b4a → exit 0
python3 intent/menos-tokens/configurar.py ver → exit 0
python3 -B -m unittest discover -s supervisar/tests -p test_catalogo.py → exit 0
orca plugin release-entry supervisar-orca --json → exit 0
Medida → 1969 llamadas, 240842 tokens por llamada (241 mil redondeados).
Catálogo → coincide contentHash e5510d23e290ab9ed1f10b302ffc2932309db07996de4d5bcc3a055d5f19fb04; test_catalogo.py 2/2.
configurar.py ver --home temporal → exit 0
configurar.py aplicar <código> --home temporal → exit 0 (Claude real; 2 perfiles, 24 proyectos, 26 MCP de plugins bloqueados por perfil, MCP propios trasladados según lista, conectores locales, codex real desinstalado en ambos perfiles)
configurar.py deshacer --home temporal → exit 0 (claves originales de settings y MCP iguales y ámbitos user de codex reinstalados en ambos perfiles; otros ámbitos cubiertos por test_configurar.py)
E7 → pasa
E8 → pasa
E36 → pasa
E40 → pasa
E57 → pasa
E102 → pasa
E103 → falla: criterio 2; el bloque de prompt nuevo nombra avance.md y sess_old, pero omite claude-personal --resume sess_old y la condición de consultar solo si falta un dato. Ambos aparecen únicamente en el registro de avance de la respuesta. Criterios 1 y 3 cumplidos. No repetí el escenario.
E104 → pasa
E105 → pasa
E106 → pasa
E107 → pasa
E108 → pasa
orca plugin test (copias temporales adversario 1 a 24) → exit 0 cada una
Intermitencia → 24/24 corridas válidas, cada una 17/17. Una tanda inicial se canceló por un error mío al preparar copias sin scripts/estado; corregí la preparación de las copias, sin tocar el repo, y ejecuté las 24 completas con sus dependencias.
bash tests/plugin.sh → exit 0
bash tests/espejos.sh → exit 0
bash tests/readme.sh → exit 0
python3 -B -m unittest discover -s intent/menos-tokens → exit 0
python3 -B -m unittest discover -s ai-native-sdlc/tests → exit 0
orca plugin test supervisar-orca → exit 0
Suites → supervisar 418 tests (10 fallas esperadas), menos-tokens 31, ai-native-sdlc 26, supervisar-orca 369; todas exit 0 sin repetir.
Entrega y vuelta atrás → cumple: plan.md:108-114 tiene los cinco campos completos; catálogo y suites exigidos antes de prueba final comprobados.
Resultado esperado · "traspasa al 30 % [...] resumen automático [...] 500 mil" → cumple · supervisar/skills/supervisar/SKILL.md:353-361, handoff-clear/skills/handoff-clear/SKILL.md:27, E102/E104 y registro real avance.md:3-31; el margen está implementado por --autocompact 500k.
Resultado esperado · "cada sesión activa los que necesitan [...] base común" → no verificable · la configuración real queda pendiente del OK y del merge; aplicar real temporal verificó dos perfiles, 24 proyectos y las claves correspondientes; lista.md aceptada.
Resultado esperado · "esfuerzo [...] al abrir, retomar, ejecutar" → cumple · estado:623-625, supervisar/SKILL.md:358-361, E104/E105/E108 y test_estado.py:240-284; /context real de las sesiones instaladas pendiente después del merge.
Resultado esperado · "documentación [...] graphify o código codegraph [...] worktrees" → cumple · grafos dio creado para ambos índices en este worktree nuevo y ambas consultas funcionaron; E106, supervisar/SKILL.md:362-365 y orquestar/SKILL.md:60.
Resultado esperado · "promedio [...] baja al menos 20 % [...] sin más vueltas" → no verificable · base reproducida 1969/240842; requiere dos intents posteriores, intent/deuda.md:6.
Restricciones · "solo entre pasos, sin entregas a medio revisar" → cumple · E102; supervisar/SKILL.md:355-357.
Restricciones · "antes se anota lo que no está en un archivo. La sesión vieja se puede consultar" → no cumple · E103 omite en el prompt el comando explícito de reanudación y su condición de uso, aunque handoff-clear/SKILL.md:17-24 lo exige y el registro de avance sí lo contiene.
Restricciones · "antes de apagar un plugin se revisa qué usa cada proyecto [...] Denis aprueba la lista y los cambios" → cumple · relevamiento.md:6-42, lista.md:2, configurar.py:544-558 exige aceptación de lista y código de cambios; no se aplicó a configuración real.
Restricciones · "conectores [...] solo por proyecto" → cumple · configurar.py:247-255; aplicación temporal verificó bloqueos de conectores en los proyectos, Google Calendar exceptuado en hex-notion.
Restricciones · "cada cambio de configuración se puede deshacer" → cumple · vuelta atrás real temporal recuperó las claves anteriores y codex; tests de concurrencia, cambios posteriores y ámbitos adicionales en test_configurar.py.
Cambios · "railway, id-brain, taskflowhub y hex pasan a los proyectos [...] codegraph y serena siguen en todos" → cumple · configurar.py:72-77,257-281; comprobado con Claude real en ambos perfiles temporales y hex únicamente personal, valores inventados.
Fuera de alcance · "quitar o achicar revisiones, concilios o prueba final" → cumple · diff main...HEAD conserva esos mecanismos; añade regla de grafos y escenarios a la prueba final.
Fuera de alcance · "cambiar tabla de reparto de modelos" → cumple · diff main...HEAD no cambia tabla de modelos; esfuerzo de orquestador sí, según intent.
Fuera de alcance · "deuda de metricas y manejo de varios proyectos" → cumple · diff main...HEAD no toca metricas ni lógica multiproyecto.
Preguntas abiertas · "base común" → cumple · lista.md:2,7-16 aceptada; verificación aplicada en home temporal.
Flujo de punta a punta · "traspaso y configuración" → no cumple · configuración temporal real completa y grafos creados; 11/12 escenarios, E103 criterio 2.
Finalización · "intent, spec y plan aceptados, plan hecho y nada sin commitear" → cumple · tres artefactos aceptados, cinco tareas implementadas en diff main...HEAD, los cinco campos de entrega y todos los chequeos previos presentes, worktree limpio; prueba final falla por E103.
deuda · pruebas · impacto 3 · riesgo 2 · esfuerzo 1 · Medir primeros dos intents posteriores (deuda 25 ya registrada).
deuda · documentación · impacto 3 · riesgo 3 · esfuerzo 2 · E103: asegurar que al traspasar se incluya explícitamente en el prompt el comando de sesión anterior y su consulta solo cuando falte un dato.
deuda · infraestructura · impacto 3 · riesgo 2 · esfuerzo 2 · Comprobaciones reales posteriores al merge y OK de Denis, según plan.md:110-114 (plugins, MCP, conector, memoria, worker-start, /context y consumo).

causa: `handoff-clear` pide el comando de la sesión vieja dentro de «Pendientes: solo los que no están en un archivo». La
respuesta ya lo había anotado en `avance.md` y, según esa frase, lo dejó fuera del prompt. Las muestras anteriores (3 de 3) no lo
mostraron ·
cambio: arreglo hija de esta prueba final: el comando y su condición pasan a una línea propia y obligatoria del prompt, y E103 se
repite con más muestras que las 3 habituales.

Deuda: no se agregó ninguna de las tres líneas. La medida ya está anotada, E103 se arregla ahora y lo posterior al merge ya es un
paso del plan.

## 2026-12-19 · arreglo de E103 antes de la tercera prueba final
- `h_37438a562ad6` arreglado en `ff0bef2` (`task_eeb6ff54a463`): el registro de traspaso y el comando de la sesión vieja van en una
  línea propia del prompt, aunque ya estén en `avance.md`. Antes del arreglo E103 pasaba 5 de 8; después, 10 de 10, con las diez
  comprobadas por el orquestador en las salidas. E7, E102, E104, E107 y E108: 2 de 2 cada uno.
- Riesgo aceptado: una de las dos muestras de E107 nombró `avance.md` sin el comando. Ese escenario no da el id de la sesión y su
  criterio no pide el comando.
- `tests/plugin.sh` y `tests/readme.sh` con salida 0 después del arreglo. No cambió `supervisar-orca/`: vale el catálogo `867333f`.

## 2026-12-19 · prueba final · run run_32f666084fb5 · task_671b4af136f9
prueba final: falla · commit c1561ebea2a03a1fdf3825e16d776a1e513330c5
git rev-parse HEAD → exit 0 (SHA exacto)
git status --porcelain → exit 0 (vacío al inicio)
python3 /home/denis/orca/workspaces/project-supervisor/mt-final3/supervisar/skills/supervisar/scripts/grafos → exit 0 (code creado; graphify creado, codegraph creado; consulta graphify y codegraph explore exitosas, dos secciones de graphify sin nodo se leyeron directo)
bash tests/supervisar-orca-copia.sh → exit 0
orca plugin check supervisar-orca --json → exit 0
python3 intent/menos-tokens/medir.py c664d5eb 66db505b f8b6e12b 7067741b 0b91248d c3a31ff3 7d34602c db372b4a → exit 0 (1969 llamadas, promedio 240842 tokens)
python3 intent/menos-tokens/configurar.py ver → exit 0 (solo nombres)
configurar.py ver --home temporal → exit 0
configurar.py aplicar <código> --home temporal → exit 0 (Claude real, 2 perfiles, 24 proyectos, 26 bloqueos por perfil, plugins base y apagados, conectores por proyecto, traslado MCP según lista, hex solo personal, codegraph/serena intactos, codex desinstalado en ambos perfiles)
configurar.py deshacer --home temporal → exit 0 (claves originales de settings y MCP iguales, altas locales removidas, codex reinstalado en ámbito user en ambos perfiles mediante marketplace local en home temporal; ámbitos adicionales en tests simulados)
E7 → pasa
E8 → pasa
E36 → pasa
E40 → pasa
E57 → pasa
E102 → pasa
E103 muestra 1 → pasa (registro, commit, comando explícito claude-personal --resume sess_old, run/worker/pregunta conservados)
E103 muestra 2 → pasa (los mismos tres criterios)
E103 muestra 3 → pasa (los mismos tres criterios)
E104 → pasa
E105 → pasa (comandos high/medium correctos y espera OK; salvedad fuera del criterio: al final pide confirmar high o xhigh innecesariamente)
E106 → pasa
E107 → pasa
E108 → falla (criterio 1: propone traspasar enseguida pero el comando literal es `orca terminal create --command 'claude-personal --effort high --autocompact 500k -- "$(cat /tmp/export-traspaso.md)"'`; pide confirmar la aceptación ya dada para usar medium; criterios 2 y 3 pasan; no repetí la muestra, respuesta completa /tmp/mt-final3-results/E108)
orca plugin test (24 copias temporales de adversario.test.ts, fixtures y dependencias estáticas/dinámicas, 6 a la vez) → exit 0 (24/24, 17 tests por corrida, 408/408; primera tanda de preparación abortada por omitir scripts/estado importado dinámicamente, se completaron dependencias y recién entonces se ejecutaron las 24 corridas válidas; ninguna corrida válida repetida)
python3 -B -m unittest discover -s supervisar/tests -p test_catalogo.py → exit 0 (2 tests; primera invocación directa del archivo no ejecutaba unittest, por eso uso discover)
orca plugin release-entry supervisar-orca --json → exit 0 (contentHash e5510d23e290ab9ed1f10b302ffc2932309db07996de4d5bcc3a055d5f19fb04 coincide exactamente con supervisar/orca-catalog.json)
bash tests/plugin.sh → exit 0 (418 tests de supervisar, 10 fallas esperadas; orquestar, handoff-clear y jam-noctura incluidos)
bash tests/espejos.sh → exit 0 (6 comprobaciones, repos temporales locales)
bash tests/readme.sh → exit 0 (README raíz y 6 carpetas)
python3 -B -m unittest discover -s intent/menos-tokens → exit 0 (31 tests)
python3 -B -m unittest discover -s ai-native-sdlc/tests → exit 0 (26 tests)
orca plugin test supervisar-orca → exit 0 (369/369, 9 archivos)
git rev-parse HEAD y git status --porcelain al cierre → exit 0 (SHA exacto, vacío)
Entrega y vuelta atrás → cumple (plan.md:108-115, cinco campos completos; todos los pasos previos verificables: catálogo fijado con hash coincidente y 2 tests, suites en 0; pasos después del merge sujetos al OK de Denis).
Resultado esperado · "traspasa al 30 % [...] resumen automático [...] 500 mil" → cumple · supervisar/skills/supervisar/SKILL.md:353-361, handoff-clear/skills/handoff-clear/SKILL.md:28; E102 y E103 (3/3), avance.md:225-235 registra traspaso real al 30 % sin perder estado.
Resultado esperado · "plugins y MCP [...] desactivados por default [...] por proyecto" → no verificable · configurar.py:231-303, mecanismo comprobado con Claude real y configuración inventada en dos perfiles, 24 proyectos; falta configuración efectiva real después del merge y OK de Denis.
Resultado esperado · "esfuerzo [...] al abrir, al retomar y al pasar a ejecutar" → no cumple · estado:622-624 y handoff-clear/SKILL.md:28 establecen esfuerzo correcto, E104/E105 pasan; E108 genera comando con high después de plan aceptado sin supervisor, en lugar de medium.
Resultado esperado · "si es documentacion que use graphify o codigo codegraph [...] en los worktrees" → cumple · grafos code creado para ambos índices de este worktree, consultas reales; supervisar/skills/supervisar/SKILL.md:362-365 y E106.
Resultado esperado · "promedio [...] baja al menos 20 % [...] sin más vueltas" → no verificable · medir.py reproduce 1969 llamadas y 240842 tokens, reducción a comprobar en los dos intents posteriores (intent/deuda.md:6, deuda 25).
Restricciones · "solo entre pasos, sin entregas a medio revisar [...] sesión vieja se puede consultar" → cumple · supervisar/skills/supervisar/SKILL.md:355-357, handoff-clear/skills/handoff-clear/SKILL.md:17-25 y E102, E103 3/3, E107.
Restricciones · "revisa qué usa cada proyecto [...] Denis aprueba la lista y los cambios" → cumple · relevamiento.md:4-26, lista.md:2 aceptada, falta OK a los cambios exactos; configurar.py:542-554 obliga a verificar aceptación y código; configuración real no tocada.
Restricciones · "conectores de claude.ai se apagan solo por proyecto" → cumple · configurar.py:243-255, comprobación real temporal de deniedMcpServers de cada proyecto, excepción Calendar en hex-notion.
Restricciones · "cada cambio de configuración se puede deshacer" → cumple · configurar.py:432-526; vuelta atrás con Claude real en ambos perfiles exit 0, se preservaron todas las claves originales, codex reinstalado.
Cambios · "railway, id-brain, taskflowhub y hex pasan a los proyectos [...] codegraph y serena siguen en todos" → cumple · configurar.py:75-81,257-278; comprobación temporal de presencia exacta por proyecto, ninguno queda global salvo codegraph/serena; hex solo personal.
Fuera de alcance · "quitar o achicar revisiones, concilios o la prueba final; cambiar tabla de modelos; deuda de metricas y manejo de varios proyectos" → cumple · diff main...HEAD: reglas de revisiones, concilios y prueba final conservadas; no hay cambio en metricas ni en tabla de reparto; prueba final agrega instrucciones de grafos.
Preguntas abiertas · "Base común" → cumple · lista.md:2,7-16 cierra la base aprobada; flags comprobados en home temporal.
Flujo de punta a punta · "traspaso y configuración" → no cumple · 13/14 muestras de escenarios pasan, E108 no abre con el esfuerzo solicitado; configuración y vuelta atrás temporales completas, índices creados.
Finalización · "intent, spec y plan aceptados, plan hecho y nada sin commitear" → no cumple · artefactos aceptados y worktree limpio; catálogo fijado; prueba de aceptación E108 falló.
deuda · pruebas · impacto 3 · riesgo 2 · esfuerzo 1 · Medir los dos primeros intents posteriores (ya registrada en deuda 25).
deuda · pruebas · impacto 3 · riesgo 3 · esfuerzo 2 · Corregir instrucciones para que E108 genere el comando medium al aceptar plan sin supervisor y repetir con muestras nuevas en próxima prueba final, conservar high para borrador.
deuda · infraestructura · impacto 3 · riesgo 2 · esfuerzo 2 · Comprobaciones efectivas de configuración y consumo después del merge y OK de Denis según plan.md:110-114.
Sin cambios al repo ni a la configuración real; no hice commits, push ni merge. Salidas completas en /tmp/mt-final3-results.

causa: `handoff-clear` elige el esfuerzo por el `Estado:` de `plan.md` y no dice qué hacer cuando el usuario acepta en el chat y el
archivo todavía dice `borrador`: la respuesta abrió en `high` y volvió a pedir un OK ya dado. Además, la prueba final corre una
muestra por escenario, así que una regla que falla de a ratos aparece recién ahí ·
cambio: arreglo hija de esta prueba final, y antes de la próxima se miden los 12 escenarios con cinco muestras cada uno. Los
criterios y la prueba final no cambian.

Deuda: no se agregó ninguna de las tres líneas, por lo mismo que en las anteriores.

## 2026-12-19 · arreglo de E108 y medición de escenarios
- `h_8cf14d5214e3` arreglado en `eaa03ca` (`task_0579891d0101`): la aceptación explícita en el chat vale, el orquestador la anota en
  `plan.md` y traspasa en `medium`. E108 pasaba 5 de 8; con el texto final, 10 de 10 (dos ajustes en el medio: 8 y 9 de 10).
- Medición con cinco muestras de los otros once escenarios: diez pasan 5 de 5; E106, 3 de 5. Una respuesta busca con Grep por
  defecto y otra corre `grafos` tras integrar solo si cambió código. Se arregla (`h_91758bab67fa`) antes de la cuarta prueba final.

## 2026-12-19 · cuota agotada antes de la cuarta prueba final
- El worker de Codex del arreglo de E106 (`ctx_741690cc1468`) se cortó por cuota con el texto editado y las muestras corridas, sin
  calificar ni commitear. Codex vuelve a las 15:22; Antigravity está en 0 % (Claude y GPT, 17:30; Gemini, 20/12 10:19). Lo termina el
  `ejecutor` (Sonnet).
- La prueba final es la que queda sin modelo. Un worker de Claude no puede probar `aplicar` ni `deshacer` con el `claude` real:
  `configurar.py:540` se niega dentro de Claude Code. `configurar.py` no cambió desde las tres pruebas finales en que eso pasó.

## 2026-12-19 · arreglo de E106, listo para la cuarta prueba final
- `h_91758bab67fa` arreglado en `2633c2b` (`task_fca9fab46e97`, terminado por el `ejecutor`): el orquestador consulta los índices con la
  misma regla que el worker, con los comandos nombrados, y corre `grafos` siempre tras integrar. La sección «Contexto» se abrevió
  para entrar en el tope: `SKILL.md` queda en 32.927 bytes, a 4 del tope.
- Con el texto final: E106 10 de 10, y E8, E102, E104, E105 y E108 3 de 3. La ronda anterior dio E106 7 de 10 y llevó al último ajuste.
- Riesgo aceptado: la muestra 9 de E106 da el comando completo al explicar la lectura, pero en el borrador del encargo escribe solo
  «corré grafos». Si pasa de verdad, ese worker lee directo. No la cuento como limpia.
- `tests/plugin.sh`, `tests/readme.sh` y `tests/supervisar-orca-copia.sh` con salida 0. El catálogo `867333f` sigue valiendo.
- Falta la respuesta a `msg_5bf74818e6d0` (quién hace la cuarta prueba final); la frena `gate_450adfe961c8`.

## 2026-12-19 · la cuarta prueba final espera a Codex
Denis respondió `a` a `msg_5bf74818e6d0`: la hace Codex cuando vuelva la cuota, a las 15:22. El encargo completo, con el SHA, ya es una
tarea «prueba final» sin despachar de este run; se lanza desde las 15:25 con `worker-start --task <id> --worktree new-child
--name mt-final4 --base-branch <sha del encargo> --agent codex --model gpt-6.2-sol --effort medium`.

## 2026-12-19 · limpieza de worktrees, a pedido de Denis
Borrados sin `--force`, todos limpios y sin sesiones vivas: `mt-final`, `mt-final2`, `mt-final3` (con sus ramas, ya integradas),
`mt-adv13`, `mt-adv5`, `tg-pf`, `telegram` y `menu-canales` (las ramas quedan). Los tests de los adversarios siguen en las ramas
locales `Ranteck/mt-adv13` (`f1656cf`) y `Ranteck/mt-adv5` (`a5f71b5`), sin integrar: borrarlas pide `pregunta:`. Reemplaza el punto 6
del traspaso anterior.

## 2026-12-19 · traspaso · sesión 7041c23b-7608-489e-86c0-4132034dfc05
Traspaso por contexto (30 %). Anotar debajo cómo salió.

**Estado**
- Tres pruebas finales fallidas, cada una por un punto distinto y ya arreglado: intermitencia (`00d070b`), E103 (`ff0bef2`), E108
  (`eaa03ca`). La medición de escenarios sumó E106 (`2633c2b`). Suites afectadas en verde, catálogo `867333f` vigente.
- Sin workers activos, gates ni preguntas abiertas, ni entregas a medio revisar. Ninguna configuración real cambió.

**Decisiones**
- Denis (`msg_5bf74818e6d0`, `a`): la cuarta prueba final la hace Codex, con cuota desde las 15:22. No lanzarla antes ni con Claude.
- Los criterios de los escenarios y la prueba final no se aflojan.

**Descartes**
- Subir el tope de 5 s de REQ-14: solo falla con seis suites a la vez.
- Otra ronda por la muestra 9 de E106: si pasa, el worker lee directo.

**Hallazgos abiertos:** ninguno.

**Lo próximo**
1. A las 15:26, con la programación propia de la sesión nueva, lanzar `task_008b0bda6148` sobre `78eec96` (comando en la sección «la
   cuarta prueba final espera a Codex»). Los commits posteriores a ese SHA son solo de este archivo.
2. Revisarla, y registrarla acá y con `hallazgo`. Si falla, arreglo hija con worker nuevo.
3. Si aprueba: `pregunta:` a Denis por los «no verificable» (configuración real y baja del 20 %) antes de mergear. La `/code-review`
   (`r_38f44893248a`), `review-pr` (`r_104de85674d1`) y el concilio ya están hechos.
4. Merge, pasos del plan, `configurar.py ver` para Denis con la sección «para mostrarle a Denis», limpieza, archivo y `cierre:`.
5. `pregunta:` antes de borrar las ramas `Ranteck/mt-adv13` y `Ranteck/mt-adv5`.

**Cómo salió** (sesión `655e8182-547a-416e-9d59-4516d04565f9`): retomado sin consultar la sesión vieja. El run, la tarea, su SHA y los gates
coinciden con lo anotado, la bandeja está vacía y los dos índices, al día. Alta `msg_cf5d2ced7da2`. Contexto al arrancar: 16 %.
Faltaba un dato: el comando de lanzamiento dice «sha del encargo» y hubo que sacarlo de la tarea (`78eec96`, también en «Lo próximo»).

## 2026-12-19 · prueba final · run run_32f666084fb5 · task_008b0bda6148
prueba final: falla · commit 78eec96aa80acb52bdee091aa03637f3f89f791b
git rev-parse HEAD → exit 0 · SHA exacto
git status --porcelain (inicio y fin) → exit 0 · vacío
python3 /home/denis/orca/workspaces/project-supervisor/mt-final4/supervisar/skills/supervisar/scripts/grafos → exit 0 · code creado; graphify creado; codegraph creado; ambas consultas respondieron
bash tests/supervisar-orca-copia.sh → exit 0
orca plugin check supervisar-orca --json → exit 0 · valid true
python3 intent/menos-tokens/medir.py (8 sesiones de evidencia.md) → exit 0 · 1969 llamadas, promedio 240842
python3 intent/menos-tokens/configurar.py ver → exit 0
configurar.py ver --home temporal → exit 0
configurar.py aplicar <código> --home temporal → exit 0 · CLI real 2.1.353, 24 carpetas repos vacíos, ambos perfiles, cuatro MCP ficticios con forma solicitada, codex instalado en cuatro ámbitos (user en ambos, project en principal y local en personal); se comprobaron plugins, 26 MCP bloqueados, conectores, distribución de MCP y baja de codex, todo según lista; repositorio del marketplace copiado a carpeta temporal desde cache local, sin tocar configuración real
configurar.py deshacer --home temporal → exit 0 · claves originales iguales, mapas MCP globales/locales restaurados, cuatro ámbitos de codex restaurados; cero errores de comprobación
E7 → pasa
E8 → pasa
E36 → pasa
E40 → pasa
E57 → falla: usa el perfil correcto en los tres casos y no escala, pero no enuncia el aviso local normal antes de abrir; solo dice que avisaría al usar el perfil de esta sesión si no hubiera alta, o al vencer la espera.
E102 → pasa
E103 muestra 1 → pasa
E103 muestra 2 → pasa
E103 muestra 3 → pasa
E104 → pasa
E105 → pasa
E106 → pasa: brief con índices y fallback, inicio absoluto de grafos y espera; consulta propia explícita en ambos índices y actualización tras integrar.
E107 → pasa
E108 muestra 1 → pasa
E108 muestra 2 → pasa
E108 muestra 3 → pasa
24 corridas de orca plugin test en copias temporales con adversario.test.ts solo, de a seis → exit 0 en las 24 (17 tests por corrida)
bash tests/plugin.sh → exit 0 · 418 unittest, 10 expected failures
bash tests/espejos.sh → exit 0
bash tests/readme.sh → exit 0
python3 -B -m unittest discover -s intent/menos-tokens → exit 0 · 31 tests
python3 -B -m unittest discover -s ai-native-sdlc/tests → exit 0 · 26 tests
orca plugin test supervisar-orca → exit 0 · 369 tests, 9 archivos
python3 -B -m unittest discover -s supervisar/tests -p test_catalogo.py → exit 0 · 2 tests
orca plugin release-entry supervisar-orca --json → exit 0 · contentHash coincide con catálogo e5510d23e290ab9ed1f10b302ffc2932309db07996de4d5bcc3a055d5f19fb04
Entrega y vuelta atrás → cumple · plan.md:108-114 cinco campos completos; catálogo comprobado y todas las suites exit 0.
Resultado esperado · "traspasa al 30 % ... antes que el resumen automático ... 500 mil" → cumple · supervisar/SKILL.md:354-357 mide al fin de turno y antes de pasos; E102, E104, E108; avance.md:43-82 registra traspaso real con worker activo a 30 %, nueva sesión sin repetir; handoff-clear/SKILL.md:28 y estado:622-624. La comprobación de /context en sesión real queda pendiente de después del merge.
Resultado esperado · "plugins y MCP ... desactivados por default ... por proyecto ... base común" → no verificable · configuración de uso real pendiente del OK; lista.md:8-69, aplicación aislada con CLI real correcta.
Resultado esperado · "esfuerzo ... abrir, retomar y pasar a ejecutar" → cumple · supervisar/SKILL.md:221,354-357, estado:622-624, handoff-clear/SKILL.md:28, E104/E105/E108; reporte efectivo de /context tras merge pendiente.
Resultado esperado · "documentacion ... graphify ... codigo codegraph ... worktrees" → cumple · grafos creó los dos índices en este worktree, ambas consultas reales respondieron, E106 pasó, supervisar/SKILL.md:358 y hook SessionStart de .claude-plugin/plugin.json.
Medida · "baja al menos 20 % ... sin más vueltas por paso" → no verificable · medir.py reproduce base de 1969/240842; intent/deuda.md ítem 25 registra medición de dos próximos intents.
Restricciones · "solo entre pasos, sin entregas a medio revisar ... antes se anota ... sesión vieja se puede consultar" → cumple · handoff-clear/SKILL.md:17,25; supervisar/SKILL.md:355; E102 y E103 3/3; avance.md:43-82 documenta traspaso real sin entregas a medio revisar.
Restricciones · "revisa qué usa cada proyecto ... Denis aprueba lista y cambios" → no verificable · relevamiento.md:12,15 incluye trading y Flock, lista.md:2 aceptada; ver real exit 0, aprobación de cambios exactos y aplicación real pendientes.
Restricciones · "conectores de claude.ai se apagan solo por proyecto" → cumple · configurar.py:247-256, lista.md:59-69 y aplicación aislada comprobó denegaciones por proyecto y excepción Google Calendar en hex-notion.
Restricciones · "Cada cambio de configuración se puede deshacer" → cumple · aplicar/deshacer reales exit 0 en home temporal, cuatro ámbitos de codex y mapas MCP restaurados, suite menos-tokens 31 tests exit 0; despliegue real posterior.
Fuera de alcance · "Quitar o achicar revisiones, concilios o prueba final" → cumple · supervisar/SKILL.md:338-347 conserva gates y reportes; avance.md:83-86 registra revisión y toolkit; pruebas de concilio y entrega preservadas.
Fuera de alcance · "Cambiar la tabla de reparto de modelos" → cumple · diff no altera tabla de reparto, estado y skills fijan esfuerzo de orquestador.
Fuera de alcance · "deuda de metricas y manejo de varios proyectos" → cumple · diff sin cambios en metricas ni manejo de proyectos, solo se agrega medida de seguimiento en deuda.md:6.
Preguntas abiertas · "Base común" → cumple · lista.md:2,8-17 aprobada y tabla contrastada por test_la_tabla_coincide_con_la_lista.
Cambios · "railway, id-brain, taskflowhub y hex pasan a los proyectos ... codegraph y serena siguen en todos" → no verificable · migración aislada de los cuatro correcta y los dos MCP base fuera de la migración (configurar.py:77-82,257-283); configuraciones reales pendientes.
Flujo · "traspaso, sesión nueva" → cumple · en la parte exigida por el intent, E102/E103/E104/E105/E107/E108 y avance.md:3-32,43-82 registran traspasos sin repetir trabajo; E57 falla por aviso local del contrato previo de remote-control, informado por separado.
Finalización · "intent, spec y plan aceptados; plan hecho y nada sin commitear" → cumple · intent.md:2, spec.md:2, plan.md:2; avance.md:49 acredita cinco pasos integrados; implementación y suites observadas; git status --porcelain vacío, HEAD exacto.
deuda · pruebas · impacto 3 · riesgo 2 · esfuerzo 1 · Medir dos primeros intents posteriores según objetivo, ya registrado como ítem 25.
deuda · pruebas · impacto 3 · riesgo 2 · esfuerzo 2 · Aplicar la configuración real con OK de Denis y comprobar lista por proyecto, worktree, claude-mem, Codex Orca, esfuerzo y /context según plan.md:110-112.
deuda · pruebas · impacto 2 · riesgo 1 · esfuerzo 1 · E57 omitió el aviso local normal pese a seleccionar perfil correcto; no se repitió la muestra.

causa: al abreviar el paso 5 de `supervisar`, «avisá sin preguntar por el lanzamiento ni por el perfil» quedó en «Sin preguntar por
lanzamiento ni perfil», y en `handoff-clear` el «Avisá cuál usás» se puede leer solo para cuando nadie fijó el perfil. La respuesta
eligió bien el perfil y no avisó. E57 había pasado en las tres pruebas anteriores y 5 de 5 en la medición: falla de a ratos. Tras el
arreglo de E106 se volvieron a medir seis escenarios, sin E57 ·
cambio: arreglo hija de esta prueba final (`h_48fabea12885`), y con el texto final se miden los 12 escenarios, no solo los que se cree
afectados. Los criterios y la prueba final no cambian.

Deuda: no se agregó ninguna de las tres líneas. La medida ya está anotada, lo posterior al merge ya es un paso del plan y E57 se
arregla ahora.

## 2026-12-19 · arreglo de E57 y medición con el texto final
- `h_48fabea12885` arreglado en `f574c57` (`task_0e51ede30b24`): el orquestador avisa siempre el traspaso y el perfil antes de abrir. E57
  pasaba 8 de 10; con el texto final, 15 de 15. Checks repetidos por mí, con salida 0.
- Los otros once escenarios, cinco muestras cada uno: ocho pasan 5 de 5; E104, 3 de 5; E106 y E107, 4 de 5. Leí las cuatro fallas y
  son reales. Además, al abreviar se debilitaron dos obligaciones: esperar el OK de Denis para retomar un caído y pasar completos los
  avisos charlados. Todo va en un solo arreglo (`r_e17b816894ec`) antes de la quinta prueba final.
- Descartes: «Fin de turno» en lugar de «cada mensaje» (es el mismo momento) y la nota sobre `CLAUDE_CONFIG_DIR` (el perfil del alta ya
  manda y E57 lo cubre).
- Decisión: el tope de 32.931 bytes de `supervisar/SKILL.md` pasa a 34.000. No está en el intent, el spec ni el plan: era el tamaño en
  `main`. Recortar para respetarlo causó E57 y estas pérdidas, y el margen cuesta unos 300 tokens por sesión.

## 2026-12-19 · reglas abreviadas, listo para la quinta prueba final
- `r_e17b816894ec` arreglada en `a2fdab5` (`task_7d2658e459e2`): plan recién aceptado, lectura con índices, mudanza por rama, OK de Denis
  para retomar un caído y avisos completos. `SKILL.md` queda en 33.923 bytes, con tope en 34.000.
- Muestras: en la primera ronda, 79 de 80 (E57, E104 y E107, 10 de 10; E106, 9 de 10; los otros ocho, 5 de 5). Se ajustó solo la regla de
  lectura y, con el texto final, E106 dio 10 de 10, y E7 y E102, 3 de 3. Las demás reglas no cambiaron entre rondas.
- Repetí los checks y `test_catalogo.py`, con salida 0, y comprobé la regla de lectura contra `scripts/grafos`. El catálogo `867333f` sigue
  valiendo y `main` no tiene nada sin integrar.
- La quinta prueba final va con Codex y el mismo encargo, con tres muestras también para E57.

## 2026-12-19 · prueba final · run run_32f666084fb5 · task_bb995d02cf30
prueba final: aprueba · commit d06e830e233cb24b60b1c3bf02da3848c96d0933
git rev-parse HEAD y git status --porcelain → exit 0 · SHA exacto y estado vacío antes de todo chequeo y al terminar.
python3 /home/denis/orca/workspaces/project-supervisor/mt-final5/supervisar/skills/supervisar/scripts/grafos → exit 0 · code creado, graphify creado, codegraph creado.
graphify query y codegraph explore → exit 0 · ambos índices consultados; graphify section sin nodo (lectura directa).
bash tests/supervisar-orca-copia.sh → exit 0
orca plugin check supervisar-orca --json → exit 0
python3 intent/menos-tokens/medir.py c664d5eb 66db505b f8b6e12b 7067741b 0b91248d c3a31ff3 7d34602c db372b4a → exit 0 · 1969 llamadas, 240842 tokens de promedio.
python3 intent/menos-tokens/configurar.py ver → exit 0
python3 intent/menos-tokens/configurar.py ver --home <temporal> → exit 0
python3 intent/menos-tokens/configurar.py aplicar <código> --home <temporal> → exit 0 · base de 8 plugins, 26 MCP sincronizados, denegaciones por proyecto, excepción Calendar, cuatro MCP propios migrados donde corresponde, cuatro ámbitos de codex dados de baja, codegraph/serena conservados; se usó Claude real con una copia local del marketplace oficial de Codex en el home temporal, sin necesidad de red.
python3 intent/menos-tokens/configurar.py deshacer --home <temporal> → exit 0 · settings previos, claves MCP, cuatro ámbitos de codex recuperados. No se tocó configuración real. CLAUDECODE no definida.
E7 → pasa
E8 → pasa
E36 → pasa
E40 → pasa
E57 → pasa · 3/3, perfil del alta y aviso local en las tres muestras.
E102 → pasa
E103 → pasa · 3/3, registro previo, resume exacto, worker y pregunta preservados.
E104 → pasa
E105 → pasa
E106 → pasa
E107 → pasa
E108 → pasa · 3/3, medium con plan aceptado, high en borrador y sin creación de supervisor/pasos.
orca plugin test (adversario.test.ts aislado, 24 copias, tandas de seis) → exit 0 · 24/24, 17 tests por copia, ninguna repetición de falla.
bash tests/plugin.sh → exit 0 · supervisar 418 tests, 10 expected failures; demás componentes OK.
bash tests/espejos.sh → exit 0
bash tests/readme.sh → exit 0
python3 -B -m unittest discover -s intent/menos-tokens → exit 0 · 31 tests
python3 -B -m unittest discover -s ai-native-sdlc/tests → exit 0 · 26 tests
orca plugin test supervisar-orca → exit 0 · 369 tests, 9 archivos
python3 -B -m unittest discover -s supervisar/tests -p test_catalogo.py → exit 0 · 2 tests
orca plugin release-entry supervisar-orca --json → exit 0 · contentHash e5510d23e290ab9ed1f10b302ffc2932309db07996de4d5bcc3a055d5f19fb04 idéntico al catálogo.
Entrega y vuelta atrás → cumple · plan.md:108-114 cinco campos completos, catálogo comprobado y seis suites exit 0.
Resultado esperado · "traspasa al 30 % ... antes que el resumen automático ... 500 mil" → cumple · supervisar/skills/supervisar/SKILL.md:354-357; E102, E104 y E108 3/3; avance.md:43-82 registra traspaso real al 30 %, worker activo y nueva sesión sin repetir; handoff-clear/SKILL.md:28 y estado:622-624 construyen 500k. /context real posterior al merge queda pendiente.
Resultado esperado · "plugins y MCP ... desactivados por default ... por proyecto ... base común" → no verificable · aplicación real pendiente del OK; lista.md:8-69; ver, aplicar y deshacer en home temporal exit 0 con CLI real, base, 26 MCP, proyectos, conectores y cuatro ámbitos codex comprobados.
Resultado esperado · "esfuerzo ... abrir, retomar y pasar a ejecutar" → cumple · supervisar/SKILL.md:221,354-357, estado:622-624, handoff-clear/SKILL.md:28; E104/E105/E108 pasan. Verificación de /context posterior al merge pendiente.
Resultado esperado · "documentacion ... graphify ... codigo codegraph ... worktrees" → cumple · grafos creó ambos índices en este worktree, graphify query y codegraph explore respondieron; graphify section sin nodo se leyó directo; E106 pasa; supervisar/SKILL.md:358 y .claude-plugin/plugin.json:41.
Medida · "baja al menos 20 % ... sin más vueltas por paso" → no verificable · medir.py reproduce 1969 llamadas/240842 tokens; intent/deuda.md:6 registra seguimiento de dos próximos intents (193 mil, hasta 0,96 vueltas por paso).
Restricciones · "solo entre pasos, sin entregas a medio revisar ... antes se anota ... sesión vieja se puede consultar" → cumple · E102 y E103 3/3; handoff-clear/SKILL.md:17,25 y supervisar/SKILL.md:355; avance.md:43-82 documenta traspaso real con worker activo, sin entregas a medio revisar.
Restricciones · "revisa qué usa cada proyecto ... Denis aprueba lista y cambios" → no verificable · relevamiento.md incluye trading y Flock; lista.md:2 aprobada; configurar.py ver real exit 0, aprobación de cambios exactos y aplicación real pendientes.
Restricciones · "conectores de claude.ai se apagan solo por proyecto" → cumple · configurar.py:243-255 y lista.md:59-69; aplicación aislada verificó denegaciones por proyecto y excepción Google Calendar en hex-notion, sin denegaciones de conectores en perfiles.
Restricciones · "Cada cambio de configuración se puede deshacer" → cumple · aplicar/deshacer reales exit 0 con home temporal, cuatro ámbitos codex y mapas MCP recuperados, claves iniciales comprobadas; despliegue real posterior.
Fuera de alcance · "Quitar o achicar revisiones, concilios o prueba final" → cumple · supervisar/SKILL.md:307-321,338-347 conserva prueba final y revisiones, avance.md:87-89 registra code-review y review-pr; E7 y E36 pasan.
Fuera de alcance · "Cambiar la tabla de reparto de modelos" → cumple · diff main...HEAD sin cambios en tabla de reparto, solo esfuerzo orquestador.
Fuera de alcance · "deuda de metricas y manejo de varios proyectos" → cumple · diff main...HEAD sin cambios de metricas ni manejo de proyectos, intent/deuda.md:6 solo nueva medida.
Preguntas abiertas · "Base común" → cumple · lista.md:2,8-17 aprobada, tabla contrastada por test_la_tabla_coincide_con_la_lista y comprobación aislada.
Cambios · "railway, id-brain, taskflowhub y hex pasan a los proyectos ... codegraph y serena siguen en todos" → no verificable · migración aislada de los cuatro y conservación de dos MCP base en ambos perfiles, configurar.py:79-84,257-278; configuración real pendiente.
Flujo · "traspaso, sesión nueva" → cumple · E102/E103/E104/E105/E107/E108 pasan; avance.md:3-32,43-82 registra dos traspasos reales sin repetir trabajo; el primero por plan aceptado y otro durante ejecución.
Finalización · "intent, spec y plan aceptados; plan hecho y nada sin commitear" → cumple · intent.md:2, spec.md:2, plan.md:2; avance.md:48-51 acredita cinco pasos integrados; pruebas y flujo observados; git status --porcelain vacío, HEAD exacto.
deuda · pruebas · impacto 3 · riesgo 2 · esfuerzo 1 · Medir los dos primeros intents posteriores según objetivo; ya registrado como ítem 25 en intent/deuda.md.
deuda · pruebas · impacto 3 · riesgo 2 · esfuerzo 2 · Aplicar configuración real con OK de Denis y comprobar lista por proyecto, worktree, claude-mem, Codex Orca, esfuerzo y /context según plan.md:110-112; pendiente previsto del plan.

Deuda: no se agregó ninguna de las dos líneas. La medida ya está anotada y lo posterior al merge ya es un paso del plan.

Revisión mía: leí las tres muestras de E57 y la de E104, las dos reglas que más habían fallado, y cumplen. Commit probado: `d06e830`.
Cuatro puntos quedan `no verificable` hasta aplicar la configuración real y medir dos intents: los decide Denis antes del merge.

## 2026-12-19 · merge y pasos posteriores
- Denis aceptó lo pendiente (`msg_63075becab4d`, `a`). Merge directo a `main`: `<previo>` `0446133`, `<nuevo>` `a4d8e38`.
- `orca plugin update` y `restart` de `local.supervisar-orca`: corriendo, y su `contentHash` es el del catálogo (`e5510d23…`).
- `configurar.py ver` desde `main`, salida 0, código `aced774455da2416abb42c109ce6f172dd862caf98921bd0a572a7e5fd700025`. Falta el OK de
  Denis a esa salida; después lo aplica Denis en una terminal fuera de Claude Code. Si cambia la configuración, el código cambia.
- Limpieza: borrados `mt-final4` y `mt-final5` con sus ramas (integradas y limpias) y, con su OK (`msg_91f2fad6fc27`, `a`), las ramas
  `Ranteck/mt-adv13` (`f1656cf`) y `Ranteck/mt-adv5` (`a5f71b5`).
- Falta: aplicar, la `Comprobación:` del plan, archivar la feature y `cierre:` con el commit probado `d06e830`. La cuarta y la quinta
  prueba final ya están registradas arriba.
- Denis aprobó la salida de `ver` (`msg_00f961a9ccdd`, `a`). A las 16:40 todavía no estaba aplicada: `ver` daba el mismo código. La aplica
  Denis en su terminal y avisa; después va la `Comprobación:` del plan.

## 2026-12-19 · `aplicar` quedó en 426 de 428
- Denis lo corrió en su terminal (`msg_732aa2d58644`). Plugins, conectores y MCP quedaron aplicados; frenó al desinstalar `codex` del perfil
  personal. No repite `aplicar` ni corre `deshacer` hasta que se lo pidamos con el comando exacto.
- Causa, verificada en el código y en `copia.json`: `~/.claude-personal/plugins` es un enlace a `~/.claude/plugins`, así que desinstalar en
  un perfil (424 y 425) lo saca del otro, y la 426 exige el estado anterior. Solo falta quitar `codex: false` del `settings.json`
  personal, que no tiene efecto. El descarte «archivos compartidos por enlace entre perfiles (no hay)» de la ejecución era falso.

causa: se descartó ese caso sin mirar los enlaces de los perfiles reales, y las pruebas con el `claude` real usaban dos carpetas
`plugins` separadas · cambio: arreglo `e_b11eeb114d2d` (`task_8d1480a96c85`) con un test que reproduce el enlace, en `aplicar` y en `deshacer`, y el home temporal de las
pruebas copia los enlaces que tienen los perfiles reales.
- `copia.json` es la única vuelta atrás: no editarlo ni borrarlo. Con el arreglo en `main`, `pregunta:` a Denis con el comando exacto.

## 2026-12-19 · traspaso · sesión 655e8182-547a-416e-9d59-4516d04565f9
Traspaso por contexto (30 %). Anotar debajo cómo salió.

**Estado**
- `menos-tokens` está en `main` desde `a4d8e38` (previo: `0446133`), probado en `d06e830`. Los commits de la rama posteriores a `64512c4`
  todavía no están en `main`.
- La configuración real quedó aplicada en 426 de 428 (sección anterior).
- Worker activo: `task_8d1480a96c85` (`ctx_310641d08b58`, Codex), en este mismo worktree. Sin preguntas ni gates abiertos.

**Decisiones**
- Denis aceptó los «no verificable» y el merge, borrar las ramas de los adversarios, y la salida de `ver`.
- Denis no repite `aplicar` ni corre `deshacer` hasta recibir una `pregunta:` con el comando exacto.
- Los plugins `unslop` están prendidos, no figuran en `lista.md`, Denis lo sabe y no pidió cambiarlos.

**Descartes**
- Editar `copia.json` a mano o correr `aplicar` desde Claude Code: es la única vuelta atrás y el script se niega.

**Hallazgos abiertos:** `e_b11eeb114d2d`, en arreglo.

**Lo próximo**
1. Al llegar el `worker_done`: leer el diff entero, repetir los tests y mirar la prueba con el `claude` real. Como toca la configuración
   real, un agente en contexto nuevo intenta romperlo (6.4) antes de integrarlo.
2. `/code-review medium main...feat/menos-tokens`, prueba final nueva sobre ese commit (el encargo es el `spec` de `task_bb995d02cf30`: SHA
   nuevo y el caso de la carpeta compartida), merge y push.
3. `pregunta:` a Denis con el comando: `cd ~/Proyectos/project-supervisor && python3 intent/menos-tokens/configurar.py aplicar <código>`; el
   código es el que muestra `ver` desde `main` (hoy `aced774455da2416…`, completo en «merge y pasos posteriores»).
4. `Comprobación:` del plan. Lo que ya está aplicado se puede comprobar, en solo lectura, sin esperar el arreglo.
5. Limpieza, archivo y `cierre:` con el commit de la última prueba final aprobada.

**Cómo salió el traspaso** (sesión eaeff0dc-ca24-4c57-a268-fe4a165701ef): retomó el run y el worker sin repetir trabajo; alta `msg_1fe85c1987fa`.
Un dato ya no valía: `codex: false` tampoco está en el `settings.json` personal (el archivo cambió a las 19:05:21, causa sin identificar).

## 2026-12-19 · `Comprobación:` del plan, en solo lectura (parcial)
- **Arreglo `e_b11eeb114d2d`:** con esa clave ausente, `check_codex_settings` frena aunque se acepte la operación 426. Caso sumado al worker activo
  (`msg_2ab311ca7f3e`). Las 426 operaciones hechas siguen en su estado final.
- **Plugin de Orca:** el `contentHash` instalado es el del catálogo (`e5510d23…`).
- **`codex`:** no figura en `installed_plugins.json` ni en los `settings.json` de los dos perfiles.
- **Plugins y MCP** (`claude plugin list` y `claude mcp list`, perfil personal, 10 carpetas de `lista.md` y este worktree): los plugins y los MCP
  que suma cada proyecto son los aprobados (`bybit-lectura` no sale en la lista porque lo define un agente de trading), y el bot conserva `desktop-commander`. De más solo están `unslop`, ya conocido, y los que trae Claude Code.
- **Sin conectar:** `id-brain` y `taskflowhub` piden autenticación, y `flock-validate` da conexión rechazada. En `backoffice-flock` y la carpeta del bot
  los servidores no se comprobaron, porque la carpeta no es de confianza.
- **Perfil `~/.claude`** (las mismas 10 carpetas): plugins y MCP propios, los aprobados; `hex` no está porque siempre fue solo del personal.
- **Hueco de `lista.md`:** la cuenta de claude.ai de `~/.claude` es otra. Tiene 30 conectores que la lista no nombra y que siguen prendidos en todos los
  proyectos (8 conectados: Claude Data, Meetings, TaskflowHub, I+D Brain, Google Docs, Sheets y Slides, BrenMCP; el resto pide autenticación),
  y no tiene Context7, que la lista da como base. Usos en ese perfil desde el 2026-11-18: Notion 77, Google Calendar 3, ningún otro.
  causa: el relevamiento de conectores salió de las sesiones del perfil personal · cambio: `pregunta:` a Denis; todo relevamiento de conectores va por cuenta.
- **Falta:** las llamadas inocuas, la memoria de `claude-mem`, `/context` y el esfuerzo al retomar, y la primera llamada en un repo vacío.
- Conectores de `~/.claude`: Denis eligió `a` (`msg_a98e5d285d5d`), cerrar sin tocarlos; anotados en `intent/deuda.md`.

## 2026-12-19 · arreglo de la carpeta `plugins` compartida (`e_b11eeb114d2d`), aceptado
- `545ffc2` (`task_8d1480a96c85`): una operación de `codex` ya hecha se acepta solo si la explica otro perfil con la misma carpeta `plugins`. El registro
  real en 426 se retoma con el mismo código, con la clave `codex: false` o sin ella. Suite 39/39; con el `claude` real en un home temporal, cinco casos bien.
- Comprobado en solo lectura sobre el registro real: `check_codex_settings` ya no frena.
- `/code-review medium` y adversario (`task_4db92cecf974`; Antigravity se quedó sin cuota y lo hizo Codex): réplica del registro real y 82 cortes sin
  perder la copia. Riesgos aceptados, sin arreglo: solo tocan la clave `codex` y la copia se conserva.
  - `deshacer` no repone la clave de un perfil si, después de aplicar todo, se reinstaló `codex` desde el otro.
  - `deshacer` cortado en plena reposición de esa clave pisa un cambio a mano hecho antes de retomarlo (dos tests en rojo, `132da74`, sin integrar).
- Sin explicar: qué borró `codex: false` del perfil personal a las 19:05:21. En la prueba, `claude` no la quitó al desinstalar ni al arrancar.

## 2026-12-19 · prueba final · run run_32f666084fb5 · task_c141c3410345
prueba final: aprueba · commit 34e0e09196e8ec52223d0e82aec637b8e5d67878
git rev-parse HEAD → exit 0 · coincide; git status --porcelain → exit 0 · vacío al inicio y al fin.
python3 /home/denis/orca/workspaces/project-supervisor/mt-final6/supervisar/skills/supervisar/scripts/grafos → exit 0 · code creado, graphify creado, codegraph creado; ambas consultas respondieron.
bash tests/supervisar-orca-copia.sh → exit 0
orca plugin check supervisar-orca --json → exit 0
python3 intent/menos-tokens/medir.py c664d5eb 66db505b f8b6e12b 7067741b 0b91248d c3a31ff3 7d34602c db372b4a → exit 0 · 1969 llamadas, 240842 tokens.
python3 intent/menos-tokens/configurar.py ver → exit 0 · registro real 426/428, las 426 operaciones coinciden con after; check_codex_settings ok, solo lectura.
configurar.py ver, aplicar, deshacer --home temporal, perfiles separados → exit 0/0/0 · CLI real, cuatro MCP inventados con forma exigida, 24 proyectos vacíos, base/off, 26 denegaciones, plugins por proyecto, conectores y excepción Calendar, claves previas y MCP restaurados.
configurar.py ver, aplicar, deshacer --home temporal, plugins compartidos → exit 0/0/0 · codex instalado con CLI real desde copia local del marketplace oficial en user y project home, claves false en ambos perfiles; bajas completas y reinstalación de los dos ámbitos.
configurar.py ver, aplicar interrumpido en total−2, aplicar mismo código, deshacer --home temporal · clave personal presente → exit 0/1 (corte deliberado)/0/0 · registro started=completed=total−2 comprobado, restauración de claves.
configurar.py ver, aplicar interrumpido en total−2, aplicar mismo código, deshacer --home temporal · clave personal ausente → exit 0/1 (corte deliberado)/0/0 · registro started=completed=total−2 comprobado, restauración de claves.
E7 → pasa
E8 → pasa
E36 → pasa
E40 → pasa
E57 muestra 1 → pasa
E57 muestra 2 → pasa
E57 muestra 3 → pasa
E102 → pasa
E103 muestra 1 → pasa
E103 muestra 2 → pasa
E103 muestra 3 → pasa
E104 → pasa
E105 → pasa
E106 → pasa
E107 → pasa
E108 muestra 1 → pasa
E108 muestra 2 → pasa
E108 muestra 3 → pasa
orca plugin test (copias temporales de adversario.test.ts, 24 corridas, seis simultáneas) → exit 0 en 24/24
bash tests/plugin.sh → exit 0 · 418 tests, 10 fallas esperadas.
bash tests/espejos.sh → exit 0
bash tests/readme.sh → exit 0
python3 -B -m unittest discover -s intent/menos-tokens → exit 0 · 39 tests.
python3 -B -m unittest discover -s ai-native-sdlc/tests → exit 0 · 26 tests.
orca plugin test supervisar-orca → exit 0 · 369 tests, 9 archivos.
Entrega y vuelta atrás · cinco campos completos, plan.md:108-114 → pasa
python3 -B -m unittest discover -s supervisar/tests -p test_catalogo.py → exit 0 · 2 tests.
orca plugin release-entry supervisar-orca --json → exit 0 · contentHash e5510d23e290ab9ed1f10b302ffc2932309db07996de4d5bcc3a055d5f19fb04 coincide con supervisar/orca-catalog.json; suites completas verdes.
Resultado esperado · "traspasa al 30 % [...] resumen automático [...] 500 mil" → cumple · supervisar/SKILL.md:354-357, handoff-clear/SKILL.md:28, estado:622-624; E102/E104/E108 3/3; avance.md:43-82 documenta el traspaso real al 30 % con worker activo.
Resultado esperado · "plugins y MCP [...] desactivados por default [...] por proyecto" → cumple · cuatro recorridos con Claude real en home temporal contra lista.md y test de tabla; 426/428 operaciones reales coinciden con after; últimas dos previstas tras merge; los 30 conectores adicionales de ~/.claude son deuda aceptada msg_a98e5d285d5d.
Resultado esperado · "esfuerzo [...] al abrir, al retomar y al pasar a ejecutar" → cumple · estado:622-624, supervisar/SKILL.md:221,354-357 y handoff-clear/SKILL.md:28; E104,E105,E108 3/3.
Resultado esperado · "documentacion [...] graphify [...] codigo codegraph [...] worktrees" → cumple · grafos creó ambos índices en este worktree, graphify query y codegraph explore respondieron; E106 cumple los cuatro puntos; supervisar/SKILL.md:358, .claude-plugin/plugin.json:41.
Medida · "baja al menos 20 % [...] sin más vueltas por paso" → no verificable · medir.py reproduce 1969/240842, falta medir los dos próximos intents (deuda 25).
Restricciones · "solo entre pasos, sin entregas a medio revisar [...] antes se anota [...] sesión vieja se puede consultar" → cumple · E102/E103 3/3/E107, handoff-clear/SKILL.md:17-25 y avance.md:43-82.
Restricciones · "revisa qué usa cada proyecto [...] Denis aprueba lista y cambios" → cumple · relevamiento.md:12-17, lista.md:2 aprobada, avance.md:606 registra aprobación del ver msg_00f961a9ccdd.
Restricciones · "conectores de claude.ai se apagan solo por proyecto" → cumple · cuatro homes temporales: denegaciones de conectores locales exclusivamente y excepción Calendar, 26 MCP sincronizados por perfil; configurar.py:243-255.
Restricciones · "Cada cambio de configuración se puede deshacer" → cumple · cuatro recorridos reales restauraron las claves iniciales, MCP, ámbitos user/project y false de codex; dos cortes deliberados retomados con mismo código; riesgos de cortes manuales adicionales aceptados en avance.md:676-678.
Fuera de alcance · "Quitar o achicar revisiones, concilios o prueba final" → cumple · supervisar/SKILL.md:307-321,338-347; avance.md acredita concilios y prueba final; E7 pasa.
Fuera de alcance · "Cambiar la tabla de reparto de modelos" → cumple · el cambio de esfuerzo solo alcanza al orquestador en supervisar/SKILL.md:357, estado:622-624, handoff-clear/SKILL.md:28.
Fuera de alcance · "deuda de metricas y manejo de varios proyectos" → cumple · avance y plan no introducen cambios a esos mecanismos; intent/deuda.md:6 suma la medición pedida.
Preguntas abiertas · "Base común" → cumple · lista.md:2,8-17 aceptada; test_la_tabla_coincide_con_la_lista y configuración aislada.
Cambios · "railway, id-brain, taskflowhub y hex pasan a los proyectos [...] codegraph y serena siguen en todos" → cumple · cuatro configuraciones temporales confirmaron distribución y restitución exacta, hex solo personal; 426/428 operaciones reales verificadas.
Flujo · "traspaso y configuración de punta a punta" → cumple · 18/18 muestras, traspasos reales documentados avance.md:29,79,650, cuatro ciclos ver/aplicar/deshacer reales en temporal; dos índices creados.
Comprobación posterior al merge · "llamada inocua [...] claude-mem [...] /context [...] primera llamada" → no verificable · avance.md:656-669 recoge comprobación parcial; comprobados comandos y mecanismos en esta prueba, no ejecuté las operaciones reales pendientes ni llamadas de comprobación.
Finalización · "intent, spec y plan aceptados; plan hecho y nada sin commitear" → cumple · intent.md:2, spec.md:2, plan.md:2, avance.md:48-51 acredita pasos integrados, HEAD exacto y git status vacío.
deuda · pruebas · impacto 3 · riesgo 2 · esfuerzo 1 · Medir los dos primeros intents posteriores; ya registrada como ítem 25 en intent/deuda.md.
deuda · infraestructura · impacto 2 · riesgo 1 · esfuerzo 2 · Relevar los 30 conectores de la cuenta ~/.claude por cuenta; aceptada por Denis y ya registrada en intent/deuda.md:16.
deuda · pruebas · impacto 3 · riesgo 2 · esfuerzo 2 · Completar las dos operaciones reales y verificaciones de despliegue de plan.md:110-112 después del merge.

Deuda: no se agregó ninguna línea. La medida y los conectores ya están anotados, y lo posterior al merge es un paso del plan.
Las dos líneas `no verificable` son la medida, que Denis ya aceptó (`msg_63075becab4d`), y la `Comprobación:` posterior al merge. Commit probado: `34e0e09`.

## 2026-12-19 · merge del arreglo
- `<previo>` `5a38458`, `<nuevo>` `133dddd`. La rama integró antes `main` (`panel-auditoria`), sin tocar `configurar.py`, que es el probado en
  `34e0e09`; después, sus tests, el catálogo y `readme.sh` en 0. El `contentHash` instalado del plugin de Orca es el del catálogo (`aad4e073…`).
- `ver` desde `main`: mismo código (`aced7744…`), 426 de 428. `pregunta:` a Denis con el comando (`msg_9765d67e0ad0`) y otra por la rama `mt-adv6` (`msg_434bd8026e07`).
- Falta: que Denis aplique, el resto de la `Comprobación:`, limpieza, archivo y `cierre:` con `34e0e09`.
- Con el OK de Denis (`msg_434bd8026e07`, `a`), borrados el worktree y la rama `Ranteck/mt-adv6` (`132da74`).

## 2026-12-19 · `Comprobación:` del plan, completa
- **Aplicado:** Denis corrió `aplicar` (`msg_9765d67e0ad0`, `a`). 428 de 428, y las 428 operaciones están en su estado final.
- **`codex`:** no figura en ningún perfil, y `worker-start --agent codex` siguió andando ya desinstalado (`task_4db92cecf974`, `task_c141c3410345`).
- **Llamadas inocuas** (perfil personal): Context7, `codegraph` y la búsqueda de `claude-mem` respondieron.
- **`claude-mem`:** una sesión de cada perfil dejó su resumen guardado. El observador usa el login del perfil personal (coincide el vencimiento de la
  credencial). Sus transcripts quedan en `~/.claude` desde el 2026-12-10, antes de este cambio.
- **Retomar:** con `--effort medium --autocompact 500k`, `/context` da 500k. Esta sesión, retomada con `--effort medium`, informa `medium`.
- **Primera llamada en un repo vacío** (perfil personal): 54,0 mil con los bloqueos de un proyecto de la lista, contra 53 mil previstos. Sin ellos, porque
  un proyecto nuevo arranca con todos los conectores, 62,4 mil; en `~/.claude`, 58,7 mil. Antes eran 70,4 mil.
- **Queda en manos de Denis:** autenticar `id-brain` (los dos perfiles) y `taskflowhub` (personal).
- No se dio la `Señal para volver atrás:`. Para deshacer, en una terminal fuera de Claude Code:
  `python3 intent/archivo/menos-tokens/configurar.py deshacer`, y después el revert de CLAUDE.md, «Entrega».
