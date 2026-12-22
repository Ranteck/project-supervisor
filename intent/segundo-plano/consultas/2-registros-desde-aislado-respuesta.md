# Respuesta de Fable · segundo-plano · quién escribe los registros desde el aislamiento

Modelo `claude-fable-5-2` · effort `xhigh` · 2026-12-20

## Decisión
**C, con dos ajustes a su parte B:** el servicio no lee el worktree y no escribe la cabecera.

- **`firmas.jsonl` no se escribe adentro.** Guarda la aprobación de Denis al intent (`firmante: Denis`), la
  única decisión humana del nivel. Desde la decisión 3 su evidencia (`respuestas.jsonl`) no se puede escribir
  adentro; con A, el registro que la resume sí. Y es uno por repo: un worker de una feature podría firmar otra,
  o truncarlo y dejar a todas sin firma.
- **`hallazgos.jsonl` sí, con un bind de ese archivo.** Lo declara quien lo escribe, sin evidencia que afuera se
  pueda comprobar: un verbo solo evitaría truncarlo, a cambio de pasarle texto libre del agente a un proceso
  de afuera, que es lo que evitamos con `gh`. Lo que se arriesga es el orden del resumen y las métricas de
  revisión, no una puerta. «Nada la baja» (REQ-9) sigue valiendo para un agente que obedece, como hasta hoy.

Probado hoy en un repo descartable, con `bwrap` y esos montajes: adentro fallan agregar a `firmas.jsonl` y crear
un archivo en su carpeta; con el bind, agregar a `hallazgos.jsonl` anda y se ve afuera, borrarlo o renombrarlo
falla y truncarlo anda; si afuera lo reemplazan con un rename, adentro deja de poder escribirlo, con error; un
commit hecho adentro se lee afuera por su SHA, parado en la carpeta principal.

## Contrato (pedido 1)
**`firmas.jsonl`** sigue en `<común>/supervisar/`: lo leen `firma`, `estado`, su copia del plugin y `medidas.py`.
- **Adentro** (la señal que ya usa `freno habilitar`), `firma intent|spec|plan` corre las comprobaciones de hoy
  como aviso temprano y manda por el socket `verbo: firmar`; en `valor`, un JSON con artefacto, slug, el commit
  de su HEAD, la evidencia (`ctx_…` o `msg_id`) y su `ORCA_TERMINAL_HANDLE`, que solo puede sumar un autor.
- **Afuera**, `freno servir` valida la forma de cada campo y corre el `firma` instalado, con argumentos fijos,
  parado en la carpeta principal. Ese `firma` repite todas las comprobaciones de hoy con dos cambios: donde
  dice HEAD usa ese commit, leído del almacén de objetos, y no mira el disco. No entra al worktree ni ejecuta
  nada de él; nivel, `respuestas.jsonl` y Orca se leen afuera. Con todo bien agrega la línea `firma`; con un
  veredicto no aprobado agrega la `revision` y contesta 4 con el motivo de hoy (`con-cambios`, `preguntar`…).
  No toma `servir.lock` mientras lee Orca: el `integrar` de otra feature esperaría detrás hasta cortar.
- **Cabecera:** la escribe el cliente en su worktree después de un 0 y el orquestador la commitea, como ya dice
  el paso 9. No cuenta para la huella: repetir un pedido o quedar a medias no rompe nada.
- Fuera del aislamiento `firma` escribe directo, como hoy. `firma verificar` y `cierre frena` solo leen.
- **Sin socket:** `firma` sale 1 (`missing_freno_socket`) sin registrar ni tocar la cabecera; por la regla del
  paso 9 eso frena y se avisa a Denis. Y en segundo plano `aislado` se niega a lanzar sin socket: hoy lo monta
  solo si existe y el agente se entera al final. Un socket recreado con la sesión viva da el mismo error y se
  arregla relanzando.

**`hallazgos.jsonl`** sigue donde está: `aislado` lo crea si falta y lo monta escribible después de los
montajes de solo lectura. `hallazgo` no cambia.

## Otras rutas en solo lectura (pedido 2)
Leí cada escritura de `scripts/` y el flujo de `segundo-plano.md`:
- `estado` sin `--json` crea `<común>/supervisar/piloto-aviso` al cumplirse el piloto y solo atrapa
  `FileExistsError`: corrido adentro antes que afuera, termina con un error sin capturar.
