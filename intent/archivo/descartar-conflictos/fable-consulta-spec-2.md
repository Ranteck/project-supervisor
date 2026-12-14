# Consulta a Fable: revisión final del spec `descartar-conflictos` y diseño de REQ-7

Sos el arquitecto (house rules 8.3). Solo lectura del repo. Dos casos en una consulta:

Repo/worktree: `/home/denis/orca/workspaces/project-supervisor/descartar-conflictos` (rama
`feat/descartar-conflictos`). Intent aceptado `intent/descartar-conflictos/intent.md`; tu primera
respuesta `fable-respuesta-spec.md`; spec actual `spec.md` (649 palabras, límite 650);
veredicto cerrado del concilio con los reportes resumidos en `concilio-spec.md` (los reportes
completos: `orca orchestration inbox` mensajes `msg_10c51f64e683` y `msg_0b83fd030812`).
Dependencia `bot-supervisor`: worktree `/home/denis/orca/workspaces/project-supervisor/bot-supervisor`.

Respondé en `intent/descartar-conflictos/fable-respuesta-spec-2.md` y avisá con
`orca orchestration send --to run:run_2c72f631e57a --subject "fable: respuesta spec 2" --body "<ruta>"`.

## 1. Diseño de REQ-7 (apareció después del concilio)
Caso real (`msg_a80644d5d14c` del supervisor): `msg_ecf35103f48e` de `orq-bot-supervisor`. El
orquestador mandó `decisión: msg_ecf35103f48e` con cuerpo "anulada: el worker del paso 0 cerró
los ítems…", y después el supervisor respondió `a` sin verificar que siguiera abierta. Salió como
conflicto en el panel.
- a) **Mi elección**: forma fija en `SKILL.md` (fila `decisión:` y paso 4 del orquestador): para
  retirar una pregunta, `decisión: <msg_id>` con cuerpo `anulada: <motivo>`. `estado` la cierra
  con un motivo propio (p. ej. `withdrawn`), no como respuesta, y las respuestas posteriores no la
  reabren ni la hacen conflicto. El panel y el bot muestran el motivo de cierre si alguien intenta
  responder.
- b) Reusar `reemplaza a`: obliga a mandar una `pregunta:` nueva aunque no haya nada que preguntar.
- c) Que `estado` trate cualquier `decisión:` sin rótulo válido, sobre una pregunta con opciones,
  como retiro. Cerraría las `decisión:` de texto libre de orquestadores viejos (como "Permission
  granted…") como retiradas, no como respondidas.
¿Y una `definitiva:` que llega después de una `anulada:`? Mi elección: la pregunta sigue
cerrada (retirada); el orquestador ignora la definitiva y, si le importa, repregunta.

## 2. Revisión final
Con el veredicto del concilio ya cerrado y aplicado, revisá el spec actual. Lo que cambie por tu
respuesta no vuelve a vos; al concilio, solo si cambia el diseño. Cerrá con tu veredicto
(aprobado, aprobado con cambios o rechazado) y los cambios concretos, respetando el límite de
650 palabras del spec (si algo entra, decí qué sale).
