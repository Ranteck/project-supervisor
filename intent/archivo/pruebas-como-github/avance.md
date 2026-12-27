# Avance: pruebas-como-github

## 2026-12-27 · traspaso · sesión bfd97451-8181-4efb-a76b-7bfed13b93a8
- **Hecho:** intent (`msg_c55e55ac41d8`), spec (`msg_e70e0a7a674b`) y plan con los cuatro textos (`msg_49df33274bb0`)
  aceptados por Denis. Pasos creados en `run_fe44c63bf05e`: 1 `task_4e4e0e656ca8`, 2 `task_e7b751a74798`,
  3 `task_6587ea33108c`, 4 `task_83062bea75d4`. Ningún worker lanzado; ningún código tocado; la rama no se pusheó.
- **Medido** con `PATH=<carpeta con un orca que anota>:/usr/bin:/bin HOME=<vacía> GIT_CONFIG_GLOBAL=/dev/null
  GIT_CONFIG_SYSTEM=/dev/null python3 tests/ci.py <archivo>`, sobre `c1b18fdd` más el intent:
  - los 58 archivos `test_*.py` pasan; los más lentos, `intent/archivo/menos-tokens/test_configurar.py` (259 s) y
    `supervisar/tests/test_estado.py` (123 s). Siete de los ocho scripts de shell pasan en menos de 5 s;
  - solo dos tests llaman al `orca` del PATH: `test_req2_otros_errores_orca_siguen_saliendo_con_1` (`test_responder.py`,
    `orchestration reply`) y uno de `test_telegram.py` (`bot chats`), que por la llamada es
    `test_telegram_pregunta_por_cada_externo_activado_desde_telegram`: **sin confirmar** corriéndolo solo;
  - en `cb6de2c3` fallan los cinco tests de aquel rojo; en `6465c1f5`, `test_parser_avance_real_en_intent_archivo`.
- **Por qué se escapan:** el de responder le saca el permiso de ejecución a su `orca` falso y la búsqueda sigue en el resto del
  PATH; el de telegram usa el script `canal` real sin poner su `orca` falso en el PATH.
- **Descartado:** fijar `PATH=/usr/bin:/bin` dentro de `tests/ci.py`, porque en GitHub el Python con PyYAML está en otra carpeta;
  va un `orca` que anota y falla, primero en el PATH. Bloquear el push al archivar, porque obliga a cambiar `freno` en todos los
  repos (Concerns del spec).
- **`tests/espejos.sh`:** pasa en el entorno limpio (554 s) y en el de la PC (556 s), corridos a la vez; en GitHub tarda unos 6
  minutos. Es la parte más larga: lanzarla sola, en segundo plano, a la par del resto.
- **Cruce:** `fix/tope-skill` pone 43.000 bytes de tope a `supervisar/SKILL.md`, no está en `main` y la skill ya pesa 43.137.
- **Al correr tests sueltos** con `python3 -m unittest` queda un `__pycache__` en `supervisar/skills/supervisar/scripts/`: borrarlo.
- **Lo próximo:** lanzar a la vez los workers de los pasos 1 y 2. Pedirle al supervisor el turno de `main` antes de `freno pedir`.

## 2026-12-27 · pasos 1 a 3
- **Hecho:** paso 1 `e88903d2`, paso 2 `f2b6b330`, arreglos del paso 3 `f002349c`.
- **Los dos rojos, repetidos en la PC** con el `tests/ci.py` nuevo (de `631c5bab`): en `cb6de2c3` fallan los cinco tests (uno de
  `test_traza.py`, cuatro de `test_adversarial.py`); en `6465c1f5`, `test_parser_avance_real_en_intent_archivo`. En `c1b18fdd`, los
  dos tests que llamaban a `orca` dan rojo con el archivo y la llamada.
- **Revisión** (`r_5ebd990b43ad`, `r_22daccae5e34`): Codex rechazó, Antigravity aprobó con cambios. Arreglado: procesos que quedaban
  vivos y llegaban al Orca real, identidad que git arma con el nombre de la máquina, ruta de Python con espacios, `BASH_ENV`,
  `OTEL_*`, tokens de GitHub y agente de SSH.
- **Riesgos aceptados:** no se anota una llamada hecha en un sandbox sin `/tmp` escribible (tampoco llega al Orca real) ni la de un
  test que reemplaza el `PATH` entero o abre otra sesión con `setsid`; una llamada asíncrona o de un caso importado puede quedar a
  nombre de otro test.
