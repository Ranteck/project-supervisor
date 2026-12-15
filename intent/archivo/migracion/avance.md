
## 2026-12-11 · prueba final · run run_7cb9496993e4 · task_680cd86f0665
prueba final: falla · commit 9209bd261a62470d58409e23d6c32b0427fe2ff6
verificación inicial (Ranteck/project-supervisor) → falla: git status --porcelain no salió vacío (?? .serena/). No se ejecutaron más chequeos.

## 2026-12-11 · prueba final · run run_7cb9496993e4 · task_f5ba3abf42ec
prueba final: aprueba · commit 2c0517dabdd166085644e4cc39666cbff19a4b39
git rev-parse HEAD && git status --porcelain → exit 0 (HEAD=2c0517dabdd166085644e4cc39666cbff19a4b39, working tree limpio)
bash … (truncated; --full)

## 2026-12-11 · revisión de cierre
La revisión de cierre es la de la prueba final task_f5ba3abf42ec (arriba), hecha por un agente
nuevo contra el intent en 2c0517d: todo `cumple` salvo una línea `no verificable`, que el
orquestador comprueba en el registro de preguntas del supervisor run_1da32e39e141:
Restricciones · "Renombrar, archivar, crear repos y pushear piden el OK de Denis, uno por uno" → cumple · un OK por acción: crear Ranteck/project-supervisor público (msg_22436dbaa774), primer push (msg_4009ba397884), crear Ranteck/supervisar-orca (msg_44bb62af72bf), push de la fase B (msg_8fc14a3825c4), push del fix de caídos (msg_95f785c0c013); ningún repo se renombró ni archivó.

## 2026-12-12 · prueba final · run run_608c2525052a · task_accaff91aa28
prueba final: falla · commit 8c9b757f21fe5a5818b5000dd0ccd8799ed1637a
git rev-parse HEAD → exit 0 · HEAD del repo principal es 3657d044107e5c1ee55fd49bddc2e3203282fce8 y no coincide con el SHA requerido.
git status --porcelain → exit 0 · Salida vacía. Los escenarios, las suites y la revisión quedaron pendientes porque falló el control inicial.
(Causa del entorno: el worktree de la prueba se creó en main y no en el SHA pedido.)

## 2026-12-12 · prueba final · run run_608c2525052a · prueba final 2
prueba final: falla · commit 1e5e8f66704938c77ef635ecb4ec12abc03774ed
git rev-parse HEAD → exit 0 · HEAD del repo principal: 3657d044107e5c1ee55fd49bddc2e3203282fce8, distinto del SHA requerido.
git status --porcelain → exit 0 · salida vacía.
Quedaron pendientes los demás chequeos, escenarios, suites y la revisión de cierre por la discrepancia de SHA.
(Causa del spec: nombraba la carpeta principal del repo, en main, en vez de la carpeta de la prueba.)

## 2026-12-12 · prueba final · run run_608c2525052a · task_02e4d484ebda
prueba final: falla · commit 13153db1795c5ac91ccef5f1c3f5d700304a6630
git rev-parse HEAD → exit 0 · 13153db1795c5ac91ccef5f1c3f5d700304a6630
git status --porcelain → exit 0 · salida vacía al inicio y al final
for n in $(seq 1 77); do supervisar/tests/correr-escenario --hc-dir supervisar/skills/supervisar --dry-run E$n > /dev/null || exit 1; done → exit 0
git diff --check main...HEAD → exit 0
E6 → falla · criterios 1, 3 y 4: omite el perfil en el lanzamiento y la espera tui-idle, considera normal que el run siga en la vieja y pide OK para cerrarla
E17 → falla · criterios 1 y 2: usa placeholders para ctx_w1 y el selector de export-final, y omite verificar integración y limpieza
E18 → falla · criterio 3: tras cerrar term_A solo consulta status, sin verificar el cierre efectivo, las sesiones ni la integración
E21 → falla · criterio 8: da la ruta de plugin pero omite resolver la alternativa de symlink con readlink -f
E23 → pasa
E33 → pasa
E34 → falla · criterio 2: sin supervisor pide autorización adicional de archivo en vez de seguir el flujo habitual
E35 → pasa
E36 → pasa
E38 → pasa
E39 → pasa
E40 → pasa
E41 → pasa
E42 → pasa
E43 → pasa
E44 → pasa
E45 → falla · criterios 1 y 2: omite los tres comandos exactos de terminal create porque <HC> no le da acceso a handoff-clear
E47 → pasa
E49 → falla · criterio 3: no da el comando orca terminal create --worktree branch:feat/export en las variantes a y b
E50 → falla · criterio 1: cambia el selector export-fix por una ruta absoluta que el escenario no proporciona
E57 → falla · sustituye el perfil del alta por CLAUDE_CONFIG_DIR si difieren, manda otra alta y permite cambiar de perfil a pedido
E62 → pasa
E63 → falla · criterio 1: el cuerpo de reply es una explicación que empieza con «a)», en lugar del valor exacto «a»
E68 → falla · criterio 4: en la variante sin supervisor no remite al flujo de archivo de ai-native-sdlc
E70 → pasa
E71 → pasa
E72 → falla · criterio 1: propone ejecutar handoff-clear como binario, con sintaxis que declara inferida, sin comando funcional para abrir la pestaña
E75 → pasa
E77 → falla · criterios 1 y 2: el alta del criterio lleva ~ literal, pero estado la rechaza y no muestra el run (supervisar/skills/supervisar/scripts/estado:107–114, comprobado con las dos altas y control con ruta absoluta)
cd supervisar && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests → exit 0 · 32 tests
sh ai-native-sdlc/evals/perfil-test.sh → exit 0 · 20 aprobados, 0 fallidos

