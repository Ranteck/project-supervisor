# Avance: house-rules fuera del monorepo

## 2026-12-11 · prueba final · run run_9a2eca539a70 · task_8f1ee50ec86f

prueba final: falla · commit 189cdbf7da0521ef00ac16bbb87dd9ebf8a52360
repo /home/denis/Proyectos/house-rules · commit 14ef8e26aed91556bdf8ca8a6676c7132154319f
git rev-parse HEAD → exit 0 · SHA esperado
git status --porcelain → exit 0 · vacío
git -C /home/denis/Proyectos/house-rules rev-parse HEAD → exit 0 · SHA esperado
git -C /home/denis/Proyectos/house-rules status --porcelain → exit 0 · vacío
test ! -e house-rules && test ! -e ai-native-sdlc/AI-NATIVE-SDLC.md && test ! -e ai-native-sdlc/install.sh && ! grep -q 'house-rules' espejos.txt → exit 0
git -C /home/denis/Proyectos/house-rules fetch -q && git -C /home/denis/Proyectos/house-rules merge-base --is-ancestor 8d4e299 origin/main && test "$(git -C /home/denis/Proyectos/house-rules rev-parse origin/main)" = 14ef8e26aed91556bdf8ca8a6676c7132154319f → exit 0
test "$(git -C /home/denis/Proyectos/house-rules remote get-url origin)" = https://github.com/Ranteck/house-rules.git && test "$(git -C /home/denis/Proyectos/house-rules branch --show-current)" = main → exit 0
git show a16479b:ai-native-sdlc/AI-NATIVE-SDLC.md | cmp - /home/denis/Proyectos/house-rules/AI-NATIVE-SDLC.md → exit 0
git -C /home/denis/Proyectos/house-rules log --format=%B -1 -- AI-NATIVE-SDLC.md | grep -q 'a16479b' → exit 0
for p in ~/.claude ~/.claude-personal; do for f in HOUSE-RULES.md AI-NATIVE-SDLC.md; do case "$(readlink -f $p/$f)" in /home/denis/Proyectos/house-rules/$f) ;; *) exit 1;; esac; done; done → exit 0
git ls-remote https://github.com/Ranteck/house-rules refs/heads/main | grep -q ^14ef8e26aed91556bdf8ca8a6676c7132154319f → exit 0
Workflow de espejos → pasa · run 48873071981 success para el commit exacto, seis líneas push_aceptado y ninguna para house-rules
README raíz, ai-native-sdlc y house-rules → pasa · destinos locales existentes y README independiente sin aviso de espejo
Imports de ambos perfiles → pasa · ~/.claude/CLAUDE.md:2 y :3, ~/.claude-personal/CLAUDE.md:2 y :3
bash tests/readme.sh → exit 0
bash tests/espejos.sh → exit 0
bash tests/plugin.sh → exit 0
sh ai-native-sdlc/evals/perfil-test.sh → exit 0
sh /home/denis/Proyectos/house-rules/tests/install.sh → exit 0
Resultado esperado · "own repo, and AI-NATIVE-SDLC goes out too" → cumple · main local y público en 14ef8e2, ambas reglas publicadas y comparadas con las del clon.
Resultado esperado · "Los enlaces […] apuntan a ese clon" → cumple · readlink -f de los cuatro symlinks e imports de ambos perfiles.
Resultado esperado · "house-rules sale del workflow de espejos" → cumple · espejos.txt:2–7, run 48873071981 y skill conservada con espejo ai-native-sdlc.
Resultado esperado · "los README […] dicen dónde vive cada cosa" → cumple · README.md:35 y README de house-rules:5–10.
Resultado esperado · "El spec elige cómo" → cumple · spec.md:28–34 autoriza retirar el instalador del espejo, README público coincide con el blob local y documenta plugin más instalador externo en ai-native-sdlc/README.md:15–27.
Restricciones · "No se pierde historial" → cumple · 8d4e299 es ancestro de origin/main.
Restricciones · "ni estrellas" → no verificable · GitHub muestra el repo 1396508487 con 0 estrellas; no hay conteo previo en la evidencia de esta prueba.
Restricciones · "sale del workflow de espejos antes de editar el repo suelto" → no cumple · git log registra la edición de house-rules en 03c2e6c (17:43:46 -03) y 14ef8e2 (17:44:39 -03), antes de quitar el espejo en 480d0ab (17:45:32 -03). El plan aceptado permite las ediciones locales en paralelo y exige el orden para publicar. El estado final y el workflow son correctos; las horas de commit no prueban el orden de los pushes.
Restricciones · "los enlaces se cambian a un archivo ya existente" → no verificable · cuatro destinos válidos e imports presentes ahora; no se observó el instante del reemplazo ni se abrieron sesiones nuevas.
Restricciones · "piden OK de Denis" → no verificable · los estados Git y de perfiles no acreditan las aprobaciones individuales.
Restricciones · "No tocar supervisar-orca/ ni supervisar/" → cumple · git diff a16479b..HEAD vacío bajo ambas rutas.
Fuera de alcance · "Partir el marketplace […] o hacer de las reglas un plugin" → cumple · git diff a16479b..HEAD sin cambios de manifiestos.
Fuera de alcance · "Cambiar el contenido de las reglas" → cumple · cmp de ambos archivos contra sus originales del monorepo.
Preguntas abiertas · "Ninguna" → cumple · intent aceptado sin preguntas pendientes.
Flujo · "instala […] desde GitHub" → cumple · espejo con README actualizado, ambas reglas descargadas del commit público idénticas al clon, suite del instalador con perfil temporal y hook real emite el intent raíz y lista la feature.
Finalización · "artefactos aceptados, plan hecho y nada sin commitear" → no verificable · intent, spec y plan aceptados, ambos estados limpios tras las suites; quedan sin corroborar sesiones nuevas y orden de publicación.


