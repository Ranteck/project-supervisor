# Consulta a Fable: por dónde viaja el motivo de espera

Sos el arquitecto (house rules 8.3). Solo lectura: no toques código, spec ni reglas, y no delegues. Leé
`intent/dormidas-motivo/intent.md` (firmado por Denis). Todavía no hay spec ni plan. Tiene que quedar **chico**.

## Qué decidir
1. Dónde deja el orquestador lo que espera, para que `estado` lo lea y el panel lo muestre.
2. Cuánto se deduce de lo que ya está registrado y cuánto tiene que avisar el orquestador.
3. Cómo se sabe que un motivo quedó viejo, si el orquestador olvidó borrarlo.

## Hechos medidos (2026-12-24, desde adentro de `aislado`)
- `estado` ya lee, en cada corrida, el buzón completo, `terminal list`, `worktree ps` y las tareas de cada run
  (`supervisar/skills/supervisar/scripts/estado:948`, `_snapshot`). No lee los gates.
- `worktree ps` trae por agente `state` (`working`, `done`, `waiting`, `blocked`) y `stateStartedAt`, también en las
  pestañas aisladas. Con eso se sabe si un trabajo está quieto y desde cuándo.
- El plugin copia campos elegidos de `estado` y tolera los que faltan
  (`supervisar-orca/src/fuentes.ts:85` y `:596`). La sección «Dormida» está en `panel.tsx:1133`.
- Desde `aislado` no se puede escribir en `<git-common-dir>/supervisar/` ni en `~/.local/state`. Sí se puede llamar
  a `orca` (mensajes, tareas, comentario del worktree).
- `aislado` vacía `settings.json`: en segundo plano no corren plugins ni hooks. Un hook `Stop` no sirve.
- Un mensaje al run del supervisor lo despierta y le cuesta un turno.
- Denis (2026-12-23): el mecanismo tiene que funcionar sin que él mire. Los orquestadores se olvidan de reglas.

## Opciones para 1
- **A. Mensaje `espera:` al supervisor.** Sigue el protocolo y trae fecha. Gasta un turno del supervisor por espera.
- **B. Comentario del worktree** (`orca worktree set --worktree active --comment`). Probado: anda aislado, no despierta a
  nadie, `worktree ps` ya lo trae. Es uno por worktree y no por run, no trae fecha y Denis puede usarlo para otra cosa.
- **C. Tarea `espera: <motivo>` en el run propio**, que se completa al retomar. Es por run, trae `created_at`, no
  despierta a nadie, sobrevive a un traspaso y `estado` ya lee las tareas (`task_status`, `:557`, solo cuenta
  `paso <n>:` y `prueba final`). Son dos comandos por espera. Probado desde
  `aislado`: se crea, `estado` la lee sin contarla como paso y se completa.
- **D. Archivo propio vía el socket de `freno`.** Agrega una operación a la parte más delicada. La descarto.

## Mi elección
- 1: **C**.
- 2: deducir lo que ya consta: pregunta abierta («espera tu respuesta a …») y tarea despachada sin terminar
  («espera que termine <título>»). El orquestador avisa solo lo demás: otro trabajo, un reinicio de cuota, una prueba a mano.
- 3: el motivo vale si se creó en el mismo turno que terminó en la quietud actual (`created_at` cerca de `stateStartedAt`).
  Mientras el agente trabaja no se muestra. Si no vale ninguno: «no avisó qué espera».

Dudas mías: si 2 respeta "no se inventa uno" del intent y qué gana cuando hay motivo avisado y deducido a la vez; si 3 es
frágil y conviene algo más simple; si hay una opción más chica que no vi.

## Respuesta
Escribila en `intent/dormidas-motivo/consultas/fable-canal-respuesta.md`, en una página como máximo: decisión para cada
punto, por qué, qué cambiarías de mi elección, riesgos con cómo comprobarlos, y qué no pudiste verificar. No commitees.
Al terminar avisá con:
`orca orchestration send --to run:run_1f7ed11f4ff3 --type question --subject "consulta canal: lista" --body "intent/dormidas-motivo/consultas/fable-canal-respuesta.md"`
