# Full installation

The [quick start](../../README.md#quick-start) installs the Claude Code plugin, the rules and the Orca panel. This page covers what each part needs and the optional ones.

## Requirements

| Part | Needs |
| --- | --- |
| Supervisor, orchestrators and panel | Claude Code, Git, Python 3 (CI uses 3.14) and [Orca](https://orca.dev) 1.4.306 or later |
| Workers | Claude; Codex and Antigravity are optional |
| Git hooks | Git and Python 3; approving a merge they refused also needs Linux with systemd |
| Answers from the phone | The [Orca mobile app](https://orca.dev/docs/mobile) (beta) |
| Quota reader and background mode | Linux with systemd |
| Background mode | Also bubblewrap and the GitHub CLI (`gh`) |

The project is developed on Linux. macOS and Windows are untested.

## Claude Code plugin

Run both commands in each Claude Code profile you use, then open a new session:

```text
/plugin marketplace add Ranteck/project-supervisor
/plugin install project-supervisor@project-supervisor
```

To edit the skills live, clone the repository and add the marketplace from that folder with `/plugin marketplace add <folder>`.

## Rules

The rules live in [Ranteck/house-rules](https://github.com/Ranteck/house-rules) and not in the plugin, because `CLAUDE.md` imports them with `@`. The installer writes `HOUSE-RULES.md` and `AI-NATIVE-SDLC.md` in `~/.claude` and adds the two import lines to the `CLAUDE.md` there. Set `CLAUDE_CONFIG_DIR` for another profile.

```sh
curl -fsSL https://raw.githubusercontent.com/Ranteck/house-rules/main/install.sh | sh
```

## Orca panel

```sh
orca plugin catalog add Ranteck/supervisor-orchestrator --json
orca plugin install ranteck.supervisar-orca --json
```

Orca answers each command with what it will allow and a fingerprint. Review it and run the command it gives you to approve.

Then open the panel, "Preguntas pendientes" (pending questions), in Orca's right sidebar:

```sh
orca plugin open ranteck.supervisar-orca
```

The plugin also has a watchdog for stalled agents. It only writes to its log until you turn off `dryRun` in the plugin settings.

## Git hooks

These hooks refuse a merge that changes the agents' rules or existing tests, in focus mode too. The plugin does not install them. Run this in each repository you want to cover, where `<scripts>` is the absolute path of `supervisar/skills/supervisar/scripts` in the installed plugin:

```sh
<scripts>/freno instalar
```

To find `<scripts>`, run `claude plugin list --json`: the folder is inside the `installPath` of `project-supervisor`.

The command also changes that repository's Git cleanup settings, so that Git keeps the history of the main branch that `metricas` reads.

If it fails with `symbolic-ref`, the repository has no `origin/HEAD`. Name your main branch with `git config supervisar.principal <main branch>` and run it again.

Run `freno instalar` again after every plugin update: the hooks hold the path of the scripts, and that path changes with each version.

Normal merges and pushes work as before. A merge that changes protected files stops with "Falta OK vigente" (no current approval), and `git reset --merge` drops it. To approve it, follow [Merging by hand](../../supervisar/README.md#merging-by-hand), which needs the `supervisar-freno.socket` unit from [Setup](../../supervisar/README.md#setup). For a merge that edits or deletes tests, see [Touched tests](../../supervisar/README.md#touched-tests).

Before you uninstall the plugin, run `<scripts>/freno desinstalar` in each repository, which also restores the cleanup settings. Without the script, the hooks refuse any commit on the main branch.

## Phone

1. Pair the Orca mobile app with your PC.
2. In Orca, create a bot named `Supervisor` and leave its Home chat open.
3. Turn on the bot in the panel's three-dot menu.

The PC has to stay on. Each question the bot publishes uses some of your Claude quota.

## Telegram

Telegram can also carry the questions, but so far it has only been tested against a simulated server. Set it up with [Telegram questions](../../supervisar/README.md#telegram-questions).

## Quota reader

A systemd timer reads the quota left in each provider every five minutes. Without it, every quota counts as unknown and the first provider in the order gets the task. Set it up with [Quota reader](../../supervisar/README.md#quota-reader-repartir).

## Background mode

Background mode is a pilot and takes manual setup: Git hooks, systemd units and a certification for each executor. Follow [Background projects](../../supervisar/README.md#background-projects).

The sandbox does not start without `gh` installed, because it replaces it inside. You use `gh` yourself, logged in and outside the sandbox, to publish something an agent prepared, such as a release. The optional notice about a failed CI run on `main` uses it too.
