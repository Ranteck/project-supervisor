# Crítica del panel y cambios a implementar (Impeccable, 2026-12-12)
Estado: aprobado por Denis para implementar · Revisa: Fable 5.2 · Base: b618c42

Todo se resuelve en `supervisar-orca/src/panel.tsx` y `supervisar-orca/test/panel.test.tsx`, con el
kit de componentes de Orca (`orca plugin types <dir>` escribe sus tipos). Las líneas citadas son de
b618c42.

## Decisiones de Denis (2026-12-12, en la sesión de Fable)
- Alcance. Pregunta: "Which ones should I send as a task to the orchestrator
  orq-responder-desde-panel to fix on feat/responder-desde-panel?". Respuesta: "All 36".
- Orden. Pregunta: "Should the panel fixes from the critique land before or after that merge?".
  Respuesta: "Before merging". El merge de `feat/responder-desde-panel` a `main` espera a estos
  cambios y a la prueba manual de Denis; eso responde la pregunta de merge que el orquestador
  tiene abierta.
- "Ya resuelta". Respuesta: "Confirm step": "The first click turns the button into 'Confirmar' and
  the second one acts. It also moves away from the input and gets a tooltip."
- Reparto: "Tell him into a supervisor to implement it on entirely. You act as a revisor or
  assessor."

## Método y resultado
Dos pases independientes: una revisión de diseño (Opus, sin ver la opinión de Fable) sobre el
código, las dos capturas de Denis y la captura del panel del bot de Orca; y `impeccable detect`,
que dio 0 hallazgos y no aplica (lee markup web; acá solo hay componentes del kit). Puntaje: 21/40
("Aceptable"). 36 hallazgos: 4 P1, 21 P2, 11 P3. No se corrió `orca plugin shot`.

## Diseño objetivo
Lista (una línea por fila, REQ-4):
```
Te necesitan 4                                  ⟳
Actualizado hace 2 min
project-supervisor
 ¿Mergeo feat/responder-desde-p…  responder-de…  14min
 Plan de claude-marketpl…  [Conflicto]  marketplace  1h
▸ Sin nadie esperando · 1
```
Detalle:
```
← Pendientes                         1 / 4  ↑ ↓
¿Mergeo feat/responder-desde-panel a main?            Heading level 2: primera oración
project-supervisor · orq-responder-desde-panel · hace 14 min · Ir a la pestaña
┌───────────────────────────────────────────────┐
│ texto completo y contexto en prosa, peso normal │   Card + Markdown, si hay más que el título
└───────────────────────────────────────────────┘
Contexto   intent/responder-desde-panel/avance.md      KeyValue code, si el contexto es una ruta
Opciones · tocá una para completar la respuesta
┌───────────────────────────────────────────────┐
│ ★ a) sí, mergeá a main ahora      Recomendada │
│   b) no, esperá a Fable y al concilio         │
└───────────────────────────────────────────────┘
               (esta parte hace scroll)
─────────────────────────────────────────────────
[ Respondé o elegí una opción       ]  [ Enviar ]
                                    Ya resuelta
```
- Compositor fijo abajo: raíz `Box height="100%"`, contenido `Box grow scroll="y"`, compositor
  `Box shrink={false}`. Sin verificar que `height="100%"` tome el alto del panel. Si no lo toma, el
  orden pasa a título, línea de datos, opciones, compositor y, debajo, texto completo y contexto.
- Título: el texto hasta el primer `.`, `?` o `!` seguido de espacio o fin, o hasta el salto de
  línea, con tope de 90 caracteres cortando en palabra y "…". Si el título es toda la pregunta, no
  se repite en la tarjeta.

