# Intención: project-supervisor (supervisión de orquestadores)
Autor: Denis · Estado: borrador · Fecha: 2026-12-15

## Problema
Pendiente de Denis (pregunta 1). Propuesta de la revisión de producto, sin confirmar: coordinar
varios orquestadores en paralelo sin vigilarlos y contestar sus preguntas incluso desde el celular.

## Resultado esperado
Pendiente de Denis. Lo que ya dijo en las features vigentes: "algo en telegram donde caigan ahí
las preguntas como botones para que sea solo tocar" (`intent/telegram/`) y "mayor visibilidad en
el movimiento de los bots" (`intent/observabilidad-panel/`).

Métricas de éxito: pendientes (pregunta 3).

## Usuarios y sistemas afectados
Denis, en la PC y en el celular. Los perfiles `~/.claude` y `~/.claude-personal`, que instalan el
plugin `project-supervisor`; Orca, su panel y su bot; y los espejos públicos de cada carpeta.

## Restricciones
- Los repos originales nunca se borran ni se archivan; siguen como espejos del monorepo.
- Renombrar, archivar, crear repos o cambiar su visibilidad pide el OK de Denis, uno por uno.
  Pushear a repos existentes no lo pide: "This is why I have a harness to manage all this."
- `house-rules` y `AI-NATIVE-SDLC.md` viven fuera del monorepo (`Ranteck/house-rules`).

## Fuera de alcance
- Alcance del monorepo: pendiente (pregunta 2). Hoy chocan "solo las del flujo de supervisión"
  (2026-12-07) y "un conglomerado de sus skills y plugins; ante la duda, lo nuevo entra"
  (2026-12-10).

## Preguntas abiertas
1. ¿Cuál es hoy el problema que resuelve el producto?
2. ¿El monorepo es solo supervisión o un conglomerado de skills y plugins?
3. ¿Cómo se mide el éxito?
4. Hallazgos 4 (usuario externo como objetivo) y 6 (espejos desincronizados) de la revisión, en
   `intent/avance.md`: ¿entran?

## Cambios
- 2026-12-15: la migración al monorepo terminó (prueba final aprobada el 2026-12-12) y quedó en
  `intent/archivo/migracion/`. Denis aprobó por el supervisor, "Si todo", archivarla y escribir
  este intent sobre el producto a partir de los hallazgos 1, 2, 3 y 5 de la revisión.