- **Costo:** `test_uv_runs_offline_from_the_host_cache_without_modifying_it` se saltea también en la PC: necesita la caché de `uv`.

## 2026-12-27 · última revisión, antes de la prueba final
`/pr-review-toolkit:review-pr tests errors comments types` sobre `c1b18fdd..a96f2454` (`r_003d356dbd6a`): nada crítico ni importante,
seis sugerencias menores y ningún arreglo. Dos quedan como riesgo aceptado: una llamada a `orca` lanzada como última acción y sin
esperarla puede morir antes de anotarse (no llega al Orca real); con una carpeta temporal que no permite ejecutar, el `orca` falso no
arranca y la llamada sigue hasta el real.

Sobre la prueba final de abajo: Sonnet (`ctx_080c02b7ad85`). Comprobado por el orquestador: otra corrida completa sobre `f002349c` (67 archivos, 1822 pruebas, verde),
los tres ensayos, y `chequeos` 52121412763 en verde. El punto «no verificable» queda resuelto: la revisión que no encontró es
esta, hecha antes de la prueba y sin arreglos, pero anotada después.

## 2026-12-27 · prueba final · run run_fe44c63bf05e · task_fbfcd3c554bc

prueba final: aprueba · commit a96f2454c7eb33b3edbf76bc358fd7f7e11ed215
git rev-parse HEAD + git status --porcelain (antes de probar) → exit 0, SHA esperado y estado vacío
nivel → exit 0, foco (intent aceptado el 2026-12-26, después del último cambio a foco: sin firma verificar)
grafos → exit 0, al_dia
python3 tests/ci.py tests/test_ci.py tests/test_ci_adversario.py supervisar/tests/test_skill.py supervisar/tests/test_responder.py supervisar/tests/test_telegram.py → exit 0 (177 corridas, 0 salteadas)
gh run list --commit a96f2454… --workflow chequeos → exit 0, success (run 52121412763)
Escenario cb6de2c3 → pasa: exit 1 (esperado), cinco tests «falló» (1 de traza, 4 de adversarial), además de las líneas de llamadas a orca
Escenario 6465c1f5 → pasa: exit 1 (esperado), test_parser_avance_real_en_intent_archivo
Escenario c1b18fdd → pasa: exit 1 (esperado), dos llamadas a orca con archivo, test y argumentos
Escenario árbol temporal → pasa: el test que llama a orca y pasa da rojo (exit 1, esperado); el que trae su orca simulado da verde (exit 0)
Escenario cuatro textos → pasa: los cuatro están palabra por palabra (espacios normalizados) y sin comandos ni rutas propias del repo
Entrega: cinco campos completos; git fetch + git merge-base --is-ancestor origin/main HEAD → exit 0; pasos 1 a 3 con tarea completed en run_fe44c63bf05e; chequeos verde → pasa
Suites: 67 de 67 archivos, 1822 pruebas y scripts corridos, 4 salteadas (fnm y uv no instalados; Graphify y CodeGraph reales requeridos), 0 fallas; las excluidas de tests/ci-exclusiones.txt quedan sin correr, como en el pipeline. Aislado con HOME vacía, config de git en /dev/null y PATH sin las herramientas de la PC. __pycache__ y worktrees propios borrados.
python3 tests/ci.py ai-native-sdlc/tests/test_deuda_adversario.py → exit 0
python3 tests/ci.py ai-native-sdlc/tests/test_load_intent.py → exit 0
python3 tests/ci.py ai-native-sdlc/tests/test_deuda.py → exit 0
python3 tests/ci.py ai-native-sdlc/tests/test_skill.py → exit 0
python3 tests/ci.py handoff-clear/tests/test_medida.py → exit 0
python3 tests/ci.py intent/archivo/menos-tokens/test_medir.py → exit 0
python3 tests/ci.py handoff-clear/tests/test_contexto.sh → exit 0
python3 tests/ci.py intent/preguntas-al-panel/test_medir.py → exit 0
python3 tests/ci.py jam-noctura/skills/despertador-limite/scripts/cron-despertar.test.sh → exit 0
python3 tests/ci.py jam-noctura/tests/test_informe.py → exit 0
python3 tests/ci.py orquestar/tests/check.sh → exit 0
python3 tests/ci.py ai-native-sdlc/evals/perfil-test.sh → exit 0
python3 tests/ci.py jam-noctura/skills/apagado-seguro/scripts/quien-trabaja.test.sh → exit 0
python3 tests/ci.py supervisar/tests/test_adversarial.py → exit 0
python3 tests/ci.py supervisar/tests/test_adversario_arreglos.py → exit 0
python3 tests/ci.py supervisar/tests/test_adversario_linea.py → exit 0
python3 tests/ci.py supervisar/tests/test_adversario_espera.py → exit 0
python3 tests/ci.py supervisar/tests/test_adversario_pestanas.py → exit 0
python3 tests/ci.py supervisar/tests/test_adversario_reabrir.py → exit 0
python3 tests/ci.py supervisar/tests/test_adversario_regresiones.py → exit 0
python3 tests/ci.py supervisar/tests/test_adversario_pestania_cerrada.py → exit 0
python3 tests/ci.py supervisar/tests/test_adversario_suspendidos.py → exit 0
python3 tests/ci.py supervisar/tests/test_adversario_telemetria.py → exit 0
python3 tests/ci.py supervisar/tests/test_adversario_valor_tokens.py → exit 0
python3 tests/ci.py supervisar/tests/test_agy_uso.py → exit 0
python3 tests/ci.py supervisar/tests/test_avisos.py → exit 0
python3 tests/ci.py supervisar/tests/test_adversario_conjunto.py → exit 0
python3 tests/ci.py supervisar/tests/test_adversario_ya_respondida.py → exit 0
python3 tests/ci.py supervisar/tests/test_canal.py → exit 0
python3 tests/ci.py supervisar/tests/test_colector.py → exit 0
python3 tests/ci.py supervisar/tests/test_control.py → exit 0
python3 tests/ci.py supervisar/tests/test_cierre.py → exit 0
python3 tests/ci.py supervisar/tests/test_despachos.py → exit 0
python3 tests/ci.py supervisar/tests/test_estado_deuda_adversario.py → exit 0
python3 tests/ci.py supervisar/tests/test_estado_propiedades.py → exit 0
python3 tests/ci.py supervisar/tests/test_correr_escenario.py → exit 0
python3 tests/ci.py supervisar/tests/test_genai.py → exit 0
python3 tests/ci.py supervisar/tests/test_grafos.py → exit 0
python3 tests/ci.py supervisar/tests/test_catalogo.py → exit 0
python3 tests/ci.py supervisar/tests/test_hallazgo.py → exit 0
python3 tests/ci.py supervisar/tests/test_leer_cuotas.py → exit 0
python3 tests/ci.py supervisar/tests/test_medidas.py → exit 0
python3 tests/ci.py supervisar/tests/test_firma.py → exit 0
python3 tests/ci.py supervisar/tests/test_nivel.py → exit 0
python3 tests/ci.py supervisar/tests/test_metricas.py → exit 0
python3 tests/ci.py supervisar/tests/test_reconocer.py → exit 0
python3 tests/ci.py supervisar/tests/test_probar_frenos.py → exit 0
python3 tests/ci.py supervisar/tests/test_aislado.py → exit 0
python3 tests/ci.py supervisar/tests/test_repartir.py → exit 0
python3 tests/ci.py supervisar/tests/test_sin_mandar_adversario.py → exit 0
python3 tests/ci.py supervisar/tests/test_freno.py → exit 0
python3 tests/ci.py supervisar/tests/test_skill.py → exit 0
python3 tests/ci.py supervisar/tests/test_responder.py → exit 0
python3 tests/ci.py supervisar/tests/test_telegram.py → exit 0
python3 tests/ci.py supervisar/tests/test_sin_mandar_adversario_arreglo.py → exit 0
python3 tests/ci.py tests/plugin.sh → exit 0
python3 tests/ci.py tests/readme.sh → exit 0
python3 tests/ci.py tests/supervisar-orca-copia.sh → exit 0
python3 tests/ci.py supervisar/tests/test_estado.py → exit 0
python3 tests/ci.py supervisar/tests/test_guardia.py → exit 0
python3 tests/ci.py supervisar/tests/test_sin_mandar.py → exit 0
python3 tests/ci.py supervisar/tests/test_traza.py → exit 0
python3 tests/ci.py tests/test_ci_adversario.py → exit 0
python3 tests/ci.py tests/test_ci.py → exit 0
python3 tests/ci.py supervisar/tests/test_traspaso.py → exit 0
python3 tests/ci.py intent/archivo/menos-tokens/test_configurar.py → exit 0
python3 tests/ci.py tests/espejos.sh → exit 0