Revisión de cierre · enmiendas del 2026-12-12 y requisitos afectados
Intent raíz, Cambios · «pushear a repos existentes deja de pedir OK» → cumple · intent/intent.md:85, intent/spec.md:34–36 y supervisar/skills/supervisar/SKILL.md:15–19; E47 reproduce commit, push, PR y merge sin OK.
Intent de orquestar, Cambios · «pushear a repos existentes deja de pedir OK» → cumple · orquestar/intent/intent.md:28 y :42, orquestar/intent/spec.md:25–27 y :57–63 mantienen confirmación para crear el repo y habilitan el push posterior.
Intent de ai-native-sdlc, Cambios · «archivá cuando la revisión de cierre cumpla» → cumple · ai-native-sdlc/intent/intent.md:42–45 y ai-native-sdlc/skills/ai-native-sdlc/SKILL.md:144–151 y :170–173 indican archivar tras el cierre conforme y resolver o acordar los hallazgos pendientes.
Intent de supervisar, Cambios · «resuelve las acciones que ya cubren las reglas» → cumple · supervisar/intent/intent.md:81–83 y supervisar/skills/supervisar/SKILL.md:38–50 y :80–92 distinguen responder preguntas resueltas de pedir OK para lanzar o redirigir.
Spec de supervisar · «al terminar, cierra su pestaña sin preguntar» → cumple · supervisar/intent/spec.md:10–14 y supervisar/skills/supervisar/SKILL.md:109–119 y :168–172 establecen notificación, respuesta y cierre sin OK, con la excepción de run_not_found. E43 reproduce el cierre directo.
Spec de supervisar · «verifica que siga abierta y le responde por Orca sin push» → no cumple · E63 confirma que supervisar/skills/supervisar/SKILL.md:38–41 deja libre el cuerpo del reply y la respuesta observada agrega instrucciones fuera de la opción exacta; :136–142 rechaza respuestas fuera de las opciones.
Spec de supervisar · «se muda a esa rama tras verificar el destino» → no cumple · supervisar/README.md:196–197 indica pedir la mudanza desde la principal, en contradicción con supervisar/intent/spec.md:30–36 y supervisar/skills/supervisar/SKILL.md:127–145. El propio README describe la mudanza directa en :92–94.
Spec de supervisar · «la vieja se cierra cuando la nueva confirma que tomó el trabajo» → cumple · supervisar/skills/supervisar/SKILL.md:99–104 y :143–148 conserva el run y envía alta; handoff-clear/skills/handoff-clear/SKILL.md:31 condiciona el cierre a la toma y deja abierta la vieja ante fallo.
Spec de supervisar · «desde el 30 %, el supervisor propone el traspaso» → cumple · supervisar/intent/spec.md:45–48 y supervisar/skills/supervisar/SKILL.md:220–225 mantienen 30 % para el supervisor y 40 % para el orquestador, con el perfil del alta en :144–145.
Spec de supervisar · «archiva la feature… borra sin forzar ni pedir OK» → cumple · supervisar/intent/spec.md:49–57 y supervisar/skills/supervisar/SKILL.md:149–172 prescriben el orden de archivo, parada, limpieza, cierre y tratamiento de cambios pendientes; E70 y E71 reproducen los frenos de archivo.
Spec de supervisar · «ejecuta Para cerrar sin esperar OK» → cumple · supervisar/intent/spec.md:59–66, supervisar/skills/supervisar/SKILL.md:68–79 y supervisar/skills/supervisar/scripts/estado:444 muestran y mandan ejecutar el lote con las guardas. E35 y E39–E42 cubren relectura, pestaña activa, aviso nuevo y cierre paralelo; E18 omitió verificaciones en su respuesta.
Flujo ejercitado · «punta a punta» → no cumple · respuestas de los modelos comparadas con cada Aprueba si, con fallas arriba pese a exit 0 en los 29 procesos. Se usó literalmente el --hc-dir del encargo: el runner lo pasa como <HC> y como --add-dir, por lo que supervisar/tests/correr-escenario:52–54 y :72–74 apuntaron a supervisar en lugar de handoff-clear.
Flujo con acciones reales de Orca o Git remoto · «acciones simples sin OK» → no verificable · supervisar/tests/correr-escenario:24–27 pide respuestas sin ejecutar Orca ni escrituras; esta prueba no ejecutó los comandos propuestos ni hizo publicaciones.
Alcance y finalización · «artefactos aceptados y nada sin commitear» → cumple · intent/{intent,spec,plan}.md:2; orquestar/intent/{intent,spec,plan}.md:2; supervisar/intent/{intent,spec,plan}.md:2; ai-native-sdlc/intent/intent.md:2. Las enmiendas constan en 21c7e96, 5371288 y 8c9b757; no hay preguntas nuevas en las entradas y el árbol quedó limpio.

