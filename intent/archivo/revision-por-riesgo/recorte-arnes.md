# Recorte del arnés: medición y propuesta (2026-12-22)
Estado: propuesta, nada aplicado; decide Denis. Agente Sonnet 5.6 (dispatch ctx_7bf01ed138cf), con /skill-doctor.


## /skill-doctor
Anduvo como `claude -p /skill-doctor` con CLAUDE_CONFIG_DIR=~/.claude-personal, desde el scratchpad (sesión headless nueva, sin skills del proyecto). Esta sesión no tiene CLAUDE_CONFIG_DIR: corre en ~/.claude, no en claude-personal como decía el pedido. Informe completo al final.
Resumen suyo: 6 skills propias y 10 de claude.ai cargadas y nunca usadas, más 11 de plugins (remember, ponytail, anti-ai-writing-tics, cowork); las skills de plugin no se apagan de a una.

## Método
Caracteres inyectados en esta sesión / 4 = tokens (aproximado). Primer pedido de esta sesión: 88,7k tokens en total. Uso: llamadas en los transcripts de los dos perfiles desde el 22/11.

## Sacar
- **claude-mem** (~3,5k tok: contexto 6,7k car., MCP 2,9k, tools 1,2k, skills 3,3k). Uso: 120 llamadas MCP, 0 skills. Además su observador gastó en Haiku 26,6M de entrada + 9,8M de escritura de caché + 10,2M de salida en 30 días (3,1k llamadas). Duplica remember y la memoria nativa. Se pierde la búsqueda de historial (los datos quedan en ~/.claude-mem). Alternativa: dejarlo y bajar CLAUDE_MEM_CONTEXT_OBSERVATIONS (ahorro sin medir, no baja el gasto del observador).
- **remember** (~1,2k). 0 invocaciones; reinyecta un handoff viejo (avisa 302 entregas) y handoff-clear ya cubre los traspasos. Se pierde el resumen diario automático. Gasto de su resumidor: sin medir.
- **ponytail** (~1,1k, y ~0,9k más en cada subagente). 0 invocaciones; repite HOUSE-RULES §1, §2 y §6. Para probar sin desinstalar: PONYTAIL_DEFAULT_MODE=off.
- **Serena** (~0,15k al arrancar; no es plugin: MCP + 4 hooks en settings.json de ambos perfiles). 19 llamadas. Sus recordatorios empujan a usar Serena y chocan con CodeGraph/graphify del proyecto. Costo del manual y de los recordatorios: sin medir.
- **Sincronizadas de claude.ai** (apagar en claude.ai): anthropic-skills (~0,6k, repite skills propias), daily-flock sincronizada (~0,2k, ya está la propia), cowork-plugin-management, my-writing-style y anti-ai-writing-tics (~0,1k; 0 o 1 usos).

## Configurar
- **superpowers** (~1,4k: hook 3,6k car., skills 2,1k). Usos: writing-plans 13, brainstorming 9, systematic-debugging 9, executing-plans 2, writing-skills 2. Choca: el hook obliga a invocar skills "con 1% de chance" y brainstorming antes de plan mode; CLAUDE.md lo limita a features nuevas. El hook no se configura: propongo sacar el plugin y copiar esas skills (y las que ellas referencian) a las propias, ~1k de ahorro. Costo: no se actualizan solas y hay que cambiar las referencias `superpowers:*` en CLAUDE.md y ai-native-sdlc. Si eso no conviene, dejarlo: CLAUDE.md ya manda.

## Dejar
- **project-supervisor** (~1,8k): el más usado. Sin choque.
- **pr-review-toolkit** (~1,7k): CLAUDE.md lo exige al cerrar intents; review-pr 16, agentes 61. code-reviewer y code-simplifier sin uso, no se quitan sueltos.
- **product-management y engineering** (~0,25k c/u): CLAUDE.md los nombra; 3 y 2 usos.
- **unslop y unslop-anything** (<0,1k; skill-doctor estima ~0,25k y ~0,2k): los exige el CLAUDE.md del proyecto; 2-3 usos.
- **security-guidance** (0 al arrancar): uso y costo de sus revisiones sin medir.
- **pyright-lsp / typescript-lsp** (0 de texto): 3 usos de LSP.

