# Línea de tiempo en el panel: plan (desde spec.md 2026-12-26 e intent.md 2026-12-24)
Estado: aceptado · Firmó: Denis (`msg_e5f796044e43`, a)

> **Para los agentes:** cada tarea va a un worker de Orca con `repartir despachar`, test primero, un commit por paso. Pasos con `- [ ]`.

**Objetivo:** que el panel muestre, por trabajo, en qué se fue el tiempo, cuánto costó y qué se repitió, con los números de `traza`.

**Arquitectura:** `traza` corrige sus cálculos y suma una salida JSON. El worker del plugin la corre por trabajo, aparte de los pedidos del panel,
y guarda el resultado. El panel dibuja lo guardado.

**Herramientas:** Python 3 estándar (`unittest`), TypeScript con `orca`, `orca/worker` y `orca/testing`. Sin dependencias nuevas.

**Spec:** `spec.md`; el contrato, `decisiones/1-contrato-de-la-linea.md`. Se leen enteros los dos antes de empezar cualquier tarea.

## Restricciones para todas las tareas
- Un solo cálculo: Markdown, JSON y Langfuse salen de `_construir_modelo_traza`. El TypeScript solo hace tres cuentas, las que define el spec:
  porcentajes de la barra, «bloqueado» (`respuesta_s` + `quieto_s`) y «tokens» (`entrada` + `salida`, con la caché al lado). Si un sumando es `null`, «sin datos».
- El JSON lleva solo los campos del contrato: ni asuntos, ni cuerpos, ni handles, ni rutas de disco, ni el texto del cierre.
- Los registros del plugin no llevan títulos ni nombres de trabajos: `run`, código, duración y cantidades.
- Un dato que falta es `null` y se lee «sin datos», nunca 0; un total incompleto, «parcial»; una duración sin telemetría, «aproximada».
- Tope de 60 s por corrida, dos a la vez, contando las de `--recientes`; Orca corta a los 30 s un pedido del panel, así que ninguno espera a `traza`.
- Todo se lee a 371 px. Filas a `size="xs"`, como las demás.
- Ningún agente busca en `~/.config` ni en perfiles del navegador. Suites solo con carga menor a 16, en tandas paralelas.

## Casos que el spec no nombra y hay que cuidar
1. Un proyecto sin supervisor: `--recientes` da `{"version": 1, "trabajos": []}` y sale con 0; no es un error (tarea 3).
2. `traza` con salida ilegible o `version` desconocida: error en esa fila, las demás siguen (tarea 4).
3. Un segmento de menos de 1 %: se dibuja al menos con 1 % y la barra suma 100 (tarea 5).
4. Dos proyectos con un trabajo del mismo nombre: la fila dice el proyecto si hay más de uno (tarea 5).
5. Duración 0 (un alta recién mandada): la fila sale sin barra y sin dividir por cero (tarea 5).

## Archivos
Existen: `supervisar/skills/supervisar/scripts/traza`, `supervisar/tests/test_traza.py`, `supervisar-orca/src/{protocol.ts,fuentes.ts,worker.ts,panel.tsx,panel.check.ts}`,
`supervisar-orca/README.md`, `tests/supervisar-orca-copia.sh`, `supervisar/orca-catalog.json`.
Nuevos: `supervisar-orca/src/linea.ts` (corre `traza`, valida y guarda), `supervisar-orca/src/linea-panel.tsx` (la sección y el detalle),
`supervisar-orca/test/{linea.test.ts,linea-panel.test.tsx,fixtures/linea.json}` y copias idénticas de `traza`, `genai.py`, `medidas.py` y `agy_uso.py` en
`supervisar-orca/scripts/`.

## Tests y requisitos
| Tarea | REQ |
| --- | --- |
| 2 | REQ-3, REQ-4, REQ-5, REQ-6, REQ-11 |
| 3 | REQ-1, REQ-6, REQ-9, REQ-10, REQ-11 |
| 4 | REQ-7, REQ-8, REQ-9, REQ-10 |
| 5 | REQ-1, REQ-2, REQ-3, REQ-4, REQ-5, REQ-7, REQ-8, REQ-10, REQ-11 |