Revisión de cierre (hecha por este worker, contra intent.md):
Resultado esperado · "Un test que depende de algo que GitHub no tiene falla en la prueba final" → cumple · escenario cb6de2c3 en la PC y tests/test_ci.py verde
Resultado esperado · "Un trabajo archivado que rompe un test se ve en la PC antes del push" → cumple · escenario 6465c1f5 rojo en la PC; la corrida tras archivar está en ai-native-sdlc SKILL.md, supervisar SKILL.md y segundo-plano.md (es regla escrita, no control)
Resultado esperado · "Ningún test llega al Orca real" → cumple · suite verde con el orca falso primero y sin el real en PATH; los tests que reemplazan PATH usan carpetas propias o /usr/bin:/bin, donde no hay orca; quedan los riesgos aceptados de avance.md
Resultado esperado · "Medida: los dos rojos fallan en la PC antes del push" → cumple · escenarios cb6de2c3 y 6465c1f5
Restricciones · "ese texto te lo muestro antes de aplicarlo" → cumple · textos del plan aceptado (msg_49df33274bb0 en avance.md) iguales a los aplicados
Restricciones · "Primero un control o un test" → cumple · control en tests/ci.py; regla escrita solo para el archivo
Restricciones · "Se corren todas las pruebas, sin recortes, en partes paralelas" → cumple · texto en prueba-final.md y esta corrida
Restricciones · "Las instrucciones de las skills sirven en cualquier repo" → cumple · los cuatro textos no nombran nada de este repo
Cambios · "2026-12-27: Denis lo aceptó como está" → cumple · Estado: aceptado
Fuera de alcance · estado/supervisar-orca, copiar el sistema de GitHub, bloquear el merge → cumple · el diff contra origin/main no los toca
Preguntas abiertas · "Ninguna" → cumple · intent.md
Finalización · intent, spec y plan aceptados, pasos 1 a 3 hechos, nada sin commitear → cumple · cabeceras y git status vacío
Finalización · paso 4, /pr-review-toolkit:review-pr antes de la prueba final → no verificable · no encontré registro en avance.md, en las transcripciones del orquestador ni como tarea completada; si no se corrió y trae arreglos, esta prueba vale solo para a96f2454
Flujo · repetir los dos rojos y la llamada a orca → cumple · escenarios de arriba