## Hallazgos y cambio de cada uno
| ID | P | Dónde | Cambio |
|---|---|---|---|
| F1 | P1 | :76 | El orquestador ocupa ~55 % de la fila y las filas no se distinguen. Pregunta primero (`Box grow minWidth={0}` + `Text truncate`); después el orquestador sin `orq-` (`Box maxWidth="35%"` + `Text muted size="sm" truncate`), el distintivo y la antigüedad. |
| F2 | P2 | :76 | Quién y qué con el mismo peso. Lo cubre F1 (orquestador en `muted`). |
| F3 | P2 | :74 | El punto de aviso está en todas las filas y no informa. Sacarlo; el tono de aviso queda solo en la antigüedad pasadas 24 h. |
| F4 | P2 | :78, :123 | "Conflicto" tiene el mismo tono que todo lo demás. `Badge tone="danger"`. |
| F5 | P1 | :202 | "Sin preguntas abiertas" aparece aunque falle una lectura. El estado vacío solo si no hay error global, `snapshot.incomplete` ni `project.error`; si los hay, `Callout tone="warning" title="No pude leer todo"` con los proyectos que fallaron, en lugar de los `Text` de :199-201. |
| F6 | P2 | :193-197 | El `Spinner` aparece en cada refresco de fondo y empuja la lista. `Spinner` o `Skeleton` solo sin `snapshot`; después, `IconButton icon="refresh" label="Actualizar"` deshabilitado mientras lee (el ⟳ del mock aprobado). |
| F7 | P2 | :198 | Error global en texto suelto y lista vieja sin marcar. `Callout tone="danger" title="No se pudo actualizar"` con el mensaje y, si hay `snapshot`, "Mostrando la última lectura". |
| F8 | P3 | cabecera | Sin hora de la última lectura. `Text muted size="sm"` con "Actualizado" y `RelativeTime` de la última lectura exitosa. |
| F9 | P3 | :192 | "Te necesitan 1" y "Te necesitan 0" junto al estado vacío. Con 1, "Te necesita 1"; con 0, título "Preguntas pendientes" y `EmptyState` "Nadie te necesita" (un único estado vacío, REQ-3). |
| F10 | P2 | :211-216 | El plegado pesa más que la lista viva. La pregunta primero, en peso normal; run, sesión y perfil en una sola línea `muted size="sm"`. No se quita ningún dato. |
| F11 | P2 | :215 | Sin cambio de código (ver abajo). |
| F12 | P3 | :209 | "Sin nadie esperando" no se explica. `Collapsible description="Su orquestador se cayó; no suman al número"`. |
| F13 | P3 | lista | Al volver del detalle no se ve cuál se abrió. Guardar la última abierta y marcarla con `ListItem current`. |
| F14 | P3 | :173 | Los conflictos van al final y el orden es el del worker. Ordenar cada proyecto por `created_at` ascendente, conflictos incluidos. |
| F15 | P3 | :80 | Riesgo aceptado, sin cambio (ver abajo). |
| F16 | P3 | :205-206 | Las listas no tienen nombre para el lector de pantalla. `List label={project.name}`; si el kit dibuja esa etiqueta, sacar el `Text` para no repetirla. |
| F17 | P2 | :74 | El lector de pantalla lee "●" en cada fila. Lo cubre F3. |
| F18 | P3 | :202 | El estado vacío no tiene ícono ni descripción. `icon="check"` y una descripción de una línea. |
| F19 | P2 | :122 | Toda la pregunta es un `Heading level={1}`. `Heading level={2}` con el título; el texto completo en `Card` con `Markdown` cuando hay más que el título. |
| F20 | P2 | :123 | El detalle no muestra la antigüedad. `RelativeTime format="long" muted` en la línea de datos, en tono de aviso pasadas 24 h. |
| F21 | P3 | :123 | El chip "Te necesita" es igual en todas. Sacarlo; `Badge` solo para "Conflicto". |
| F22 | P2 | :128 | "Ir a la pestaña" es el control más fuerte y saca del panel. `Button variant="ghost" size="sm" icon="terminal"` en la línea de datos; sin pestaña sigue deshabilitado (REQ-9). |
| F23 | P2 | :131 | Una ruta sola ocupa una `Card` entera. Ruta: `KeyValue` con `{ label: 'Contexto', value, code: true }`. Prosa: dentro de la tarjeta del texto completo. |
| F24 | P2 | :135-142 | Las opciones parecen texto. Dentro de `Box border radius="md"`, con la etiqueta visible "Opciones · tocá una para completar la respuesta". |
| F25 | P2 | :140 | La ★ suelta no dice qué significa. `ListItem icon="star"` y "Recomendada" (`description` o texto `muted` a la derecha); sigue siendo la estrella de REQ-5. |
| F26 | P1 | :156-159 | "Ya resuelta" actúa con un clic, sin deshacer, pegada al campo. Dos pasos: el primer toque la cambia por "Confirmar" (`tone="danger"`) y "Cancelar" (`ghost`); el segundo actúa; cambiar de pregunta lo cancela. `tooltip="La saca del panel y del supervisor; el orquestador no recibe nada"`. Separada del campo con `Separator` y alineada al final. |
| F27 | P1 | :59 | Tras enviar, la pantalla cambia sin avisar. En la pantalla siguiente (detalle o lista), `Callout tone="success"`: "Enviado a {orquestador}: «{respuesta}»", o "Marcada como resuelta: «{título}»". Se va con la siguiente acción. |
| F28 | P2 | :150-153 | Enviar solo se deshabilita. El botón dice "Enviando…" mientras envía. |
| F29 | P2 | :162 | El error de envío es texto suelto. `Callout tone="danger"` con título según la acción que falló ("No se envió", "No se pudo ir a la pestaña") y el mensaje; el texto escrito se conserva (REQ-8). |
| F30 | P2 | :132-134 | El detalle de un conflicto no explica nada ni ofrece salida. `Callout tone="warning" title="Respondieron distinto"` que diga cómo se cierra un conflicto según lo que hace `estado`; las dos respuestas en `KeyValue` ("Supervisor", "Pestaña"); "Ir a la pestaña" como botón sólido en esa vista. |
| F31 | P2 | detalle | Llegar al campo lleva ~6 Tab. ←, anterior y siguiente dentro de `Toolbar label="Navegación"` (sin verificar que sea una sola parada); el compositor queda inmediatamente después de las opciones. |
| F32 | P2 | :115-118 | "↑" y "↓" son botones de glifo. `IconButton icon="collapse" label="Anterior"` e `icon="expand" label="Siguiente"` si en la captura se leen como arriba y abajo; si no, quedan como están (ya tienen `tooltip`). |
| F33 | P2 | :110-164 | El compositor se mueve con el contenido. Ver "Diseño objetivo". |
| F34 | P3 | :149 | No se implementa: Denis eligió b (ver abajo). |
| F35 | P3 | :91 | No se implementa: Denis eligió b (ver abajo). |
| F36 | P2 | :10-17 | Borradores y selección viven en átomos sin nombre. Verificar si el panel se vuelve a montar al cambiar de pestaña del lateral; si se pierden, usar átomos con nombre y el `persist` más acotado que sobreviva al cambio. |

