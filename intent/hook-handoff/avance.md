# Avance: hook de handoff

## 2026-12-23 · traspaso · sesión 58495e21-38fc-41a3-ad5b-84e3367c0081
Run `run_960d823c5c65`. Commits de la sesión: `b6a6585..e7e0b36`, locales, sin pushear.

**Hecho**
- Intent aceptado (`msg_4d8efd2ee8a1`) y enmendado: meta de 15 turnos para 9 de cada 10 sesiones (`msg_6be7e9fa8276`).
  `firma intent` salió con `not_segundo_plano`; el supervisor ya lo sabe.
- Spec aceptado con margen de 5 (`msg_f90a3c5da5ec`).
- Plan en borrador. La revisión de Codex está aplicada en `e7e0b36` y registrada (`r_00c70ac2b67e`).

**Decisiones**
- Mide `handoff-clear` y decide `supervisar`: el rol y el aviso dependen de su run y su protocolo.
- El rol sale de `run-current` y del título; nunca de la pestaña sola, porque un `claude -p` la hereda.
- Todo error propio del hook deja pasar: un falso positivo cuesta más que un traspaso perdido.
- Quien espera una respuesta de Denis también traspasa.

**Descartes**
- Revisión de Fable: la había pedido Fable, no Denis, y revisar un spec no es uno de sus casos. Fue al concilio.
- `onFailure: "block"` y parar la sesión con el tope de `Stop`: el tope vuelve a cero con cada herramienta.
- Los del concilio, con motivo, están en `relevamiento.md` (spec) y `plan.md` (plan).

**Abierto**
- Antigravity (`ctx_971699986d74`, tarea `task_9e50995cc7c2`) revisa el plan en `69a08f8`, antes de los cambios de Codex:
  parte de sus hallazgos puede estar resuelta. Falta leerlo, aplicarlo y registrarlo con `hallazgo`.
- El plan no se le mandó a Denis. No hay preguntas abiertas de este run.

**Lo próximo**
1. Cerrar la revisión de Antigravity y releer el plan entero (tuvo muchos cambios juntos).
2. Mandar a Denis por el panel la `pregunta:` de aprobación, con la explicación en llano en `contexto:` y sin « · » adentro:
   el panel no muestra `resumen:`.
3. Con su OK: aceptar el plan, crear los pasos y traspasar en medium antes de lanzar workers.

## 2026-12-23 · traspaso · sesión d9d46ab7-8b3c-49d6-b64d-f8147d6a381b
Run `run_960d823c5c65`. Commits: `0861522` y el de este registro, locales, sin pushear. Proyecto en foco.

**Hecho**
- Revisión de Antigravity verificada, aplicada y registrada (`r_e535bf6e9285`): nueve aplicados, uno descartado.
- Plan aceptado por Denis (`msg_82083315fd83` a `msg_54e00c03be71`, a).
- Pasos creados, sin lanzar: 1 `task_91e8d9301f25`, 2 `task_501c7cc06aaf`, 3 `task_315a898d57ec`, 4 `task_89bf4c4363ab`,
  5 `task_33dcce20f56f`. Orca los muestra todos `ready`: el orden (1 → 2 → 3 → 5, y la 4 en paralelo con la 3) está solo en el plan.

**Decisiones**
- El traspaso propio se reconoce por `-n <nombre propio>`, sin leer el prompt: leerlo rechazaba traspasos legítimos.
- `abriendo` sale también por cambio de turno: la documentación de hooks no dice si `PostToolBatch` corre tras una cancelación.
- Sin archivo `run` el aviso de falla va a la pestaña, no al panel. Se le dijo a Denis en la pregunta y aprobó.

**Descartes**
- Que `run-current --json` no traiga `objective`, y sumar `PostToolUseFailure`: motivos en `plan.md`.

**Abierto**
- Nada: sin workers activos, preguntas ni gates.

**Lo próximo**
1. Lanzar el worker del paso 1 (hijo de su paso, con `--parent`), revisarlo y aceptarlo; después, el orden del plan.

## 2026-12-23 · traspaso · sesión 53a21d85-e150-4d63-8095-a7d8b6c2f825
Run `run_960d823c5c65`. Commits: `edaaef7..3c25c7f` en `hook-handoff/orq` y `a6ec1ce` en `hook-handoff-p4/reglas`, locales, sin pushear.

**Hecho**
- Paso 1 aceptado (`edaaef7`): sin diferencias con el `contexto` anterior en unos 45 transcripts reales; peor caso 0,115 s con 19,9 MB.
- Paso 2 aceptado (`4b5360b` y su arreglo `3c25c7f`): contra 1063 comandos reales ya no se escapa ninguna de las formas de lanzar buscadas (antes, 70).
- Paso 4 entregado y revisado, sin aceptar (`a6ec1ce`, worktree `hook-handoff-reglas`): E6, E7, E43 y E128 en 2 de 2, calificados por el worker.

**Decisiones**
- Sin nombre propio válido, `terminal create` pasa y cuenta como apertura propia: si no, la sesión no podría traspasar.
- `SinMedida` avisa solo en `Stop` y solo con rol; `CLAUDE_CODE_ENTRYPOINT` que empieza con `sdk` deja afuera a `claude -p` (probado).
- El segundo `Stop` del mismo `prompt_id` sin abrir pasa a `falla`. Cambia una aserción de un test del paso 2.
- Paso 4 en Sonnet: a Gemini le quedaba 9 % semanal, y a Codex, 9 %.

**Descartes**
- Rechazar los comandos que no se pueden analizar, y exigir que `--command` abra Claude (revisión automática de seguridad): el plan deja pasar
  ante la duda y el spec acepta que es una guarda contra olvidos.
- `nohup`, `xargs` y scripts en archivos: mismo motivo.

**Abierto**
- Paso 3 en curso: `ctx_9199a71e1336` (tarea `task_6aa699fe8ad8`), Antigravity, en la carpeta del orquestador. Sus tres dudas se contestaron en `msg_d2ad114ff5ee`.
- Pregunta a Denis `msg_308bb37e1b77`, con gate `gate_32d203290f1b` en el paso 4: si el supervisor traspasa fuera de `aislado` en segundo plano.
- Al paso 4 le falta: E8 (pide proponer y esperar OK) y el criterio 1 de E102 (medir en cada turno) contradicen la regla nueva; aplicar la
  respuesta de Denis; comparar los textos con lo que haga el paso 3; integrar su rama y borrar el worktree.
- Una mudanza con `orca worktree create` después del turno 5 se rechaza. No se decidió si alcanza con prepararla antes.
- `tests/plugin.sh` no queda en verde: `test_large_fetch_inside_still_works` y
  `test_loose_object_folder_cannot_be_renamed_and_new_objects_still_land_in_it` de `test_aislado.py` fallan también en `2fba01b`, por «Enlace
  cruzado entre dispositivos». Son de `run_173bb565bfbd`; hay que resolverlos antes de integrar.
- `claude plugin validate` sin correr sobre `a6ec1ce`: una regla de Denis pide su confirmación.
- Un worker de Codex arrancó sin herramienta para ejecutar comandos (`ctx_eae29bf160ed`). Causa desconocida.

**Lo próximo**
1. Al llegar el paso 3: leer el diff, correr la suite repartida por archivo y aceptarlo o mandar un arreglo.
2. Con la respuesta de Denis, resolver el gate y mandar un solo arreglo del paso 4 con lo de arriba.
3. Después, el paso 5.
