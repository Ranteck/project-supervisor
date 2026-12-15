# Intención: project-supervisor (supervisión de orquestadores)
Autor: Denis · Estado: borrador · Fecha: 2026-12-15

## Problema
Coordinar varios orquestadores en paralelo sin vigilarlos y contestar sus preguntas incluso desde
el celular (propuesta de la revisión de producto que Denis eligió, `msg_8d7972e617a2`, a).

## Resultado esperado
Lo que Denis ya dijo en las features vigentes: "algo en telegram donde caigan ahí
las preguntas como botones para que sea solo tocar" (`intent/telegram/`) y "mayor visibilidad en
el movimiento de los bots" (`intent/observabilidad-panel/`).

Métricas de éxito (Denis, `msg_f8d14e794f70`, d): "una combinación de todo (tiempo de espera,
intervenciones y tokens)". Las preguntas esperan menos, Denis entra menos a las pestañas y se ve
si los tokens "están bien o hay cosas que no sirven, muchas vueltas o se desperdician" (para eso
está Langfuse).

## Usuarios y sistemas afectados
Denis, en la PC y en el celular, y quien lo necesite: "Funciona para mí y para el que lo
necesite" (`msg_72547e9985b4`, a). Los perfiles `~/.claude` y `~/.claude-personal`, que instalan el
plugin `project-supervisor`; Orca, su panel y su bot; y los espejos públicos de cada carpeta.

## Restricciones
- Los repos originales nunca se borran ni se archivan; siguen como espejos del monorepo.
- Renombrar, archivar, crear repos o cambiar su visibilidad pide el OK de Denis, uno por uno.
  Pushear a repos existentes no lo pide: "This is why I have a harness to manage all this."
- `house-rules` y `AI-NATIVE-SDLC.md` viven fuera del monorepo (`Ranteck/house-rules`).

## Fuera de alcance
- Skills y plugins fuera del flujo de supervisión (`daily-flock`, `backoffice-flock`,
  `graph-engineer` y similares) y las de terceros: el monorepo junta "solo las del flujo de
  supervisión" (Denis, `msg_80c2d51a7c54`, a).
- Que cada espejo se instale y funcione solo, y detectar espejos desincronizados: los espejos
  siguen como hoy (`msg_72547e9985b4`, a).

## Preguntas abiertas
- Umbrales de cada métrica (p. ej., minutos máximos de espera de una pregunta).

## Cambios
- 2026-12-15: la migración al monorepo terminó (prueba final aprobada el 2026-12-12) y quedó en
  `intent/archivo/migracion/`. Denis aprobó por el supervisor, "Si todo", archivarla y escribir
  este intent sobre el producto a partir de los hallazgos 1, 2, 3 y 5 de la revisión.
- 2026-12-15: el monorepo junta solo el flujo de supervisión; deja sin efecto el "conglomerado;
  ante la duda, lo nuevo entra" del 2026-12-10 (`msg_80c2d51a7c54`, a).
