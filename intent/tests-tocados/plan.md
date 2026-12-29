# Plan: tests-tocados (desde spec.md 2026-12-29 e intent.md 2026-12-28, enmendado el 2026-12-29)
Estado: borrador

**Arquitectura:** el hook de `freno` calcula solo qué pruebas cambiaron y cuáles declara un plan aprobado. Lo declarado pasa sin
paso previo; el resto necesita un recibo de otro agente.

## Restricciones para todas las tareas
- Biblioteca estándar; errores con el formato y las salidas de `freno`.
- `supervisar-orca/` no se toca.
- Cada regla, con su caso sembrado (`REVIEW.md`).

## Archivos que cambian
- Crear `supervisar/skills/supervisar/scripts/pruebas.py` y `supervisar/tests/test_pruebas.py`.
- En `supervisar/skills/supervisar/scripts/`: `freno` y `firma` (la comprobación de autoría pasa a una función).
- `supervisar/skills/repartir/scripts/repartir` y `supervisar/skills/repartir/assets/reparto.json`.
- Textos: `orquestar/skills/orquestar/SKILL.md`, `orquestar/agents/{ejecutor,mecanico}.md`,
  `ai-native-sdlc/skills/ai-native-sdlc/SKILL.md` (plantilla del plan), y en `supervisar/`: `README.md`,
  `skills/supervisar/orquestador.md`, `skills/supervisar/assets/{prueba-final,segundo-plano}.md`.

## Pruebas existentes que cambian
- `supervisar/tests/test_freno.py`: los casos que integran cambios de pruebas los declaran.
- `supervisar/tests/test_repartir.py`: el encargo de quien implementa lleva una frase más.
- `supervisar/tests/escenarios.md`: escenarios nuevos.

## Contrato
- **Prueba tocada:** nombre como `PRUEBA` de `tests/ci.py`, o en una carpeta `test`, `tests` o `__tests__`; de los `.md`, solo
  `escenarios*`. Existía y perdió líneas, se borró, se renombró o ganó una marca de salteo.
- **Declarada:** línea `` - `ruta`: motivo `` en `## Pruebas existentes que cambian` de un plan aprobado que entra en el cambio o sigue
  fuera de `intent/archivo/`. En foco vale la sección del último commit que lo pasó a `Estado: aceptado`; en segundo plano, con firma válida.
- **Revert:** pasa si el cambio, sin `intent/`, es el inverso exacto de un avance del reflog de la principal.
- **Recibo:** ruta, contenido anterior y contenido nuevo. Si cambia alguno, no vale.
- **Destrabe:** `pruebas.py destrabar --rama <rama> (--worker <ctx> | --pregunta <msg>)`. Lee del `worker_done` una línea por archivo:
  `prueba tocada: <ruta> · <anterior>..<nuevo> · legítima · <pedido citado>`, o `· sin motivo · <qué afloja>`, sin flechas ni
  «no cumple»: `cierre` los lee como veredicto. Vale el worker de
  la prueba final o de una revisión lanzada para esto, en una terminal que no tocó esas pruebas.
- **Cuenta:** `mirar --rama <rama>` anota cada freno por rama y ruta, con su último desenlace, en `pruebas-tocadas.jsonl` (carpeta
  de control); `cuenta` los suma.

## Orden de trabajo
### Tarea 1: detectar, declarar y contar (REQ-1, 2, 7, 8, 10)
`pruebas.py` con `mirar` y `cuenta`.
### Tarea 2: avisar en vez de cambiar, y leer siempre (REQ-9, 11)
La frase del encargo y los textos de `orquestar`. En paralelo con la 1.
### Tarea 3: destrabar (REQ-4, 5, 6)
Después de la 1.
### Tarea 4: frenar (REQ-3, 5, 7, 8)
Los cuatro caminos a la principal, y `mirar` y `destrabar` desde `aislado`. En paralelo con la 3.
### Tarea 5: plantillas, documentación y escenarios (REQ-2, 3, 4, 6)
### Tarea 6: adversario y ensayo real
Ensayo en un repo descartable, en foco y en `aislado`.

## Tests a escribir
| Caso sembrado | REQ |
| --- | --- |
| Editar, borrar, renombrar o saltear frena; sumar casos o crear, no | 1 |
| Declarada pasa sin correr `mirar`; agregada tras la aprobación, frena | 2 |
| `merge`, `update-ref`, push directo, PR y servicio frenan y nombran el archivo | 3 |
| Quien tocó la prueba no la destraba; un revisor ajeno sí, aun sin plan | 4, 8 |
| Contenido distinto al del recibo frena | 5 |
| `cierre` y `estado` leen igual una prueba final con esas líneas | 4 |
| `sin motivo` no destraba; un «a» de Denis sí, con comentario no | 6 |
| Revert y archivo de un intent pasan; borrar solo la prueba frena | 7 |
| Registro o plan ilegible, o git que falla: frena y dice por qué | 8 |
| `orquestar` y el encargo piden lo suyo | 9, 11 |
| Reintentar no suma; legítima, restaurada y pregunta dan 1, 1 y 1 | 10 |

## Riesgos
- El aviso del worker (REQ-11) no es un control: si calla, frena el REQ-3.
- Los planes ya aceptados no tienen la sección: su prueba final destraba.
- Rige en otro repo al mergear: el mensaje tiene que alcanzar.

## Entrega y vuelta atrás
Antes de la prueba final: `main` traído, suites verdes, ensayo en `avance.md`.
Después del merge: avisar a los orquestadores activos; correr `pruebas.py cuenta` en los dos repos.
Comprobación: en un clon, un cambio sembrado frena y uno que solo suma pruebas pasa.
Señal para volver atrás: un cambio legítimo que no se puede destrabar siguiendo el mensaje.
Cómo deshacer: `git diff --binary <previo> <nuevo> | git apply -R --index`, commit y push.

## Prueba
`python3 tests/ci.py`, `bash tests/supervisar-orca-copia.sh` y los escenarios nuevos.