## 2026-12-27 · entrega
- **Integrado y publicado** con OK de Denis (`msg_05ca59fa15d6`, `msg_4d7b85fb10af`): previo `c1b18fdd`, nuevo `8e47bdf8`.
- **Después del merge:** plugin actualizado a `8e47bdf8603b`, que usan los dos perfiles, con los cuatro textos adentro; avisados los
  orquestadores vivos (`aviso-frenada`, `preguntas-al-panel`).
- **Comprobación:** `espejos` 52127461947 en verde. `chequeos` 52127461897 en `main`: en verde, 1822 pruebas, 13 excluidas y 4 salteadas.
- **Al archivar**, antes del push, `test_parser_avance_real_en_intent_archivo` dio rojo en la PC con este mismo archivo: había una nota
  entre el título de la prueba final y su primera línea. Se movió la nota; el test no cambió.

## 2026-12-27 · traspaso · sesión 53d4d4ff-becd-4f81-81e5-dbd19cfc3bea
- **Hecho:** `main` publicado en `8e47bdf8`, plugin actualizado, workers parados, sus worktrees y ramas borrados. La carpeta ya está en
  `intent/archivo/`, commiteada en `feat/pruebas-como-github` (`29fed1f4` y este registro) y sin pushear.
- **Decidido:** los textos de las skills no se tocan; las sugerencias menores de la última revisión no se aplican. `CHANGELOG`, deuda y
  release de `supervisar-orca`: nada que hacer.
- **Falta, en este orden:** `chequeos` 52127461897 en verde y anotado en «entrega»; corrida completa sobre ese commit; llevar `main` por
  fast-forward y push; devolver el turno de `main`; mirar los `chequeos` del archivo; borrar la rama remota y el worktree; `cierre:`.
- **Señal para volver atrás:** si `chequeos` falla en `main` por el entorno nuevo, deshacer según el plan y preguntar, sin archivar.
- **Preguntas abiertas:** ninguna. Turno de `main`: lo tiene este intent (`msg_c6b888ac9f73`); `aviso-frenada` lo espera.