## Ahorro
Sacando lo anterior y configurando superpowers: ~7,8k tok por sesión (~9 % del arranque), más el gasto en segundo plano de claude-mem.

## Fuera de plugins, pesa igual o más
- CLAUDE.md y reglas: ~10k tok (M8).
- Conectores claude.ai: ~3k (nombres de tools e instrucciones); ya anotado como deuda.
- Hook de prompt de CodeGraph: ~2,3k en este pedido, sin relación con la tarea.
- MCP langfuse: ~1,2k, 7 llamadas; se puede dejar solo donde se usa.

## Informe de /skill-doctor
```
Skills loaded this session

  skill                                              source              context  7d tokens   uses  last used
  accessibility                                      userSettings              -          -     0×  never
  algorithmic-art                                    userSettings              -          -     0×  never
  android-widget-builder                             userSettings              -          -     0×  never
  best-practices                                     userSettings              -          -     0×  never
  built-in-browser                                   userSettings              -          -     0×  never
  chrome-browser                                     userSettings            ~30          -     0×  never
  context7-mcp                                       userSettings              -          -     0×  never
  core-web-vitals                                    userSettings              -          -     0×  never
  crawl4ai                                           userSettings              -          -     0×  never
  doc-coauthoring                                    userSettings              -          -     0×  never
  docs                                               userSettings              -          -     0×  never
  docx                                               userSettings              -          -     0×  never
  google-workspace                                   userSettings              -          -     0×  never
  hex                                                userSettings            ~30          -     0×  never
  import-memory                                      userSettings              -          -     0×  never
  iphone-widget-builder                              userSettings              -          -     0×  never
  jira-summary                                       userSettings              -          -     0×  never
  langfuse                                           userSettings            ~30          -     0×  never
  logging-best-practices                             userSettings            ~30          -     0×  never
  memanto                                            userSettings            ~30          -     0×  never
  morning                                            userSettings              -          -     0×  never
  pdf                                                userSettings              -          -     0×  never
  performance                                        userSettings              -          -     0×  never
  pptx                                               userSettings              -          -     0×  never
  pragmatic-programmer                               userSettings              -          -     0×  never
  security-and-hardening                             userSettings              -          -     0×  never
  seo                                                userSettings              -          -     0×  never
  skill-creator                                      userSettings              -          -     0×  never
  unix-cli                                           userSettings              -          -     0×  never
  use-railway                                        userSettings            ~30          -     0×  never
  web-quality-audit                                  userSettings              -          -     0×  never
  xlsx                                               userSettings              -          -     0×  never
  remember:doctor                                    remember                ~30          -     0×  never
  product-management:brainstorm                      claude.ai sync          ~40          -     0×  never
  remember:remember                                  remember                ~30          -     0×  never
  superpowers:diagnosing-superpowers                 superpowers             ~40          -     0×  never
  superpowers:dispatching-parallel-agents            superpowers             ~40          -     0×  never
  superpowers:requesting-code-review                 superpowers             ~40          -     0×  never
  superpowers:subagent-driven-development            superpowers             ~40          -     0×  never
  superpowers:using-git-worktrees                    superpowers             ~40          -     0×  never
  ponytail:ponytail                                  ponytail                ~30          -     0×  never
  ponytail:ponytail-audit                            ponytail                ~30          -     0×  never
  ponytail:ponytail-debt                             ponytail                ~30          -     0×  never
  ponytail:ponytail-gain                             ponytail                ~30          -     0×  never
  ponytail:ponytail-help                             ponytail                ~30          -     0×  never
  ponytail:ponytail-review                           ponytail                ~30          -     0×  never
  claude-mem:2026                                    claude-mem              ~30          -     0×  never
  claude-mem:agent-cost-report                       claude-mem              ~40          -     0×  never
  claude-mem:babysit                                 claude-mem              ~30          -     0×  never
  claude-mem:backup-setup                            claude-mem              ~30          -     0×  never
  claude-mem:build                                   claude-mem              ~30          -     0×  never
  claude-mem:build-and-release                       claude-mem              ~30          -     0×  never
  claude-mem:ccs-align                               claude-mem              ~30          -     0×  never
  claude-mem:childhood                               claude-mem              ~30          -     0×  never
  claude-mem:cloud-sync                              claude-mem              ~30          -     0×  never
  claude-mem:codex-setup                             claude-mem              ~30          -     0×  never
  claude-mem:design-is                               claude-mem              ~30          -     0×  never
  claude-mem:do                                      claude-mem              ~30          -     0×  never
  claude-mem:gbrain                                  claude-mem              ~30          -     0×  never
  claude-mem:handoff                                 claude-mem              ~30          -     0×  never
  claude-mem:how-it-works                            claude-mem              ~30          -     0×  never
  claude-mem:knowledge-agent                         claude-mem              ~40          -     0×  never
  claude-mem:make-plan                               claude-mem              ~30          -     0×  never
  claude-mem:mem-search                              claude-mem              ~30          -     0×  never
  claude-mem:mode-creator                            claude-mem              ~30          -     0×  never
  claude-mem:oh-my-issues                            claude-mem              ~30          -     0×  never
  claude-mem:owner-goals                             claude-mem              ~30          -     0×  never
  claude-mem:pathfinder                              claude-mem              ~30          -     0×  never
  claude-mem:release                                 claude-mem              ~30          -     0×  never
  claude-mem:request-progress                        claude-mem              ~40          -     0×  never
  claude-mem:screenpipe                              claude-mem              ~30          -     0×  never
  claude-mem:set-mode                                claude-mem              ~30          -     0×  never
  claude-mem:smart-explore                           claude-mem              ~30          -     0×  never
  claude-mem:standup                                 claude-mem              ~30          -     0×  never
  claude-mem:timeline-report                         claude-mem              ~40          -     0×  never
  claude-mem:version-bump                            claude-mem              ~30          -     0×  never
  claude-mem:weekly-digests                          claude-mem              ~30          -     0×  never
  claude-mem:what-the                                claude-mem              ~30          -     0×  never
  claude-mem:wowerpoint                              claude-mem              ~30          -     0×  never
  engineering:architecture                           claude.ai sync          ~30          -     0×  never
  engineering:code-review                            claude.ai sync          ~30          -     0×  never
  engineering:debug                                  claude.ai sync          ~30          -     0×  never
  engineering:deploy-checklist                       claude.ai sync          ~40          -     0×  never
  engineering:documentation                          claude.ai sync          ~30          -     0×  never
  engineering:incident-response                      claude.ai sync          ~40          -     0×  never
  engineering:standup                                claude.ai sync          ~30          -     0×  never
  engineering:tech-debt                              claude.ai sync          ~30          -     0×  never
  product-management:competitive-brief               claude.ai sync          ~40          -     0×  never
  product-management:metrics-review                  claude.ai sync          ~40          -     0×  never
  product-management:roadmap-update                  claude.ai sync          ~40          -     0×  never
  product-management:sprint-planning                 claude.ai sync          ~40          -     0×  never
  product-management:stakeholder-update              claude.ai sync          ~40          -     0×  never
  product-management:synthesize-research             claude.ai sync          ~40          -     0×  never
  product-management:write-spec                      claude.ai sync          ~40          -     0×  never
  anti-ai-writing-tics:anti-ai-writing-tics          claude.ai sync          ~40          -     0×  never
  cowork-plugin-management:cowork-plugin-customizer  claude.ai sync          ~40          -     0×  never
  cowork-plugin-management:create-cowork-plugin      claude.ai sync          ~40          -     0×  never
  anthropic-skills:computer-use                      claude.ai sync          ~40          -     0×  never
  anthropic-skills:docs                              claude.ai sync          ~30          -     0×  never
  anthropic-skills:docx                              claude.ai sync          ~30          -     0×  never
  anthropic-skills:google-workspace                  claude.ai sync          ~40          -     0×  never
  anthropic-skills:import-memory                     claude.ai sync          ~40          -     0×  never
  anthropic-skills:morning                           claude.ai sync          ~30          -     0×  never
  anthropic-skills:pdf                               claude.ai sync          ~30          -     0×  never
  anthropic-skills:pptx                              claude.ai sync          ~30          -     0×  never
  anthropic-skills:skill-creator                     claude.ai sync          ~40          -     0×  never
  anthropic-skills:xlsx                              claude.ai sync          ~30          -     0×  never
  superpowers:receiving-code-review                  superpowers             ~90          -     1×  69 days
  tui-design                                         userSettings              -          -     1×  65 days
  superpowers:finishing-a-development-branch         superpowers             ~50          -     2×  57 days
  superpowers:test-driven-development                superpowers             ~40          -     2×  57 days
  superpowers:verification-before-completion         superpowers             ~90          -     1×  46 days
  claude-mem:learn-codebase                          claude-mem              ~80          -     1×  44 days
  herdr                                              userSettings              -          -     6×  39 days
  technical-writer                                   userSettings           ~220          -     3×  38 days
  anti-ai-writing-tics                               userSettings           ~110          -     3×  27 days
  superpowers:executing-plans                        superpowers             ~70          -     5×  19 days
  superpowers:using-superpowers                      superpowers             ~60          -     2×  19 days
  find-skills                                        userSettings           ~110          -     5×  17 days
  deep-research                                      userSettings           ~200          -     1×  10 days
  observability-and-instrumentation                  userSettings           ~120          -     1×  8 days
  computer-use                                       userSettings           ~200          -     2×  7 days
  graphify                                           userSettings           ~130          -    12×  7 days
  project-supervisor:apagado-seguro                  project-supervisor      ~60          -     3×  7 days
  project-supervisor:turno-noche                     project-supervisor      ~70     396.8k     7×  6 days
  daily-flock                                        userSettings           ~280     895.4k    25×  4 days
  registro-limites-claude                            userSettings           ~240     501.7k     3×  4 days
  engineering:system-design                          claude.ai sync          ~90       2.7m     1×  4 days
  superpowers:writing-skills                         superpowers             ~40       2.2m     3×  3 days
  superpowers:brainstorming                          superpowers             ~80       2.1m    16×  2 days
  project-supervisor:orquestar                       project-supervisor     ~190      37.3m    11×  2 days
  product-management:product-brainstorming           claude.ai sync         ~120       4.4m     3×  2 days
  impeccable                                         userSettings            ~70       7.6m     7×  today
  orca-cli                                           userSettings           ~290        15m    65×  today
  orchestration                                      userSettings           ~340      10.3m   120×  today
  pr-review-toolkit:review-pr                        pr-review-toolkit       ~30      65.3m    15×  today
  superpowers:systematic-debugging                   superpowers             ~40       1.2m    12×  today
  superpowers:writing-plans                          superpowers             ~40        13m    23×  today
  project-supervisor:ai-native-sdlc                  project-supervisor     ~150      32.9m    45×  today
  project-supervisor:despertador-limite              project-supervisor      ~90       1.1m     3×  today
  project-supervisor:supervisar                      project-supervisor     ~130       4.9m    56×  today
  project-supervisor:handoff-clear                   project-supervisor     ~110        22m    29×  today
  unslop:unslop                                      unslop                 ~250          -     2×  today
  unslop-anything:unslop-anything                    unslop-anything        ~220       1.6m     3×  today
  engineering:testing-strategy                       claude.ai sync          ~90     711.7k     1×  today

  context = this skill's one-line listing in the system prompt, included every turn
  (dash = not in the current listing, costs nothing; full SKILL.md loads only when it runs)
  7d tokens = tokens attributed to the skill over the last 7 days of sessions on this machine

6 skills loaded but never used. Each one adds to the system prompt every turn. Disable in /skills, or remove from .claude/skills.
10 skills synced from claude.ai loaded but never used. Each one adds to the system prompt every turn. Disable in /skills, or turn them off on claude.ai — a deleted synced copy is re-downloaded on the next sync.
11 plugin skills loaded but never used, from remember, ponytail, anti-ai-writing-tics, cowork-plugin-management. Each one adds to the system prompt every turn. Plugin skills can't be turned off individually — disable those plugins in /plugin.
```
