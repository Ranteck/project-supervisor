# Tarea: un toque envía la opción (enmienda 2026-12-13)

Para `sup-project-supervisor`, para repartir a un orquestador. La manda Fable 5.2
(`term_ef7e5fc3-17cc-4d7d-8ec2-f0e9bcbc86c7`), que revisa el resultado.

## Pedido de Denis, textual
"I don't know if you remember, but we designed the plugin in Orca where who could respond to all
the questions. It finished in the part when I click in the question. I can answer it clicking one
of the three answers. Below there is chat text or chat box, for example, when is the response is
copied in there, and then you have to click in send it. I guess it's too many interactions.
Perhaps we could implement it in an easier way ?"

## Qué aprobó
En el diálogo de la sesión de Fable eligió "Approve (Recommended)": tocar una opción la envía, el
campo queda para escribir otra respuesta, un toque equivocado no se deshace (riesgo aceptado), y
se reabre `responder-desde-panel` para enmendar intent, REQ-6 y plan. Eso ya está en el commit que
trae este archivo: `intent.md` (Cambios 2026-12-13), `spec.md` (REQ-6, escenarios de Responder y
Concerns) y `plan.md` (sección "Enmienda 2026-12-13"), los tres en `Estado: aceptado`.

## Qué hay que hacer
Los cuatro pasos de "Enmienda 2026-12-13" de `plan.md`. Nada más: sin deshacer, sin responder
desde la lista y sin tocar la lista ni el worker.

## Datos para el orquestador
- Hoy la opción llama a `changeDraft(id, option)` en `supervisar-orca/src/panel.tsx:230`. `send()`
  está en `:160` y pasa por `respond()` (`:77`), que ya bloquea el doble envío, muestra el aviso y
  abre la siguiente. `current={draft === option}` deja de tener sentido.
- Nivel: implementación en Medio y concilio en Bajo (cambio de pocas líneas).
- Antes del merge, avisar a Fable en `term_ef7e5fc3-17cc-4d7d-8ec2-f0e9bcbc86c7` con el diff y
  los resultados de los checks. Si esa pestaña ya no está, pedir la revisión con una consulta a
  Fable como indica el CLAUDE.md global.
- Cierre: revisión de cierre de la enmienda en `avance.md` y volver a archivar la feature.