## Sin cambio de código
- F11: las preguntas del plegado quedan de solo lectura. Su orquestador no está para recibir la
  respuesta y retomarlo desde el panel está fuera de alcance en el intent. La frase "se puede
  responder desde el plegado" de `propuesta-rediseno.md` §2 es un error de ese borrador.
- F15: el tono de 24 h se recalcula en cada refresco (`pendientes.changed`); no se agrega un timer.

## Resueltos por Denis: no se implementan
Denis (2026-12-12, msg_2f96aa82152c) eligió b en los dos; REQ-6 y REQ-15 quedan sin cambios.
- F34 (`Textarea` en vez de `Input`): sigue el `Input` de una línea, que envía con Enter.
- F35 (tras responder la última, ir a una anterior pendiente): vuelve a la lista, como dice
  REQ-15.

## Sin verificar: comprobar antes de construir encima
- Que `Box height="100%"` tome el alto del panel y que `Box grow scroll="y"` haga scroll.
- Cómo se ven los glifos `collapse` y `expand`, y un `ListItem` con `icon` junto a otro sin él.
- Que `Toolbar` sea una sola parada de Tab y que `List label` no se dibuje.
- Que el panel se vuelva a montar al cambiar de pestaña del lateral.
- Los hallazgos que no están entre F1, F5, F19, F23, F26 y F27 no se contrastaron uno por uno con
  el código: van como los reportó la revisión.

## Tests y verificación
- Los tests de `panel.test.tsx` que cambian lo hacen por un pedido de Denis; decir cuál y por qué
  en el commit (6.2). Ninguno se afloja.
- Tests nuevos, como mínimo: F1 (pregunta primero, sin `orq-`), F5 (sin estado vacío cuando falla
  una lectura), F9 (1 y 0), F14 (orden), F26 (dos pasos y cancelar), F27 (aviso tras enviar y tras
  "Ya resuelta").
- `orca plugin test . --json`, `orca plugin check . --json` y el `cmp` de la copia de `estado`.
- Capturas con `orca plugin shot` a 375 px, en oscuro y claro: lista, detalle con opciones, detalle
  de conflicto, vacío y error. `--act` y `--scenario` necesitan la ventana de Orca oculta o
  minimizada: pedírselo a Denis si hace falta.
- Prueba de ruptura en contexto fresco (6.4) y concilio, como en el resto del intent.

## Revisión de Fable
Al terminar, avisar a `term_ef0ee133-48b8-4074-bd59-4313d1e306ca` (la sesión de Fable de esta
crítica, mientras siga abierta; si no, una consulta nueva a Fable con este archivo) con el diff
contra b618c42, las capturas, la salida de los tests y qué quedó sin verificar. Fable revisa contra
este archivo antes de la prueba manual de Denis y del merge.

## Anexo: el resto de la crítica
Denis, 2026-12-12: "Don't forget to tell him everything what you find in the table. all the fixes
and design." Esto es lo que la crítica encontró además de la tabla de hallazgos. No agrega tareas,
salvo el `Separator` de la comparación.

### Puntaje por heurística (21/40)
La revisión posterior vuelve a puntuar con esta misma tabla.