## 2026-12-11 · prueba final · run run_9a2eca539a70 · task_48f42e05a3d8

prueba final: aprueba · commit 5925ecd450301a4ccc6297667a0b82d2be0ec6a0
repo /home/denis/Proyectos/house-rules · commit 14ef8e26aed91556bdf8ca8a6676c7132154319f
git rev-parse HEAD → exit 0 (SHA esperado)
git status --porcelain → exit 0 (vacío)
git -C /home/denis/Proyectos/house-rules rev-parse HEAD → exit 0 (SHA esperado)
git -C /home/denis/Proyectos/house-rules status --porcelain → exit 0 (vacío)
test ! -e house-rules && test ! -e ai-native-sdlc/AI-NATIVE-SDLC.md && test ! -e ai-native-sdlc/install.sh && ! grep -q 'house-rules' espejos.txt → exit 0
git -C /home/denis/Proyectos/house-rules fetch -q && git -C /home/denis/Proyectos/house-rules merge-base --is-ancestor 8d4e299 origin/main && test "$(git -C /home/denis/Proyectos/house-rules rev-parse origin/main)" = 14ef8e26aed91556bdf8ca8a6676c7132154319f → exit 0
test "$(git -C /home/denis/Proyectos/house-rules remote get-url origin)" = https://github.com/Ranteck/house-rules.git && test "$(git -C /home/denis/Proyectos/house-rules branch --show-current)" = main → exit 0
git show a16479b:ai-native-sdlc/AI-NATIVE-SDLC.md | cmp - /home/denis/Proyectos/house-rules/AI-NATIVE-SDLC.md → exit 0
git -C /home/denis/Proyectos/house-rules log --format=%B -1 -- AI-NATIVE-SDLC.md | grep -q 'a16479b' → exit 0
for p in ~/.claude ~/.claude-personal; do for f in HOUSE-RULES.md AI-NATIVE-SDLC.md; do case "$(readlink -f $p/$f)" in /home/denis/Proyectos/house-rules/$f) ;; *) exit 1;; esac; done; done → exit 0
git ls-remote https://github.com/Ranteck/house-rules refs/heads/main | grep -q ^14ef8e26aed91556bdf8ca8a6676c7132154319f → exit 0
bash tests/readme.sh → exit 0
bash tests/espejos.sh → exit 0
bash tests/plugin.sh → exit 0
sh ai-native-sdlc/evals/perfil-test.sh → exit 0
sh /home/denis/Proyectos/house-rules/tests/install.sh → exit 0
Orden de publicación → pasa · 2026-12-11 UTC: 20:50:51 push monorepo 189cdbf < 20:51:13 cierre del run 48873071981 < 20:51:29 push house-rules 14ef8e2.
Run de espejos → pasa · 48873071981, success en 189cdbf7da0521ef00ac16bbb87dd9ebf8a52360. El log confirma orquestar, ai-native-sdlc, jam-noctura, supervisar, handoff-clear y supervisar-orca, sin house-rules.
README de ambos repos y ai-native-sdlc → pasa · referencias locales verificadas; el README de house-rules documenta las dos reglas y el instalador propio, sin presentarlo como espejo.
Imports en los dos CLAUDE.md → pasa · líneas 2 y 3 de cada perfil, con los destinos legibles.
Resultado esperado · "repo principal de las reglas" → cumple · origin/main y HEAD coinciden en 14ef8e2; ambos archivos viven en el clon y el historial incluye 8d4e299.
Resultado esperado · "Los enlaces […] apuntan a ese clon" → cumple · readlink -f verifica los cuatro destinos.
Resultado esperado · "salen del monorepo […] la skill […] sigue […] con su espejo" → cumple · rutas retiradas, espejos.txt y log del run 48873071981.
Resultado esperado · "los README […] dicen dónde vive cada cosa" → cumple · README.md:33 del monorepo y README.md:5 de house-rules; ai-native-sdlc/README.md:13 documenta la instalación.
Resultado esperado · "evalúa si install.sh sigue haciendo falta" → cumple · spec.md:30 y :68 registran el retiro y la aceptación del plugin completo; ai-native-sdlc/README.md:13-27 documenta plugin más instalador de reglas; .claude-plugin/plugin.json:32 registra el hook.
Restricciones · "No se pierde historial ni estrellas" → cumple para el historial · 8d4e299 es ancestro de origin/main.
Restricciones · "ni estrellas" → no verificable · GitHub informa 0 estrellas actualmente en Ranteck/house-rules; falta un conteo anterior comparable.
Restricciones · "sale del workflow […] antes de publicar" → cumple · reflogs y run confirman 20:50:51 < 20:51:13 < 20:51:29 UTC.
Restricciones · "Las reglas nunca quedan sin cargar" → cumple para los perfiles actuales · ambos imports resuelven a archivos legibles.
Restricciones · "los enlaces se cambian a un archivo ya existente" → no verificable · los symlinks y el historial Git no acreditan cada transición del perfil.
Restricciones · "piden OK de Denis" → no verificable · los estados de Git y los perfiles no acreditan cada aprobación individual.
Restricciones · "No tocar supervisar-orca/ ni supervisar/" → cumple · git diff 7cfbd36..HEAD en esas rutas está vacío.
Cambios · "antes de publicar cambios en el repo suelto" → cumple · run sin house-rules finalizado 16 s antes del push del repo suelto.
Fuera de alcance · "Partir el marketplace […] o hacer […] un plugin" → cumple · .claude-plugin sin cambios y house-rules incorpora regla, docs e instalador con sus pruebas.
Fuera de alcance · "Cambiar el contenido de las reglas" → cumple · cmp exacto de AI-NATIVE-SDLC.md contra a16479b; git diff 8d4e299..HEAD de HOUSE-RULES.md vacío.
Preguntas abiertas · "Ninguna" → cumple · intent sin preguntas y decisión de instalación aceptada en spec.md:68.
Flujo · "instala las reglas" → cumple · tests/install.sh ejercita el instalador dos veces en perfil temporal, verifica imports, symlinks y fallas sin cambios parciales; los perfiles reales se inspeccionaron sin editarlos.
Finalización · "plan hecho y nada sin commitear" → cumple · intent, spec y plan aceptados, cinco pasos contrastados con archivos, suites y publicación; ambos estados vacíos al cierre.
Sesiones reales de Claude → no verificable · evals/run.sh quedó fuera de la prueba por instrucción expresa.
