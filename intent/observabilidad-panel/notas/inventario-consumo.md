# Inventario de `traza`: tokens, costo, supervisor y marcas
Fecha: 2026-12-24 · Foto: `/tmp/inventario-traza/` (16 trabajos, 19:52–19:58 UTC). Rutas en `supervisar/skills/supervisar/scripts/`.

Medido: la foto, recorrida entera. El worktree de cada consulta sale de la telemetría local y los asuntos y horas de entrega
del correo de Orca, leídos después de la foto. «Deducido» marca lo demás. Tokens = entrada sin caché / caché / salida.

## 1. Diferencias
| # | Palabra del intent | Qué da `traza` hoy | Diferencia: trabajos y número | Qué dice el contrato | Decisión que falta |
|---|---|---|---|---|---|
| 1 | costo total | Solo filas por agente (`traza:1395-1402`, `1572-1597`) | **Nueva.** Ni el modelo ni el Markdown tienen total de tokens o costo, en los 16 | `consumo` por trabajo | Fijar el total: suma de `agentes`, con `null` si ninguno tiene dato |
| 2 | tokens, caché aparte | «Tokens entrada» incluye caché leída y escrita (`genai.py:421-426`); el Markdown no muestra la caché | Ya hallada. P. ej. `segundo-plano`: 737 M de entrada, 708 M son caché leída | `entrada` sin caché, `cache` aparte | ninguna: la cubre el contrato (la caché escrita queda en `entrada`) |
| 3 | tokens cuando hay telemetría | Agente sin eventos: «sin datos» (`traza:1356-1368`) | Ya hallada. 107 de 262 filas con tarea no tienen telemetría; solo `panel-auditoria` tiene todas sus filas con dato | `null` y `parcial` | ninguna: la cubre el contrato |
| 4 | tokens (Antigravity) | No lee la base de `agy`; `metricas` sí (`medidas.py:1905`) | **Nueva.** `metricas` da tokens de Gemini donde `traza` dice «sin datos»: 56 tareas en `segundo-plano` 40, `hook-handoff` 5, `panel-reabrir` 5, `telegram` 5, `panel-ya-respondida` 1 | No lo dice; el intent deja esa telemetría fuera | Confirmar que el panel muestra «sin datos» aunque `metricas` tenga el número |
| 5 | costo Codex | Suma todos los tokens de la sesión y los cobra al último modelo (`traza:495-512`) | **Nueva.** En `hook-handoff`, `menu-canales`, `panel-auditoria`, `panel-reabrir`, `panel-ya-respondida` y `telegram`, `metricas` dice «sin tarifa» y `traza` no avisa (deducido: el último modelo sí tiene tarifa) | `parcial` si falta tarifa | Estimar por modelo, como `metricas`, y marcar `parcial` |
| 6 | costo, modelos sin tarifa | Costo vacío y lista «Modelos sin tarifa», solo Codex (`traza:511`) | Sin diferencia en `menos-tokens` (1 fila) y `segundo-plano` (3 filas) | `parcial` | ninguna: la cubre el contrato |
| 7 | costo igual que `metricas` | Ventanas y dueños propios (`traza:1127-1167`) | **Nueva.** Solo `prueba-dormida` coincide. `traza` − `metricas`: de −9,12 (`segundo-plano`) a +19,07 USD (`revision-por-riesgo`); detalle en §2 | «los de `traza <slug>`» (REQ-8) | Decir que `metricas` puede dar otro total y no se muestra |
| 8 | supervisor | Toda terminal que escribió al run es «consulta», salvo la actual y las que contestaron (`traza:854-858`, `medidas.py:565-599`) | Ya hallada. 7 terminales del supervisor suman 158,53 USD en 9 trabajos | Solo cuenta quien corrió en worktree dedicado | Ver §2, casos 1 y 2 |
| 9 | costo sin contar dos veces | Cada trabajo suma la terminal (`traza:1106-1126`) | Ya hallada, medida entera: 9 terminales en 2 a 4 trabajos; 117,12 USD repetidos. Todas son consultas solo por correo | La regla del supervisor las saca | ninguna: tras la regla no queda ninguna repetida en la foto |
| 10 | costo de una consulta | Toda la telemetría de la terminal dentro de la ventana del trabajo (`traza:908-913`) | **Nueva.** La misma terminal da cifras distintas: `term_63669f04` 4,88 y 8,93; `term_f8c798ba` 2,27, 4,45 y 5,90 USD | Nada | Aceptarlo para consultas dedicadas y rotularlo «sesión entera» |
| 11 | agentes sin telemetría: consultas | Fila con todo vacío | Ya hallada. 44 filas: 19 consolas vivas (sin duración) y 25 solo por correo (duración 0) | Van a `consultas_sin_datos`; la regla saca las 25 | ninguna: la cubre el contrato |
| 12 | terminal sin agente | Consola con un puñado de tokens sale como «consulta» (`traza:1071-1082`) | **Nueva.** 21 filas con 0 a 8 tokens de entrada: `segundo-plano` 13, `menos-tokens` 4, `hook-handoff` 3, `panel-reabrir` 1 | Pasan la regla: tienen telemetría y duración | Excluir consultas sin ningún pedido al modelo (umbral o sin mensajes) |
| 13 | otro orquestador | Fila sin consumo, solo por correo (`traza:1084-1104`, `1131-1132`) | **Nueva.** 13 filas en `segundo-plano` 5, `aprender-de-fallas` 2, `panel-reabrir` 2, `review-md` 2, `observabilidad-panel` 1, `telegram` 1: fuerzan `parcial` para siempre | El rol está en la lista y a la vez «solo por el correo no es agente» | Sacarlas: no son agentes ni cuentan para `parcial` |
| 14 | relanzados, consumo | El intento parado se suma en la fila que entregó (`traza:987-1001`, `1356-1363`) | Sin diferencia: el costo del reintento entra una vez | Igual | ninguna |
| 15 | marcas | No hay marcas en el modelo ni en el Markdown; solo `orca.vuelta` al exportar (`traza:1662-1677`) | Ya hallada | `marcas` por agente y por trabajo | ninguna: la cubre el contrato |
| 16 | sin entregar: parado, fallido | El estado de la fila es el de la tarea (`traza:1019`); `_es_dispatch_parado` mira cada intento (`medidas.py:959`) | Ya hallada en parte. 23 filas: `segundo-plano` 7, `menos-tokens` 6, `reparto-por-cuota` 4, `dormidas-motivo` 2, `panel-reabrir` 2, `panel-ya-respondida` 1, `pestana-en-blanco` 1 | Tarea o último intento parado, fallido o cancelado | Ver §2, caso 3 |
| 17 | sin entregar: cancelado sin worker | La tarea no tiene fila | **Nueva.** 13 tareas: `segundo-plano` 7, `dormidas-motivo` 2, `menos-tokens` 2, `panel-reabrir` 2 | «Un paso contenedor no es un agente»; del resto, nada | No marcar lo que nunca se lanzó |
| 18 | relanzado que entregó | Plegado en `intentos_anteriores` | Sin diferencia con la regla: 8 tareas quedan sin «sin entregar» y con «repetido» (`hook-handoff`, `menos-tokens`, `panel-reabrir`, `panel-ya-respondida` 1 cada uno; `segundo-plano` 4) | Más de un intento es «repetido» | ninguna |
| 19 | repetido: arreglos | `clasificar_tareas_y_vueltas` separa `items`, `frutos` y `arreglos_sin_padre` (`medidas.py:1126-1201`) | Ya hallada en parte. 29 arreglos sin padre (`segundo-plano` 18): 76 marcas sin ellos, 96 con ellos | «las vueltas», sin decir cuáles listas | Las tres listas, sin pasar `ids_conocidos` |
| 20 | repetido: arreglo de prueba final | Solo entra como hija de una prueba **fallida** (`medidas.py:1221-1233`) | **Nueva.** 3 arreglos quedan sin marca: `panel-reabrir` 2, `menos-tokens` 1 | La regla no los alcanza | Marcar toda tarea cuyo título empieza con «arreglo» |
| 21 | repetido: prueba final fallida | `prueba_final_fallida` | Sin diferencia: 1 `dormidas-motivo`, 4 `menos-tokens`, 1 `panel-reabrir`, 1 `pestana-en-blanco`; las canceladas no cuentan | Igual | ninguna |
| 22 | repetido: segunda revisión | No la cuenta (`concilio` nunca es vuelta) | Ya hallada. Por título «revisión intent/…», 15 en serie: `dormidas-motivo` 7, `pestana-en-blanco` 3, `observabilidad-panel` 2, `reparto-por-cuota` 2, `revision-por-riesgo` 1 | Segunda o posterior del mismo artefacto | Ver §2, caso 4 |
| 23 | rol del agente | Por el título (`traza:332-344`) | **Nueva.** 6 workers salen como «consulta» (`telegram` 2, `segundo-plano` 3, `observabilidad-panel` 1); la regla del supervisor no debe tocarlos | `rol` incluye consulta | La regla aplica solo a filas sin tarea |

