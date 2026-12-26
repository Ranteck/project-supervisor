# Serena, CodeGraph y graphify: medición y propuesta (nada aplicado)

Estado: propuesta, nada aplicado; decide Denis. Agente Sonnet 5.6 (dispatch ctx_edfd4fc09313), 2026-12-22. Corrige el conteo de Serena que pasó el supervisor (54 y 74 contaban menciones del texto, no llamadas).

**Recomendación: sacar Serena entera y dejar CodeGraph y graphify.** El aviso de Serena no vale la pena: 1.662 avisos en 30 días y ninguno seguido de una llamada a Serena en las 3 siguientes.

## Qué aporta cada una
- **CodeGraph (la más útil para código):** código, llamadores y saltos dinámicos en una llamada. Ejemplo (panel-auditoria, sesión 9913e323): `Panel → ChannelSettings [dynamic: renders <ChannelSettings>]`.
- **graphify (la única para docs):** Markdown y scripts sin extensión. En la sesión de43615a, `graphify outline .../scripts/traza` listó `TrazaError`; `codegraph explore "TrazaError"` responde hoy «Not in the index».
- **Serena: nada que no den las otras, en el uso observado.** Los `serena_repl` que vi leen archivos (`s.fs.read_file`), memorias o ayuda. En teoría suma rename y referencias por LSP y funciona sin índice; no vi ningún uso de eso.

## Costo (project-supervisor, 30 días, caracteres/4)
Promedio por transcript sobre 416 (incluye subagentes); no incluye relecturas de caché.

| | Al arrancar | Por mensaje / aviso | Resultados de sus llamadas | Total aprox. |
|---|---|---|---|---|
| CodeGraph | 548 (instrucciones MCP) | 478 (hook; ~470 por inyección) | 267 | 1,3k |
| graphify | bloque en CLAUDE.md, ~450 (estimado) | 165 (~145 por aviso) | 71 | 0,25k + CLAUDE.md |
| Serena | ~130 (MCP + activate, estimado) | 81 (~53 por aviso) | 77 (manual: ~2,3k cada lectura) | 0,3k |

Esquemas de herramientas: sin medir.

## Valor
Heurística: en las 6 llamadas siguientes, ¿se volvió a leer un archivo nombrado en la respuesta?

| project-supervisor | Respuestas | Releyó el mismo archivo | Editó sin releer | Buscó otra cosa / nada |
|---|---|---|---|---|
| `codegraph_explore` | 23 | 8 | 2 | 13 |
| graphify | 28 | 19 (esperable: da ubicaciones) | 2 | 7 |
| `serena_repl` | 5 | 0 | 0 | 5 |

- Hook de CodeGraph: en 44 de 412 inyecciones (11 %) se tocó después un archivo nombrado.
- Aviso de graphify: seguido de graphify en 10 de 608 (1,6 %).
- Mi conteo de Serena (6 `serena_repl`, 13 lecturas del manual en la búsqueda amplia) es mucho menor que el que me pasaron (54 y 74). Cuento solo bloques `tool_use` sin duplicados; no reconcilié la diferencia.

## Por repo
- **project-supervisor:** CodeGraph para TS y Python; graphify para docs y scripts sin extensión.
- **flock-validate (TS/TSX):** tiene los tres índices; CodeGraph cubre el código.
- **backoffice-flock:** no encontré índice de CodeGraph ni graphify, ni llamadas a `serena_repl`.
- **Worktrees:** a veces sin índice («isn't indexed», visto en telegram). Ahí quedan grep, Read y la herramienta LSP de Claude Code.

## Fuentes
- Serena, [clients](https://github.com/oraios/serena/blob/main/docs/02-usage/030_clients.md): los hooks son opcionales, alpha y «not generally recommended for standard use».
- Anthropic, [context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents): un fallo común son conjuntos de herramientas inflados o con puntos de decisión ambiguos.
- Anthropic, [writing tools](https://www.anthropic.com/engineering/writing-tools-for-agents): las herramientas solapadas confunden al agente.
- Docs de Claude Code, [costs](https://code.claude.com/docs/en/costs.md): desactivar servidores MCP sin uso; para lenguajes tipados recomienda plugins de code intelligence.
- CodeGraph, [README](https://github.com/colbymchenry/codegraph): informa 62 % menos tokens (benchmark propio, no verificado).
- Lo demás es medición o criterio mío.

## Opciones
| | Ahorro | Se pierde | Cómo |
|---|---|---|---|
| **A. Solo el aviso** | ~88k tok/30 días (ambos perfiles) | Nada observado | Quitar el hook `serena-remind.sh` de los dos `settings.json` |
| **B. Serena entera (elegida)** | ~0,3k por transcript; ~0,3M/30 días (estimado) | LSP de Serena en repos sin índice (sin uso observado) | Quitar sus 4 hooks y `claude mcp remove serena` en cada perfil; el binario queda, se revierte fácil |
| **C. B + apagar el hook de CodeGraph** | además ~480 por transcript; ~280k/30 días | El contexto automático por mensaje; no sé si bajaría el uso de `explore` (sin medir) | `CODEGRAPH_NO_PROMPT_HOOK=1` en `env` de `settings.json` |

**Elijo B:** pesa más que Serena no aporta nada propio que el ahorro, y elimina el aviso que se pisa con el de graphify (pasó en esta misma sesión). C la probaría aparte, después de medir. Si querés conservar Serena para algún repo sin índice, agregala solo ahí con `claude mcp add --scope project`.
