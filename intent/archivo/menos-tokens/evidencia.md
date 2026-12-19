# Evidencia previa al spec (supervisor, 2026-12-18)

Punto de partida para el spec, no requisitos. Costos a precio de lista. Lo marcado «doc» viene de la
documentación de Claude Code leída ese día por un subagente: verificalo antes de construir encima.

## Cómo se midió
- Costos: `metricas <slug> --json` de 10 runs (US$ 570). Faltan datos de 83 tareas de workers.
- Contexto por llamada: en el `.jsonl` de cada sesión de orquestador, por cada `message.id` de
  `assistant` fuera de sidechain, `input_tokens + cache_read_input_tokens + cache_creation_input_tokens`.
  8 sesiones (c664d5eb, 66db505b, f8b6e12b, 7067741b, 0b91248d, c3a31ff3, 7d34602c, db372b4a),
  1.969 llamadas: promedio 241 mil. Es la base de la medida del intent. No cuenta los 12 mensajes
  `<synthetic>`, que escribe Claude Code sin llamar al modelo (comprobado en la ejecución, 2026-12-18).

## Traspaso y resumen automático
- 7 runs con datos del orquestador: 1 traspaso y 10 resúmenes automáticos, entre 366 y 370 mil tokens.
- doc: la ventana de auto-compact por defecto en modelos de 1M es 400K y corre cerca de 367K
  (code.claude.com/docs/en/model-config.md). `--autocompact <tokens>` la fija por sesión; el flag existe
  en la versión local. `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE` puede agrandar la ventana: no usarlo.
- Crecimiento del contexto por turno (226 turnos): mediana 9 mil, p90 36 mil, máximo 88 mil.
- Simulación de relectura: traspaso a 300 mil, -17 %; con arranque 25 mil más liviano, -23 %.
- El traspaso real (f8b6e12b → 7d34602c) salió bien, pero con el trabajo cerrado. No hay evidencia de
  uno a mitad de un plan. El prompt de `handoff-clear` tiene un máximo de 250 palabras.

## Arranque
- Con `claude -p` y Haiku en este repo: 86 mil tokens; con 8 plugins, 74 mil; con 8 plugins y sin
  conectores de claude.ai (`disableClaudeAiConnectors`), 61 mil.
- Probado: `enabledPlugins` en `.claude/settings.local.json` del proyecto les gana a los de usuario.
- doc: `disableClaudeAiConnectors: true` en cualquier nivel gana, así que apagado en general no se
  puede prender por proyecto. `.claude/settings.local.json` no se versiona: revisar qué pasa en worktrees.

## Esfuerzo
- Los orquestadores abren en `high` y pasan a `xhigh` al retomarlos: `estado` (línea 622) y el paso 3 de
  `supervisar` arman `<perfil> --resume <sesión>` sin `--effort`, y el `modelSettings` del perfil
  personal dice `xhigh`. En medium gastaron unos US$ 6 de US$ 248.

## Grafos
- 15 consultas a los grafos contra 461 lecturas o búsquedas por Bash.
- `.codegraph/` y `graphify-out/` no están versionados y existen solo en la carpeta principal.

## Resumen automático contra traspaso (supervisor, 2026-12-18, después del spec)
Mismas 8 sesiones. Estimaciones, no requisitos.
- Fueron 11 resúmenes automáticos, no 10 (c664d5eb 2, 66db505b 1, f8b6e12b 3, 0b91248d 2, c3a31ff3 1,
  7d34602c 1, db372b4a 1).
- Primera llamada tras un resumen: 145-180 mil tokens. Primera de una sesión nueva: 77-91 mil.
- Las sesiones nuevas crecen más al principio: mediana +29 mil a las 10 llamadas, +21 mil a las 20, +12
  mil a las 40. Solo una de las 8 fue un traspaso.
- Costo simulado contra resumir a 367 mil (caché leída 0,1x, escrita 2x, salida 5x, 30 mil de relectura
  por traspaso): traspaso a 367 mil, -10 %; a 300 mil, -18 %; resumir a 300 mil, -6 %. Con unos 85 mil de
  relectura empatan: el traspaso conviene solo si la sesión nueva relee poco.
- doc, sin verificar: tras un resumen las skills vuelven con hasta 5.000 tokens cada una y 25.000 en total.
  En los 11 resúmenes no se aplicó, pero `supervisar` (unos 33 KB) lo supera y perdería el final.
- El orquestador de este intent: 82 mil en la primera llamada y 128 mil tras cargar tres skills y las
  instrucciones de los MCP que se conectaron después.
