# Relevamiento: línea de tiempo en el panel (2026-12-24)

Base: `main` en `a1f4c89` y `dormidas-motivo/orq` en `29b2800`. Lo marcado «deducido» no se probó.

## Qué ya está resuelto desde el 2026-12-14
- **Qué espera cada trabajo quieto:** lo agrega `dormidas-motivo` («En espera», campo `en_espera` de `estado`), por
  integrar. La línea de tiempo no lo repite.
- **Trabajos caídos, suspendidos y dormidos:** ya tienen su grupo en el panel.
- **Vueltas y consumo por tarea:** `metricas` y `medidas.py` los calculan; `traza` ya usa esa clasificación al exportar.
- **Langfuse:** se exporta cada hora desde el 2026-12-23. Sigue siendo otra ventana.
- **Sin resolver:** ver en el panel fases, sesiones, workers, tiempo bloqueado, tokens y costo. Nada del intent sobra.

## Qué falta en los datos
- **En segundo plano no hay tokens ni costo.** `aislado` arranca con `--clearenv` y su lista `ENV`
  (`supervisar/skills/supervisar/scripts/aislado:36`) no incluye `CLAUDE_CODE_ENABLE_TELEMETRY` ni `OTEL_*`. Medido:
  el proceso de Claude de esta sesión aislada tiene 0 de esas variables; `dormidas-motivo`, `revision-por-riesgo` y
  `aprender-de-fallas` tienen 0 eventos el 23 y el 24/12, y `hook-handoff`, 9.192. Probado el 24/12
  con Claude Code 2.1.358 desde adentro: con esas variables puestas, el colector recibe `api_request` con tokens y costo, y
  del prompt y la respuesta solo el largo. Con Codex no se probó. Lo que ya corrió no se recupera del colector.
- **Costo del arreglo:** `aislado` es ruta protegida (freno de Denis al integrar) y su huella es parte del certificado
  (`aislado:328`): al cambiarlo no se lanza nada en segundo plano hasta repetir `probar-frenos` por ejecutor, afuera.
- **Sin telemetría, la duración es una cota** y `traza` lo marca.
- **Las respuestas dadas en el panel salen «sin atribuir»** en `traza`; `metricas` las cuenta como de Denis. El total de
  «pregunta abierta» no cambia.

## Restricciones técnicas para el spec
- `traza` solo imprime Markdown; el modelo ya existe en `_construir_modelo_traza` (`traza:748`). No hay salida JSON.
- Tiempos medidos: 2,0-2,7 s en intents chicos y 16-17 s en `segundo-plano`. El panel lee `estado` con un tope de 23 s
  por proyecto (`fuentes.ts:451`). Leer todos los intents en cada ronda no entra.
- El costo de `segundo-plano` está en recorrer la telemetría una vez por participante (`traza:580`, 8,6 millones de llamadas).
- El plugin lleva copia de sus scripts (`tests/supervisar-orca-copia.sh`): sumar `traza` arrastra `genai.py`,
  `medidas.py` y `agy_uso.py`.
- El panel no tiene temporizador propio: relee al abrir, a pedido y por eventos de agentes, una vez por minuto como máximo.
- `traza` incluye títulos de tareas, asuntos de preguntas y el cuerpo del cierre: el filtro de lo que va al panel se define por
  campos permitidos.
- Un intent mediano (`dormidas-motivo`) tiene 32 participantes y 82 hitos: en unos 390 px no entra entero.
- Orca corta a los 30 s un pedido del panel: un cálculo de 16 s, o varios seguidos, no puede ir dentro del pedido.
- Otra rama, `cuenta-principal/orq`, cambia el montaje de `~/.claude.json` en `aislado` (`msg_1b4626a06a8c`): el supervisor pide
  integrar los dos cambios con un solo permiso y avisarle el SHA revisado antes de pedir el freno.
- Vecino: `dormidas-motivo` cambia `panel.tsx`, `fuentes.ts`, `protocol.ts` y `estado`. No se toca código hasta que esté en `main`.

## Lo que sumó la primera revisión del spec (verificado el 2026-12-24)
- **`traza` cobra al supervisor dentro de cada trabajo.** `identificar_sesiones_supervisor` (`medidas.py:565`) solo reconoce su
  pestaña actual y las que respondieron preguntas; las anteriores a un traspaso salen como «consulta», con su consumo completo.
  La terminal `term_572e30fb` suma USD 8,90 en `dormidas-motivo` y otra vez en `revision-por-riesgo`. Corren en la carpeta principal,
  no en el worktree del trabajo.
- **«Sin causa»** es el cuarto bloque de tiempo de `traza` y suele ser el mayor: 50 h 46 min de 53 h en `revision-por-riesgo`.
- **Relanzados:** `traza` pliega el intento parado dentro del que entregó (`intentos_anteriores`), sin contarlo como vuelta.
- **La entrada incluye la caché leída**, que es casi todo el número.
- Consulta de `reparto-por-cuota` a Fable (`msg_6398eac51223`): no pasar variables por el prefijo `OTEL_`, porque
  `OTEL_EXPORTER_OTLP_HEADERS` puede llevar credenciales.

## Inventario de `traza` (2026-12-24, 16 trabajos)
Qué calcula `traza` frente a cada palabra del intent, en `notas/inventario-estructura.md`, `notas/inventario-tiempos.md` y
`notas/inventario-consumo.md`: 75 filas, 30 nuevas. Las decisiones están en `notas/contrato-preparado.md`, que el revisor del spec recibe
junto con el spec.
