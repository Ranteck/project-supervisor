# Plan: plegar preguntas por proyecto (desde spec.md 2026-12-16 e intent.md 2026-12-16)
Estado: aceptado

## Archivos que cambian
Existentes, verificados:
- `supervisar-orca/src/panel.tsx`: hoy cada grupo de `groupEntries` se dibuja como un `Text`
  con el nombre del proyecto y una `List`. Pasa a un `Collapsible` del kit (el mismo de «Sin
  nadie esperando» y «Bot del celular») con título `<proyecto> · <cantidad>`. Se suma un atom
  con nombre y `persist: 'plugin'` con los ids de los proyectos plegados, como `drafts`. El
  título, el `EmptyState` y el salto tras responder (`respond`, que hoy usa `openEntries`)
  cuentan solo los grupos desplegados.
- `supervisar-orca/test/panel.test.tsx`: tests nuevos con `mount` y `mockHost` de
  `orca/testing`, con proyectos de nombre inventado (`alpha`, `beta`).
- `supervisar-orca/src/panel.check.ts`: un escenario nuevo, «un proyecto plegado», para
  `orca plugin check` y la captura a 390 px.

No se tocan `worker.ts`, `bot-worker.ts`, `fuentes.ts` ni `protocol.ts`.

Lo construido sumó (revisiones y 6.4): `supervisar-orca/README.md` (contador y navegación),
`supervisar-orca/test/adversario-plegado.test.tsx` (nuevo, del adversario) y el pin del release
en `supervisar/orca-catalog.json` (el subtree split de HEAD, como exige `test_catalogo.py`).

## Tests a escribir
| Test (comportamiento observable) | REQ que cubre |
| --- | --- |
| Tocar el encabezado de un proyecto esconde sus filas, deja su nombre y su cantidad, y no toca los otros grupos; tocarlo otra vez las muestra | REQ-1, REQ-2 |
| Sin nada guardado, todos los grupos arrancan desplegados | REQ-3 |
| Un proyecto plegado sigue plegado al volver a montar el panel con el estado guardado | REQ-4 |
| Una lectura nueva con otra pregunta del proyecto plegado sube su cantidad y lo deja plegado | REQ-5 |
| El título cuenta solo las preguntas de grupos desplegados | REQ-6 |
| Con todo plegado, el título dice «Preguntas pendientes» y no aparece «Nadie te necesita» | REQ-6 |
| Al responder, el panel pasa a la siguiente pregunta de un grupo desplegado y el aviso dice «N de M» sobre las desplegadas; si no queda ninguna, vuelve a la lista | REQ-7 |
| Plegar y desplegar no hace ningún pedido al worker | REQ-8 |
| Una pregunta de un grupo plegado que ya estaba abierta (selección guardada) se sigue mostrando | REQ-7, restricción de REQ vigentes |
| `orca plugin check` pasa con el escenario nuevo; la captura a 390 px se revisa contra las 8 reglas | REQ-9 |

## Orden de trabajo
### Tarea 1: grupos plegables por proyecto
Implementar REQ-1 a REQ-9 en `panel.tsx` con los tests de la tabla en `panel.test.tsx` y el
escenario en `panel.check.ts`. Primero los tests, que deben fallar contra el panel actual.
Correr `orca plugin test . --json` y `orca plugin check . --json` en `supervisar-orca/`, y
dejar la captura a 390 px del escenario nuevo. Ningún test existente se afloja; si alguno cambia,
explicar qué pedido lo cambia. Worker: Codex o Antigravity, nivel medio.

## Riesgos
- La navegación «Anterior» / «Siguiente» del detalle y el «N de M» usan la misma lista que el
  salto. Si se filtran los plegados ahí, una pregunta de un grupo plegado abierta por otra vía
  (selección guardada, aviso del bot) podría dejar de mostrarse. El test de la tabla lo cubre.
- `BotPending` cruza los avisos del bot con `entries`. Tiene que seguir viendo todas las
  preguntas, también las de grupos plegados (REQ-8).
- Regla 1 de diseño: el encabezado plegable no es un control de configuración, pero la captura
  confirma que no queda nada entre el título y la primera pregunta.
- El id que Orca da a cada proyecto define qué queda plegado: si cambia, el grupo vuelve
  desplegado (Concerns del spec).

## Prueba
- `orca plugin test . --json` y `orca plugin check . --json` en `supervisar-orca/`: todos verdes,
  incluidos los tests nuevos (REQ-1 a REQ-8).
- 6.4: un agente en contexto nuevo intenta romper el plegado (estado guardado corrupto o con ids
  que ya no existen, lecturas con proyectos que aparecen y desaparecen, responder la última
  pregunta desplegada) y deja cada falla como test.
- `/code-review medium` y `/pr-review-toolkit:review-pr tests errors comments types` sobre
  `main...feat/panel-proyectos`.
- Prueba final en un worktree limpio con `assets/prueba-final.md`.
- Manual, Denis en su Orca: plegar trading-engine, cerrar y reabrir el panel, y ver que sigue
  plegado con su cantidad y fuera del título (REQ-4, REQ-6). Antes, se le carga al
  panel de su Orca la versión que se va a probar.
