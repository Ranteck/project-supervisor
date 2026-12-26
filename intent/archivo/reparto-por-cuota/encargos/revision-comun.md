
## Contexto
- Rango: `main...HEAD` de esta rama (la implementación de `intent/reparto-por-cuota/`). Leé primero `intent.md`, `spec.md`, `plan.md`
  y `decisiones/` de esa carpeta, y `REVIEW.md` si existe.
- Uso real: un solo desarrollador en una PC y sus agentes. El lector (`leer-cuotas`) toca credenciales y corre por timer; `repartir`
  lo corren los orquestadores. Un hallazgo pide cambio si falla en el uso normal o si, aunque sea raro, pierde datos o expone secretos.
  Lo raro a propósito que se resuelve repitiendo va en una línea como riesgo aceptado.
- Ya aceptado, no lo reportes: lanzar a mano sigue siendo posible y sale «sin registro»; el formato de `agy usage` está supuesto
  hasta la muestra real; el gasto está medido solo en Codex; un worker que falla con su bolsa en cero cuenta como cortado.
- Es de solo lectura sobre el código del repo: no lo arregles ni commitees. No lances workers de Orca, no corras `leer-cuotas` contra
  proveedores reales ni escribas en `~/.local/state`: usá comandos falsos en `PATH` y `HOME`/`SUPERVISAR_CONTROL_DIR` temporales.
- Corrés sin `aislado`: no abras ningún `settings.json`, credenciales ni las rutas que lista `~/.config/supervisar/secretos`.
- La suite completa la corre el orquestador; vos corré solo los archivos de tests que necesites.

## Entrega (`worker_done`)
Reporte en un archivo de `/tmp` y su ruta en `--report-path`. Primera línea: `veredicto: aprobado|con-cambios|rechazado`. Después, uno por
línea: `critico|importante|menor · archivo:línea · qué falla · cómo se reproduce`. Al final, qué revisaste y qué no pudiste comprobar.
