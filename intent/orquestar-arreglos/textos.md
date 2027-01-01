# Textos exactos de `orquestar-arreglos`
Estado: borrador · A1 a A4 ya aprobados (`msg_8471526b975f`); cambian A5, A6, A7, B1 y B2 · acompaña a `plan.md` · líneas contadas en `9dbbd70d`

## A. En este repo

### A1. Explorador: el índice primero (cambio 1)

`orquestar/agents/explorador.md:13-14`. Antes:

> - No modifiques archivos. En Bash usá solo comandos de lectura (ls, cat, git log, git diff, git show, grep, find).
> - Buscá de lo amplio a lo puntual: Glob/Grep primero y Read solo de los tramos relevantes.

Después:

> - No modifiques archivos del proyecto. En Bash usá solo comandos de lectura (ls, cat, git log, git diff, git show, grep, find, graphify query, codegraph explore) y `curl` para bajar una página a una carpeta temporal.
> - Si la tarea es sobre archivos del repo, consultá primero el índice que exista: `graphify query "<pregunta>"` con `graphify-out/graph.json`, `codegraph explore "<pregunta o símbolos>"` con `.codegraph/`. Después, `grep` o `find`, y Read solo de los tramos relevantes. Si el índice falta o falla, buscá directo.

### A2. Citas comprobadas en el texto (cambio 5)

`orquestar/agents/explorador.md`, regla nueva después de «Si no encontrás algo, decilo; no inventes.»:

> - Para decir si una fuente trae una frase o una cifra, buscala en el texto: `grep` en el archivo o, si es una página, `curl` y después `grep`. WebFetch devuelve un resumen y no alcanza para eso. Devolvé la línea encontrada, o «no está» con las palabras que buscaste; si la página no baja como texto, decilo.

`orquestar/skills/orquestar/SKILL.md`, plantilla del brief, línea nueva después de «Lectura:»:

> Citas: si una fuente dice o no una frase o una cifra se comprueba buscándola en el texto (`grep`; una página, bajada con `curl`), no en un resumen.

### A3. La cifra y la razón para elegir Sonnet (cambio 3)

`SKILL.md:14`. Antes, desde «Medido por Anthropic»:

> Medido por Anthropic ([fuente](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)): sobre un corpus de 21,6 M de tokens, un coordinador Fable con 25 workers Sonnet salió 47–55% más barato que los modelos solos, **pero sacó 10–12 puntos menos que Fable solo**. Repartir ahorra, pero puede costar calidad: por eso la verificación (§5) no es opcional. Con una cadena dependiente, o algo que entra en un solo contexto, **salió más caro** que el modelo caro solo con menos esfuerzo.

Después:

> Anthropic midió ([fuente](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence), leída el 2026-12-31) que repartir convino solo en dos casos: trabajo que no entra en una ventana de contexto y trabajo rutinario en el que unos pocos casos concentran el costo. En una cadena dependiente, o en algo que entra en un solo contexto, convino el modelo caro solo con menos esfuerzo. En su prueba de búsqueda de defectos, con subagentes Sonnet el puntaje quedó casi igual y con Haiku bajó: por eso la verificación (§5) no es opcional.

`SKILL.md:45`. Antes:

> - Ante la duda entre Haiku y Sonnet, elegí Sonnet: un reintento cuesta más que la diferencia de precio.

Después:

> - Haiku para ubicar, listar, aplicar cambios exactos y correr comandos; Sonnet (`model: "sonnet"`) cuando un dato faltante o mal resumido cambia una decisión. Anthropic midió en Haiku más omisiones importantes y más contenido inventado que en Sonnet.

`orquestar/README.md:121-123`. Antes:

> Anthropic lo midió ([fuente](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)):
> un coordinador grande con 25 workers Sonnet salió 47–55% más barato que los modelos solos, pero
> sacó 10–12 puntos menos de calidad. Por eso la skill trata la verificación como obligatoria.

Después:

