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