### Tarea 1: contrato en tipos y ejemplo
**Archivos:** `src/protocol.ts`, `test/fixtures/linea.json`.
**Produce:** los tipos `LineaConsumo`, `LineaFase`, `LineaAgente` y `LineaTrabajo`, con los nombres de campo del contrato, y:

```ts
export type LineaFila = { project: string; projectName: string; run: string; intent: string; cerrado: string | null
  trabajo?: LineaTrabajo; error?: string; calculando?: true }
export type Linea = { filas: LineaFila[]; calculado: string | null; error?: string }
// calculado: inicio de la última vuelta completa. error: falta el comando de Orca o no se pudo leer un proyecto (lo nombra);
// las filas de los demás van igual. Una fila con error conserva el último `trabajo` bueno, si lo hubo.
// PluginRequests: linea: { input: Record<string, never>; output: Linea }
// PluginPanelEvents: 'linea.changed': { ok: boolean }
```

- [x] Agregar los tipos; `linea.json` es un `Linea` con un trabajo en curso, uno cerrado, uno con `error` y uno con todo en `null`.
- [x] `orca plugin check` en `supervisar-orca/`: exit 0. Commit.

### Tarea 2: corregir qué calcula `traza`
**Archivos:** `scripts/traza`, `tests/test_traza.py`.
**Produce:** en el modelo, `calculado`, `fase_actual`, `fases[].{estado,duracion_s}`, `tiempos`, `consumo`, `marcas`, y por participante `estado`,
`duracion_s`, `aproximada`, `consumo`, `marcas`, con las reglas del contrato. `_construir_modelo_traza(slug, ahora=None)`: `ahora` es la hora del cálculo.

- [x] Tests, cada uno falla antes: abierto con una pregunta de hace dos horas da `respuesta_s == 7200`; un cerrado termina en su `cierre:` aunque llegue
  un aviso después; el inicio es la primera alta y una fase aceptada antes queda con `duracion_s is None`; la aceptación retirada vuelve la fase a «en curso»;
  cerrado, `fase_actual is None`; una pregunta abierta gana al trabajo estimado y no al medido; un mensaje sin entregar deja de contar con la señal
  siguiente del trabajo; los cuatro tiempos suman `duracion_s`.
- [x] Tests de agentes: una sesión del supervisor que habló con dos trabajos no es agente de ninguno; una consulta en un worktree dedicado con 1.000 tokens, sí, y con
  999, no; un agente dura desde su primer despacho; `completed` con worker parado no lleva `sin_entregar`; parado sin aceptar, sí; llevan `repetido` un
  arreglo, un relanzado, una prueba final fallida y la segunda revisión del mismo título; un cancelado de un solo intento, no. Un handle conocido solo por el
  correo y otro orquestador que escribió no son agentes ni suman, tampoco en lo exportado: `test_otro_orquestador_con_alta_en_supervisor_no_cuenta_como_consulta`
  hoy exige lo contrario y se cambia por esa regla del contrato.
- [x] Tests de consumo: el total es la suma de los agentes; sin datos, `null` y `parcial`; un modelo sin tarifa deja `parcial` en el agente y en el trabajo.
- [x] Test de los otros dos lectores, `render_markdown` y `construir_otlp_payload`: con una fase en curso y otra pendiente (sin fecha ni commit) no fallan, no
  exportan un tramo de la pendiente y dan a cada fase el inicio y la duración del modelo (hoy el tramo va de una aceptación a la siguiente).
- [x] Implementar. El Markdown muestra los mismos valores, con el total del consumo.
- [x] `python3 tests/ci.py supervisar/tests/test_traza.py`: todo pasa. Un test viejo que cambie por una regla del contrato se
  nombra en la entrega con su regla. Commit.

### Tarea 3: salida JSON, lista de recientes y velocidad
**Archivos:** `scripts/traza`, `tests/test_traza.py`. Después de la 2.
**Produce:** `traza --recientes --json` y `traza <ruta del intent> --json`, con la forma del contrato. Error: exit 1, stdout vacío y el evento en stderr.

