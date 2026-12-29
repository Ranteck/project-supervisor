# Plan: tests-tocados (desde spec.md 2026-12-29 e intent.md 2026-12-28, enmendado el 2026-12-29)
Estado: borrador

**Objetivo:** frenar al integrar si cambió una prueba existente que el plan aprobado no declara, y que la destrabe otro agente.

**Arquitectura:** el hook de `freno` ve solo el antes y el después de `main`: no sabe qué plan rige ni quién revisó.
Por eso comprueba un recibo por prueba (ruta, contenido anterior y nuevo). Los recibos los da antes un comando, `pruebas.py`, que
sí lee el plan y valida al que destraba. Lo que no tiene recibo no entra.

**Pendiente antes de pedir la aprobación:** consultar a Fable el contrato de recibos (8.3) y revisión independiente del plan.

## Restricciones para todas las tareas
- Solo biblioteca estándar. Los errores siguen el formato de `freno` (evento JSON a stderr; salida 0 permite, 4 frena, 1 no se pudo).
- Repo público: sin fallas de otros proyectos ni de seguridad.
- `supervisar-orca/` no se toca: la cuenta sale de `pruebas.py cuenta`, no de `metricas`.
- Cada regla lleva su caso sembrado, que falla si se saca la guarda (`REVIEW.md`).

## Archivos que cambian
- Crear `supervisar/skills/supervisar/scripts/pruebas.py` y `supervisar/tests/test_pruebas.py`.
- Modificar en `supervisar/skills/supervisar/scripts/`: `freno` (`ref_transaction`, `pre_push`, `service_request`, PR en `resolve_gh`) y
  `firma` (sacar a una función la comprobación de autoría, líneas 1126-1198).
- Modificar `supervisar/skills/repartir/scripts/repartir` (`lanzar`) y `supervisar/skills/repartir/assets/reparto.json`.
- Textos: `orquestar/skills/orquestar/SKILL.md` §3 y §5, `orquestar/agents/{ejecutor,mecanico}.md`,
  `ai-native-sdlc/skills/ai-native-sdlc/SKILL.md` (plantilla del plan), `supervisar/skills/supervisar/orquestador.md` (pasos 6 y 8),
  `supervisar/skills/supervisar/assets/{prueba-final,segundo-plano}.md`, `supervisar/README.md`, `supervisar/tests/escenarios.md`.

## Pruebas existentes que cambian
- `supervisar/tests/test_freno.py`: suma casos; los que integran un cambio de pruebas pasan a tener recibo.
- `supervisar/tests/test_repartir.py`: el encargo de un implementador ahora lleva una frase más.
- `supervisar/tests/escenarios.md`: suma escenarios y ajusta los que citan el texto que cambia.

## Contrato
`pruebas.py` (módulo que importa `freno`, y comando):
- `es_prueba(ruta) -> bool`: nombre con el patrón `PRUEBA` de `tests/ci.py`, o carpeta `test`, `tests` o `__tests__`. Los `.md` no, salvo
  los que empiezan con `escenarios`.
- `tocadas(viejo, nuevo) -> dict[ruta, (blob_anterior, blob_nuevo | None)]`: existía y perdió líneas, se borró, se renombró
  (borrado más alta) o ganó una marca de salteo. Fuera, el movimiento idéntico a `intent/archivo/`.
- `sin_recibo(viejo, nuevo) -> dict`: lo anterior menos los recibos y menos un revert. Es revert si el cambio entero, sin `intent/`, es el
  inverso de un avance del reflog de la principal, que `freno instalar` conserva.
- `mirar --rama <rama> [--slug <slug>]`: compara el resultado del merge con la principal, da recibo a lo declarado, anota un freno por el resto
  y sale 4 nombrando cada archivo. Anota `restaurada` si un freno abierto de esa rama ya no aparece.
- `destrabar --rama <rama> (--worker <ctx_…> | --pregunta <msg_…>)` y `cuenta`.
- Registro: `pruebas-tocadas.jsonl` en la carpeta de control, con `control.agregar`. Un freno se identifica por ruta y contenido anterior, así
  un reintento no suma.

