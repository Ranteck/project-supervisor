# 5. Almacén de objetos de git por worktree
Estado: aceptada · 2026-12-23 · `msg_79c425d859f5` y respuesta a `msg_4a8849f5b223` · Fecha: 2026-12-23 · Firmó: Denis

## Contexto
Desde git 2.98, `git add` y `git commit` fallan adentro de `aislado`: git arma los objetos en una carpeta temporal
de `objects/` y los mueve, y `aislado` montaba aparte cada carpeta `xx`. Además, una sesión escribía en el mismo
almacén que lee la PC. Restricción: afuera, y en las otras worktrees, se lee solo lo que la PC comprobó.

## Opciones
- **A. El almacén de la worktree como `alternates` del repo.** Pros: poco código. Contras: la PC leería objetos sin
  comprobar (probado).
- **B. Un almacén por worktree que la PC incorpora recalculando cada hash.** Pros: arregla las dos causas y no toca la
  configuración de git del host. Contras: suma un paso antes de cada cambio de referencia.
- **C. Montar una versión vieja de git, o empaquetar siempre y no montar las carpetas.** Pros: menos cambios.
  Contras: conservan la escritura en el almacén común; la segunda dejó 6 tests en rojo.

## Elegida y por qué
B, con diseño de Fable 5.2.
- Adentro, `<common>/supervisar/objetos/<worktree>` es la única carpeta de objetos escribible y el principal se ve en
  solo lectura. El hook de referencias pide `freno incorporar` antes de mover la rama; `aislado` también incorpora al
  lanzar y al salir.
- **Se borra solo lo que ya entró al principal o lo que no es el objeto que su nombre dice. El pedido sale 0 solo si
  entró todo.** Lo demás se conserva y frena las referencias de esa worktree. Las primeras rondas decidían con una lista
  de casos qué borrar, y el caso que faltaba perdía un objeto válido.
- git escribe en modo estricto. Se toleran cuatro defectos de árboles que git mismo produce o que trae la historia vieja:
  `zeroPaddedFilemode`, `gitignoreSymlink`, `gitattributesSymlink` y `mailmapSymlink`.
- El certificado de cada ejecutor guarda la versión de git.

El orquestador cambió dos cosas del diseño: cada pedido incorpora solo el almacén de su worktree, con lock propio, para
que una no frene a todas; y un objeto de más de 600 MiB se conserva y hace fallar el pedido.

Sin verificar: submódulos y clones locales hechos adentro.

## Consecuencias
- La vista de la propia worktree no está protegida de otra sesión en la misma worktree. Quien no confíe lee con
  `GIT_OBJECT_DIRECTORY=/run/supervisar/objetos` o usa otra.
- Lo que está solo en el índice no llega afuera hasta la próxima incorporación; mientras tanto fallan ahí
  `git diff --cached` y `git gc`, sin perder nada.
- Sin socket (solo en foco), los commits se ven afuera recién al salir.
- Un objeto que git rechaza frena su worktree hasta que se saque o se amplíe la lista, que pide el OK de Denis. Los pasos
  están en `assets/segundo-plano.md`.
- Una worktree nueva con el nombre de una borrada hereda su objeto retenido.
- Cada actualización de git vence los certificados y pide repetir `probar-frenos`.

## Cómo revertirla
Con las sesiones cerradas: `freno incorporar` hasta que salga 0, revertir el rango («Cómo deshacer» del plan) y borrar
`<common>/supervisar/objetos`. El código anterior no commitea adentro con git 2.98: hay que volver también a git 2.56.1.

## Quién decidió
Denis: el arreglo completo y sus límites (`msg_79c425d859f5`), la versión de git en el certificado
(`msg_930280d1e715`) y conservar y frenar (respuesta a `msg_4a8849f5b223`). Diseño: Fable 5.2. Los dos cambios: el
orquestador.