> Anthropic midió ([fuente](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence),
> leída el 2026-12-31) que repartir convino solo cuando el trabajo no entra en una ventana de contexto
> o es rutinario y unos pocos casos concentran el costo. Con subagentes Sonnet el puntaje quedó casi
> igual y con Haiku bajó. Por eso la skill trata la verificación como obligatoria.

`orquestar/README.md:98`. Antes: «Ante la duda entre Haiku y Sonnet, la skill elige Sonnet.» Después: «La skill sube de Haiku a Sonnet cuando un dato faltante o mal resumido cambia una decisión.»

### A4. Tabla alineada con `repartir` (cambio 4)

`SKILL.md`, §2, viñeta nueva antes de «Si no existe el worker que necesitás»:

> - Si el proyecto usa la skill `repartir`, la implementación y las revisiones salen por ahí, y `ejecutor` queda para cuando `repartir` lo indique. Sin `repartir`, vale la tabla.

### A5. Los checks, alguien que no hizo el cambio

Denis: «Alguien que no hizo el cambio: quien lo lanzó o, si lo hizo él mismo, el verificador» (`msg_8abcd5296be1`, a). Reemplaza «siempre al verificador».

`SKILL.md:38`, tabla. Antes:

> | Correr tests/lint/typecheck/build/scripts y resumir resultados o logs | `verificador` | Haiku |

Después:

> | Correr tests/lint/typecheck/build de un cambio que hiciste vos; resumir logs largos | `verificador` | Haiku |

`SKILL.md:79`. Antes:

> - Revisá sin releer todo: `git status --porcelain` (incluye archivos nuevos) y `git diff HEAD --stat`, el diff de los archivos clave y el reporte del `verificador`.

Después:

> - Leé vos el diff completo, con los archivos nuevos que muestre `git status --porcelain`.

`SKILL.md:82`. Antes:

> - El `verificador` corre aparte del worker que implementó: el "tests OK" del propio `ejecutor` o `mecanico` no cuenta como verificación. Si hubo workers en paralelo, corrélo una vez más sobre el resultado integrado.

Después:

> - Los checks los corre alguien que no hizo el cambio: si lo hizo un worker, vos; si hiciste vos una parte, el `verificador`, con la suite completa y todas las fallas en el brief. El worker corre sus pruebas igual, pero su "tests OK" no cuenta como verificación. Si hubo workers en paralelo, corrélos una vez más sobre el resultado integrado.

`SKILL.md:84`. Antes:

> - Un "listo" sin evidencia (test que pasa, build ok, captura) no cuenta. La evidencia del `verificador` trae comando, exit code y tests pasados/fallados/saltados.

Después:

> - Un "listo" sin evidencia (test que pasa, build ok, captura) no cuenta. La de los checks es el registro que escribe el shell, también cuando los corrés vos: `d=$(git rev-parse --path-format=absolute --git-common-dir)/verificaciones; mkdir -p "$d"; log=$(mktemp "$d/$(date +%Y%m%d-%H%M%S)-XXXX.log"); { echo "inicio=$(date -Is) sesion=$CLAUDE_CODE_SESSION_ID carpeta=$PWD commit=$(git rev-parse HEAD) sin_commitear=$(git status --porcelain | wc -l)"; echo '$ <comando>'; <comando>; echo "exit=$? fin=$(date -Is)"; } >"$log" 2>&1; echo "$log"` (fuera de un repo, `log=$(mktemp)`). Leé su final (`tail`) y comprobá el commit, el comando, `exit=` y los tests pasados, fallados y saltados. Si el registro falta, está cortado o no coincide con el informe, se corren otra vez.

`orquestar/README.md:77-78`. Antes: «Verifica lo que vuelve: revisa las citas `archivo:línea` de las que depende una decisión y hace correr los tests a un `verificador` aparte.» Después: «Verifica lo que vuelve: lee el diff, revisa las citas `archivo:línea` de las que depende una decisión y corre los tests. Si el cambio lo hizo Opus, los corre un `verificador` aparte. La salida queda guardada.»

`supervisar/skills/supervisar/orquestador.md:153`. Antes:

> - **Aceptar:** revisá la entrega (8.2 de las house rules).

Después:

