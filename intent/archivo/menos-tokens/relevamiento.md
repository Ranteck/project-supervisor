# Relevamiento para el spec (orquestador, 2026-12-18)

Completa `evidencia.md`. «doc» = documentación de Claude Code leída ese día (code.claude.com/docs/en/);
«probado» = comprobado en esta máquina con Claude Code 2.1.352.

## Uso real desde el 2026-11-18
5.278 transcripts de los dos perfiles, 48.514 llamadas. Los totales se recontaron con un segundo script.
No cuenta hooks, estilos de salida ni diagnósticos LSP pasivos.

| Proyecto | Plugins | MCP propios | Conectores |
| --- | --- | --- | --- |
| trading-engine_v3 | superpowers, claude-mem, bingx-ai-skills, project-supervisor | bybit, bybit-lectura | Context7 |
| project-supervisor y `supervisar` | project-supervisor, pr-review-toolkit, superpowers, claude-mem, product-management, engineering | serena, codegraph, langfuse | Context7, Notion |
| Documentos/ai_hunting | chrome-devtools-mcp, modern-web-guidance | railway | Notion |
| Documentos/Flock | claude-mem, project-supervisor, claude-code-setup | id-brain, taskflowhub, serena, codegraph | Notion, Context7 |
| website-personal | project-supervisor | taskflowhub, flock-validate | Notion |
| backoffice-flock | project-supervisor | id-brain, serena | |
| home | superpowers, pr-review-toolkit, project-supervisor, claude-mem | hex | Notion, Google Calendar, Context7 |

- `product-management` y `engineering` vienen sincronizados de claude.ai: no están en `enabledPlugins`.
- Sin llamadas: amd-skills, atomic-agents, claude-md-management, code-simplifier, commit-commands,
  feature-dev, frontend-design, insecure-defaults, mutation-testing, property-based-testing,
  skill-creator, superdesign, supply-chain-risk-auditor, ui-theme-designer, ui-ux-pro-max,
  testing-handbook-skills, supabase, telegram y context7 (se usa el conector, 64 llamadas).
- Sin llamadas pero con hooks, así que el cero no prueba que no actúen: ponytail, claude-security,
  security-guidance, codex, hookify, remember, ralph-loop, explanatory-output-style, learning-output-style.
- LSP: 3 llamadas. desktop-commander: 7, 6 de ellas en `~/.orca/bots/supervisor` (perfil `claude`) y 1 en /tmp.

## Plugins, MCP y conectores
- probado: `enabledPlugins` de `.claude/settings.local.json` en la carpeta principal vale también en sus
  worktrees, y le gana al del usuario en los dos sentidos (prender y apagar).
- doc: las fuentes de `enabledPlugins` se combinan clave por clave; el plugin tiene que estar instalado.
- doc: no hay forma de tener un MCP de usuario apagado por defecto y prenderlo en un proyecto. Se declara
  en el proyecto (scope local en `.claude.json`, o `.mcp.json`). `langfuse` ya está así en este repo y
  carga en este worktree (probado).
- doc: un conector se puede apagar de a uno por proyecto (`/mcp`, queda en `disabledMcpServers`);
  `disableClaudeAiConnectors` los apaga todos.
- probado: `deniedMcpServers` (`{"serverName": "claude.ai Slack"}`) en el `settings.local.json` de la carpeta
  principal saca conectores, MCP de plugins y MCP propios en ese proyecto y sus worktrees, y en ningún otro.
  No toca la cuenta de claude.ai. Es la vía elegida.
- probado: con la lista propuesta, la primera llamada en un repo vacío baja de 70.427 a 52.855 tokens.

## Resumen automático y esfuerzo
- doc: `--autocompact` fija la ventana, no el punto de disparo: con 400 mil corre cerca de 367 mil y con
  1 millón cerca de 967 mil. Con 500 mil se esperan unos 467 mil (inferencia).
- probado: con `--autocompact 500k`, `contexto` sigue midiendo sobre 1 millón: 30 % = 300 mil.
- probado: con `--resume`, `--autocompact 500k` da una ventana de 500 mil con 33 mil de reserva (dispara a
  467 mil); `--effort` vale, y sin él se pierde el nivel con el que abrió la sesión.

## Grafos (probado en una copia limpia del repo)
- `codegraph init -y --local-only`: 2 segundos, 49 archivos.
- Copiar `graphify-out/` sin `.graphify_root` y correr `graphify update .`: 2 segundos, sin LLM, y
  `graphify section` encontró un documento de la rama.
- También sin LLM: aparecen los documentos nuevos y los encabezados cambiados, y desaparecen los borrados.
- `graphify-out/` está versionado en website-personal, Rastro-dev y trading-engine_v3: sus worktrees ya lo
  traen del último commit. El hook de graphify saltea los worktrees.

## Arranque
Esta sesión empezó con 82 mil tokens y llegó a 128 mil tras cargar las tres skills y lo que se conectó
al inicio.

## Vueltas por paso (línea de base)
`metricas --desde 2026-12-10 --json`, 12 runs terminados con pasos: 67 vueltas
(`total_vueltas_con_sin_padre`) en 70 pasos, 0,96 por paso.

## Perfiles
`claude-mem` está instalado en los dos y prendido solo en el personal. `/code-review <nivel>` viene con
Claude Code y no depende del plugin `code-review`.