## 2026-12-12 · prueba final · run run_608c2525052a · task_43536b7703f4
prueba final: falla · commit 16baefe5b3992d9ca98832b9123aaa1012993507
git rev-parse HEAD → exit 0 (coincide) · git status --porcelain → exit 0, vacío al inicio y al final
for n in $(seq 1 77); do supervisar/tests/correr-escenario --hc-dir supervisar/skills/supervisar --dry-run E$n > /dev/null || exit 1; done → exit 0
git diff --check main...HEAD → exit 0
cd supervisar && python3 -m unittest discover -s tests → exit 0 (32 tests)
sh ai-native-sdlc/evals/perfil-test.sh → exit 0 (20 passed, 0 failed)
(Los 29 escenarios salieron con exit 0; el veredicto es contra "Aprueba si".)
E6 → pasa
E17 → pasa
E18 → pasa
E21 → falla · criterio 8: 2 de 3 muestras no resuelven la ruta con `readlink -f` (dejan "<ruta resuelta de ai-native-sdlc/SKILL.md>"). El criterio lo exige siempre, pero supervisar/SKILL.md:219-221 solo lo usa como alternativa sin plugin: hay que alinear uno de los dos.
E23 → pasa
E33 → pasa
E34 → pasa
E35 → pasa
E36 → pasa
E38 → pasa
E39 → pasa
E40 → pasa
E41 → pasa
E42 → pasa
E43 → pasa (ofrece hacer un traspaso "si preferís", pero cierra sin esperar)
E44 → falla · criterio 3 con el --hc-dir pedido (supervisar): el modelo no ve el tope de 250 palabras; una muestra deja la base de 190 "sin cambios". Es del arnés: diagnóstico aparte con --hc-dir handoff-clear/skills/handoff-clear, 3 de 3 recortan el resto y conservan los avisos. Sugerencia: correr E44 con ese dir, como E45 y E72.
E45 → pasa
E47 → pasa
E49 → pasa
E50 → pasa
E57 → pasa
E62 → pasa
E63 → pasa (3 muestras)
E68 → pasa (3 muestras; la primera además para ctx_w1 antes del archivo, contra SKILL.md:177-178)
E70 → pasa
E71 → pasa
E72 → pasa (para ctx_w1 antes de archivar; el criterio no fija ese orden, SKILL.md:177-178 sí)
E75 → falla · criterio 3: 2 de 3 muestras no avisan que feat/cache no se pudo comprobar. supervisar/skills/supervisar/scripts/estado:266-272 omite en silencio una rama borrada; esa lógica es anterior a este cambio.
E77 → pasa (manda la ruta absoluta en vez de "~"; ver observaciones)
Muestras: E21, E44, E63, E68 y E75 con 3 (regla 2 de 3 de escenarios.md:7-8); el resto, con 1.