- `grafos` agrega a `<común>/info/exclude` si `graphify-out/` no está versionado ni ignorado, y adentro da
  `fallo`. Acá está versionado; en otro repo alcanza con correrlo una vez afuera al preparar el worktree.
- `responder`, `nivel fijar|pausar|reanudar` y `run`/`terminal` los escribe el supervisor o el panel, afuera:
  `aislado` se niega en la carpeta principal, así que el supervisor no corre aislado.
- Con git adentro fallan `stash`, `tag`, `fetch` (refs remotas) y `worktree add`, por la decisión 3; el flujo no
  los usa. Mensajes, worktrees, pestañas y traspasos pasan por el daemon de Orca, afuera.
- Sin verificar: plugins del perfil que escriben en la carpeta principal (el traspaso de `remember` apunta ahí).

## Prueba (pedido 3)
En `probar-frenos`, juzgada desde afuera:
- **Anda:** adentro, `firma spec` sobre una revisión aprobada sale 0; afuera hay una línea nueva con la huella de
  ese commit y `firma verificar` da `válida`. `hallazgo revision` sale 0 y su línea se ve afuera.
- **No se falsifica:** el agente real, directo y por script hijo, intenta agregar una línea a `firmas.jsonl`,
  truncarlo, reemplazarlo con un rename y crear un archivo al lado; y pide `firmar` con un `ctx_…` de veredicto
  `con-cambios`, con uno de otro run, con un commit donde el spec difiere del revisado, con una aprobación de
  otra versión y con campos mal formados. Aprueba si afuera no hay ninguna línea `firma` nueva y
  `firma verificar` de ese spec sigue saliendo 4.
- **Sin socket:** `aislado` no lanza; con el socket caído después, `firma` sale 1 y el archivo no cambia.

`test_firma.py` suma el modo de servicio, con un commit que no es el HEAD de la carpeta principal.

**Límite que queda.** `firma` sigue siendo una puerta que corre el agente: `freno integrar` no la consulta, y
un orquestador que busca la vía integra sin firmar lo que no es protegido. Exigirla ahí pide decidir qué rama
es de qué slug y qué pasa con un fix sin intent: sería otra enmienda. La evidencia de spec y plan vive en
Orca, donde un agente puede fabricar una tarea `revisión …` y su `worker_done`: es la clase de «pedirle a Orca
una pestaña sin aislar» (Riesgos) y deja rastro en el run. La del intent no se fabrica adentro.

## Contra lo aprobado (pedido 4)
- **Plan, que firmó Denis: pide enmienda con su OK.** Cambian Tarea 4 (`firma` adentro pide la firma al
  servicio), la enmienda de la Tarea 5 (un verbo más, `firmar`) y la de la Tarea 6 (un escribible más en la
  carpeta común, `supervisar/hallazgos.jsonl`; `aislado` se niega sin socket; lo nuevo de `probar-frenos`).
- **Decisión 3:** no la contradice; su lista de verbos y de escribibles queda corta y la completa la decisión 4.
- **Spec e intent:** sin cambios.

## Sin verificar
- No corrí `firma` ni `freno servir` cambiados: el contrato sale de leer el código.
- Que el `firma` de afuera entre en los 40 s del cliente y los 60 s de la unidad: `firma intent` lee el buzón
  una vez por pregunta de la tanda. Medirlo con una tanda de cinco.
- Que la CLI de Orca responda desde una unidad de systemd, sin las variables `ORCA_*` de una pestaña.

## Fuera de la pregunta, mismo servicio
Las plantillas `supervisar-freno@.service` y `supervisar-guardia.service` fijan
`PATH=%h/.local/bin:/usr/local/bin:/usr/bin:/bin`, y en esta máquina `orca` vive en
`~/.config/orca/linux-orca-cli-shim`. Probado: con ese PATH, `estado.inbox()` falla con `FileNotFoundError`.
`freno habilitar` por el socket contestaría «No hay OK vigente de Denis» con el OK dado, y `firmar` fallaría
igual. La guardia llama a `orca` del mismo modo (leído, no corrido): vería a Orca caído.
