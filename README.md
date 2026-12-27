# project-supervisor

A Claude Code plugin and marketplace (`project-supervisor`) that groups the skills, agents, and Orca plugin for the supervision workflow in one monorepo.

Each folder keeps its original git history and mirrors to its standalone repository under `Ranteck/`.

## Skills

| Skill | What it does | Folder | Mirror |
| --- | --- | --- | --- |
| [`supervisar`](supervisar/skills/supervisar/SKILL.md) | Coordinates parallel intent orchestrators on a project from a single Orca supervisor session | [`supervisar/`](supervisar/) | [Ranteck/supervisor-orchestrator](https://github.com/Ranteck/supervisor-orchestrator) |
| [`repartir`](supervisar/skills/repartir/SKILL.md) | Picks provider, model and effort for each worker, reviewer or consultation from the quota left, and launches it | [`supervisar/`](supervisar/) | [Ranteck/supervisor-orchestrator](https://github.com/Ranteck/supervisor-orchestrator) |
| [`orquestar`](orquestar/skills/orquestar/SKILL.md) | Plans and reviews in the main session (Opus) while delegating reads, searches, mechanical edits, and checks to cheaper Haiku/Sonnet subagents | [`orquestar/`](orquestar/) | [Ranteck/claude-orquestador](https://github.com/Ranteck/claude-orquestador) |
| [`handoff-clear`](handoff-clear/skills/handoff-clear/SKILL.md) | Builds a short prompt (up to 250 words) to continue work in a fresh session after `/clear` or in a new Orca tab | [`handoff-clear/`](handoff-clear/) | [Ranteck/handoff-clear](https://github.com/Ranteck/handoff-clear) |
| [`ai-native-sdlc`](ai-native-sdlc/skills/ai-native-sdlc/SKILL.md) | Templates and rules for the `intent.md` → `spec.md` → `plan.md` chain in `intent/`, gating each stage on explicit approval and flagging scope drift | [`ai-native-sdlc/`](ai-native-sdlc/) | [Ranteck/ai-native-sdlc](https://github.com/Ranteck/ai-native-sdlc) |
| [`turno-noche`](jam-noctura/skills/turno-noche/SKILL.md) | Runs unattended work sessions on approved tasks without asking questions, isolating changes per branch and optionally shutting down when done | [`jam-noctura/`](jam-noctura/) | [Ranteck/jam-noctura](https://github.com/Ranteck/jam-noctura) |
| [`apagado-seguro`](jam-noctura/skills/apagado-seguro/SKILL.md) | Checks all Orca agent terminals to confirm none are working or waiting on reset before scheduling `shutdown +5` | [`jam-noctura/`](jam-noctura/) | [Ranteck/jam-noctura](https://github.com/Ranteck/jam-noctura) |
| [`despertador-limite`](jam-noctura/skills/despertador-limite/SKILL.md) | Queries Claude/Codex token usage and schedules automatic wake-up crons after quota resets during unattended runs | [`jam-noctura/`](jam-noctura/) | [Ranteck/jam-noctura](https://github.com/Ranteck/jam-noctura) |

The plugin also installs the `SessionStart` hook from `ai-native-sdlc` (`load-intent.sh`), which injects `intent/intent.md` and lists active feature intents at session start, resume, `/clear`, and compaction.

## Agents

Provided by [`orquestar/`](orquestar/). When installed from this plugin, agents are prefixed with `project-supervisor:` (instead of `orquestar:` from `Ranteck/claude-orquestador`):

| Agent | Model | Role |
| --- | --- | --- |
| [`project-supervisor:explorador`](orquestar/agents/explorador.md) | Haiku (read-only) | Searches code and summarizes files, docs, or web pages with `file:line` citations |
| [`project-supervisor:verificador`](orquestar/agents/verificador.md) | Haiku | Runs tests, lint, typecheck, build, or specified scripts and summarizes results without fixing them |
| [`project-supervisor:mecanico`](orquestar/agents/mecanico.md) | Haiku | Applies exact, fully specified mechanical changes (renames, repetitive edits, boilerplate, copy, imports) |
| [`project-supervisor:ejecutor`](orquestar/agents/ejecutor.md) | Sonnet (`medium` effort) | Implements bounded code changes with a clear spec, writes or updates tests, and runs verification |
| [`project-supervisor:navegador`](orquestar/agents/navegador.md) | Sonnet (`medium` effort) | Controls Chrome via the Claude in Chrome extension for specified tasks, stopping before saving or submitting unless approved |

## Rules (installed separately)

`HOUSE-RULES.md` and `AI-NATIVE-SDLC.md` live in [Ranteck/house-rules](https://github.com/Ranteck/house-rules) and are **not** part of this monorepo or plugin: rules are `@`-imported from `CLAUDE.md` so they stay in context in every session, whereas skills load on demand.

| Rule | What it sets |
| --- | --- |
| `HOUSE-RULES.md` | Language-agnostic coding rules for AI agents (search before writing, stay in scope, never swallow errors, structured logging, upfront config validation, never weaken tests) |
| `AI-NATIVE-SDLC.md` | Default AI-Native SDLC process rule (`intent.md` → `spec.md` → `plan.md` chain, explicit approvals, scope-drift guard) |

Install and `@`-import both rules into your Claude Code profile (`~/.claude`, or set `CLAUDE_CONFIG_DIR`):

```sh
curl -fsSL https://raw.githubusercontent.com/Ranteck/house-rules/main/install.sh | sh
```

Or, if you prefer symlinks from a local clone (`~/Proyectos/house-rules`), link both files and import `@HOUSE-RULES.md` and `@AI-NATIVE-SDLC.md` in `CLAUDE.md`:

```sh
git clone https://github.com/Ranteck/house-rules.git ~/Proyectos/house-rules
ln -s ~/Proyectos/house-rules/HOUSE-RULES.md ~/.claude/HOUSE-RULES.md
ln -s ~/Proyectos/house-rules/AI-NATIVE-SDLC.md ~/.claude/AI-NATIVE-SDLC.md
```

## Orca plugin

[`supervisar-orca/`](supervisar-orca/) is an [Orca](https://onorca.dev) plugin (`Supervisar`, id `supervisar-orca`, requires Orca `>=1.4.260`), **not** part of the Claude Code plugin.

| Plugin | What it does | Folder | Mirror |
| --- | --- | --- | --- |
| [`supervisar-orca`](supervisar-orca/README.md) | Adds the **Preguntas pendientes** panel and status bar counter for open supervisor questions and reply conflicts across local Git projects (via `supervisar`'s `scripts/estado --json`), plus the **Vigía** watchdog that detects stalled, busy, blocked, or missing orchestrator tabs past the wait threshold (default 15 min) and sends a `handoff` notification to an available supervisor (`dryRun` enabled by default) | [`supervisar-orca/`](supervisar-orca/) | [Ranteck/supervisar-orca](https://github.com/Ranteck/supervisar-orca) |

See [`supervisar-orca/README.md`](supervisar-orca/README.md) for development loading, permissions, and configuration (`skillPath`, `thresholdMinutes`, `dryRun`). When using the `project-supervisor` Claude Code plugin, set `skillPath` to `<clone>/supervisar/skills/supervisar`, because the default `~/.claude/skills/supervisar` does not exist without a manual symlink.

## Installation

Inside Claude Code:

```text
/plugin marketplace add Ranteck/project-supervisor
/plugin install project-supervisor@project-supervisor
```

Start a new session after installing so the agents become available. If you use multiple profiles (`CLAUDE_CONFIG_DIR`), install the plugin in each one.

**Live editing (local clone):** clone the repository and add the marketplace from your local folder so edits to skills take effect on `/reload-plugins` or in the next session without reinstalling:

```sh
git clone https://github.com/Ranteck/project-supervisor.git ~/Proyectos/project-supervisor
```

Then inside Claude Code:

```text
/plugin marketplace add ~/Proyectos/project-supervisor
/plugin install project-supervisor@project-supervisor
```

## Mirrors

Each folder (`supervisar/`, `orquestar/`, `handoff-clear/`, `ai-native-sdlc/`, `jam-noctura/`, `supervisar-orca/`) is published to its standalone mirror on GitHub (`Ranteck/supervisor-orchestrator`, `Ranteck/claude-orquestador`, `Ranteck/handoff-clear`, `Ranteck/ai-native-sdlc`, `Ranteck/jam-noctura`, `Ranteck/supervisar-orca`), keeping its original git history, stars, forks, and URL (including `Ranteck/claude-orquestador` and `Ranteck/supervisor-orchestrator`'s standalone plugins).

- All changes and pull requests are made here in `Ranteck/project-supervisor`.
- Direct commits to the mirror repositories are not accepted: publishing splits each folder and fast-forwards the mirror's `main`, so direct commits on a mirror break synchronization.

## Checks

[`.github/workflows/chequeos.yml`](.github/workflows/chequeos.yml) runs the repository's tests from a clean copy on every push and pull request. A failed run is reported by GitHub and does not block merging. One job copies the repository with read access; the job that runs the code has no permissions.

[`tests/ci.py`](tests/ci.py) finds `test_*.py`, `*test.sh` and `tests/*.sh` anywhere in the repository, so new tests run without registering them. Tests that do not run are listed with a reason in [`tests/ci-exclusiones.txt`](tests/ci-exclusiones.txt), and every run prints what it excluded or skipped.

Each folder and script runs, locally and on GitHub, with an empty `HOME`, no git identity or configuration, and none of the machine's Orca, Claude or personal configuration variables. A stand-in `orca` comes first on `PATH`: any test that reaches it turns the run red, even if the test passes.

```sh
python3 tests/ci.py                    # everything
python3 tests/ci.py supervisar/tests   # one folder or file
```

## License

MIT
