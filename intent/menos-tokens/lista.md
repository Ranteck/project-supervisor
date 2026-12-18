# Qué queda prendido y qué se apaga (para aprobar, REQ-8)
Estado: borrador

Usos desde el 2026-11-18, por carpeta de repo (worktrees incluidos). Criterio de Denis: lo específico se
apaga, lo típico de todas las sesiones sigue. Medido en un repo vacío: la primera llamada baja de 70,4 mil
a 52,9 mil tokens.

## Base, en todos los proyectos
- **Plugins (9):** `project-supervisor`, `superpowers`, `pr-review-toolkit`, `claude-mem` (en los dos
  perfiles; hoy falta en `~/.claude` y se prende ahí, con el consumo a cargo del personal), `security-guidance`, `typescript-lsp`, `pyright-lsp`, `ponytail`, `cc-plugin-you-should-know`.
- **MCP propios:** `codegraph`, `serena`.
- **Conectores:** Context7 (64 usos) y Notion (139; lo usan `daily-flock` y `registro-limites-claude` desde
  cualquier proyecto).
- `product-management` y `engineering` siguen: vienen de claude.ai. Se bloquean sus 23 servidores MCP, que
  están sin autenticar o sin configurar; sus skills no cambian.

## Se elimina
- **codex:** se desinstala de los dos perfiles y en todos sus ámbitos (Denis: "eliminalo, total uso ya la orquestacion"). Sin
  llamadas a sus skills ni a su agente; los workers de Codex por Orca no cambian. Se deshace reinstalándolo.

## Se apagan en general (31 plugins)
- **Sin ninguna llamada:** amd-skills, atomic-agents, claude-md-management, code-simplifier, commit-commands,
  feature-dev, frontend-design, insecure-defaults, mutation-testing, property-based-testing,
  rust-analyzer-lsp, skill-creator, superdesign, supabase, supply-chain-risk-auditor, telegram,
  testing-handbook-skills, ui-theme-designer, ui-ux-pro-max, context7 (se usa el conector).
- **Sin llamadas, pero con hooks que hoy corren en cada sesión:** claude-security, hookify,
  ralph-loop, remember (deja de escribir `.remember/`; `claude-mem` cubre la memoria), y los estilos
  explanatory y learning.
- **Con uso en pocos proyectos:** chrome-devtools-mcp (77), desktop-commander (7), modern-web-guidance (1),
  claude-code-setup (1), code-review (1; `/code-review` viene con Claude Code).
- **MCP propios:** `railway`, `id-brain`, `taskflowhub`, `hex`.

## Lo que suma cada proyecto
| Carpeta | Plugins | MCP propios | Conectores además de la base |
| --- | --- | --- | --- |
| trading-engine_v3 | bingx-ai-skills (ya está en el proyecto) | bybit, bybit-lectura (ya están) | |
| project-supervisor | | langfuse (ya está) | |
| Documentos/ai_hunting | chrome-devtools-mcp, modern-web-guidance | railway | |
| Documentos/Flock/Dani OS/flock-validate | | id-brain, taskflowhub | |
| website-personal | floorplan (ya está) | taskflowhub, flock-validate (ya está) | |
| backoffice-flock | | id-brain | |
| hex-notion | | hex | Google Calendar |
| ~ (home) | | hex | Google Calendar, Gmail, Slack, Microsoft 365 (los usa `/morning`) |
| ~/.orca/bots/supervisor | desktop-commander | | |
| rebake, whispy, ldtray (Rust) | rust-analyzer-lsp | | |

## Conectores que se apagan en cada proyecto relevado
Solo en la configuración local de Claude Code de cada proyecto: en la cuenta de claude.ai siguen conectados y
Denis los sigue usando fuera de Claude Code.

Claude Docs, github, Microsoft 365, Claude Academy, Slack, LunarCrush, Crypto.com, Scholar Gateway, Mermaid
Chart, Google Drive, Gmail, Vercel y, salvo donde dice la tabla, Google Calendar. Ninguno tuvo usos. `/morning` va a encontrar agenda, mail y chat solo en
home o en un proyecto sin configurar.

Proyectos relevados: los de la tabla más house-rules, daily-flock, skills/ai-native-sdlc, strong-mode,
Rastro-dev, repo-de-repos, Linux/umbriel-dotfiles-desktop, Documentos/Flock y
Documentos/Flock/Dani OS/flock-agents-os. Un proyecto nuevo arranca con todos los conectores.

## Para mirar antes de aprobar
- `backoffice-flock` tiene una rama (`feat/id-brain-mcp`) que usaría `id-brain`. Si se mergea y cerrás el
  día desde otro proyecto, ahí va a faltar: se suma con una línea.
- `desktop-commander` queda prendido en la carpeta del bot supervisor, que hizo 6 de sus 7 llamadas.
- El cero de los plugins con hooks no prueba que no hagan nada.
