# Avance: arreglos de la auditoría del panel

## 2026-12-19 · implementación y revisiones · run run_6b450bbc22eb
- Pasos: panel `5c3010d` (002), `88141e4` (001), `2e53798` (004); README y ajustes `3080b94` (003); catálogo `83f0931`.
- `003` contra el código: `workspace:write` lo usa `terminal.focus` (`supervisar-orca/src/worker.ts:606`), de «Ir a la pestaña».
- `/code-review medium` y `pr-review-toolkit` (tests y comentarios; sin tipos ni manejo de errores en el diff): nada importante.
- Adversario: aprobado. Riesgos aceptados, todos menores: un alta con la ruta mal escrita (`intent/a//b/intent.md`) deja el
  nombre del caído con esa barra; la descripción de «Umbral de espera» no dice que algunos avisos salen sin esperar; el plural
  «2 no se reenviaron» y el orden del intent en los caídos no tienen test en el repo (la prueba final comprobó los dos).

## 2026-12-19 · prueba final · run run_6b450bbc22eb · task_5a0aba1eff98
prueba final: aprueba · commit 49a754d5cf00278ce454db49c61bed278e2724af
HEAD y status inicial/final → pasa (SHA fijado, limpio)
grafos → exit 0 (ambos índices creados)
orca plugin validate supervisar-orca → exit 0
orca plugin check supervisar-orca --json → exit 0
orca plugin test supervisar-orca → exit 0
python3 -B -m unittest discover -s supervisar/tests -p test_catalogo.py → exit 0
orca plugin release-entry supervisar-orca --json → exit 0
git subtree split --quiet --prefix=supervisar-orca HEAD → exit 0
bash tests/plugin.sh → exit 0
bash tests/supervisar-orca-copia.sh → exit 0
python3 -B -m unittest discover -s ai-native-sdlc/tests → exit 0
python3 -B -m unittest discover -s intent/menos-tokens → exit 0
python3 -B -m unittest discover -s supervisar/tests → exit 0
bash tests/espejos.sh → exit 0
bash tests/readme.sh → exit 0
contentHash y commit del catálogo → pasa (aad4e073524145b638f7fa5ca5bafa1aa881c0f95ade09005e77a65890f8e4a9 / d6c03efeb70fe9bf2912424a4b855a5b42c3c1ee)
orca plugin test (copia temporal externa, independent.test.tsx) → exit 0 (15/15 renders propios)
001 bot apagado sin Acciones ni botón → pasa
001 bot prendido con Acciones y Reiniciar chat del bot → pasa
001 1 anterior a Telegram, singular → pasa
001 2 anteriores al bot de Orca → pasa
001 cantidad desconocida, Telegram → pasa
001 1 no se reenvió → pasa
001 2 no se reenviaron → pasa
002 primera línea intent menu-canales y raíz Proyecto, preguntas y datos después → pasa
003 versión Orca 1.4.306, coincide con engines → pasa
003 README incluye canal y existe canal/canales.py → pasa
003 README Sacar sin avisar, render y acción → pasa
003 workspace:write documentado, terminal.focus en worker y commit 92dbb29 → pasa
003 tres descripciones en manifiesto, dryRun explica que no manda avisos → pasa (interpretación en configuración instalada pendiente)
004 1 plegada, 3 plegadas, ninguna cuando desplegadas, muted sm; título Te necesitan 2 → pasa
004 nombres Diálogo en la PC, Telegram y Sin avisos → pasa
001 No tocar → pasa (diff solo texto, posición del título y no altera channelLabels, switches, error, Pendientes, borde ni contexto)
002 No tocar → pasa (solo inserta Text; datos, plegable y ausencia de retomar intactos)
003 No tocar → pasa (comparación JSON: permisos y dryRun=true iguales)
004 No tocar → pasa (diff conserva título y estado vacío; vigia-worker.ts sin cambios)
Entrega y vuelta atrás → pasa (cinco campos en plan.md:17-22; catálogo, test_catalogo exit 0 y hashes coincidentes; deshacer detallado en CLAUDE.md:19)
Resultado esperado · "Los hallazgos de los planes 001 a 004 ... arreglados" → cumple · 15/15 renders propios, diff, README:5,7,13,56 y orca-plugin.json:24-28.
Resultado esperado · "instalados en Orca" → no verificable · update/restart, hash instalado, capturas y configuración gráfica se verifican después del merge.
Restricciones · "Solo lo que dicen los cuatro planes" → cumple · diff 64512c4..HEAD limitado a los cuatro planes, intent/plan, panel/test, README, manifiesto y catálogo.
Restricciones · "No cambian el valor de dryRun, los permisos, el título ni la barra de estado" → cumple · manifiesto comparado con base, panel.tsx:830-833 y vigia-worker.ts:122-127 intactos.
Restricciones · "Se respetan las decisiones aprobadas que cada plan nombra en No tocar" → cumple · cuatro revisiones del diff arriba.
Fuera de alcance · "Funciones nuevas del panel ... y los canales pausados" → cumple · diff sin nuevos controles ni cambios en lógica de canales.
Preguntas abiertas y cambios → cumple · intent sin preguntas abiertas ni enmiendas.
Flujo · abrir pregunta, seleccionar respuesta y volver a lista → cumple · render independiente con host simulado, request responder verificada (project, msg_id, body) y regreso a Pendientes; prueba real en Orca pendiente.
Finalización · artefactos aceptados, implementación commiteada y worktree limpio → cumple · intent, 4 planes que cumplen función de spec y plan general aceptados, SHA fijado, status vacío; entrega posmerge no verificable.
Salidas: /tmp/pa-final-logs (376/376 tests Orca; 418 unittest supervisar, 10 fallos esperados; 26 SDLC; 31 menos-tokens). Revisión hecha personalmente según encargo, sin cambios en repo ni avance.md.

## 2026-12-19 · merge y pasos posteriores
- Lo no verificable («instalados en Orca») se aceptó para después del merge (`msg_bcc18a83e28b`, `a`). Merge directo a `main`: `<previo>` `64512c4`, `<nuevo>` `e4e29ac`.
- `orca plugin update` y `restart` de `local.supervisar-orca`: el `contentHash` instalado es el del catálogo (`aad4e073…`).
- Captura con `orca plugin shot … --width 390`: el panel abre, lista las preguntas y muestra «Te necesitan 2», «3 plegadas» y «Avisos por: Diálogo en la PC».
- La primera lectura tras el reinicio salió `degraded` (`terminal_close_failed`); la siguiente, 16 s después, `success`.
- Sin captura del menú ni del caído (`msg_d9f1f11c2ebd`, `b`): valen los renders de la prueba final. No se miraron en Orca instalado
  el menú, el nombre del caído ni las descripciones de los tres ajustes en Configuración, y no se probó responder desde el panel nuevo.
- Limpieza: borrados `pa-final` y `pa-adversario` con sus ramas.
