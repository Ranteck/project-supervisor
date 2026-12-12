# Spec: project-supervisor (desde intent.md 2026-12-09)
Estado: aceptado

## Requisitos
- REQ-1 MUST: `Ranteck/project-supervisor` tiene una carpeta por repo (`supervisar`, `orquestar`,
  `handoff-clear`, `ai-native-sdlc`, `jam-noctura`, `house-rules`, `supervisar-orca`) cuyos commits originales
  siguen en el historial, idénticos. Origen: Resultado esperado.
- REQ-2 MUST: el README raíz parte del de `supervisor-orchestrator` y lista cada skill, qué hace y
  su espejo. Origen: Resultado esperado.
- REQ-3 MUST: la raíz es un marketplace con un solo plugin, `project-supervisor`, que expone las
  siete skills (`supervisar`, `orquestar`, `handoff-clear`, `ai-native-sdlc`, `turno-noche`,
  `apagado-seguro`, `despertador-limite`) y los cinco agentes de `orquestar`. Origen: Resultado
  esperado.
- REQ-4 MUST: en los dos perfiles, el plugin se instala desde la carpeta local y un cambio se ve
  en la sesión siguiente o con `/reload-plugins`, sin reinstalar, como con los symlinks. Origen:
  Resultado esperado, "reemplaza los symlinks".
- REQ-5 MUST: terminada la migración, ninguna skill ni agente del flujo aparece dos veces. Origen:
  Resultado esperado.
- REQ-6 MUST: cada skill responde a su nombre suelto y hace lo mismo que antes, incluidos los
  scripts de otra skill y el hook que carga el intent; la excepción es el bug de ventana de
  `contexto` (intent, Cambios 2026-12-10). Los agentes pasan a
  `project-supervisor:<agente>`. Origen: Fuera de alcance; Cambios 2026-12-09.
- REQ-7 MUST: `HOUSE-RULES.md` y `AI-NATIVE-SDLC.md` siguen cargándose desde `~/.claude`, pero
  apuntando al monorepo. Origen: Resultado esperado.
- REQ-8 MUST: al publicar el monorepo, cada espejo recibe los cambios de su carpeta como commits
  normales, sin paso manual ni reescribir historia; conserva URL, estrellas y forks, y su README
  avisa que se edita en el monorepo. Origen: Resultado esperado, "cada vez que yo actualice ese
  repo […]"; Restricciones.
- REQ-9 MUST: quien instaló `orquestar` desde `Ranteck/claude-orquestador` lo sigue usando y
  actualizando igual. Origen: Usuarios afectados; Cambios 2026-12-09.
- REQ-10 MUST: `supervisar` y `handoff-clear` entran juntas, y `supervisor-orchestrator` pasa a
  espejo, tras cerrar `supervisar-orca`; hasta entonces funciona desde su lugar y su `.git/supervisar/` no se toca.
  Origen: Restricciones.
- REQ-11 MUST: crear o renombrar un repo y cambiar el CLAUDE.md global piden OK de Denis,
  uno por uno. Pushear a un repo existente se hace sin pedir OK. Ningún repo se borra ni
  archiva en GitHub. Origen: Restricciones, Fuera de alcance, Cambios 2026-12-12.
- REQ-12 MUST: los intents de cada repo quedan dentro de su carpeta (`supervisar/intent/`), y los
  clones viejos se conservan hasta el cierre; después de la prueba final se borran (Cambios
  2026-12-11). Origen: Cambios 2026-12-07 y 2026-12-11.

## Capacidades y escenarios
### Historial (REQ-1)
- GIVEN el monorepo migrado WHEN Denis corre
  `git log $(git subtree split --prefix=jam-noctura HEAD)`
- THEN ve los 32 commits originales de `jam-noctura` (autores, fechas y SHA intactos) y los posteriores. (`git log --
  <carpeta>/` no los muestra: conservan sus rutas sin prefijo; enmienda 2026-12-09,
  msg_45a56f4e3528.)

### Plugin en vivo (REQ-3, REQ-4, REQ-5, REQ-6)
- GIVEN el plugin instalado desde la carpeta local en los dos perfiles
- WHEN Denis edita un `SKILL.md` y corre `/reload-plugins`
- THEN la skill cambia sin reinstalar y figura una sola vez.

### Script entre skills (REQ-6)
- GIVEN el plugin WHEN `turno-noche` consulta el uso de tokens
- THEN corre el script de `despertador-limite` sin rutas `~/.claude/skills`.

### Espejo (REQ-8)
- GIVEN un commit en `jam-noctura/` WHEN Denis publica el monorepo
- THEN `Ranteck/jam-noctura` lo recibe como avance rápido.
- GIVEN un espejo con un commit directo WHEN se publica el monorepo
- THEN su sincronización falla y avisa, sin forzar nada.

### Usuario existente (REQ-9)
- GIVEN alguien con `orquestar@claude-orquestador` WHEN actualiza
- THEN recibe la versión nueva, con agentes `orquestar:<agente>`.

### Antes de cerrar `supervisar-orca` (REQ-10)
- GIVEN `supervisar-orca` abierto WHEN se migran las otras carpetas
- THEN `supervisar`, incluido el script `contexto` de `handoff-clear`, sigue funcionando.

## Concerns
- **`handoff-clear` y `supervisar`:** `supervisar` usa el script `contexto` de `handoff-clear` por
  ruta fija. Migrar `handoff-clear` antes obliga a dejar su symlink y duplicarla (choca con REQ-5).
  Decidido (msg_6f6d08e6a93e, a): migran juntas, en REQ-10.
- **Credencial de los espejos:** sincronizar solo pide un token con escritura en seis repos, como
  secreto del monorepo; si se filtra, sirve para todos.
- **Contribuciones en los espejos:** un PR mergeado en un espejo frena su sincronización hasta
  traerlo a mano al monorepo.
- **Dos prefijos:** `orquestar/SKILL.md` sirve al plugin (`project-supervisor:`) y al espejo
  (`orquestar:`). Ya pide el nombre exacto de la lista de agentes; solo cambia el ejemplo.

## Cambios
2026-12-12: el push a repos existentes deja de pedir OK en REQ-11 porque el harness lo controla.
Denis: "This is why I have a harness to manage all this."