Plan aprobado: en foco, la sección `## Pruebas existentes que cambian` del commit donde `plan.md` pasó a `Estado: aceptado`; en segundo plano,
la de `HEAD` si `firma verificar --hasta plan` da `válida`. Una línea por prueba: `` - `ruta`: motivo ``.

Destrabe: línea del `worker_done`, sin flecha para que `cierre` y `estado` no la lean como chequeo:
`prueba tocada: <ruta> · <12 del blob nuevo> · legítima · <pedido citado>` o `… · sin motivo · <qué afloja>`.

## Orden de trabajo
### Tarea 1: detectar, declarar y contar (REQ-1, 2, 7, 8, 10)
`pruebas.py` con `mirar` y `cuenta`, y `test_pruebas.py`. Test primero.
### Tarea 2: avisar en vez de cambiar, y leer siempre (REQ-9, 11)
`repartir` agrega a todo encargo que implementa la frase `frase_pruebas` de `reparto.json`; con `--task` avisa que no pudo, como con Codex.
Más los textos de `orquestar`. En paralelo con la 1.
### Tarea 3: destrabar (REQ-4, 5, 6)
`destrabar` y la función sacada de `firma`. Depende de la 1.
### Tarea 4: frenar (REQ-3, 5, 7, 8)
`freno` usa `sin_recibo` en los cuatro lugares. El servicio suma el verbo `pruebas` para pedir `mirar` y `destrabar` desde `aislado`. En
paralelo con la 3.
### Tarea 5: plantillas, documentación y escenarios (REQ-2, 3, 4, 6)
La prueba final corre `mirar` y escribe las líneas de destrabe. En un arreglo sin plan, `repartir despachar --tipo revision`.
### Tarea 6: adversario y ensayo real
Agente nuevo que intente romperlo; ensayo en un repo descartable, en foco y en `aislado`.

## Tests a escribir
| Caso sembrado (falla al sacar la guarda) | REQ |
| --- | --- |
| Editar, borrar, renombrar y saltear una prueba existente: cada uno frena | 1 |
| Sumar casos o crear una prueba: no frena | 1 |
| Declarada en el plan aprobado: pasa. Agregada después de la aprobación: frena | 2 |
| `git merge`, `update-ref`, push directo y servicio sin haber corrido `mirar`: frenan y nombran el archivo | 3 |
| Destraba quien tocó la prueba, o su misma terminal: no vale | 4 |
| Sin plan, un revisor ajeno destraba | 4, 8 |
| El contenido cambia después del recibo: frena | 5 |
| `sin motivo`: no da recibo. Un «a» de Denis: lo da; con comentario, no | 6 |
| Revert de un avance y archivo de un intent: pasan. Borrar una prueba sola: frena | 7 |
| Registro ilegible, plan ilegible o git que falla: frena con motivo | 8 |
| `orquestar` y el encargo piden lo suyo (escenarios y `test_repartir`) | 9, 11 |
| Reintentar no suma; legítima, restaurada y pregunta dan 1, 1 y 1 | 10 |
| `cierre` y `estado` aceptan un registro con líneas `prueba tocada:` | 4 |

## Riesgos
- Rige en otro repo apenas se mergea: el mensaje tiene que alcanzar para destrabar sin conocer esta feature.
- `falso-terminado` cambia `estado` y `cierre`: entra antes. Traer `main` antes de la tarea 3.
- `supervisar` y `orquestador.md` tienen tope de tamaño: medir antes de sumar texto.

## Entrega y vuelta atrás
Antes de la prueba final: `main` traído; suites en verde; ensayo de la tarea 6 anotado en `avance.md`.
Después del merge: el freno rige solo, los hooks ya apuntan a estos scripts. Correr `pruebas.py cuenta` en los dos repos.
Comprobación: en un clon descartable, un cambio sembrado frena y uno que solo suma pruebas pasa.
Señal para volver atrás: un cambio legítimo que no se puede destrabar siguiendo el mensaje.
Cómo deshacer: `git diff --binary <previo> <nuevo> | git apply -R --index`, `git commit -m "revert: tests-tocados"` y push.

## Prueba
`python3 tests/ci.py`, `bash tests/supervisar-orca-copia.sh` y los escenarios nuevos.
