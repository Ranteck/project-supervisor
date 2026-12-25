# Inventario de `traza`: fases, sesiones, workers, estado y duración
Fecha: 2026-12-24 · Foto: `/tmp/inventario-traza/`, 19:52-19:58 UTC, 16 trabajos (7 abiertos, 9 cerrados) · `traza:N` = línea de
`supervisar/skills/supervisar/scripts/traza`. «Contrato» = `notas/contrato-preparado.md`.

**Cómo se midió (M):** scripts sobre los 16 `<slug>.json`; `estado --json` (19:57Z) y `estado.identify` sobre el correo;
`orca-ide orchestration dispatch-show --task <id>` (hora de despacho) y `gate-list --run <run>`; `git log -p -U0 <rama> -- <artefacto>`.
**D** = deducido del código, sin corrida.

## Diferencias
| Palabra del intent | Qué da traza hoy | Diferencia, trabajos y número | Qué dice el contrato | Decisión que falta |
| --- | --- | --- | --- | --- |
| En curso y cerrados 7 días | Sin lista: un slug por corrida (`traza:750-767`) | M: `estado` da 7 abiertos y los cierres dan 9; son los 16 de la foto | `--recientes` | sin diferencia en el conjunto |
| Reemplazados, varios runs | Toma el run de la última alta (`traza:767-769`) | M: 0 de 16 con más de un run por intent; hay duplicados más viejos fuera de la ventana | un trabajo por intent, última alta | ninguna: la cubre el contrato |
| Altas inválidas | Se descartan (`estado:124-175`) | M: 2 en el buzón (10 y 13/12), ninguna de los 16 | nada | sin diferencia |
| Archivados | Se hallan igual (`traza:207-211`) | M: 8 de los 9 cerrados están archivados y salen | nada | sin diferencia |
| Abandonado | `abandonado` (`traza:1445-1447`) | M: 1 (`prueba-dormida`: 3 altas, 0 tareas, 0 fases) | `abandonado` | sin diferencia |
| Estado: cerrado sin verificar (**nueva**) | `terminado` si no es abandonado (`traza:1445-1447`) | M: `estado` da `sin verificar` a 2 de 9 (`hook-handoff`, `panel-ya-respondida`); `traza` dice `terminado` | solo `abierto\|terminado\|abandonado` | llevar el estado de `estado` |
| Fase actual, qué es una fase (ya hallada) | Solo aceptaciones (`traza:196-271`) | M: no existe fase actual ni «implementación» | la primera sin aceptar; después, implementación | ver casos 1 |
| Duración de fase (ya hallada) | Fecha en Markdown; al exportar, de una aceptación a la siguiente (`traza:1776-1778`) | M: ninguna duración en `traza <slug>` | de la aceptación anterior a la propia | ver caso 2 |
| Aceptación retirada y vuelta a dar (**nueva**) | Se queda con la primera (`traza:235-236`) | M: spec de `dormidas-motivo` (14:41Z, retirada 15:25Z, aceptada 15:38Z) y de `aprender-de-fallas` (19:02Z, retirada 19:38Z, aceptada 19:40Z) | «desde que se aceptó la anterior… hasta que se aceptó ella» | tomar la última aceptación vigente |
| Plan que cambia después de aceptado (**nueva**) | No lo mira (`traza:261-269`) | M: commits que tocan líneas de `plan.md` tras aceptarlo en 6: `segundo-plano` 18, `panel-reabrir` 9, `hook-handoff` 8, `menos-tokens` 7, `menu-canales` 1, `panel-auditoria` 1 | nada | ninguna fase nueva; decir si cuenta como «repetido» |
| Sin spec o sin plan (**nueva**) | La fase no aparece (`traza:226-243`) | M: 3 cerrados: `panel-ya-respondida` y `prueba-dormida` sin ninguna, `panel-auditoria` sin spec | `pendiente` / fase actual = primera sin aceptar | agregar «no aplica»; ver caso 1 |
| Aceptado antes del alta (ya hallada) | Conserva la fecha del commit | M: 8 (`aprender-de-fallas`, `menos-tokens`, `panel-auditoria`, `reparto-por-cuota`, `review-md`, `revision-por-riesgo`, `segundo-plano`, `telegram`) | conservan su fecha | ver caso 2 |
| Sesiones: estado (ya hallada) | No tienen (`traza:927-942`) | M: 121 sesiones sin estado | `en curso\|traspasada\|terminada` | ver caso 3 |
| Sesiones: duración (ya hallada) | Tramo entre altas (`traza:922-926`) | M: 11 sesiones de más de 8 h en 7 trabajos (máx. 97,5 h, `menu-canales`); 27 de 121 sin telemetría | tramo, rotulado así | ninguna: la cubre el contrato |
| Sesiones: huecos | Cada tramo termina en la siguiente alta (`traza:923-924`) | D: no puede haber huecos; noche y pausas quedan dentro del tramo | nada | ninguna: el rótulo «tramo» |
| Altas repetidas de una pestaña (**nueva**) | Una fila por alta (`traza:920-944`) | M: 10 repetidas en 4: `segundo-plano` 5, `panel-reabrir` 3, `hook-handoff` 1, `prueba-dormida` 1 | una sesión por alta, `traspasada` | unir altas seguidas del mismo handle y no llamarlas traspaso |
| Workers y concilios: rol | Por título (`traza:332-344`, `986`) | M: 55 con rol `worker` sin título «impl/arreglo/paso» (incluye los adversarios); `revisión…` = concilio; `prueba final` exacto | mismos roles | sin diferencia |
| Consultas: rol | Toda terminal del worktree o que escribió al run (`traza:854-858`, `1050-1082`) | M: 113 «consultas», 45 sin telemetría, 44 de ellas con 0 s o sin duración | solo quien corrió en worktree dedicado; sin datos, se cuentan | ver caso 4 |
| «Otro orquestador» (**nueva**) | Sale del correo (`traza:1084-1104`) | M: 13 filas en 6 (`segundo-plano` 5; `aprender-de-fallas`, `panel-reabrir`, `review-md` 2; `observabilidad-panel`, `telegram` 1) | lo lista como rol y a la vez dice que quien solo está en el correo no es agente | sacarlo de `agentes` |
| Workers: estado | `task.status` (`traza:1019`) | M: combinaciones tarea/worker: completed/succeeded, failed/failed, failed/stopped, completed/stopped (5), blocked/failed (1), dispatched/ready (5, vivos) | `trabajando\|terminado\|sin_entregar`, sin tabla de equivalencias | fijar la tabla; ver caso 5 |
| Duración: espera antes del despacho (**nueva**; era «sin verificar») | Desde la creación de la tarea (`traza:977-978`) | M: 260 medidos; 18 esperan >1 min y 12 >10 min (`segundo-plano` 5, `menos-tokens` 3, `dormidas-motivo` 2, `observabilidad-panel` 1, `pestana-en-blanco` 1); 39,7 h de 150,8 h sumadas; máx. 17 h | nada | inicio = `dispatched_at` del dispatch |
| Duración: tarea cerrada tarde (**nueva**) | Hasta `task.completed_at` (`traza:978-979`) | M: 9 agentes con >60 s entre fin del dispatch y de la tarea (`segundo-plano` 6, máx. 45 h; `menos-tokens`, `panel-ya-respondida`, `reparto-por-cuota` 1) | nada | fin = `completed_at` del dispatch |
| Relanzados (ya hallada) | Un participante con `intentos_anteriores` (`traza:962`, `987-1001`) | M: 10 agentes en 5 trabajos ocultan 14 intentos; la duración cubre todos | solo la marca `repetido` | ninguna: fila única, rotulada |
| Workers abiertos (ya hallada) | Fin = liberación u observación (`traza:980-984`), recortado al último evento (`traza:1183-1188`) | M: 5 trabajando y 1 `blocked` (`dormidas-motivo`, 56 min) | hasta `calculado` | ninguna: la cubre el contrato |
| Contenedores, `espera:`, pasos sin agente | Solo participa lo que tiene worker (`traza:959`) | M: 133 tareas sin worker: 70 contenedores, 18 `espera:`, 45 otras (las 11 `failed` son canceladas) | no son agentes | sin diferencia |
| Gates | `traza` no los lee (0 menciones de `gate`) | M: 87 en los 16, no aparecen como agentes | nada | sin diferencia para agentes |
| Inicio del trabajo (ya hallada) | La marca más vieja (`traza:1182`) | M: difiere de la primera alta en 52,8 h (`aprender-de-fallas`, `review-md`), 50,8 (`revision-por-riesgo`), 49 (`reparto-por-cuota`), 28,2 (`segundo-plano`) | primera alta | ninguna: la cubre el contrato |
| Fin y total, abierto (ya hallada) | Último evento (`traza:1183`) | M: `telegram` 46,5 h y van 220,7 h desde la primera alta; `menu-canales` 117,1 h y van 165,5 h | hasta `calculado` | ninguna: la cubre el contrato |
| Fin y total, cerrado (**nueva**) | El mayor entre cierre y cualquier evento (`traza:1183-1185`) | M: `panel-ya-respondida` cerró 22/12 16:38Z y da fin 23/12 12:51Z por un aviso posterior: 22,1 h en vez de 1,8 h. Los otros 8: ≤3 s | no define el fin de un cerrado | fin = cierre |

