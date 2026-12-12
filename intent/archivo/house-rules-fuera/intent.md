# Intención: house-rules fuera del monorepo
Autor: Denis · Estado: aceptado · Fecha: 2026-12-11

## Problema
Las reglas que actúan como arnés de todos los proyectos quedaron copiadas dentro de
`project-supervisor`: "the house rule project, where it acts as a harness of every running or
every project, also copy inside project supervisor. This wasn't the first idea. House rules act as
a main rules about what agents do." Hoy `~/.claude{,-personal}/HOUSE-RULES.md` y
`AI-NATIVE-SDLC.md` apuntan a carpetas del monorepo, y `Ranteck/house-rules` es solo su espejo.

## Resultado esperado
"own repo, and AI-NATIVE-SDLC goes out too":
- `Ranteck/house-rules` vuelve a ser el repo principal de las reglas, clonado en
  `~/Proyectos/house-rules`, con `HOUSE-RULES.md` y `AI-NATIVE-SDLC.md`, y se edita ahí.
- Los enlaces de `~/.claude` y `~/.claude-personal` apuntan a ese clon.
- `house-rules/` y `ai-native-sdlc/AI-NATIVE-SDLC.md` salen del monorepo; `house-rules` sale del
  workflow de espejos. La skill `ai-native-sdlc` sigue en el monorepo con su espejo.
- El README raíz del monorepo y el de `Ranteck/house-rules` dicen dónde vive cada cosa.
- Quien instala `Ranteck/ai-native-sdlc` desde GitHub sigue teniendo un `install.sh` y un README
  que funcionan, aunque la regla ya no esté ahí (hoy el script la enlaza y agrega
  `@AI-NATIVE-SDLC.md` al `CLAUDE.md`). El spec elige cómo, y evalúa si `install.sh` sigue
  haciendo falta ahora que la skill se instala con el plugin (Denis preguntó por qué la necesita).

## Usuarios y sistemas afectados
Denis (los dos perfiles cargan las reglas en cada sesión), el workflow de espejos, el monorepo y
quien instala las reglas desde `Ranteck/house-rules`.

## Restricciones
- No se pierde historial ni estrellas de `Ranteck/house-rules`.
- `house-rules` sale del workflow de espejos antes de publicar cambios en el repo suelto, para
  que un push al monorepo no los pise.
- Las reglas nunca quedan sin cargar: los enlaces se cambian a un archivo ya existente.
- Push, crear o renombrar repos, borrar y cambiar instrucciones globales piden OK de Denis (texto
  concreto en este último caso).
- No tocar `supervisar-orca/` ni `supervisar/` (los trabaja `responder-desde-panel`).

## Fuera de alcance
- Partir el marketplace en plugins elegibles o hacer de las reglas un plugin: queda para después.
- Cambiar el contenido de las reglas.

## Preguntas abiertas
Ninguna.

## Cambios
- 2026-12-11: «antes de editar el repo suelto» pasa a «antes de publicar cambios en el repo
  suelto», como ya precisaban REQ-4 y el plan: el riesgo es el push, no el commit local (prueba
  final task_8f1ee50ec86f; msg_482710a24fe0, a).