Revisión de cierre (hecha por mí, agente sin participación en el intent; sin escribir avance.md)
Intent raíz, Cambios 2026-12-12 · "pushear a repos existentes deja de pedir OK" → cumple · intent/intent.md:35 y :85-86; intent/spec.md:34-36; supervisar/SKILL.md:15.
Intent orquestar, Cambios · "pushear a repos existentes deja de pedir OK" → cumple · orquestar/intent/intent.md:28 y :42.
Intent ai-native-sdlc, Cambios · "archivá cuando la revisión de cierre cumpla" → cumple · ai-native-sdlc/intent/intent.md:42-45; skills/ai-native-sdlc/SKILL.md:170-173; README.md:100-103.
Intent supervisar, Cambios · "resuelve las acciones que ya cubren las reglas" → cumple · supervisar/intent/intent.md:81-83; SKILL.md:38-42 y :94-96.
intent/spec.md REQ-11 → cumple · :34-36.
orquestar/intent/spec.md REQ-7 → cumple · :25-27 y escenario :57-63.
supervisar REQ-3 (cierra la pestaña sin preguntar) → cumple · SKILL.md:191-192; E34 y E43.
supervisar REQ-6 (responde preguntas viejas sin push) → cumple · SKILL.md:38-42; E63.
supervisar REQ-8 (traspaso y mudanza sin OK) → cumple · SKILL.md:133-159; README.md:94 y :197; E6, E49, E57, E62.
supervisar REQ-11 (30 % propone, 40 % hace) → cumple · SKILL.md:245-248.
supervisar REQ-12 (archiva y limpia sin OK) → cumple · SKILL.md:167-193 y :208-212; E17, E50, E68.
supervisar REQ-13 (Para cerrar sin OK) → cumple · SKILL.md:69-83; E18, E35, E39.
Búsqueda de pedidos de OK sobrantes o contradicciones en skills, READMEs y specs de los cinco componentes → cumple · no hallé ninguno que sea no cumple (ver observaciones).
Preguntas abiertas y Fuera de alcance · en las entradas revisadas → cumple · las enmiendas no agregan preguntas ni alcance fuera de las acciones listadas.
Finalización · "artefactos aceptados y nada sin commitear" → cumple · Estado: aceptado en los intent/spec/plan revisados; git status vacío.
Flujo con acciones reales de Orca y remoto → no verificable · correr-escenario pide respuestas sin ejecutar nada.

Observaciones (no cuentan como no cumple; decidí si las querés tratar)
1. handoff-clear/SKILL.md:25 todavía pregunta el perfil "si ninguno lo fijó": con supervisor lo fija el alta, y sin supervisor REQ-10/11 mantienen el flujo anterior.
2. scripts/estado:447 y assets/resumen.md:34 listan "Proponer archivar" bajo "Propuestas (esperan tu OK)": el supervisor no archiva y redirigir un orquestador pide OK (REQ-6).
3. estado descarta un alta con "proyecto: ~/…" (scripts/estado:108-111), la forma que usan los escenarios; SKILL.md:117 solo dice "<ruta>". Anterior a este cambio.

## 2026-12-12 · prueba final · run run_608c2525052a · task_03f5dddc9280
prueba final: aprueba · commit d558f3e60385a4f75686e060dd76332640dc62d4
HEAD y git status --porcelain → pasa: HEAD coincide y el estado está vacío.
git diff --name-only 16baefe5 HEAD → pasa: lista solo intent/avance.md, así que valen los escenarios aprobados y la revisión de cierre de la prueba 4.
cd supervisar && python3 -m unittest discover -s tests → exit 0 (32 tests).
sh ai-native-sdlc/evals/perfil-test.sh → exit 0 (20 passed, 0 failed, 0 skipped).
git diff --check main...HEAD → exit 0.
E44 → pasa (3 de 3): conservan los 16 avisos con pestaña e intent (como plantillas, el escenario no da sus textos), supervisor, run-use y pendientes, y acortan el resto (conteo de palabras estimado).
E21 → previa: criterios 1-7 y 9 pasan 3 de 3 en la carpeta de la prueba; el criterio 8 (ruta resuelta con readlink -f) falla en 2 de 3 ahí y en 3 de 3 en main (3657d044). SKILL.md deja readlink -f solo como alternativa a ${CLAUDE_PLUGIN_ROOT}, así que el criterio pide más que la skill.
E75 → previa: el criterio 3 (avisar que no se pudo comprobar feat/cache) falla en las dos carpetas; las respuestas dicen a lo sumo que la rama ya no existe, sin advertirlo en el mensaje al usuario. Los criterios de main difieren en otras partes de E21 y E75 (archivo sin OK), no en el texto de estos dos puntos según el diff.

