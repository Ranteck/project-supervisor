# project-supervisor

[![chequeos](https://github.com/Ranteck/project-supervisor/actions/workflows/chequeos.yml/badge.svg?branch=main)](https://github.com/Ranteck/project-supervisor/actions/workflows/chequeos.yml)

**Run several coding agents in parallel and get only the decisions that need you, on your PC or your phone.**

project-supervisor adds a supervisor on top of [Claude Code](https://code.claude.com/docs) and [Orca](https://orca.dev). Each feature gets its own orchestrator, which takes it from a written intent to a tested merge and hands the work to Codex, Antigravity or Claude, depending on the quota you have left. When an orchestrator needs you, it asks one question with options, and your answer goes back to the session that asked.

- **You stop checking tabs.** Open questions from every project land in one list.
- **Rule changes wait for you.** Git hooks refuse a merge that touches skills, hooks or `CLAUDE.md` until you approve that exact change.
- **You can see where the time went.** Each feature has a timeline: working, waiting for you, idle, and the cost of each agent.

[Install](#install) · [Example](#a-feature-from-start-to-finish) · [How it works](#how-it-works) · [Why Orca](#why-orca-and-not-herdr) · [Status](#status)

<p>
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/panel-questions-dark.png"><img src="docs/readme/panel-questions-light.png" width="400" align="top" alt="Orca panel listing four things that need the user, grouped by project"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/panel-question-dark.png"><img src="docs/readme/panel-question-light.png" width="400" align="top" alt="One question open in the panel, with two options and the recommended one marked"></picture>
</p>

*The real Orca panel with sample data. The interface is in Spanish: "Te necesitan 4" means four things need you, and "Recomendada" marks the option the agent recommends.*

## What changes for you

```mermaid
flowchart TB
    subgraph After
        direction TB
        B1["10:40 The agent asks and stops"] --> B2["10:41 The question is on your phone"]:::you --> B3["10:46 You tap an answer"]:::you --> B4["Stopped for 6 minutes"]:::ok
    end
    subgraph Before
        direction TB
        A1["10:40 The agent asks and stops"] --> A2["You are working in another tab"]:::you --> A3["13:00 You open its tab and answer"]:::you --> A4["Stopped for 2 h 20 min"]:::no
    end
    classDef ok fill:#dafbe1,stroke:#1a7f37,color:#116329
    classDef no fill:#ffebe9,stroke:#cf222e,color:#82071e
    classDef you fill:#ddf4ff,stroke:#0969da,color:#0a3069
```

*Example with made-up times. With several agents running, each one can be stopped like this without you knowing.*

## A feature, from start to finish

The sample project is `acme-shop`, and the feature exports orders to CSV. The prompts are in Spanish because the skills are; each one has its translation.

1. **Open the supervisor.** In an Orca tab inside your repository, start Claude Code and type:

   ```text
   Sos el supervisor; cargá `supervisar`.
   ```

   *("You are the supervisor; load `supervisar`.")* It creates its mailbox and renames the tab to `sup-acme-shop`. You need one per repository.

2. **Say what you want.** In another tab, describe the feature in your own words. Claude writes `intent/checkout-export/intent.md` as a draft, asks what is missing and waits for your approval.

3. **Start its orchestrator:**

   ```text
   Sos el orquestador del intent intent/checkout-export/intent.md.
   ```

   *("You are the orchestrator of the intent …")* It finds the supervisor, signs on and moves to the branch `feat/checkout-export`.

4. **Answer its question.** While writing the spec it finds something only you can settle. The question appears in the panel, and in the bot if you turned it on. This is what the supervisor's `estado` script prints:

   ```text
   # Estado de acme-shop
   Nivel: foco

   ## Preguntas abiertas
   1. (orq-checkout-export) · How should the CSV export show refunded orders?
      · a) As negative rows, so totals match the bank ★
      · b) Leave them out and note the count
      · contexto: intent/checkout-export/spec.md
   ```

   You pick `a)`. The orchestrator receives `a) As negative rows, so totals match the bank`, wakes up and finishes the spec.

5. **Approve the spec and the plan.** The orchestrator then launches a worker for each step, reads the result and runs the checks before accepting it.

6. **Get the result.** A worker that did not build the feature runs the full test suites on the merged commit. If they pass, the orchestrator closes the feature, moves its documents to `intent/archivo/` and you get one notification.

## How it works

### Who does what?

```mermaid
flowchart TB
    U(["You"]):::you
    S["Supervisor<br/>one per repository"]
    A["Orchestrator<br/>checkout export"]
    B["Orchestrator<br/>search filters"]
    A1["Codex"]
    A2["Claude Sonnet"]
    B1["Antigravity"]
    B2["Codex"]
    U -->|answers| S
    S -->|questions, results| U
    S <--> A
    S <--> B
    A --> A1 & A2
    B --> B1 & B2
    classDef you fill:#ddf4ff,stroke:#0969da,color:#0a3069
```

The supervisor and the orchestrators are Claude Code sessions. Workers build, review and test. An orchestrator sends the supervisor only four kinds of message: it started, it has a question, you decided something in its tab, or it finished. There are no progress reports to read.

### What happens to a question while you are out?

```mermaid
flowchart TB
    O["The orchestrator asks, with options, and stops"] --> M["The question waits in the supervisor's mailbox"]
    M --> P["The Orca plugin shows it in the panel and gives it to the bot"]
    P --> Y["Your phone lists it under Needs you: tap an option"]:::you
    Y --> C["A script sends back your exact choice"]
    C --> W["The orchestrator wakes up and goes on"]:::ok
    classDef ok fill:#dafbe1,stroke:#1a7f37,color:#116329
    classDef you fill:#ddf4ff,stroke:#0969da,color:#0a3069
```

The bot exists because questions did not reach the phone when the project's author was away from the PC. It only publishes and closes items. The script that returns your choice exists [so that no model approves anything in your name](intent/archivo/bot-supervisor/intent.md). You can turn on the panel, the bot and Telegram separately.

### When do you have to say yes?

```mermaid
flowchart TB
    subgraph G["Background"]
        direction TB
        G1["Intent: you,<br/>questions in one batch"]:::you --> G2["Spec: orchestrator,<br/>after a fresh review"] --> G3["Plan: orchestrator,<br/>after a fresh review"] --> G4["Each step: orchestrator"] --> G5["Final test: fresh worker"]
    end
    subgraph F["Focus (default)"]
        direction TB
        F1["Intent: you"]:::you --> F2["Spec: you"]:::you --> F3["Plan: you"]:::you --> F4["Each step: orchestrator"] --> F5["Final test: fresh worker"]
    end
    classDef you fill:#ddf4ff,stroke:#0969da,color:#0a3069
```

You set the level of each repository. In the background, the orchestrator still stops for real money, publishing, deleting, secrets, a change to the intent, or a change to the agents' rules and permissions. The chain follows Anthropic's [AI-Native SDLC Playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook) with one deliberate exception: the playbook has a person approve the step from spec to build, and background mode moves that decision to the intent.

### Who gets each task?

```mermaid
flowchart TB
    T["Medium task<br/>needs 20 % of a five-hour quota"] --> C{"Claude Sonnet<br/>12 % left"}
    C -->|too low| X{"Codex<br/>64 % left"}
    X -->|enough| W["Codex gets the task"]:::ok
    X -.->|if it were too low| G{"Antigravity"}
    classDef ok fill:#dafbe1,stroke:#1a7f37,color:#116329
```

*Example values. The real ones are read every five minutes.*

There are several providers because each one has its own quota. With a fixed table, the orchestrator [found out that a quota was gone when the worker was cut off](intent/archivo/reparto-por-cuota/intent.md). Harder tasks need more quota left and get more reasoning effort. The most expensive models never run unless you or a written rule asks for them.

Plan and code reviews usually go to one Codex and one Antigravity model. That mix is a judgment call: the [project's own research](docs/investigacion/articulos-agentes-y-supervision-2026-12-30.md) rates the evidence for it as mixed.

### What gets stopped?

```mermaid
flowchart LR
    A["Merging product code"] -->|Git hooks| P["Goes through"]:::ok
    B["Merging a change to skills, hooks or CLAUDE.md"] -->|Git hooks| Q["Refused until you approve that exact change"]:::no
    C["Merging a change that edits or deletes tests"] -->|Git hooks| R["Refused until the plan lists it or another agent clears it"]:::no
    D["Deleting an unmerged remote branch"] -->|Git hooks| S["Refused"]:::no
    classDef ok fill:#dafbe1,stroke:#1a7f37,color:#116329
    classDef no fill:#ffebe9,stroke:#cf222e,color:#82071e
```

You install these hooks in each repository with `freno instalar`. They run in your clone, so a merge made on the GitHub website does not go through them, and in focus mode they catch mistakes but do not contain an agent. Background mode adds that: agents run inside a [bubblewrap](https://github.com/containers/bubblewrap) sandbox that hides the secret files you list, and only executors that pass a set of escape attempts can run there.

## Why Orca, and not Herdr

Long sessions get replaced on purpose: when an orchestrator reaches 30 % of its context, a hook orders a handoff to a fresh session. Your answer has to arrive even if the session that asked is gone, and that depends on what the address is.

```mermaid
flowchart TB
    subgraph R["The address is an Orca run"]
        direction TB
        R1["A session asks you"] --> R2["Handoff: a new session takes the run"] --> R3["You answer"]:::you --> R4["The new session reads it in the run's mailbox"]:::ok
    end
    subgraph T["The address is a terminal"]
        direction TB
        T1["A session asks you"] --> T2["Handoff: its terminal closes"] --> T3["You answer"]:::you --> T4["Nobody is there to read it"]:::no
    end
    classDef ok fill:#dafbe1,stroke:#1a7f37,color:#116329
    classDef no fill:#ffebe9,stroke:#cf222e,color:#82071e
    classDef you fill:#ddf4ff,stroke:#0969da,color:#0a3069
```

| The system needs | Orca 1.4.328 | Herdr app 0.1.21, core 0.1.23 |
| --- | --- | --- |
| An address that outlives the session | Yes, the run | A terminal's id or name, while that terminal lives |
| A mailbox that can be read again | Yes, one per run | None found in its docs; `hc send` types into the terminal |
| Waking an agent without polling | Yes | Yes; a parent also gets notes when a child finishes or gets stuck |
| Answering from the phone | Bot items with option buttons | You open the agent's real terminal and type |
| A panel of its own | Yes, through plugins | Yes, through mods |
| Knowing each agent's state | Enough for this system | **Better:** working, blocked, done or idle, in one list |
| Phone connection | Relay with an Orca account, or your local network | **Simpler:** direct over SSH, no account |

*From the official docs of both, read on 30 December 2026. project-supervisor has not been tested on Herdr.*

If you mainly want to see which agent needs you and answer in its terminal, Herdr does that on its own. If one Claude Code session with helpers is enough, look at [agent teams](https://code.claude.com/docs/en/agent-teams), which are built in and experimental. [Gas Town](https://github.com/gastownhall/gastown) also has a coordinator, mailboxes and handoffs, and says it scales to 20 to 30 agents; its authors now recommend running it as part of [Gas City](https://github.com/gastownhall/gascity).

## See where the time and the tokens went

<p>
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/panel-timeline-dark.png"><img src="docs/readme/panel-timeline-light.png" width="400" align="top" alt="Timeline of four features, each with a bar split into working, waiting for an answer, idle and unknown"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/panel-job-dark.png"><img src="docs/readme/panel-job-light.png" width="400" align="top" alt="Detail of one feature: time split, tokens, cost, phases and the agents that worked on it"></picture>
</p>

*The real timeline with sample data. "Trabajando" is working, "espera respuesta" is waiting for an answer, "quieto" is idle, and "sin causa" is time with no recorded cause.*

The timeline exists because [an orchestrator once sat idle for five hours](intent/archivo/observabilidad/intent.md) and nothing said so. The same data is available from the command line, run from [`supervisar/skills/supervisar/scripts/`](supervisar/skills/supervisar/scripts/):

| Command | What you get |
| --- | --- |
| `traza <feature>` | Phases, sessions, questions, time split, tokens and cost of one feature |
| `traza <feature> --exportar` | The same as an OpenTelemetry trace, sent to a [local Langfuse](supervisar/langfuse/README.md) or another collector |
| `metricas --desde <date>` | Waiting times, cost per closed feature, review findings and regressions over a period |

Antigravity sends no telemetry, so totals that include it are marked "parcial".

## Tests and evals

- **Tests:** every push and pull request runs the suites on GitHub from a clean copy. The run on `main` of 30 December 2026 had 2,176 tests and no failures. Exclusions are [listed with their reason](tests/ci-exclusiones.txt).
- **Evals of the instructions:** [156 scenarios](supervisar/tests/escenarios.md) put a fresh agent in a situation and check what it decides. For example, one rule about writing task briefs took scenario E142 from 0 of 6 correct runs to 6 of 6. The samples are small: they show whether a rule works, not how two rates compare.

## Status

### Works on `main`

- Supervisor, orchestrators, handoffs and the final test
- Questions in the panel and in the Orca bot
- Blocking a turn that ends with an unsent question
- Quota-based choice of provider, model and effort
- Git-hook brakes and the check on edited tests
- Timeline, traces, metrics and Langfuse export
- CI on every push
- Background mode, as a pilot

### Still missing

- An English version of the panel, the skills and most folder docs
- A Telegram test with a real account; so far it ran only against a simulated server
- Notices for questions asked in sessions outside the flow
- Usage data from Antigravity, which sends no telemetry
- The Orca plugin's own tests in CI; they need the Orca app
- In background mode: the review of the pilot, support for Antigravity, and a way to update Claude Code without certifying it again
- An experiment that has not sent its first question yet: 20 product questions without a recommended option, to see whether the recommendation steers the answers

## Install

You need:

- [Claude Code](https://code.claude.com/docs), Git and Python 3 (CI uses 3.14).
- [Orca](https://orca.dev) 1.4.306 or later, with plugins turned on in **Settings → Plugins**.
- Codex and Antigravity are optional workers.
- Linux with systemd, bubblewrap and the GitHub CLI for background mode. The project is developed on Linux; macOS and Windows are untested.

**1. The Claude Code plugin.** Inside Claude Code, in each profile you use:

```text
/plugin marketplace add Ranteck/project-supervisor
/plugin install project-supervisor@project-supervisor
```

Then open a new session.

**2. The rules.** They are `@`-imported from `CLAUDE.md`, so they live in [Ranteck/house-rules](https://github.com/Ranteck/house-rules) and not in the plugin:

```sh
curl -fsSL https://raw.githubusercontent.com/Ranteck/house-rules/main/install.sh | sh
```

**3. The Orca panel:**

```sh
orca plugin catalog add Ranteck/supervisor-orchestrator --json
orca plugin install ranteck.supervisar-orca --json
```

Orca answers each command with what it will allow and a fingerprint. Review it and run the command it gives you to approve. The plugin's stall watchdog only writes to its log until you turn off `dryRun` in its settings.

**4. Your phone (optional).** Pair the [Orca mobile app](https://orca.dev/docs/mobile) (beta), create an Orca bot named `Supervisor`, leave its Home chat open and turn on the bot in the panel's three-dot menu. The PC has to stay on, and each question uses some of your Claude quota.

**5. Background mode (optional).** It takes manual setup: Git hooks, systemd units and a certification per executor. Follow [Background projects](supervisar/README.md#background-projects). The [quota reader](supervisar/README.md#quota-reader-repartir) is another systemd timer.

To edit the skills live, clone the repository and add the marketplace from that folder with `/plugin marketplace add <folder>`.

## Components

### Skills

| Skill | What it does | Folder and mirror |
| --- | --- | --- |
| [`supervisar`](supervisar/skills/supervisar/SKILL.md) | Runs the supervisor and the orchestrators' protocol | [`supervisar/`](supervisar/) · [Ranteck/supervisor-orchestrator](https://github.com/Ranteck/supervisor-orchestrator) |
| [`repartir`](supervisar/skills/repartir/SKILL.md) | Picks provider, model and effort from the quota left, and launches the worker | [`supervisar/`](supervisar/) · same mirror |
| [`orquestar`](orquestar/skills/orquestar/SKILL.md) | Keeps planning and review in the main session and sends reading, edits and checks to cheaper subagents | [`orquestar/`](orquestar/) · [Ranteck/claude-orquestador](https://github.com/Ranteck/claude-orquestador) |
| [`ai-native-sdlc`](ai-native-sdlc/skills/ai-native-sdlc/SKILL.md) | Templates and rules for `intent.md` → `spec.md` → `plan.md` | [`ai-native-sdlc/`](ai-native-sdlc/) · [Ranteck/ai-native-sdlc](https://github.com/Ranteck/ai-native-sdlc) |
| [`handoff-clear`](handoff-clear/skills/handoff-clear/SKILL.md) | Writes a short prompt to continue in a fresh session, and opens it in Orca | [`handoff-clear/`](handoff-clear/) · [Ranteck/handoff-clear](https://github.com/Ranteck/handoff-clear) |
| [`turno-noche`](jam-noctura/skills/turno-noche/SKILL.md) | Works unattended on approved tasks, with no push or merge | [`jam-noctura/`](jam-noctura/) · [Ranteck/jam-noctura](https://github.com/Ranteck/jam-noctura) |
| [`apagado-seguro`](jam-noctura/skills/apagado-seguro/SKILL.md) | Shuts the PC down once no agent is working | [`jam-noctura/`](jam-noctura/) · same mirror |
| [`despertador-limite`](jam-noctura/skills/despertador-limite/SKILL.md) | Wakes a session when its usage limit resets | [`jam-noctura/`](jam-noctura/) · same mirror |

### Subagents

They come from [`orquestar/`](orquestar/) and are named `project-supervisor:<agent>`.

| Agent | Model | Role |
| --- | --- | --- |
| [`explorador`](orquestar/agents/explorador.md) | Haiku, read-only | Finds code and summarizes files or web pages |
| [`verificador`](orquestar/agents/verificador.md) | Haiku | Runs tests, lint or builds and reports the result |
| [`mecanico`](orquestar/agents/mecanico.md) | Haiku | Applies fully specified mechanical edits |
| [`ejecutor`](orquestar/agents/ejecutor.md) | Sonnet, medium effort | Implements a bounded change with its tests |
| [`navegador`](orquestar/agents/navegador.md) | Sonnet, medium effort | Drives Chrome, and stops before submitting anything |

### Hooks

The Claude Code plugin installs hooks that load the project's intent when a session starts, copy the code indexes to a new worktree if you use them, order the handoff at 30 % of the context, and hold a turn that ends with a question you were not sent.

### Orca plugin

[`supervisar-orca/`](supervisar-orca/README.md) is installed in Orca, not in Claude Code. It adds the questions panel, the timeline, a status bar counter, the bot relay and the stall watchdog. Its settings are `thresholdMinutes` (15), `dryRun` (on) and `botName` (`Supervisor`). Mirror: [Ranteck/supervisar-orca](https://github.com/Ranteck/supervisar-orca).

## Contributing

Changes and pull requests go here. Each folder is published to its mirror from `main`, and a direct commit to a mirror breaks the sync.

```sh
python3 tests/ci.py                    # everything CI runs
python3 tests/ci.py supervisar/tests   # one folder or file
```

A failed run is reported and does not block the merge.

## License

MIT
