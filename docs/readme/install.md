# Full installation

The [quick start](../../README.md#quick-start) installs the Claude Code plugin, the rules and the Orca panel. This page covers what each part needs and the optional ones.

## Requirements

| Part | Needs |
| --- | --- |
| Supervisor, orchestrators and panel | Claude Code, Git, Python 3 (CI uses 3.14) and [Orca](https://orca.dev) 1.4.306 or later |
| Workers | Claude; Codex and Antigravity are optional |
| Answers from the phone | The [Orca mobile app](https://orca.dev/docs/mobile) (beta) |
| Quota reader and background mode | Linux with systemd |
| Background mode | Also bubblewrap and the GitHub CLI |

The project is developed on Linux. macOS and Windows are untested.

## Claude Code plugin

Run both commands in each Claude Code profile you use, then open a new session:

```text
/plugin marketplace add Ranteck/project-supervisor
/plugin install project-supervisor@project-supervisor
```

To edit the skills live, clone the repository and add the marketplace from that folder with `/plugin marketplace add <folder>`.

## Rules

The rules live in [Ranteck/house-rules](https://github.com/Ranteck/house-rules) and not in the plugin, because `CLAUDE.md` imports them with `@`. The installer uses `~/.claude`; set `CLAUDE_CONFIG_DIR` for another profile.

```sh
curl -fsSL https://raw.githubusercontent.com/Ranteck/house-rules/main/install.sh | sh
```

## Orca panel

```sh
orca plugin catalog add Ranteck/supervisor-orchestrator --json
orca plugin install ranteck.supervisar-orca --json
```

Orca answers each command with what it will allow and a fingerprint. Review it and run the command it gives you to approve.

The plugin also has a watchdog for stalled agents. It only writes to its log until you turn off `dryRun` in the plugin settings.

## Phone

1. Pair the Orca mobile app with your PC.
2. In Orca, create a bot named `Supervisor` and leave its Home chat open.
3. Turn on the bot in the panel's three-dot menu.

The PC has to stay on. Each question the bot publishes uses some of your Claude quota.

## Quota reader

A systemd timer reads the quota left in each provider every five minutes. Set it up with [Quota reader](../../supervisar/README.md#quota-reader-repartir).

## Background mode

Background mode is a pilot and takes manual setup: Git hooks, systemd units and a certification for each executor. Follow [Background projects](../../supervisar/README.md#background-projects).