## 2. Casos donde el contrato propuesto falla o no alcanza
**Regla del supervisor, por trabajo** (consultas con telemetría que dejan de sumar; «s/t» = sin telemetría, solo por correo):

| Trabajo | Saca (`term_…`) | USD | Tokens | s/t | `traza` → con regla / `metricas` USD |
|---|---|---|---|---|---|
| aprender-de-fallas | 5f5b289a, baa50bc8 | 15,36 | 0,54/29,0/0,13 M | 2 | 17,12 → 1,76 / 3,09 |
| dormidas-motivo | 572e30fb, 6ed106bb, baa50bc8 | 25,28 | 1,13/70,8/0,22 M | 6 | 25,28 → sin datos / 12,41 |
| hook-handoff | 63669f04, 83c6e8e5 | 15,02 | 0,45/50,8/0,11 M | 0 | 76,45 → 61,43 / 72,18 |
| observabilidad-panel | 058faa94 | 7,63 | 0,34/22,2/0,06 M | 1 | 9,59 → 1,96 / 7,65 |
| panel-reabrir | 3a9bd3f5, 63669f04, 83c6e8e5, f8c798ba | 27,37 | 1,07/81,7/0,20 M | 6 | 220,39 → 193,02 / 204,68 |
| pestana-en-blanco | 572e30fb, 6ed106bb, f7b4bd67, f8c798ba | 39,10 | 3,37/85,4/0,41 M | 1 | 39,15 → 0,05 / 28,56 |
| reparto-por-cuota | 058faa94, baa50bc8 | 15,29 | 0,66/42,9/0,12 M | 2 | 20,58 → 5,29 / 2,85 |
| review-md | 5f5b289a | 7,70 | 0,23/8,3/0,07 M | 0 | 9,68 → 1,98 / 8,19 |
| revision-por-riesgo | 058faa94, 572e30fb, baa50bc8 | 24,19 | 0,96/68,8/0,19 M | 3 | 28,72 → 4,53 / 9,65 |
| segundo-plano | 3a9bd3f5, 63669f04, 7af70478, 83c6e8e5, f8c798ba | 30,38 | 1,28/87,2/0,22 M | 4 | 409,52 → 379,14 / 418,64 |
| menos-tokens, menu-canales, panel-auditoria, panel-ya-respondida, prueba-dormida, telegram | ninguna | 0 | 0 | 0 | sin cambio |

