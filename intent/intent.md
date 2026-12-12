# Intención: project-supervisor (monorepo de skills de supervisión)
Autor: Denis · Estado: aceptado · Fecha: 2026-12-07

## Problema
"Son demasiadas skills": supervisor, orquestador, handoff, AI-native SDLC y las demás viven cada
una en su repo, desperdigadas en `~/Proyectos/` y en GitHub (`Ranteck`). Ningún lugar las junta.

## Resultado esperado
"Otro repositorio que tenga subcarpetas y cada una de esas subcarpetas sea […] cada skill":
- Un monorepo nuevo `Ranteck/project-supervisor`, con las skills del flujo de supervisión y un
  README raíz que parte del de `supervisor-orchestrator` ("tenía como una especie de link a los
  otros repos […] los agrupaba"): lista cada skill, qué hace y su repo.
- Una carpeta por repo de hoy, con su historial (`git subtree`): `supervisar`, `orquestar`
  (hoy `claude-orquestador`), `handoff-clear`, `ai-native-sdlc`, `jam-noctura` (`turno-noche`,
  `apagado-seguro`, `despertador-limite`), `house-rules` y `supervisar-orca` (plugin de Orca).
- El monorepo es un plugin de Claude Code, `project-supervisor`, con un marketplace en la raíz:
  "tiene que ir todo en un plugin […] en vez de tener todo suelto como handoff, etc.". Instala
  todas las skills y `orquestar` con sus agentes, y reemplaza los symlinks de `~/.claude/skills` y
  el plugin de `claude-orquestador` en los dos perfiles. Las reglas (`HOUSE-RULES.md`,
  `AI-NATIVE-SDLC.md`) no son skills: siguen enlazadas en `~/.claude`, apuntando al monorepo.
- Los repos sueltos, `supervisor-orchestrator` incluido, pasan a ser espejos: "cada vez que yo
  actualice ese repo, las carpetas […] que actualice ese repositorio para mantenerlo
  actualizado". Conservan estrellas, forks y URL, y su README avisa que se edita en el monorepo.

## Usuarios y sistemas afectados
Denis (los perfiles `~/.claude` y `~/.claude-personal` comparten `skills/`), quien llega a sus
repos públicos y quien instaló `orquestar` desde el marketplace `Ranteck/claude-orquestador`.

## Restricciones
- No se pierden historial ni estrellas.
- No rompe el intent activo `supervisar-orca` (rama `feat/supervisar-orca`, en el worktree de
  Orca `~/orca/workspaces/supervisar/supervisar-orca`) ni el estado del supervisor en
  `.git/supervisar/`. `supervisar` se migra, y `supervisor-orchestrator` pasa a espejo, recién
  después de cerrar `supervisar-orca`.
- Renombrar, archivar y crear repos piden el OK de Denis, uno por uno.
- Cambiar la convención `~/Proyectos/skills/<nombre>/` del CLAUDE.md global, o sus referencias a
  estas skills y agentes, pide su OK sobre el texto concreto.

## Fuera de alcance
- Otras skills de Denis (`daily-flock`, `backoffice-flock`, `graph-engineer`) y las de terceros.
- Cambiar qué hace cada skill, salvo arreglar bugs que Denis apruebe (ver Cambios 2026-12-10).
- Una CLI del entorno: va en un intent de feature aparte (`intent/cli/`), después de migrar.
- Borrar o archivar repos en GitHub.

## Preguntas abiertas
Ninguna.

## Cambios
- 2026-12-07: es un repo nuevo, no `supervisor-orchestrator` renombrado. Renombrarlo fue una
  propuesta del supervisor que Denis nunca hizo: "la idea era otro repo, para no eliminar las
  estrellas que ya tiene" y "un monorepo que ahí vayan todas las skills sin perder las estrellas
  de los otros".
- 2026-12-07: `supervisar` entra copiado con su historial después de cerrar `supervisar-orca`.
- 2026-12-07: se llama `project-supervisor` y no `claude-skills` ni `project-orchestrator`, porque
  Denis tiene muchas otras skills de Claude y este repo junta solo las del flujo de supervisión.
- 2026-12-07: los repos sueltos no se archivan: pasan a ser espejos que se actualizan desde el
  monorepo. Denis: "para poder mantener actualizados esos repositorios que ya tienen un montón de
  estrellas y varios forks", "algo más firme" que una redirección o una mención. El README raíz
  parte del de `supervisor-orchestrator`.
- 2026-12-07: la CLI queda fuera de este intent; va en uno aparte después de migrar.
- 2026-12-07: preguntas abiertas resueltas. El clon local es `~/Proyectos/project-supervisor/`
  (este directorio, que ya no se borra al terminar) y los clones viejos se conservan. Este intent
  vive en `intent/` del monorepo; el de `supervisar` pasa a `supervisar/intent/`.
- 2026-12-09: el monorepo es un solo plugin `project-supervisor` (marketplace en la raíz) con
  todas las skills y `orquestar` con sus agentes, en vez de symlinks sueltos; resuelve de dónde
  se instala `orquestar`. Denis eligió la opción a (msg_4376821be3d5) sabiendo que los agentes
  pasan a `project-supervisor:<agente>` y que el espejo `claude-orquestador` conserva su plugin.
- 2026-12-10: Denis: `project-supervisor` es un conglomerado de sus skills y plugins; ante la
  duda, lo nuevo entra como carpeta del monorepo con su historial y espejo, y los repos
  originales nunca se borran ni se archivan. Por eso entra `supervisar-orca` (plugin de Orca, hoy
  solo local) con espejo nuevo `Ranteck/supervisar-orca` (msg_eaf7d7b44676, a), y en la fase B se
  arregla `handoff-clear/scripts/contexto`, que fija la ventana en 1M en vez de leer la real.
- 2026-12-11: tras la prueba final, los clones locales ya migrados se borran. Denis: "If you want
  to, you can delete all the older files, the old skills, when you finish the entire project, even
  when Claude Code, both accounts, for example, main and personal, have the new implemented. Even
  if it's needed Orca. On the last step, if you want to, it is deleted." (msg_fdb735785d68). Antes
  se verifica que nada de los perfiles ni de Orca apunte a un clon viejo y que ninguno tenga
  trabajo sin copiar; los repos de GitHub no se tocan. Reemplaza "los clones viejos se conservan"
  de 2026-12-07.
- 2026-12-11: `house-rules` y `AI-NATIVE-SDLC.md` salen del monorepo. Denis: "House rules act as
  a main rules about what agents do", "own repo, and AI-NATIVE-SDLC goes out too"
  (msg_c57ea984cf7d, a). `Ranteck/house-rules` vuelve a ser el repo principal, deja de ser espejo
  y conserva su historial; la skill `ai-native-sdlc` sigue en el monorepo. Detalle en
  `intent/house-rules-fuera/`. Reemplaza `house-rules` en la lista de carpetas de arriba.
- 2026-12-12: pushear a repos existentes deja de pedir OK porque el harness lo controla.
  Denis: "Just do it by yourself. Don't ask me. This is why I have a harness to manage all this."
