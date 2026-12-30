# Plan: tests-tocados (desde spec.md 2026-12-29 e intent.md 2026-12-28, enmendado el 2026-12-29)
Estado: aceptado

**Arquitectura:** el hook de `freno` calcula solo qué pruebas cambiaron y cuáles declara el plan aprobado de la feature que entra. Lo
declarado pasa sin paso previo; el resto necesita un recibo, que da `pruebas.py` cuando otro agente leyó la diferencia.

## Restricciones para todas las tareas
- Biblioteca estándar; errores con el formato y las salidas de `freno`.
- `supervisar-orca/` no se toca.
- Cada regla, con su caso sembrado (`REVIEW.md`).

## Archivos que cambian
- Crear `supervisar/skills/supervisar/scripts/pruebas.py` y `supervisar/tests/test_pruebas.py`.
- En `supervisar/skills/supervisar/scripts/`: `freno`, `firma` (la comprobación de autoría pasa a una función) y `control.py`
  (anotar rutas que no son UTF-8).
- `supervisar/skills/repartir/`: `SKILL.md`, `scripts/repartir` y `assets/reparto.json`.
- Textos: `orquestar/skills/orquestar/SKILL.md`, `orquestar/agents/{ejecutor,mecanico}.md`,
  `ai-native-sdlc/skills/ai-native-sdlc/SKILL.md` (plantilla del plan), y en `supervisar/`: `README.md`,
  `skills/supervisar/orquestador.md`, `skills/supervisar/assets/{prueba-final,segundo-plano}.md`.

## Pruebas existentes que cambian
- `supervisar/tests/test_freno.py`: los casos que integran cambios de pruebas los declaran.
- `supervisar/tests/test_repartir.py`: todo encargo lleva una frase más.
- `supervisar/tests/escenarios.md`: escenarios nuevos.

## Contrato
El de `decisiones/1-contrato.md`, en esta carpeta: qué es una prueba tocada, quién la declara, el recibo, el destrabe y la cuenta.

## Orden de trabajo
### Tarea 1: detectar, declarar y contar (REQ-1, 2, 7, 8, 10)
`pruebas.py` con `mirar` y `cuenta`; la función que detecta y anota es la que después usa el hook.
### Tarea 2: avisar en vez de cambiar, y leer siempre (REQ-9, 11)
La frase en todo encargo, de cualquier ejecutor y nivel; con `--task` avisa que no pudo sumarla. Más los textos de `orquestar`. En
paralelo con la 1.
### Tarea 3: destrabar (REQ-4, 5, 6)
`destrabar` y la función de autoría que sale de `firma`. Después de la 1.
### Tarea 4: frenar (REQ-3, 5, 7, 8)
Los cuatro caminos a la principal (merge, push, PR y servicio), y `mirar` y `destrabar` desde `aislado`. Mide el costo del
hook. Después de la 3, que fija lo que viaja por el servicio.
### Tarea 5: plantillas, documentación y escenarios (REQ-2, 3, 4, 6)
### Tarea 6: adversario y ensayo real
Ensayo en un repo descartable, en foco y en `aislado`.

## Tests a escribir
| Caso sembrado | REQ |
| --- | --- |
| Editar, borrar, renombrar, saltear o excluir del CI frena; sumar casos o crear, no | 1 |
| Declarada pasa sin correr `mirar`, también en un `plan-*.md`; agregada tras la aprobación, con la firma vencida o en el plan de otra feature, frena | 2 |
| `merge`, `update-ref`, push directo, PR y servicio frenan y nombran el archivo; un PR a otra rama, no | 3 |
| No destraba quien tocó la prueba, ni un revisor que la cambió sin informarlo; un revisor ajeno sí, aun sin plan | 4, 8 |
| `cierre` y `estado` leen igual una prueba final con líneas de destrabe | 4 |
| Contenido o destino distinto al del recibo frena | 5 |
| `sin motivo` no destraba; un «a» de Denis destraba 150 archivos, con comentario no | 6 |
| Revert de uno o varios avances y archivo de un intent pasan; borrar solo la prueba frena | 7 |
| Registro ilegible o git que falla: frena y dice por qué | 8 |
| `orquestar` y el encargo piden lo suyo | 9, 11 |
| Reintentar no suma; legítima, restaurada y pregunta dan 1, 1 y 1, aun sin correr `mirar` | 10 |

## Riesgos
- El aviso del worker (REQ-11) no es un control: si calla, frena el REQ-3.
- Los planes ya aceptados no tienen la sección: su prueba final destraba.
- Rige al mergear en todo repo con `freno`. En otros repos también se cambian pruebas seguido: el mensaje tiene
  que alcanzar.

## Entrega y vuelta atrás
Antes de la prueba final: `main` traído, suites verdes, ensayo en `avance.md`.
Después del merge: avisar a los orquestadores activos; repetir `supervisar/tests/probar-frenos` por cada ejecutor certificado, porque
cambiar `freno` vence sus certificados y sin ellos no se lanza en segundo plano; correr `pruebas.py cuenta` en los dos repos.
Comprobación: en un clon, un cambio sembrado frena y uno que solo suma pruebas pasa; los certificados quedan vigentes.
Señal para volver atrás: un cambio legítimo que no se puede destrabar siguiendo el mensaje.
Cómo deshacer: `git diff --binary <previo> <nuevo> | git apply -R --index`, commit, push y repetir `probar-frenos`.

## Prueba
`python3 tests/ci.py`, `bash tests/supervisar-orca-copia.sh` y los escenarios nuevos.