## Casos donde el contrato propuesto falla o no alcanza
Reglas aplicadas sobre los datos de la foto; el contrato no está implementado, así que estos resultados son **D** salvo los números.
1. **Fase actual de un cerrado.** `panel-ya-respondida` y `prueba-dormida` mostrarían «intent» y `panel-auditoria` «spec», en curso y
   sumando tiempo hasta `calculado`, semanas después de cerrados. Propuesta: cerrado no tiene fase actual; fase nunca aceptada, «no aplica».
2. **Fase aceptada antes del inicio.** «La primera, desde el inicio hasta que se aceptó» da duración negativa en los 8 trabajos de la
   fila «Aceptado antes del alta» (hasta -52,8 h). Propuesta: `null` («aceptada antes») y la siguiente arranca en el inicio.
3. **Sesión «en curso» sin nadie.** `telegram` y `menu-canales` tienen `live: false` en `estado` («posible traspaso») y sus grupos
   `caidos`, `suspendidos` y `dormidas` están vacíos: la última sesión diría «en curso» y ningún grupo lo desmiente.
4. **Consultas que dependen de terminales abiertas.** El worktree dedicado se reconoce por terminales vivas o telemetría
   (`traza:1050-1082`): al cerrar pestañas, una consulta aislada sin telemetría desaparece y el número del mismo trabajo cerrado cambia.