> - **Aceptar:** revisá la entrega (8.2 de las house rules): leé el diff completo y corré vos los checks, con la salida guardada; si una parte del cambio es tuya, los corre el subagente `verificador`. Las pruebas que informa el worker no cuentan como verificación.

### A6. Registro que escribe el shell

`orquestar/agents/verificador.md`, regla nueva después de «Corré solo los comandos del brief…»:

> - Guardá la salida de cada comando en un registro, sin tuberías que tapen el código de salida: `d=$(git rev-parse --path-format=absolute --git-common-dir)/verificaciones; mkdir -p "$d"; log=$(mktemp "$d/$(date +%Y%m%d-%H%M%S)-XXXX.log"); { echo "inicio=$(date -Is) sesion=$CLAUDE_CODE_SESSION_ID carpeta=$PWD commit=$(git rev-parse HEAD) sin_commitear=$(git status --porcelain | wc -l)"; echo '$ <comando>'; <comando>; echo "exit=$? fin=$(date -Is)"; } >"$log" 2>&1; echo "$log"`. Fuera de un repo, `log=$(mktemp)`.

El registro queda en la carpeta local de git y no se commitea (`msg_3deda52eacd0`, a).

`verificador.md:18`. Antes:

> - Comando(s) corrido(s), exit code y resultado: OK / FALLA (con cantidades: tests pasados/fallados/saltados, errores/warnings).

Después:

> - Por comando: ruta del registro, comando, `exit=` y cantidades (tests pasados/fallados/saltados, errores/warnings), copiados del registro. Es OK solo con `exit=0`; si no lo corriste o se cortó, decilo así.

### A7. Enmienda del intent de `orquestar`

`orquestar/intent/intent.md`, `## Cambios`:

> - 2026-12-31: se cambia el comportamiento de `explorador` y `verificador` y el texto de la skill, que estaban en Fuera de alcance y en Restricciones: índices primero, citas buscadas en el texto, checks que corre alguien que no hizo el cambio, con la salida guardada, y tabla alineada con `repartir`. Agregar workers sigue fuera de alcance. Motivo: el uso medido entre el 2026-12-05 y el 2026-12-31. Denis: «a) Sí, los cuatro, y mostrame el plan» (`msg_972dc8815dca`), «Alguien que no hizo el cambio: quien lo lanzó o, si lo hizo él mismo, el verificador» (`msg_8abcd5296be1`) y el OK a este plan (`<msg_id de la pregunta que lo aprueba>`).

`orquestar/intent/spec.md`, `## Cambios`:

> 2026-12-31: REQ-3 deja de exigir el comportamiento del archivo corregido en lo que enmendó el intent ese día.

## B. Fuera de este repo

### B1. House rules, 8.2 (repo `house-rules`)

Reemplaza el texto aprobado en `msg_c28b1b63562f`, que no se llegó a aplicar. Antes:

> 8.2 Before integrating a worker's result, read the full diff, run the checks yourself
>     and verify every source it cites.
>     Why: workers report green tests on wrong code, and some invent sources.

Después:

> 8.2 Before integrating a worker's result, read the full diff, verify every source it
>     cites and run the checks yourself or, if you wrote any of the change, have an agent
>     that did not write it run them. The worker still runs its own tests, but its report
>     does not count as verification. Read the exit codes and counts in the saved output.
>     Why: workers report green tests on wrong code, some invent sources, and nobody
>     should be the only one to verify their own change.

### B2. `CLAUDE.md` global (repo de dotfiles), líneas 112-113

Hoy manda todos los checks al `verificador`, así que contradice lo decidido. Antes:

> - Buscar, leer, resumir, cambios mecánicos y correr checks van a los subagentes de `orquestar`
>   (`project-supervisor:explorador`, `project-supervisor:mecanico`, `project-supervisor:verificador`).

Después:

> - Buscar, leer, resumir y cambios mecánicos van a los subagentes de `orquestar`
>   (`project-supervisor:explorador`, `project-supervisor:mecanico`). Los checks los corre alguien que no
>   hizo el cambio: quien lo lanzó o, si lo hizo él mismo, `project-supervisor:verificador`.
