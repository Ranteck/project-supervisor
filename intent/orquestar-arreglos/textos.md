# Textos exactos de `orquestar-arreglos`
Estado: aceptado con el plan · acompaña a `plan.md` · líneas contadas en `9dbbd70d`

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

### A5. Los checks, siempre al verificador (respuesta b)

`SKILL.md:79`. Antes:

> - Revisá sin releer todo: `git status --porcelain` (incluye archivos nuevos) y `git diff HEAD --stat`, el diff de los archivos clave y el reporte del `verificador`.

Después:

> - Leé vos el diff completo, con los archivos nuevos que muestre `git status --porcelain`, y mandá los checks siempre al `verificador`.

`SKILL.md:82`. Antes:

> - El `verificador` corre aparte del worker que implementó: el "tests OK" del propio `ejecutor` o `mecanico` no cuenta como verificación. Si hubo workers en paralelo, corrélo una vez más sobre el resultado integrado.

Después:

> - Nunca verifica el que implementó: el "tests OK" del propio `ejecutor` o `mecanico` no cuenta, y si el cambio lo hiciste vos, los checks también van al `verificador`. Si hubo workers en paralelo, corrélo una vez más sobre el resultado integrado.

`SKILL.md:84`. Antes:

> - Un "listo" sin evidencia (test que pasa, build ok, captura) no cuenta. La evidencia del `verificador` trae comando, exit code y tests pasados/fallados/saltados.

Después:

> - Un "listo" sin evidencia (test que pasa, build ok, captura) no cuenta. La del `verificador` es el registro que dejó el comando: leé su final (`tail`) y comprobá el comando, `exit=` y los tests pasados, fallados y saltados. No aceptes un «OK» sin registro ni repitas la corrida.

`orquestar/README.md:77-78`. Antes: «Verifica lo que vuelve: revisa las citas `archivo:línea` de las que depende una decisión y hace correr los tests a un `verificador` aparte.» Después: «Verifica lo que vuelve: lee el diff, revisa las citas `archivo:línea` de las que depende una decisión y manda los tests siempre a un `verificador` aparte, que deja la salida guardada.»

`supervisar/skills/supervisar/orquestador.md:153`. Antes:

> - **Aceptar:** revisá la entrega (8.2 de las house rules).

Después:

> - **Aceptar:** revisá la entrega (8.2 de las house rules): el diff lo leés vos y los checks van al subagente `verificador`, nunca a quien implementó.

### A6. Control sin modelo en el verificador

`orquestar/agents/verificador.md`, regla nueva después de «Corré solo los comandos del brief…»:

> - Guardá la salida de cada comando en un registro temporal, sin tuberías que tapen el código de salida: `log=$(mktemp); { echo '$ <comando>'; <comando>; echo "exit=$?"; } >"$log" 2>&1`.

`verificador.md:18`. Antes:

> - Comando(s) corrido(s), exit code y resultado: OK / FALLA (con cantidades: tests pasados/fallados/saltados, errores/warnings).

Después:

> - Por comando: ruta del registro, comando, `exit=` y cantidades (tests pasados/fallados/saltados, errores/warnings), copiados del registro. Es OK solo con `exit=0`; si no lo corriste o se cortó, decilo así.

### A7. Enmienda del intent de `orquestar`

`orquestar/intent/intent.md`, `## Cambios`:

> - 2026-12-31: se cambia el comportamiento de `explorador` y `verificador` y el texto de la skill, que estaban en Fuera de alcance y en Restricciones: índices primero, citas buscadas en el texto, checks siempre en el `verificador` con la salida guardada, y tabla alineada con `repartir`. Agregar workers sigue fuera de alcance. Motivo: el uso medido entre el 2026-12-05 y el 2026-12-31. Denis: «a) Sí, los cuatro, y mostrame el plan» (`msg_972dc8815dca`), «b) No, que los checks vayan siempre al verificador» (`msg_1dcdf9ae3f05`) y el OK a este plan (`msg_8471526b975f`).

`orquestar/intent/spec.md`, `## Cambios`:

> 2026-12-31: REQ-3 deja de exigir el comportamiento del archivo corregido en lo que enmendó el intent ese día.

## B. Fuera de este repo: solo propuesta

### B1. House rules, 8.2 (repo `house-rules`)

Es el único choque de fondo: dice que los checks los corra uno mismo. La leen también Codex y Antigravity, que no tienen `verificador`; por eso habla de un agente que no implementó.

Antes:

> 8.2 Before integrating a worker's result, read the full diff, run the checks yourself
>     and verify every source it cites.
>     Why: workers report green tests on wrong code, and some invent sources.

Después:

> 8.2 Before integrating a worker's result, read the full diff, verify every source it
>     cites and have the checks run by an agent that did not write the change (the
>     verifier subagent, if there is one; otherwise you, if you did not write it). Read
>     the exit codes and counts in the saved output, not in its summary.
>     Why: workers report green tests on wrong code, some invent sources, and whoever
>     wrote a change shares its blind spots.

### B2. `CLAUDE.md` global

No hay que tocarlo: ya manda «correr checks» al `verificador`.
