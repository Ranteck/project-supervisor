# Consulta de diseño: preguntas por Telegram (revisión cruzada, house rules 8.4)

Sos uno de los dos arquitectos. Proponé tu diseño **sin leer** los otros archivos de
`intent/telegram/arquitectura/` salvo `relevamiento.md` y este. Es de solo lectura: no edites
nada del repo salvo tu archivo de respuesta.

## Leé
- `intent/telegram/intent.md` (aceptado por Denis): qué se quiere y sus restricciones.
- `intent/telegram/arquitectura/relevamiento.md`: hechos verificados del repo, Orca y Telegram.
- Lo que necesites de `supervisar/skills/supervisar/SKILL.md`, `supervisar/skills/supervisar/scripts/estado`
  y `supervisar-orca/src/`.
- No hay spec ni plan todavía.

## Qué decidir
Las decisiones costosas de revertir que el intent no resuelve:
1. **Dónde vive el bot y su ciclo de vida:** proceso propio en la PC, parte del plugin
   `supervisar-orca`, parte de `supervisar` u otra cosa; cómo arranca, cómo se recupera y qué
   pasa si el runtime de Orca o la red no están.
2. **Contrato de datos:** de dónde saca las preguntas abiertas de todos los proyectos con
   supervisor y cómo manda la respuesta siguiendo el protocolo de `supervisar`.
3. **El resumen de "Más":** cómo lo escribe el orquestador al preguntar y cómo llega al bot.
   Si cambia el protocolo de `pregunta:` (contrato público usado por `estado`, el panel y el bot
   de Orca), decí cómo queda compatible con preguntas sin resumen.
4. **Consistencia entre canales:** cómo desaparece en Telegram lo respondido en el panel, el
   supervisor o la pestaña, y al revés; cómo se evita una respuesta doble.
5. **Seguridad y configuración:** token y chat de Denis, dónde viven y cómo se validan.
6. **Límites con el trabajo en paralelo:** `feat/panel-claridad` toca el plugin.

## Ya descartado
- El plugin de canal oficial de Telegram para Claude Code: necesita una sesión de Claude y su
  cuota, que la restricción excluye.
- Cambiar el bot de Orca: Denis lo deja como está (Cambios 2026-12-15 del intent).
- Que el bot recomiende o use un LLM: fuera de alcance.

## Formato de tu respuesta
Hasta 900 palabras, en español: por cada decisión, tu elección, la alternativa principal que
descartaste y por qué, y los supuestos que la sostienen. Cerrá con los riesgos que ves y qué
tendría que probar el plan. Citá archivo:línea cuando te apoyes en el código.