1. **No deja adentro al supervisor:** ninguna de sus 7 terminales corrió en un worktree dedicado. Que sean del supervisor
   (`572e30fb`, `6ed106bb`, `baa50bc8`, `058faa94`, `63669f04`, `83c6e8e5`, `3a9bd3f5`) se deduce de los asuntos de su correo.
2. **Saca consultas que parecen legítimas:** `f7b4bd67` (carpeta de inicio, 19,21 USD en `pestana-en-blanco`, corrió suites),
   `7af70478` (carpeta de inicio, 1,56 en `segundo-plano`), `5f5b289a` (repo `house-rules`, 7,70 en `aprender-de-fallas` y en
   `review-md`) y, dudosa, `f8c798ba` (carpeta principal, 12,62 en tres trabajos, informa pruebas). Las cifras son la sesión
   entera, no el pedido del trabajo. Además, un trabajo cuyo orquestador corre en la carpeta principal y sin workers aparte no
   tiene worktree dedicado, y una consulta aislada sin telemetría no tiene worktree que mirar. Decisión: que la consulta a mano
   quede afuera y decirlo, o registrarla como tarea.
3. **«Sin entregar» miente en 5 tareas `completed` cuyo único o principal intento quedó parado y sin `worker_done`:**
   `menos-tokens` (arreglo de prueba final, índices), `panel-ya-respondida` (adversario del conjunto), `segundo-plano` (adversario
   del freno; arreglo rama 1 de 4 y 3 de 4). No se comprobó quién entregó. Propuesta: tarea `completed` no lleva «sin entregar».
