# Plan: arreglos de la auditoría del panel (desde intent.md 2026-12-19)
Estado: aceptado (Denis, 2026-12-19: «Fix them all»)

Sin spec aparte: cada plan trae su resultado exacto y su verificación. Todo va en una sola entrega.

### Tarea 1: panel
`002`, `001` y `004`, en ese orden (los tres tocan `supervisar-orca/src/panel.tsx` y su test: un solo worker).

### Tarea 2: README y ajustes
`003`, más la línea del README que pide `004`.

### Tarea 3: catálogo
Volver a fijar `supervisar/orca-catalog.json` una sola vez, con todo lo anterior commiteado (`CLAUDE.md`, «Entrega»).

## Entrega y vuelta atrás
- Antes de la prueba final: el catálogo fijado (Tarea 3); `test_catalogo.py` sale con 0.
- Después del merge: `orca plugin update local.supervisar-orca` y `orca plugin restart local.supervisar-orca` en la
  carpeta principal.
- Comprobación: el `contentHash` instalado es el del catálogo, y una captura con
  `orca plugin shot local.supervisar-orca --width 390` muestra el panel con los cambios visibles en la lista.
- Señal para volver atrás: el panel no abre, no lista las preguntas o no deja responder.
- Cómo deshacer: `CLAUDE.md`, «Entrega».
