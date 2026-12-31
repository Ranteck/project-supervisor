# Reglas comunes de los encargos

- Leé enteros `intent/reparto-por-margen/intent.md`, `spec.md` y `plan.md`. Están aceptados: no los cambies. Si algo del encargo
  los contradice, o falta una decisión que cambia el comportamiento, preguntá con `orca orchestration ask` antes de seguir.
- Primero corré `python3 supervisar/skills/supervisar/scripts/grafos` en tu carpeta y esperá a que termine. Para ubicar código usá
  `codegraph explore "<símbolos>"`; para documentos, `graphify query "<pregunta>"`. Leé directo solo si el índice falta o falla.
- Trabajá solo en tu worktree. No delegues la tarea. No busques ni leas nada en `~/.config` ni en perfiles del navegador, y no
  escribas en `~/.local/state`: los tests usan un HOME temporal.
- El repo es público: ni en archivos ni en commits pongas nombres o datos de repos privados, secretos o fallas de seguridad.
- Commits en inglés, Conventional Commits, `feat(repartir): …` o `docs(reparto-por-margen): …`. Commiteá en tu rama; sin push ni
  merge.
- No aflojes, saltees ni borres una prueba para que pase. Las que el plan declara en «Pruebas existentes que cambian» se pueden
  cambiar solo donde el spec cambió el comportamiento: listá cada una, con el REQ que lo pide.
- Si algo sigue fallando tras tres intentos, frená y avisá con la evidencia.
- Al terminar, `worker_done` con: commits, comandos corridos y su resultado, cada prueba existente que cambiaste y por qué REQ,
  qué no verificaste y qué decidiste por tu cuenta.
