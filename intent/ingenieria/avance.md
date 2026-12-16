
## 2026-12-16 · prueba final · run run_19781f95be88 · task_709f6595c176
prueba final: falla · commit 380a4483c7ebd7c4b508c87afaa71d946a59b14a
Repo /home/denis/Proyectos/project-supervisor: HEAD es 473aace4b48c41a0bf6466e7d8da405064ff4295, no el SHA indicado, y git status --porcelain no sale vacío (?? .codegraph/). Por la regla de precondición no corrí ningún comando, escenario, suite ni revisión. El worktree /home/denis/orca/workspaces/project-supervisor/seagrass sí está en 380a448 con estado limpio.
causa: la plantilla dice «repo principal» sin aclarar que es la carpeta donde arranca el worker · cambio: `assets/prueba-final.md` lo dice explícitamente

## 2026-12-16 · prueba final · run run_19781f95be88 · task_96028fe418f0
prueba final: aprueba · commit 46cef84f3f1eb2760e6168489aa911e4b1e205d6
bash tests/supervisar-orca-copia.sh → exit 0
bash tests/plugin.sh → exit 0
python3 -m unittest supervisar/tests/test_catalogo.py → exit 0
grep REQ-9 (plugin engineering|engineering@) → exit 0
python3 -m unittest discover ai-native-sdlc/tests → exit 0 (24 tests)
python3 -m unittest discover supervisar/tests → exit 0 (242 tests, 8 expected failures)
E83 → pasa (3/3)
E84 → pasa (3/3)
E85 → pasa (3/3)
E86 → pasa (3/3)
E87 → pasa (3/3)
E88 → pasa (3/3)
Entrega: plan.md tiene ## Entrega y vuelta atrás con los cinco campos completos → cumple; paso previo (traer main y re-fijar release): origin/main es ancestro de HEAD y test_catalogo.py + supervisar-orca-copia.sh salen 0 → cumple
Revisión · Resultado esperado "checklist de entrega con rollback" → cumple · supervisar/SKILL.md:219, ai-native-sdlc/SKILL.md:124 (## Entrega y vuelta atrás), assets/prueba-final.md:20; E83/E84 pasan
Revisión · Resultado esperado "formato fijo para decisiones (ADR) de 8.3/8.4" → cumple · ai-native-sdlc/assets/decision.md, supervisar/SKILL.md:266, ai-native-sdlc/SKILL.md:140; E88 pasa
Revisión · Resultado esperado "revisión periódica de deuda técnica al cerrar cada intent" → cumple · scripts/deuda agregar|vincular (agregar probado: fila con prioridad 40 en tabla), ai-native-sdlc/SKILL.md:191-201, supervisar/SKILL.md:288; E87 pasa
Revisión · Cambios "línea causa y cambio tras cada falla" → cumple · ai-native-sdlc/SKILL.md:199, supervisar/SKILL.md:292; E85 pasa
Revisión · Cambios "revisión de código/depuración quedan en house rules; guía de tipos de prueba no entra" → cumple · sin cambios de ese tipo en el diff de 16 archivos
Revisión · Restricción "sin depender del plugin engineering" → cumple · grep REQ-9 sin coincidencias en ai-native-sdlc/skills y supervisar/skills
Revisión · Restricción "lo que el flujo ya cubre no se duplica" → no verificable · juicio de diseño; el diff solo agrega entrega, ADR, deuda y causa
Revisión · Fuera de alcance "conectores (CI, monitoreo, trackers, PagerDuty, Datadog)" → cumple · grep de datadog|pagerduty|jira en las skills sin coincidencias
Revisión · Fuera de alcance "enmienda de tokens" → cumple · el diff no toca intent/intent.md raíz
Revisión · Preguntas abiertas "Ninguna" → cumple · intent.md las declara cerradas
Revisión · Finalización → cumple · intent, spec y plan en Estado: aceptado, working tree vacío en 46cef84; plan hecho (suites verdes)
Revisión · Flujo punta a punta → cumple · deuda agregar escribe la tabla; estado cubierto por test_estado y supervisar-orca-copia.sh; E83-E88 recorren el flujo

## 2026-12-16 · entrega
Merge a `main` por avance rápido: previo `473aace4b48c41a0bf6466e7d8da405064ff4295` → nuevo `cb2d6f86dd8230105e29cf047975fca94148fc98`, pusheado.
Después del merge: `orca plugin update local.supervisar-orca` y `orca plugin restart local.supervisar-orca` en `~/Proyectos/project-supervisor`.
Comprobación: hash instalado `44d3c85be187d2c98fe2562d1dd3d1f5a3740c2a8a1fb05b725039d6ed652a82` = último release del catálogo; plugin `running`; `estado` → exit 0 (degraded solo por las 2 altas inválidas viejas). Señal para volver atrás: no se cumple.
