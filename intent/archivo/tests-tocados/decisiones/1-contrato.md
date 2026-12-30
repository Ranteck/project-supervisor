# 1. Contrato para frenar y destrabar pruebas tocadas
Estado: aceptada · Fecha: 2026-12-29 · Firmó: orquestador

## Contexto
El hook de `freno` recibe solo el commit anterior y el nuevo de la principal. Tiene que saber qué pruebas cambiaron, cuáles
declara un plan aprobado y cuáles revisó otro agente (REQ-1 a REQ-8). Rige en otros repos apenas se mergea.

## Opciones
- **A. Recibo para todo.** Un comando previo lee el plan y deja un recibo por prueba. Pros: hook simple. Contras: si nadie lo
  corrió, frena también lo declarado, contra el REQ-2.
- **B. El hook lee los planes** y el recibo queda para lo que destraba otro agente. Pros: lo declarado pasa sin paso previo.
  Contras: más lógica en el hook.

## Elegida y por qué
B, acotada por Fable al plan de una feature que el avance toca. Con cualquier plan activo, los que duran meses serían permisos
permanentes: de 30 archivos nombrados solo por un plan que ya estaba en `main`, 8 eran del plan de otra feature.

**Prueba.** Nombre como `PRUEBA` de `tests/ci.py`, o en una carpeta `test`, `tests` o `__tests__`. De los `.md`, solo `escenarios*`.

**Tocada.** Existía y perdió líneas, se borró, se renombró o ganó una marca de salteo. También `tests/ci-exclusiones.txt` si gana
una línea, porque saltea desde afuera. No lo está la que pasa igual a `intent/archivo/` (`archived()` de `freno`).

**Declarada.** Línea `` - `ruta`: motivo `` en `## Pruebas existentes que cambian` de un plan aprobado:
- es un `plan*.md` de la carpeta de un intent que cambia en este avance; para el intent raíz cuentan solo sus propios artefactos;
- con `Firmó: orquestador`, vale si la firma está vigente;
- sin esa firma, en foco vale la sección del último commit que lo pasó a `Estado: aceptado`, y de ella lo que sigue estando; en
  segundo plano, o con el archivo de nivel inválido, no declara nada;
- sin pruebas tocadas no se lee ningún plan; uno ilegible o sin la sección no declara nada.

**Revert.** El cambio neto, sin `intent/`, es el inverso exacto del que hay entre dos estados del reflog de la principal: la
receta de «Deshacer» revierte un rango.

**Recibo.** (ruta, contenido anterior, contenido nuevo), sin vencimiento. En un renombre, «nuevo» incluye la ruta de destino.
Sale de lo que escribió el revisor o de la pregunta a Denis, nunca del estado de la rama al destrabar.

**Destrabe.** `pruebas.py destrabar (--worker <ctx> [--run <run>] | --pregunta <msg>)`; sin `--run`, el run actual.
- Una línea por archivo en el `worker_done`, que `mirar` ya imprime con ruta y contenidos:
  `prueba tocada: <ruta> · <anterior>..<nuevo> · legítima · <referencia>`, o `· sin motivo · <qué afloja>`.
- La referencia es una ruta con su REQ o un `msg_…`, no una cita. Ninguna línea admite flechas, «no cumple» ni «no verificable»:
  `cierre` los lee como veredicto.
- Vale el worker de la `prueba final` o de una tarea `revisión de pruebas <rama>`, que terminó bien y con la autoría de `firma`.
  Esa revisión empieza su reporte con `revisión de pruebas: commit <sha completo>`; la prueba final ya trae el suyo.
- El contenido nuevo es el de ese commit, que es anterior al arranque del worker (`dispatched_at` de Orca, no la creación de la
  tarea, que puede esperar un gate). Sin esto, un revisor que cambia la prueba y no informa `filesModified` podría destrabarla.
- La función que se saca de `firma` no hereda el rechazo en foco ni el run sacado del alta. Desde `aislado` viajan por el servicio
  el run y la terminal de quien pide.
- Con Denis, `mirar` arma la pregunta: `opciones: a) Aceptar el cambio en esas pruebas · b) Restaurarlas`, con
  `pruebas: <cantidad> · versión: <huella de la lista>` en el cuerpo. Vale solo la opción exacta, y un OK cubre toda la lista.

**Cuenta.** El hook y `mirar --rama <rama>` anotan `frenado` con la misma función; `destrabar`, el desenlace. Todo va a
`pruebas-tocadas.jsonl`, en la carpeta de control. `cuenta` agrupa por (ruta, contenido anterior), así un reintento no suma.
Sin desenlace, es restaurada si la punta de la rama frenada ya entró a la principal, y pendiente si no. Si no se puede
escribir, frena igual.

**Mensaje.** Nombra hasta 20 archivos y el total, y dice qué correr para destrabar. El servicio de `freno` corta a los 16 KB y
tapa lo que escribe el hook («El merge fue denegado»), así que al integrar lo comprueba antes, como ya hace con los permisos.

**PR.** Se comprueba solo si su base es la principal; hoy `freno` no lee esa base.

Sin verificar: el costo del hook con todo el reflog (la tarea 4 lo mide) y cómo se ve en un clon nuevo, que no tiene reflog.

## Consecuencias
Acotar los planes agrega frenos: unos 13 archivos en tres semanas, estimado por nombre de archivo. Un revert en un clon sin reflog
frena y pide destrabe. Una rama rehecha con rebase o squash puede dejar una restaurada como pendiente. Si el plan entró
en un avance anterior y el código entra sin tocar la carpeta del intent, frena y pide destrabe. Dos ramas que tocan la misma prueba
desde el mismo contenido cuentan como un solo freno. Cambiar `freno` vence los certificados de segundo plano.
En segundo plano, la feature no delegada frena por cada prueba tocada aunque su plan la declare; la destraba su prueba final, sin
pregunta a Denis.

## Cómo revertirla
Revertir el merge de la feature. El registro queda y nadie más lo lee.

## Quién decidió
Fable 5.2 (consulta 8.3, `ctx_0bf4992e2c69`) sobre la propuesta del orquestador. Del orquestador: los `plan*.md` (existe
`intent/menu-canales/plan-interruptor.md`), los artefactos del intent raíz, y cómo se deduce una restaurada. Entró como contrato del plan que
Denis aprobó (`msg_398c40de0a1e`, a). El 2026-12-29, después de esa aprobación, Fable cambió la regla del plan sin firma en segundo
plano (reenvío 8.3, `ctx_e2e09a175bc0`): una rama podía crear su propio plan `Estado: aceptado` y declararse sola.
