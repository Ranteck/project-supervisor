# Avance: panel-reabrir

## 2026-12-22 · traspaso · sesión eafa0afd-e574-40b6-9dbd-ae2a72411b3b

Run `run_65ac91c463f9`. Intent, spec y plan aceptados por Denis en el panel (`msg_35dac60d96d5`, `msg_d4c0a51ee8d2`, `msg_fdabecc17936`). No hay código escrito ni workers lanzados.

**Decisiones de Denis:**
- Botón después de responder: también cuando pasa sola a la siguiente (`msg_5770361bd89a`, a). Reemplaza «avisa solo si falla» del 16/12.
- Al reabrir, la sesión retoma sola y gasta cuota.
- Reabrir no tiene tope de tiempo (chat, 2026-12-22). Los 2 s son solo para responder: los 1,5 s que se le mostraron eran de la terminal que se abre al responder.
- Los tres audits van sobre el último commit que se instala, incluido `b6b8fef` (`msg_fdc2230abfb9`). El OK para cambiar esa línea de «Entrega» del `CLAUDE.md` está en `msg_5770361bd89a`.
- Orden de las preguntas sumado a esta entrega (`msg_df822dcbf8e0`, aprobado con el plan).

**Descartes:**
- Una sola terminal para verificar y enviar: medida, da más de 2 s.
- `agent.resume` de Orca: pide un permiso nuevo (`agent:launch`), elige la cuenta por su lado y no lleva effort. Se usa `terminal.create`.
- Limitarse a la lista de caídos para saber si una sesión vive: tarda hasta 60 s en actualizarse. Se busca la sesión con `agents.list`.

**Comprobado:**
- `claude --resume` funciona desde la carpeta principal con el worktree borrado (repo descartable, Haiku). Con `menu-canales`, no probado.
- El worker es un proceso Node sin restricciones; con su mismo entorno, `estado --pregunta` tarda 0,4 s y `orca` 0,03 s. Hay que sumar `$ORCA_USER_DATA_PATH/linux-orca-cli-shim` al `PATH`.
- Causa del desorden: `order()` de `estado` desempata por id. Los mensajes del inbox traen `sequence`.

**Hallazgo incluido en la tarea 2:** `responder` sale con 3 cuando no sabe si envió, y el panel lo muestra como «No se envió».

**Lo próximo:** lanzar las tareas 1, 2 y 5 en paralelo, cada una en su worktree; al integrarlas, la 3 y la 4.
