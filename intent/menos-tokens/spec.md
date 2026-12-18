# Spec: que los orquestadores gasten menos tokens (desde intent.md 2026-12-18)
Estado: borrador

Mediciones en `evidencia.md` y `relevamiento.md`.

## Requisitos
- REQ-1 MUST: desde el 30 % de contexto (300 mil de 1 millón) el orquestador traspasa al cerrar el paso
  en curso, nunca con una entrega a medio revisar. Origen: Resultado 1; Restricciones.
- REQ-2 MUST: antes de traspasar, lo que solo está en la conversación queda en un archivo commiteado que
  el prompt nombra junto con la sesión vieja, que se puede consultar. Origen: Resultado 1, "que no se
  pierda info necesaria".
- REQ-3 MUST: todo orquestador, abierto o retomado, corre con el resumen automático en 500 mil.
  Origen: Resultado 1.
- REQ-4 MUST: el orquestador corre en high hasta que se acepta el plan; ahí traspasa, sin esperar al 30 %,
  a una sesión en medium. Al retomar rige el mismo nivel. Origen: Resultado 3.
- REQ-5 MUST: en los dos perfiles, un proyecto sin configurar carga solo los plugins de la base común;
  cada proyecto suma los suyos y sus worktrees los heredan. Origen: Resultado 2.
- REQ-6 MUST: cada servidor MCP propio carga solo en los proyectos que lo usan. Origen: Resultado 2.
- REQ-7 MUST: cada proyecto relevado apaga los conectores de claude.ai que no usa; nunca se apagan en
  general. Origen: Resultado 2; Restricciones.
- REQ-8 MUST: nada se apaga sin que Denis apruebe la lista por proyecto, con el uso de cada ítem. Origen:
  Restricciones.
- REQ-9 MUST: cada cambio de configuración tiene copia previa y una vuelta atrás probada. Origen:
  Restricciones.
- REQ-10 MUST: si el proyecto tiene índices de graphify o CodeGraph, cada worktree nuevo arranca con los
  suyos, del código de su rama y sin gastar tokens de LLM. Origen: Resultado 4.
- REQ-11 MUST: orquestadores y workers consultan graphify para documentación y CodeGraph para código antes
  de buscar o leer en crudo. Origen: Resultado 4.
- REQ-12 MUST: los tokens por llamada y las vueltas por paso se calculan igual que la línea de base, y
  queda anotado medir los dos intents siguientes. Origen: Medida.

## Capacidades y escenarios
### Traspaso (REQ-1, 2, 3)
- GIVEN 31 % y una entrega a medio revisar · THEN termina la revisión, anota lo que falta y traspasa.
- GIVEN un traspaso a mitad de un plan · WHEN arranca la nueva · THEN nombra el paso siguiente, los workers
  y las preguntas abiertas, sin repetir trabajo ni volver a preguntar lo decidido.
- GIVEN 30 % y un turno de 88 mil tokens (el máximo medido) · THEN el resumen no se dispara.

### Esfuerzo (REQ-3, 4)
- GIVEN un orquestador caído con plan aceptado y `xhigh` en el perfil · WHEN se lo retoma con el comando
  de `estado` · THEN corre en medium y con 500 mil; sin plan aceptado, en high.

### Plugins, MCP y conectores (REQ-5 a 9)
- GIVEN un proyecto nuevo · WHEN abre una sesión · THEN carga solo la base.
- GIVEN trading o Flock · WHEN abre una sesión, también en un worktree · THEN tiene todo lo aprobado para
  él y no lo demás.
- GIVEN la lista sin aprobar · THEN no cambia ninguna configuración.
- WHEN se deshace un cambio · THEN la configuración queda igual a la previa.

### Grafos (REQ-10, 11)
- GIVEN un worktree nuevo · WHEN se busca código que solo está en su rama · THEN CodeGraph lo encuentra;
  un documento, graphify.
- GIVEN un proyecto sin índices · THEN no se crean.

### Medida (REQ-12)
- WHEN se mide la muestra de `evidencia.md` · THEN da 241 mil.

## Concerns
- **Base propuesta:** la del intent más `cc-plugin-you-should-know`, que da los avisos «✦» que lee el
  supervisor. `context7` entra solo si se autentica: hoy se usa su conector.
- **Se apagarían** `ponytail` y los estilos `explanatory` y `learning`: cambian cómo responde Claude.
- **MCP propios:** no pueden quedar apagados por defecto; hay que pasarlos a cada proyecto en
  `.claude.json`, que el intent no nombra. Pide enmienda.
- **Conectores:** un proyecto nuevo arranca con todos.
- **Más traspasos:** cada uno paga un arranque (128 mil en esta sesión, con las skills).
