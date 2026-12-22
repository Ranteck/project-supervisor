# Consulta a Fable: supervisor a pedido (2026-12-22)

Solo lectura: no edites nada salvo `intent/supervisor-a-pedido/respuesta-fable.md`, que escribís vos.
No toques el worktree de `segundo-plano` ni escribas en otras pestañas.

## Qué decidir
Si `intent/supervisor-a-pedido/intent.md` (borrador) está bien planteado. Denis pidió: «mandale esta
revision a fable, si lo aprueba. queda aprobado». O sea que tu «aprobado» lo pasa a aceptado sin otra
lectura suya: rechazá o pedí cambios si algo no cierra.

## Posición que hay que revisar
1. El panel cubre el papel de mensajero del supervisor; queda el de coordinar, que hace falta cuando
   varios trabajos de un proyecto se cruzan, no según cuántos orquestadores haya.
2. Denis propuso que «el supervisor actue como filtro dado que los ultimos cambios que hago es
   justamente para eso, que pueda actuar muchas cosas solo». La respuesta fue que el filtro va en el
   orquestador (REQ-5 y REQ-7 de `segundo-plano`), porque el supervisor decidiría lo mismo con menos
   contexto. Denis contestó «dale».
3. Se hace después del piloto de `segundo-plano`.

## Evidencia
- El supervisor hace más que mensajería: `supervisar/skills/supervisar/SKILL.md`, «Si sos el supervisor».
- En contra de la posición, en `/home/denis/orca/workspaces/project-supervisor/segundo-plano`:
  `supervisar/skills/supervisar/assets/segundo-plano.md` le da al supervisor tareas fuera del
  aislamiento (nivel, tanda, worktrees, limpieza, resumen, retomar caídos), y `scripts/guardia`
  (`_supervisor_vivo` y su uso) avisa «supervisor caído» si hay runs abiertos y su pestaña no vive.
- El buzón es `<git-common-dir>/supervisar/run`; hoy lo crea solo el supervisor. Sin él, `estado` da
  `missing_run` y la skill manda seguir sin supervisor.
- Preguntas a supervisores desde el 2026-12-08, contadas por texto del inbox de Orca (aproximado, e
  incluye alguna que contestó un supervisor): 226; 223 respondidas; 158 sin recomendada marcada; de las
  65 con recomendada, 55 eligieron esa.
- `segundo-plano` cambia `SKILL.md` (con tope de 34.000 bytes, casi lleno), `estado`, `responder`,
  `handoff-clear` y el release del panel.

## Descartado
- Un supervisor abierto en cada proyecto, siempre: repite lo que hace el panel.
- Que todo caiga al bot: lee las mismas preguntas que el panel y Denis lo tiene pausado.

## Qué contestar
En `respuesta-fable.md`, hasta 400 palabras:
- Veredicto: aprobado, aprobado con cambios o rechazado.
- Si hay cambios, el texto exacto a reemplazar. Marcá aparte los que cambien algo que Denis decidió:
  esos vuelven a él.
- Tu respuesta a las dos preguntas previas al spec, con el motivo.
- Si el punto 2 está mal, decilo: es donde se le llevó la contra a Denis.
- Si algo de esto se puede hacer en paralelo con `segundo-plano` sin pisarlo.

Al terminar, avisá:
`orca orchestration send --to term_11923e5d-1fa1-406b-8bb9-5e610e3e953d --subject "respuesta fable: supervisor-a-pedido" --body "<veredicto>"`

## Agregado 11:10: Denis cambió la premisa
Después de leer que en segundo plano el supervisor hace tareas fuera del aislamiento y que la guardia
avisa si se cierra, dijo: «ok, entonces no lo cerremos, dejemos al supervisor. Sino preguntale a fable
y que lo vea el». Por defecto, entonces, el supervisor queda abierto, y te deja a vos ver si conviene
otra cosa. Esto manda sobre el borrador, que todavía propone cerrarlo.

Elegí una y justificala:
- a) Descartar el intent: con el supervisor abierto, no hace falta.
- b) Reducirlo a lo que no depende de cerrarlo: que un proyecto sin supervisor tenga buzón y que cada
  pregunta con opciones traiga su recomendada. Es la que prefiere quien consulta.
- c) Mantenerlo como está, solo en foco, si hay una razón fuerte contra dejarlo siempre abierto.

Con a) o b), «aprobado» cierra el tema; con b), dejá el texto exacto del intent reducido. Con c), que va
contra lo que Denis dijo por defecto, la decisión vuelve a él con tu motivo.
