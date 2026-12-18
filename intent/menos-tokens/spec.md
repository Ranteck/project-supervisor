# Spec: que los orquestadores gasten menos tokens (desde intent.md 2026-12-18)
Estado: aceptado

Datos: `evidencia.md` y `relevamiento.md`.

## Requisitos
- REQ-1 MUST: el orquestador mide su contexto al cerrar cada turno; desde el 30 % (300 mil) no empieza
  otro paso: termina la revisión en curso y traspasa. Origen: Resultado 1; Restricciones.
- REQ-2 MUST: antes de traspasar, lo necesario que solo está en la conversación queda en un archivo
  commiteado, sin secretos ni datos personales; el prompt lo nombra junto con la sesión vieja, que se puede
  consultar. Origen: Resultado 1, "que no se pierda info necesaria".
- REQ-3 MUST: todo orquestador, abierto o retomado, corre con el resumen automático en 500 mil.
  Origen: Resultado 1.
- REQ-4 MUST: el orquestador corre en high hasta que se acepta el plan; ahí traspasa, sin esperar al 30 %,
  a una sesión en medium. Al retomar rige el mismo nivel. Origen: Resultado 3.
- REQ-5 MUST: un proyecto sin configurar carga solo los plugins de la base común; cada proyecto suma los
  suyos y sus worktrees los heredan. Origen: Resultado 2.
- REQ-6 MUST: los MCP propios siguen cargando en todos los proyectos. Origen: Denis, `msg_7d7c21f5db91`, b.
- REQ-7 MUST: cada proyecto relevado apaga los conectores de claude.ai que no usa; nunca se apagan en
  general. Origen: Resultado 2; Restricciones.
- REQ-8 MUST: nada se apaga sin que Denis apruebe la lista por proyecto, con el uso de cada ítem, y los
  cambios exactos de configuración. Origen: Restricciones.
- REQ-9 MUST: cada cambio de configuración tiene copia previa y una vuelta atrás probada. Origen:
  Restricciones.
- REQ-10 MUST: si el proyecto tiene índices de graphify o CodeGraph, cada worktree tiene los suyos, al día
  con su rama y sin gastar tokens de LLM. Origen: Resultado 4.
- REQ-11 MUST: con índice, orquestadores y workers consultan graphify para documentación y CodeGraph para
  código antes de leer en crudo; si falla, leen directo. Origen: Resultado 4.
- REQ-12 MUST: los tokens por llamada y las vueltas por paso se calculan igual que la línea de base, y
  queda anotado medir los dos intents siguientes: 193 mil o menos y hasta 0,96 vueltas. Origen: Medida.

## Capacidades y escenarios
### Traspaso (REQ-1, 2, 3)
- GIVEN 31 % y una entrega a medio revisar · THEN termina la revisión, anota lo que falta y traspasa.
- GIVEN un traspaso a mitad de un plan · WHEN arranca la nueva · THEN nombra el paso siguiente, los workers
  y las preguntas abiertas, sin repetir trabajo ni preguntas.

### Esfuerzo (REQ-3, 4)
- GIVEN un orquestador caído con plan aceptado y `xhigh` en el perfil · WHEN se lo retoma con el comando
  de `estado` · THEN corre en medium y con 500 mil; sin plan aceptado, en high.

### Plugins, MCP y conectores (REQ-5 a 9)
- GIVEN un proyecto nuevo · THEN carga solo la base.
- GIVEN trading o Flock, también en un worktree · THEN carga lo aprobado para él y nada más.
- GIVEN la lista sin aprobar · THEN no cambia ninguna configuración.
- WHEN se deshace un cambio · THEN queda la configuración previa.

### Grafos (REQ-10, 11)
- GIVEN un worktree · WHEN se busca código que solo está en su rama · THEN CodeGraph lo encuentra; un
  documento, graphify.
- GIVEN un proyecto sin índices · THEN no se crean.

### Medida (REQ-12)
- WHEN se mide la muestra de `evidencia.md` · THEN da 241 mil.

## Concerns
- **Base:** la del intent más `ponytail` (Denis, `msg_5c1aadffd350`, b) y `cc-plugin-you-should-know` («✦»); `claude-mem`, solo en el perfil
  personal; `context7`, si se autentica.
- **Se apagan** los estilos `explanatory` y `learning`.
- **MCP propios:** el intent los pedía por proyecto; Denis prefirió no tocar `.claude.json`.
- **Conectores:** un proyecto nuevo arranca con todos.
- **Más traspasos:** cada uno paga un arranque (acá, 128 mil).