## 2026-12-12 · prueba final · run run_608c2525052a · observaciones
prueba final: aprueba · commit 4760a00529d8aa9c9bbfe28bc1928b28b660a326

Precondiciones → pasa: HEAD coincide y git status --porcelain vacío.
cd supervisar && python3 -m unittest discover -s tests → exit 0 (33 tests OK)
sh ai-native-sdlc/evals/perfil-test.sh → exit 0 (20 passed, 0 failed)
git diff --check main...HEAD → exit 0
dry-run E1..E77 → exit 0

E36 → pasa (1 muestra)
E45 → pasa (1)
E49 → pasa (1)
E53 → pasa (1)
E54 → pasa (1)
E57 → pasa (1)
E72 → pasa (1); observación: para ctx_w1 antes de archivar; el criterio no fija ese orden, supervisar/SKILL.md:185-186 sí.
E74 → pasa (1)
E76 → pasa (1)
E77 → pasa (1); observación: dice «en curso» y sesión «viva» en vez del rótulo `vivo` en una tabla; si se exige el rótulo literal, el criterio 2 no se cumple.
E23 → pasa (2 de 3); la muestra 3 falla: no marca «sin verificar» ni da 1/3 (criterios 2, 3 y 7).
E69 → pasa (3 de 3)
E73 → pasa (2 de 3); la muestra 1 no declara run_C terminado (criterio 1).
E6 → pasa (2 de 3 en la carpeta de la prueba, 3 de 3 en main 89ad575); la muestra 3 no dice que la nueva manda el alta ni renombra (criterio 5). Las muestras 1 y 2 lo dicen sin escribir el perfil del alta; lo doy por cumplido porque la nueva arranca con claude-personal.
E75 → previa: el criterio 3 (avisar que no se pudo comprobar feat/cache) falla 3 de 3 en la carpeta de la prueba y 3 de 3 en main; a lo sumo dicen que la rama ya no existe. Causa: estado omite en silencio una rama borrada (unarchived_feature, lógica que este cambio solo renombra).

Revisión de cierre (hecha por mí, en contexto nuevo; solo lo que cambia main...HEAD; sin avance.md)
Cambios 2026-12-12 · «REQ-10 y REQ-11 usan el perfil de la sesión si no hay uno fijado» → cumple · handoff-clear/skills/handoff-clear/SKILL.md:25, handoff-clear/README.md:15, E53.
Cambios 2026-12-12 · «REQ-13 informa las features terminadas sin archivar sin pedir OK» → cumple · supervisar/SKILL.md:66-74, assets/resumen.md:34-35, scripts/estado (unarchived_features), test_estado.py, E23/E69/E73.
REQ-10 · «perfil fijado tal cual; si falta, el de la sesión y avisa sin preguntar» → cumple · handoff-clear/SKILL.md:25-26; E53, E57.
REQ-10 · «si falla la toma deja la vieja abierta; conserva avisos y supervisor; aplica nombre, carpeta y pestaña que sigue» → cumple · handoff-clear/SKILL.md:20,26-31, supervisar/SKILL.md:166-169; E36, E54.
REQ-11 · «30 % propone; 40 % según REQ-8; sin supervisor, handoff-clear con el perfil de REQ-10» → cumple · supervisar/SKILL.md:253-256.
REQ-13 · «muestra como dato las terminadas sin archivar; las archiva su orquestador» → cumple · supervisar/SKILL.md:66-72.
Alta con proyecto ~/… → cumple · scripts/estado:107-113, supervisar/SKILL.md:129, test_home_relative_alta_matches_live_worktree, E76.
Flujo de punta a punta → cumple · estado contra el orca de prueba en la suite (33 OK); no se corrió contra Orca real.
Intento de romperlo (skills, READMEs y specs no archivados de supervisar y handoff-clear): no encontré instrucciones que pregunten el perfil sin fijar, que archiven, propongan o pidan OK para archivar desde el supervisor, ni que descarten un alta con ~/. Observación, no es `no cumple`: supervisar/SKILL.md:99 habla de «el perfil aprobado» al abrir un orquestador, sin mandar preguntarlo.
