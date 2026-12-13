# Consulta a Fable (arquitecto): decisiones de diseño del spec `descartar-conflictos`

Sos el arquitecto (house rules 8.3). Solo lectura del repo. Decidí las preguntas de abajo; Denis
solo aprueba el spec y el plan terminados.

- Repo/worktree: `/home/denis/orca/workspaces/project-supervisor/descartar-conflictos` (rama
  `feat/descartar-conflictos`).
- Intent (aceptado, fuente de Denis): `intent/descartar-conflictos/intent.md`, con las enmiendas
  del 2026-12-13 en `## Cambios`.
- Borrador del spec con mis elecciones: `intent/descartar-conflictos/spec.md`.
- Dependencia: `bot-supervisor` (worktree `/home/denis/orca/workspaces/project-supervisor/bot-supervisor`,
  `intent/bot-supervisor/spec.md` REQ-11 aceptado y `plan.md` Tareas 1, 2 y 4b, en borrador)
  cambia antes que yo `estado` (`answer_label`, primera respuesta válida, conflicto por rótulo),
  `SKILL.md` (paso 4 del orquestador) y extrae `answerQuestion` del handler `responder`. Su
  orquestador acordó secuenciar: implemento después de su merge. Sobre mi punto (2) dijo: encaja
  "si llega con una forma distinguible de un Re: común (p. ej. 'decisión: <msg_id>' o un asunto
  propio), no como otro Re: más" (`msg_3592561957f2`).
- Respondé en `intent/descartar-conflictos/fable-respuesta-spec.md` y avisá con
  `orca orchestration send --to run:run_2c72f631e57a --subject "fable: respuesta spec" --body "<ruta>"`.

## Evidencia del código actual
- Conflicto = más de una respuesta distinta por texto: `supervisar/skills/supervisar/scripts/estado`
  `questions()` (~178-259). `ya resuelta (panel)` solo cierra si hay ≤1 respuesta (línea ~232: la
  rama `resolved` no se evalúa con 2+), así que hoy no puede cerrar un conflicto.
- Panel: `supervisar-orca/src/panel.tsx` `Detail` (~153-270) oculta respuesta y "Ya resuelta" en
  conflictos (`replyDisabled = sending || Boolean(conflict)`) y explica "sale del panel cuando la
  reemplaza con otra o cierra su trabajo". Worker `src/worker.ts` handler `responder` (~185-235)
  rechaza con `question_conflict` cualquier acción sobre un conflicto.
- "Ya resuelta" = `orca orchestration send --to run:<supervisor> --subject "decisión: <msg_id>"
  --body "ya resuelta (panel)"` (`src/fuentes.ts` `sendPanelResponse` ~395).
- Caso real (`msg_8af722a9c189`): `Re:` del supervisor "a — Denis aprueba reinstalar…" y
  `decisión:` del orquestador "Permission granted for this exact command only (aprobó en la
  pestaña…)". Mismo sentido; con REQ-11 de bot-supervisor sigue siendo conflicto, porque la
  `decisión:` no trae rótulo y se compara por texto.
- Hoy el supervisor cubre "respondida en la pestaña sin `decisión:`" a mano: paso 3 de
  `SKILL.md`, `orca search "<texto>"` por cada abierta y `decisión:` a su propio run. El panel no
  lo hace, y solo pasa cuando el supervisor muestra preguntas.