- [x] Tests: salen el abierto y el cerrado hace 6 días y archivado, no el de hace 8; un proyecto sin supervisor da la lista vacía; JSON y Markdown del mismo caso
  dan los mismos números y `trace_id`; con textos señuelo en pregunta, respuesta, mensaje y cierre, ninguno aparece en stdout ni en stderr; las
  claves del JSON son exactamente las del contrato; sin claves de Langfuse ni colector, sale con 0.
- [x] Tests: con una sesión y una consulta reales, ningún handle (`term_…`) sale en el JSON; con `intent/a/b/intent.md` e `intent/a-b/intent.md`, cada ruta da su
  propio run (hoy gana la primera que coincide).
- [x] Implementar eligiendo campos uno por uno, nunca volcando el modelo. El `id` de un agente es `span_id_para_registro(registro_id)`: hoy el de una
  consulta es su handle.
- [x] Recorrer la telemetría una sola vez, agrupada por terminal, en `_construir_modelo_traza`. `time traza segundo-plano --json`: hoy 17 s; meta, menos de 6 s, con la
  misma salida antes y después. Si no llega, informar el número y no seguir optimizando. Commit.

### Tarea 4: el worker del plugin
**Archivos:** `src/linea.ts`, `src/worker.ts`, `src/fuentes.ts`, `scripts/` (copias), `tests/supervisar-orca-copia.sh`, `test/linea.test.ts`. En paralelo con la 2, con un
`traza` falso; las copias se hacen al integrar la 3.
**Consume:** los tipos de la tarea 1. **Produce:** `lineReader(orca, trazaPath, cliDirectory)` con `request(): Linea` y `stop(): void`; `runProcess` suma un último
parámetro opcional `cwd`.

Corrida: `runProcess(['python3', '-I', '-B', trazaPath, …], cliDirectory, …, 60_000, <carpeta del proyecto>)`, con la copia del plugin y los proyectos locales
de `loadHostContext` (`fuentes.ts`, hoy sin exportar). `-B` evita que Python escriba `__pycache__` en la carpeta del plugin e `-I`, que importe archivos del proyecto.

Ritmo: una vuelta lee `--recientes` y recalcula cada trabajo; hay una sola a la vez.
- `request()` devuelve lo guardado al instante. Si no hay ninguna en curso y pasaron 4 minutos desde que empezó la última (o no hubo), arranca una aparte.
- `linea.changed` sale al terminar cada trabajo y siempre al terminar la vuelta, también vacía o fallida. El panel, si la sección sigue abierta, vuelve a pedir.
- Si alguien pidió después del aviso final, a los 4 minutos del inicio de esa vuelta (o al terminarla, si tardó más) arranca otra. Al plegar la sección corre a lo
  sumo una más.
- Se guarda por proyecto y `run`. Un trabajo no se repite solo cuando su propio detalle ya dice cerrado: si `--recientes` lo da por cerrado y lo guardado es de cuando
  estaba abierto, se recalcula. Un detalle cuyo `run` o `intent` no es el de `--recientes` se descarta.

- [x] Tests con reloj falso: el primer pedido vuelve sin esperar y con `calculando`; a los 4 minutos recalcula también sin agentes activos; con cero trabajos, y
  con `--recientes` fallido, la vuelta siguiente descubre un alta nueva; una vuelta de 5 minutos no se superpone con otra; sin pedidos después del aviso final, no corre
  nada más; abierto, después cerrado y después un run nuevo del mismo intent dan cada vez los datos del suyo, y el cerrado corre una sola vez; nunca hay más de dos procesos.
- [x] Tests de fallas: uno que falla y otro de 20 s, y mientras tanto `pendientes` y `responder` contestan igual y el vigía corre; `version: 2` y JSON roto dan
  `error` en su fila; un campo de más se descarta; sin el comando de Orca, `Linea.error` dice que hace falta una versión más nueva; si
  falla `--recientes` en un proyecto, `Linea.error` lo nombra y las filas del otro salen.
- [x] Test de registros: `linea.refresh` lleva `id`, `outcome`, `duration_ms`, cantidades y códigos; del stderr de `traza` solo se toma `code`; ni el
  nombre ni el título señuelo aparecen.
- [x] Implementar; sumar los cuatro scripts a la lista de `supervisar-orca-copia.sh`. `orca plugin test`: todo pasa. Commit.

