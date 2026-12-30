# Plan: reparto-por-margen (desde spec.md 2026-12-30 e intent.md 2026-12-30)
Estado: borrador

## Archivos que cambian
- `supervisar/skills/repartir/assets/reparto.json`: costos por cuenta; `minimo_propio` queda solo con la semana.
- `supervisar/skills/repartir/scripts/repartir`: mínimos, elección, revisiones de arquitectura, `reservar` y `cerrar`.
- `supervisar/skills/repartir/SKILL.md`: los mínimos, los dos comandos y «Sin cuota».
- Nuevos: `intent/reparto-por-margen/reglas.md` (texto exacto de las reglas) y `medir_resultado.py` (las tres métricas).
- Fuera del repo, con otro OK: `HOUSE-RULES.md` (repo `house-rules`) y el `CLAUDE.md` global (dotfiles).

## Pruebas existentes que cambian
- `supervisar/tests/test_repartir.py`: esperan el mínimo por nivel, el margen de 35 % solo si se lanza desde la cuenta
  personal, el orden fijo y el gasto único de los modelos tope (REQ-1 a REQ-7).
- `supervisar/tests/test_skill.py`: suma que «Sin cuota» separa una revisión crítica (REQ-11).
- `supervisar/tests/escenarios.md`: suma un escenario de revisión crítica sin cuota (REQ-11).

## Tests a escribir
| Test (comportamiento observable) | REQ que cubre |
| --- | --- |
| Un worker recién lanzado descuenta 3 en Claude personal y 17 en Codex | REQ-1 |
| En el borde de cada mínimo sale, y un punto abajo no, desde cualquier perfil | REQ-2 |
| Claude personal primero; sin lugar, gana la de más semana para lo que falta; sin fecha de renovación cuenta la semana entera; desconocida, última | REQ-3 |
| `concilio` con Codex bajo el mínimo: Claude personal y Gemini | REQ-4 |
| Modelo fijado sin lugar: no sale, no cambia, dice cuándo se renueva | REQ-5 |
| Cruzada con 44 en Codex: no; con 45: sí. La segunda parte del mismo run, con 11. Otra cruzada u otro run, 45 de nuevo. Relanzar una primera parte fallida, también 45. Consulta en Claude, con 6 | REQ-6 |
| Sin lugar: devuelve la pregunta con lo que queda y lo que pide, y no registra despacho | REQ-7 |
| Dos `reservar` simultáneos con lugar para uno: uno sale | REQ-8 |
| Abierta descuenta con lecturas nuevas; `terminada`, hasta la siguiente; `anulada`, nada; sin cerrar vence con la ventana. Lectura vieja o ausente: 3 y `cuota_desconocida` | REQ-8 |
| `cerrar` repetido sale 0; id ajeno u otro resultado, 1 | REQ-8 |
| El motivo nombra cada cuenta descartada y su mínimo | REQ-9 |
| `concilio` y `revision` en bajo agregan un aviso | REQ-10 |
| Líneas viejas del registro, sin los campos nuevos, no rompen nada | REQ-1 |
| «Sin cuota» y su escenario: informa, espera y no baja de modelo | REQ-11 |

## Orden de trabajo
Las tareas 1 y 3 van en paralelo; la 2 sigue a la 1 porque toca el mismo archivo. Cada worker escribe primero el test.

### Tarea 1: mínimos y elección (REQ-1 a REQ-7, 9 y 10)
Los costos de la tabla del spec van a `reparto.json` y el código suma los mínimos: ningún porcentaje suelto. Cada reserva
anota qué clase de gasto es. Cruzada es `arquitectura` con esfuerzo `max`; consulta, con otro esfuerzo. Es segunda parte si
ese run tiene en esa cuenta una primera sin pareja. Antigravity conserva sus mínimos. El orden de los concilios no cambia.

### Tarea 2: reserva de integridad (REQ-8)
`reservar` y `cerrar` según `decisiones/1-interfaz-integridad.md`, con el candado y el registro de `despachar`. Los
descuentos valen también para workers y cruzadas.

### Tarea 3: texto de las reglas (REQ-11)
`reglas.md` con el antes y el después exactos de House Rules 8.4 (Neon), `CLAUDE.md` global (sin cuota de Fable y Neon) y
«Sin cuota» de `repartir`. Concilio y OK de Denis. Recién entonces se aplican, con el test y el escenario. Si no llega, el
código se entrega igual y las reglas siguen como hoy.

### Tarea 4: verificación (todos)
Agente nuevo que intenta romperlo, concilio sobre el código, `/code-review medium`, `pr-review-toolkit` y prueba final. Antes,
`medir_resultado.py` debe dar los valores de hoy: 17 %, 46 % y 1,5 %.

## Riesgos
- El merge lo activa en todas las sesiones: un error frena todos los lanzamientos. Queda la «Salida de emergencia».
- Si los costos reales son mayores, la reserva no alcanza; los de integridad se corrigen con su ensayo.
- En segundo plano solo hay Claude y Codex: puede haber más esperas.

## Entrega y vuelta atrás
Antes de la prueba final: `main` traída a la rama; suites en verde; `freno comprobar` para integrar.
Después del merge: turno del supervisor antes; `repartir tabla`, `cuotas` y `elegir` desde la carpeta principal; avisar a
`run_4177a13af271`; si las reglas tienen OK, aplicarlas y regenerar las copias de Codex y Gemini con `agent-sync`.
Comprobación: los mínimos de la tabla del spec, y el primer despacho real registrado con su motivo. A las dos semanas,
`medir_resultado.py` contra las métricas del intent.
Señal para volver atrás: un `despachar` que se rompe por error propio, o más de 3 esperas sin arquitectura en los primeros 100
despachos.
Cómo deshacer: `git diff --binary <previo> <nuevo> | git apply -R --index`, `git commit -m "revert: reparto-por-margen"` y
push. Las líneas nuevas del registro no molestan a la versión anterior.

## Prueba
`python3 -m unittest` sobre `supervisar/tests`, repartido en procesos, y `tests/readme.sh`: todo en verde. A mano, `elegir` con
las cuotas reales da lo que dice la tabla.
