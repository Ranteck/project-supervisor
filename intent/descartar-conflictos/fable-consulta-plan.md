# Consulta a Fable: decisiones de diseño del plan `descartar-conflictos`

Sos el arquitecto (8.3). Solo lectura. Borrador: `intent/descartar-conflictos/plan.md` (749
palabras, límite 750), sobre el spec aceptado (`6e953b9`) y tus tres respuestas. Dependencia:
`bot-supervisor` en `/home/denis/orca/workspaces/project-supervisor/bot-supervisor` (plan
aceptado; Tareas 1, 2 y `67af841` hechas; 4b, 5 y 6 pendientes; `questions()` en su `estado`
~196-284; `answerQuestion` y `bot-worker.ts` todavía no existen).

Respondé en `intent/descartar-conflictos/fable-respuesta-plan.md` y avisá a `run:run_2c72f631e57a`
con asunto "fable: respuesta plan".

## Decisiones
1. **Contrato de origen (REQ-4).** a) **Mi elección**: cada conflicto de `estado` trae
   `answers: [{text, origin}]`, `origin` ∈ `supervisor` (`Re:` cuyo `from_handle` es la terminal
   de `supervisar/terminal`, que `estado` ya lee ~412), `pestaña` (`decisión:`), `otro` (`Re:` de
   otra terminal: panel, bot o un supervisor anterior). Reemplaza `supervisor_answers` y
   `tab_answers` en worker, panel y bot-worker en un solo commit. b) Mantener los dos campos y
   sumar `other_answers`: no rompe a `bot-worker` pero deja tres listas paralelas. c) Origen
   `panel` exacto: el worker guarda en storage qué `msg_id` respondió; sobrevive reinicios pero
   no distingue el bot si el bot comparte `answered`.
2. **Cuándo arrancar.** a) **Mi elección**: todo después del merge de `bot-supervisor` a `main`
   (rebase). b) Tarea 1 (`estado`) y Tarea 4 (`SKILL.md`) ya, sobre su rama `feat/bot-supervisor`
   (sus Tareas 1 y 2 están hechas), y 2-3 tras su merge: adelanta, pero un rebase sobre un
   `SKILL.md` que ellos todavía pueden tocar.
3. **Release.** a) **Mi elección**: entrada propia en `orca-catalog.json` tras mi merge, como
   `227e23e`. b) Una sola con la Tarea 6 de `bot-supervisor` si mergeamos cerca.
4. **Precedencia en `questions()` (Tarea 1).** Definitiva → `answered` con la última, aunque haya
   marca o motivo excluyente (`replaced`, `closed`…); sin definitiva, marca + dos o más respuestas
   → `resolved`; con una, lo de hoy. ¿Bien que la definitiva gane a `replaced`?
5. Revisá además el plan entero (tareas, paralelismo, tests por REQ MUST) y cerrá con veredicto
   y cambios concretos dentro del límite de 750 palabras.