### Tarea 5: la sección en el panel
**Archivos:** `src/linea-panel.tsx`, `src/panel.tsx`, `src/panel.check.ts`, `test/linea-panel.test.tsx`, `README.md`. Después de la 1 y con «Sin arrancar» y el arreglo del clic
en `main`; puede ir en paralelo con las demás.
**Consume:** `Linea` y `linea.json`. **Produce:** `LineSection()` y `LineDetail({ fila })`; `shares(tiempos): [number, number, number, number]`, enteros que suman 100.

Dibujo: `notas/propuesta-linea.png`, columna a). Va después de «Trabajos quietos», plegada. Colores por tono de Orca: trabajando `success`, espera respuesta
`warning`, quieto `danger`, sin causa el fondo `muted` de `Box`; los nombres, arriba de la primera fila. Orca pinta los fondos
por tono como un tinte, más suave que el dibujo: cada tramo lleva además el borde de su tono. La fila: nombre, duración, barra, fase o «cerrado hace…», «bloqueado …», costo y,
si hay, «N repetidos · N sin entregar». La barra no tiene texto accesible (`Box` no lo admite): los cuatro tiempos se leen en el detalle. Un agente
`sin_entregar` lleva la marca y no repite el estado en palabras.

- [x] Tests: la fila de `linea.json` muestra nombre, duración, fase o «cerrado hace…», «bloqueado» igual a respuesta más quieto, costo y «2 repetidos · 1 sin entregar»;
  plegada no pide `linea`; abierta pide, y vuelve a pedir con `linea.changed`; `shares` con un tiempo de 0,2 % da 1 y suma 100; duración 0, sin barra;
  el proyecto se nombra solo si hay más de uno; la hora del cálculo está a la vista.
- [x] Tests del detalle: cuatro tiempos, tokens con la caché aparte, costo, fases y agentes de `linea.json`; «sin datos», «parcial», «aproximada», «última sesión» y
  «sesión entera»; las marcas; «Volver» regresa a la lista. No hay ningún botón que actúe sobre un trabajo.
- [x] Test: con una fila en `error`, las preguntas y los grupos se ven como hoy.
- [x] Implementar y documentar la sección en el README. `orca plugin test` y `orca plugin check`: exit 0. Commit.

## Riesgos
- «Sin arrancar» y el arreglo del clic (`fix/panel-clic-aviso`) tocan `panel.tsx` y `scripts/estado`: las tareas 1 a 4 no los tocan y arrancan con
  el plan aprobado; la 5 espera a que los dos estén en `main` y a traerlo a esta rama.
- La tarea 2 cambia totales ya exportados: los de Langfuse de antes y de después no se comparan.
- La exportación de cada hora usa `traza`: si falla después del merge, se nota ahí primero.

## Entrega y vuelta atrás
Antes de la prueba final: `main` integrado; adversario; `/code-review high`; `/pr-review-toolkit:review-pr tests errors comments types`; Impeccable, Unslop y Unslop
Anything sobre el último commit de `supervisar-orca/`; release en el catálogo; `4b364e7` fuera de la historia. Al integrar, `freno comprobar`.
Después del merge: `orca plugin update` y `restart` de `local.supervisar-orca`; `claude plugin update` en los dos perfiles.
Comprobación: `contentHash` igual al catálogo; en el panel real, la fila de un trabajo muestra los números de `traza <slug>` y los cuatro colores de la barra se
distinguen en su tema oscuro y en el claro (si no, se corrige el color, sin deshacer); la exportación siguiente a Langfuse sale bien.
Señal para volver atrás: una pregunta deja de verse o tarda más, `traza` falla, o un texto de mensaje aparece en el panel.
Cómo deshacer: `git diff --binary <previo> <nuevo> | git apply -R --index`, `git commit -m "revert: observabilidad-panel"`, push, los mismos pasos posteriores y hash previo.

## Prueba
`supervisar/tests`, `tests/*.sh`, `orca plugin test` y `orca plugin check` en `supervisar-orca/`: exit 0. Captura real a 371 px con `orca plugin shot`, comparada con el dibujo.