4. **La segunda revisión no se puede calcular como está escrita:** la tarea no trae artefacto ni versión como campo. El título
   sirve para «revisión intent/…», no para rondas con otro nombre (`segundo-plano`: «concilio plan … ronda 2/3», «adversario …
   ronda 2»; `panel-reabrir`: «segunda pasada del borrador», tipo construcción). Solaparse en el tiempo tampoco sirve:
   «concilio paso 9: Antigravity» y «: Codex» corrieron en serie sobre lo mismo. 71 de 85 especificaciones de revisión
   mencionan algo con forma de SHA, pero no se comprobó que sea la versión revisada. Propuesta: mismo título sin el sufijo de
   revisor o ronda, y cuenta si arrancó después de un arreglo o de otra ronda.
5. **«Repetido» marca lo cancelado que no se rehízo:** `reparto-por-cuota` pasos 2 y 3 (cancelados) salen como
   `worker_parado_o_relanzado` (`medidas.py:1166-1186`), igual `segundo-plano` «paso 11: cuota en el piloto». Deducido: nadie los
   relanzó con ese título. Propuesta: cancelado sin reemplazo lleva solo «sin entregar».
6. **`parcial` no dice nada:** con las reglas actuales sería cierto en 15 de 16 trabajos (filas 3 y 13).

**Marcas «repetido» por trabajo** (sin → con arreglos sin padre; suma intentos múltiples y revisiones en serie):
`dormidas-motivo` 8→8, `hook-handoff` 4→7, `menos-tokens` 14→14, `menu-canales` 2→4, `observabilidad-panel` 2→2,
`panel-reabrir` 9→12, `panel-ya-respondida` 1→2, `pestana-en-blanco` 4→4, `reparto-por-cuota` 5→5, `revision-por-riesgo` 4→4,
`segundo-plano` 23→34; `aprender-de-fallas`, `panel-auditoria`, `prueba-dormida`, `review-md`, `telegram` 0.

## 3. Sin verificar
- Que las terminales sacadas sean supervisor o consulta: se juzgó por asuntos y carpeta, sin leer las sesiones.
- El worktree de las consultas sin telemetría ni terminal viva, y qué terminales había vivas al sacar la foto.
- El mecanismo de la fila 5 pedido por pedido: se leyó en el código y se ven los totales, no se recalculó por modelo.
- Si `traza` pierde eventos de un agente con telemetría parcial (p. ej. aislado desde la mitad): saldría como dato completo.
- La telemetría sin atribuir (`traza` la lista en eventos, sin tokens) no se cruzó con ningún agente.
- Las revisiones repetidas con título libre: no hay forma mecánica de contarlas todas.
- Codex aislado y el panel dibujado.
