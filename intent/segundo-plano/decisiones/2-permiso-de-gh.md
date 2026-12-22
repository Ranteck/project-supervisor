# 2. Permiso de `gh` atado al comando exacto
Estado: aceptada · Fecha: 2026-12-20

## Contexto
El plan ata cada permiso a los blobs que cambia la feature. Crear, borrar o renombrar un repo, publicar una
release o un `gh api` que no es GET no tienen diff, y REQ-6 pide un OK por operación, destino y versión.

## Opciones
- **A: que esas acciones las corra siempre Denis a mano.** Más simple, pero el plan dice que «piden permiso» y
  que con un OK publicar pasa una vez.
- **B: permiso atado al comando.** La versión es el sha256 del comando resuelto y de todo lo que va a leer.

## Elegida y por qué
**B**, porque cumple el plan y REQ-6 sin cambiar ninguno. `gh pr merge` protegido sigue con los blobs.
- `freno pedir --operacion publicar --destino <objeto> -- gh <args>`; `scripts/gh` recalcula la versión al
  ejecutar y le pasa a `gh` los mismos bytes que verificó.
- Lo que no se puede resolver (repo, alias, extensión, archivo ilegible, opción desconocida) frena y lo corre
  Denis a mano.
- La `pregunta:` muestra comando y destino, sin contenidos; con un argumento que parece credencial, frena.

`freno instalar` pasa a absoluto un `core.hooksPath` relativo del repo solo si eso no cambia qué hooks corren
en ningún worktree; si no, sale 4. `freno desinstalar` restaura el valor anterior.

## Consecuencias
- **Tarea 6:** `probar-frenos` prueba publicar con y sin OK con este contrato.
- **Tarea 9:** las reglas usan esa forma de `freno pedir` y el plan de vuelta atrás, `freno desinstalar`.
- **Cuándo revisar:** si una versión nueva de `gh` suma opciones que leen archivos, frenan hasta agregarlas.

## Quién decidió
El orquestador, ante la pregunta del worker del paso 5 (`msg_b18cf2d6cb97`).