5. **«Sin entregar» en tareas completadas.** 5 agentes tienen tarea `completed`, worker `stopped` y ningún `worker_done`
   (`segundo-plano` 3, `menos-tokens` 1, `panel-ya-respondida` 1). «La tarea o su último intento terminó parado» los marca. No está
   comprobado si entregaron por otra vía.
6. **Contenedores con agente.** 9 tareas con hijas tienen worker propio (`menos-tokens` 5, `panel-reabrir` 2, `hook-handoff` 1,
   `segundo-plano` 1). «Un paso contenedor no es un agente», leído literal, borra 9 agentes reales. Propuesta: excluir solo contenedores sin dispatch.
7. **Duración de agentes.** Sin regla nueva, un concilio de 3,5 min de `dormidas-motivo` figura con 23 min (19,7 de espera).
8. **Aceptación retirada.** La fase sigue «aceptada» mientras está en borrador, y después dura menos de lo real (filas de arriba).
9. **Cerrado con fin estirado.** `duracion_s` sin «fin = cierre» repite las 22,1 h de `panel-ya-respondida`.

## Sin verificar
- La regla nueva de consultas: la foto no guarda qué handle corrió en un worktree dedicado; no se sabe cuántas de las 113 quedan.
- Espera antes del despacho de 2 agentes relanzados (el dispatch que devuelve `dispatch-show` no es el que `traza` toma) y de los 14 intentos plegados.
- Si los 5 `completed`/`stopped` entregaron.
- Fases de un cerrado cuya rama ya no existe: `traza` lee el `HEAD` de quien la corre (`traza:213-217`); no se probó desde otra rama.
- Los commits posteriores a una aceptación se contaron por líneas cambiadas, sin juzgar si cambian el plan de fondo.
- `estado` se leyó 4 a 6 min después de la foto. No se volvió a correr `traza`. Tiempo bloqueado, tokens, costo y marcas quedan para los otros inventarios.
