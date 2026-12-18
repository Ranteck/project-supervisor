# Qué queda prendido y qué se apaga (para aprobar, REQ-8)
Estado: aceptado (Denis, `msg_9c8dc93e36e7`; falta su OK a los cambios exactos antes de aplicar)

Usos desde el 2026-11-18, por carpeta de repo (worktrees incluidos). Criterio de Denis: lo específico se
apaga, lo típico de todas las sesiones sigue. Medido en un repo vacío: la primera llamada baja de 70,4 mil
a 52,9 mil tokens.

## Base, en todos los proyectos
- **Plugins (8):** `project-supervisor`, `superpowers`, `pr-review-toolkit`, `claude-mem` (en los dos
  perfiles; hoy falta en `~/.claude` y se prende ahí, con el consumo a cargo del personal),
  `security-guidance`, `ponytail`, `remember`, `cc-plugin-you-should-know`.
- **MCP propios:** `codegraph`, `serena`.
- **Conectores:** Context7 (64 usos) y Notion (139; lo usan `daily-flock` y `registro-limites-claude` desde
  cualquier proyecto).
- `product-management` y `engineering` siguen: vienen de claude.ai. Se bloquean sus 26 servidores MCP (16 y
  10; decía 23 por un conteo errado, corregido el 2026-12-18 tras la aprobación), que
  están sin autenticar o sin configurar; sus skills no cambian.

## Se elimina
- **codex:** se desinstala de los dos perfiles y en todos sus ámbitos (Denis: "eliminalo, total uso
  ya la orquestacion"). Sin llamadas a sus skills ni a su agente; los workers de Codex por Orca no cambian. Se deshace reinstalándolo.

## Se apagan en general (32 plugins)
- **Sin ninguna llamada:** amd-skills, atomic-agents, claude-md-management, code-simplifier, commit-commands,
  feature-dev, frontend-design, insecure-defaults, mutation-testing, property-based-testing, skill-creator,
  superdesign, supabase, supply-chain-risk-auditor, telegram, testing-handbook-skills, ui-theme-designer, ui-ux-pro-max, context7 (se usa el conector).
- **Sin llamadas, pero con hooks que hoy corren en cada sesión:** claude-security, hookify,
  ralph-loop y los estilos explanatory y learning.
- **Con uso en pocos proyectos:** chrome-devtools-mcp (77), desktop-commander (7), modern-web-guidance (1),
  claude-code-setup (1), code-review (1; `/code-review` viene con Claude Code).
- **Servidores de lenguaje:** typescript-lsp, pyright-lsp y rust-analyzer-lsp pasan a ir por proyecto.
- **MCP propios:** `railway`, `id-brain`, `taskflowhub`, `hex`.

## Lo que suma cada proyecto
| Carpeta | Plugins | MCP propios | Conectores además de la base |
| --- | --- | --- | --- |
| trading-engine_v3 | property-based-testing, mutation-testing, bingx-ai-skills (ya está en el proyecto) | bybit, bybit-lectura (ya están) | |
| project-supervisor | | langfuse (ya está) | |
| Documentos/ai_hunting | chrome-devtools-mcp, modern-web-guidance | railway | |
| Documentos/Flock/Dani OS/flock-validate | | id-brain, taskflowhub | |
| website-personal | floorplan (ya está) | taskflowhub, flock-validate (ya está) | |
| backoffice-flock | | id-brain | |
| hex-notion | | hex | Google Calendar |
| ~ (home) | | hex | |
| ~/.orca/bots/supervisor | desktop-commander | | |

### Servidores de lenguaje
Se prenden donde hay 10 archivos versionados o más de ese lenguaje (`git ls-files`, sin `.d.ts`).

| Plugin | Carpetas |
| --- | --- |
| typescript-lsp | flock-agents-os (764), trading-engine_v3 (242), ai_hunting (240), flock-validate (206), Rastro-dev (158), Documentos/Hunting de ai (140), strong-mode (60), strong-mode-tsconfig (60), project-supervisor (20), website-personal (13) |
| pyright-lsp | project-supervisor (27 y 17 scripts sin extensión), Linux/umbriel-dotfiles-desktop (22), Linux/hyprland-config/agent-sync (22), trading-engine_v3 (10) |
| rust-analyzer-lsp | rebake (47), whispy (27), ldtray (19) |

Quedan afuera, por tener pocos archivos: hex-notion (2 de Python), website-personal (2 de Python) y
skills/ai-native-sdlc (3 de Python).

## Conectores que se apagan en cada proyecto relevado
Solo en la configuración local de Claude Code de cada proyecto: en la cuenta de claude.ai siguen conectados y
Denis los sigue usando fuera de Claude Code.

Claude Docs, github, Microsoft 365, Claude Academy, Slack, LunarCrush, Crypto.com, Scholar Gateway, Mermaid
Chart, Google Drive, Gmail, Vercel y, salvo donde dice la tabla, Google Calendar. Fuera de eso, ninguno
tuvo usos. `/morning` queda sin agenda, mail ni chat en Claude Code, también en home: Denis lo aceptó. Google Calendar sigue en hex-notion, con
3 usos medidos.

Proyectos relevados: los de las dos tablas más house-rules, daily-flock, skills/ai-native-sdlc,
repo-de-repos y Documentos/Flock. Un proyecto nuevo arranca con todos los conectores.

## Para tener en cuenta
- `backoffice-flock` tiene una rama (`feat/id-brain-mcp`) que usaría `id-brain`. Si se mergea y cerrás el
  día desde otro proyecto, ahí va a faltar: se suma con una línea.
- `desktop-commander` queda solo en la carpeta del bot supervisor, que hizo 6 de sus 7 llamadas.
  No hay ninguna medición de que ahorre frente a las herramientas propias de Claude Code, y `rtk` no recorta
  su salida porque solo actúa sobre Bash (datos del supervisor).
- El cero de los plugins con hooks no prueba que no hagan nada.