| # | Heurística | Puntaje | Problema principal | Suben un punto con |
|---|---|---|---|---|
| 1 | Visibilidad del estado | 2 | Sin confirmación tras enviar; el spinner corre la lista | F27, F28, F6 |
| 2 | Lenguaje del usuario | 3 | "Te necesitan 1", ids de run, "sin perfil" | F9, F10 |
| 3 | Control y libertad | 2 | "Ya resuelta" sin deshacer; el conflicto no tiene salida | F26, F30 |
| 4 | Consistencia | 3 | Opciones que parecen texto; glifos donde el kit tiene íconos | F4, F24, F32 |
| 5 | Prevención de errores | 2 | "Sin preguntas abiertas" con una lectura fallida; ocultar con un clic | F5, F26 |
| 6 | Reconocer antes que recordar | 2 | Filas indistinguibles; ★ sin etiqueta; sin antigüedad en el detalle | F1, F20, F25 |
| 7 | Eficiencia | 2 | Muchos Tab hasta el campo; el compositor se va de la vista | F31, F33 |
| 8 | Diseño minimalista | 2 | Toda la prosa en el título; una `Card` para una ruta; énfasis mal puesto | F19, F22, F23, F3 |
| 9 | Recuperación de errores | 2 | Mensaje crudo, sin paso siguiente | F7, F29 |
| 10 | Ayuda | 1 | El placeholder es la única pista | F12, F26 (tooltip), F30 |

### Carga cognitiva: fallan 5 de 8
- Foco único: "Ir a la pestaña" es el control habilitado más fuerte (F22).
- Agrupación: las opciones y "Ya resuelta" no se agrupan ni se distinguen (F24, F26).
- Jerarquía visual: en la fila, orquestador y pregunta pesan igual; debajo del título nada dice
  dónde actuar (F1, F19).
- Pocas opciones: el detalle muestra 7 controles más uno por opción (F21, F22).
- Memoria de trabajo: hay que abrir las filas para identificarlas, y la antigüedad de la lista no
  está en el detalle (F1, F20).

### Qué funciona: no romperlo
- Una pregunta por pantalla con ←, "i / n", ↑ ↓ y avance automático tras enviar.
- Un solo compositor: tocar una opción lo llena, se puede editar y "a" + Enter funciona. "Enviar"
  se deshabilita si está vacío, el doble envío está bloqueado y los borradores se guardan por
  pregunta y sobreviven a un error.
- Las reglas de triage: aviso pasadas 24 h, los caídos no suman, un conflicto bloquea una segunda
  respuesta y las rutas se detectan y van como código.

### Comparación con el panel del bot de Orca (la referencia de Denis)
- Chip, antigüedad y contexto en una sola línea atenuada: se alcanza con `Row` y `RelativeTime`
  (F20, línea de datos del diseño objetivo).
- Título corto y la prosa en una tarjeta de peso normal: se alcanza (F19).
- Línea divisoria entre la cabecera y el contenido: se alcanza con `Separator`. Ponerla debajo de
  la línea de datos, además de la que va sobre el compositor.
- Compositor fijo abajo: la ubicación se alcanza; fijarlo está sin verificar (F33).
- "2 / 2 ↑ ↓" dentro del compositor: acá queda arriba a la derecha, como en el mock que Denis
  aprobó.
- Número en la pestaña del panel: no está en los tipos del kit.
- Avatar, id corto "#7" y chip "En respuesta a ×": no, ya descartados en `propuesta-rediseno.md` §3.

### Personas
- Usuario experto e impaciente: no distingue las filas (F1); la lista salta en cada refresco (F6);
  no hay autofoco ni teclas para Esc o siguiente, porque el kit no tiene manejadores de teclas;
  responder la recomendada lleva dos pasos salvo que sepa "a" + Enter; nada confirma el envío (F27).
- Teclado y lector de pantalla: ●, ★, ↑ y ↓ se leen como glifos (F17, F25, F32); las listas no
  tienen etiqueta (F16); el título de seis líneas (F19); ~6 Tab hasta el campo (F31). Sin arreglo
  propuesto: el cambio de pantalla tras enviar y los errores no se anuncian, y "Enviar"
  deshabilitado no dice por qué.

### Recorrido de Denis
Un vistazo a la lista tranquiliza, porque el número es claro, y enseguida frustra: tres filas dicen
lo mismo (F1). En el detalle no se sabe si tocar una opción envía ni qué hace "Ya resuelta" (F24,
F26). Tras enviar, la pantalla cambia en silencio (F27). La tarea termina en duda.

### Preguntas de la revisión, con su respuesta
1. Si todas las filas "te necesitan", ¿para qué sirve el tono de aviso? Para nada: lo resuelve F3.
2. ¿La lista debería ser una `Table` del kit? No: REQ-4 pide filas bajo la etiqueta de su proyecto.
   La revisión dice que `Table` trae flechas, Enter y ocultar columnas; no lo verifiqué.
3. Con el supervisor dejando `decisión:` (REQ-17), ¿"Ya resuelta" sigue haciendo falta? Sí: REQ-7 la
   pide y el spec dice que una respuesta que el supervisor no llega a comprobar sigue abierta hasta
   "Ya resuelta".