- Transcripción de Claude: el alta trae `proyecto`, `sesión` y `perfil`, que dan
  `~/<perfil>/projects/<cwd con / → ->/<sesión>.jsonl`. Los turnos `type: user` con
  `origin.kind: human` incluyen el prompt que Orca tipea al crear la pestaña (no es de Denis); los
  avisos de Orca que llegan a mitad de turno no aparecen como turno propio; los que llegan con la
  pestaña ociosa se tipean como turno de usuario ("You have N orchestration message. Run `orca
  orchestration check …`"). `orca search` devuelve `sessionId`, `filePath`, snippet y rol, pero
  necesita un texto de búsqueda (no lista turnos).

## Decisiones
1. **Pregunta abierta 1 del intent.** ¿Alcanza con "Ya resuelta" en el conflicto, o además dos
   respuestas que dicen lo mismo con otro texto no deberían contar como conflicto?
   - a) Solo "Ya resuelta" (y responder, REQ-3); la equivalencia queda en el rótulo de REQ-11 de
     bot-supervisor. **Mi elección**: lo semántico no se puede comparar sin un modelo, y el caso
     real se resuelve en un toque.
   - b) Además, una `decisión:` sin rótulo no cuenta para el conflicto si ya hay un `Re:` válido
     (la primera válida gana). Cerraría el caso real solo, pero puede esconder un desacuerdo real.
2. **Pregunta abierta 2.** ¿Descartar pide confirmación? a) Sí, los mismos dos pasos que "Ya
   resuelta" hoy (**mi elección**, consistencia y sin deshacer); b) no.
3. **Forma de la respuesta definitiva desde el panel (REQ-3).**
   - a) El panel manda un `Re:` con cuerpo marcado (`definitiva: <respuesta>`); `estado` y el
     paso 4 del orquestador lo toman como cierre del conflicto. Simple, pero es "otro Re:" y
     bot-supervisor pidió que no lo sea.
   - b) **Mi elección**: el panel manda al run del orquestador un mensaje con asunto propio
     (`definitiva: <msg_id>`, cuerpo = respuesta textual) y al supervisor la `decisión: <msg_id>`
     con ese cuerpo; `estado` cierra la pregunta como `answered` con esa respuesta cuando ve
     `definitiva:`; `SKILL.md` paso 4: el orquestador aplica `definitiva:` aunque haya conflicto y
     descarta la `pregunta:` de conflicto pendiente. Distinguible y sin tocar `Re:`.
   - c) Solo `reply` normal y que el orquestador lo trate como desempate por venir después de un
     conflicto. Ambiguo con REQ-11.
4. **Pregunta abierta 3: cómo se sabe que se respondió en otro chat (REQ-5) y en qué chats.**
   Chats: pestaña del orquestador (directo o Remote Control, la misma sesión), pestaña del
   supervisor (ya cubierta por su `reply`), panel (cubierto) y bot (bot-supervisor responde por el
   worker). Queda la pestaña del orquestador.
   - a) **Mi elección**: `estado` (lo usan el supervisor y el panel) lee la transcripción de la
     sesión del alta y cierra la pregunta si hay un turno humano posterior a ella que sea una
     respuesta válida según `answer_label` de REQ-11, excluyendo avisos de Orca; sin transcripción
     legible, queda abierta con aviso (REQ-6). Reemplaza el `orca search` manual del paso 3 del
     supervisor.
   - b) `orca search` con el texto de la pregunta y `--since`: encuentra el turno del asistente,
     no la respuesta; poco fiable.
   - c) Heurística: si el mismo run manda otro mensaje después (otra `pregunta:`, `cierre:`), la
     anterior se da por respondida. Barata; falla con dos preguntas a la vez.
   - d) Hook `UserPromptSubmit` en la sesión del orquestador que mande `decisión:` solo. Fuerte,
     pero toca la instalación de cada perfil.
   Decidí también: con dos preguntas abiertas del mismo orquestador, ¿un turno válido cierra solo
   la más reciente, todas a las que su rótulo aplica, o ninguna (queda para Denis)?
5. **"anything else" de Denis.** ¿Agregamos algo más al detalle del conflicto (p. ej. elegir con
   un toque una de las dos respuestas ya dadas como definitiva)? Mi elección: no; responder
   cubre ese caso tocando la opción.

Cerrá con tu veredicto sobre el borrador (aprobado, aprobado con cambios o rechazado) y los
cambios concretos.
