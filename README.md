<h1 align="center">project-supervisor</h1>

<p align="center"><strong>Run several coding agents in parallel and get only the decisions that need you, on your PC or your phone.</strong></p>

<p align="center"><a href="https://github.com/Ranteck/project-supervisor/actions/workflows/chequeos.yml"><img src="https://github.com/Ranteck/project-supervisor/actions/workflows/chequeos.yml/badge.svg?branch=main" alt="CI status on main"></a></p>

<p align="center"><a href="#quick-start">Quick start</a> · <a href="#a-feature-from-start-to-finish">Example</a> · <a href="#how-it-works">How it works</a> · <a href="#why-orca-and-not-herdr">Why&nbsp;Orca</a> · <a href="#status">Status</a></p>

<p align="center">
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/answer-dark.gif"><img src="docs/readme/answer-light.gif" width="400" align="top" alt="Orca panel: four things need you; opening a question, tapping an option, and three are left"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/panel-job-dark.png"><img src="docs/readme/panel-job-light.png" width="400" align="top" alt="Detail of one feature: time split, tokens, cost, phases and the first four of its six agents"></picture>
</p>

<p align="center"><em>The real Orca panel with sample data: answering an agent, and the time, tokens and cost of one feature.<br>The interface is in Spanish: "Te necesitan" is "they need you".</em></p>

project-supervisor is two plugins, one for [Claude Code](https://code.claude.com/docs) and one for [Orca](https://orca.dev). Each feature gets an orchestrator that takes it from a written intent to a tested merge and hands the work to Codex, Antigravity or Claude, depending on the quota you have left.

- **You stop checking tabs.** Open questions from every project land in one list, with options, and your answer goes back to the session that asked.
- **Rule changes wait for you.** In each repository where you [install the Git hooks](docs/readme/install.md#git-hooks), a merge that touches skills, hooks or `CLAUDE.md` is refused until you approve that exact change.
- **You can see where the time went.** Each feature has a timeline: working, waiting for you, idle, and the cost of each agent.

## Quick start

You need Claude Code, Git, Python 3 and [Orca](https://orca.dev) 1.4.306 or later, with plugins turned on in **Settings → Plugins**. The project is made on Linux; macOS and Windows are untested.

1. Inside Claude Code, install the plugin:

   ```text
   /plugin marketplace add Ranteck/project-supervisor
   /plugin install project-supervisor@project-supervisor
   ```

2. In a terminal, add the [rules](https://github.com/Ranteck/house-rules) the skills refer to, which are written in `~/.claude`, and the Orca panel. Orca shows what the panel can do and asks you to approve it:

   ```sh
   curl -fsSL https://raw.githubusercontent.com/Ranteck/house-rules/main/install.sh | sh
   orca plugin catalog add Ranteck/supervisor-orchestrator --json
   orca plugin install ranteck.supervisar-orca --json
   ```

3. Open a new Claude Code session in an Orca tab inside your repository and type:

   ```text
   Sos el supervisor; cargá `supervisar`.
   ```

   *("You are the supervisor; load `supervisar`.")* You need one supervisor per repository.

   It has started when its tab is renamed to `sup-<repo>`. If that does not happen, see [Common problems](supervisar/README.md#common-problems). To see the panel, called "Preguntas pendientes" (pending questions), run `orca plugin open ranteck.supervisar-orca`.

Git hooks, phone, background mode and requirements for each: [full installation](docs/readme/install.md).

## What changes for you

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/before-after-dark.svg"><img src="docs/readme/before-after-light.svg" alt="Before: at 10:40 the agent asks and stops while you are working in another tab; at 13:00 you open its tab and answer, so it was stopped for 2 h 20 min. After: at 10:41 the question is on your phone and at 10:46 you tap an answer, so it was stopped for 6 minutes."></picture></p>

*Example with made-up times. With several agents running, each one can be stopped like this without you knowing.*

## A feature, from start to finish

The sample project is `acme-shop`, and the feature exports orders to CSV. The prompts are in Spanish because the skills are.

1. **Say what you want.** With the supervisor open, describe the feature in your own words in another Orca tab. Claude writes `intent/checkout-export/intent.md` as a draft, asks what is missing and waits for your approval.

2. **Start its orchestrator:**

   ```text
   Sos el orquestador del intent intent/checkout-export/intent.md.
   ```

   *("You are the orchestrator of the intent …")* It finds the supervisor, signs on and moves to the branch `feat/checkout-export`.

3. **Answer its question.** While writing the spec it finds something only you can settle. The question appears in the panel, and in the bot if you turned it on. This is what the supervisor's `estado` script prints:

   ```text
   # Estado de acme-shop
   Nivel: foco

   ## Preguntas abiertas
   1. (orq-checkout-export) · How should the CSV export show refunded orders?
      · a) As negative rows, so totals match the bank
      · b) Leave them out and note the count
      · contexto: intent/checkout-export/spec.md
   ```

   You pick `a)`. The orchestrator receives `a) As negative rows, so totals match the bank`, wakes up and finishes the spec.

4. **Approve the spec and the plan.** The orchestrator then launches a worker for each step, reads the result and runs the checks before accepting it.

5. **Get the result.** A worker that did not build the feature runs the full test suites on the merged commit. If they pass, the orchestrator closes the feature, moves its documents to `intent/archivo/` and you get one notification.

## How it works

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/roles-dark.svg"><img src="docs/readme/roles-light.svg" alt="You answer the supervisor, one per repository, and it sends you questions and results. It talks to two orchestrators: checkout export, with a Codex and a Claude Sonnet worker, and search filters, with an Antigravity and a Codex worker."></picture></p>

The supervisor and the orchestrators are Claude Code sessions. Workers build, review and test. An orchestrator only writes to the supervisor when it starts, has a question, records a decision you made in its tab, or finishes.

<details>
<summary><strong>When do you have to say yes?</strong> At the intent, the spec and the plan; in background mode, only at the intent.</summary>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/approvals-dark.svg"><img src="docs/readme/approvals-light.svg" alt="Focus, the default: you approve the intent, the spec and the plan. Background: you approve the intent, and the orchestrator approves the spec and the plan, each after a fresh review. In both, the orchestrator accepts each step and a fresh worker runs the final test."></picture></p>

You set the level of each repository. In the background, you get the questions about the intent in one batch, and the orchestrator still stops for real money, publishing, deleting, secrets, a change to the intent, or a change to the agents' rules and permissions. The chain follows Anthropic's [AI-Native SDLC Playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook) with one deliberate exception: the playbook has a person approve the step from spec to build, and background mode moves that decision to the intent.

</details>

<details>
<summary><strong>What happens to a question while you are out?</strong> With the bot turned on, it reaches your phone and a tap sends the answer.</summary>

1. The orchestrator asks, with options, and stops. The question waits in the supervisor's mailbox.
2. The Orca plugin shows it in the panel and gives it to the bot.
3. Your phone lists it under "Needs you", where you tap an option.
4. A script sends back your exact choice, and the orchestrator wakes up and goes on.

The bot exists because questions did not reach the phone when the project's author was away from the PC. It only publishes and closes items. The script that returns your choice exists [so that no model approves anything in your name](intent/archivo/bot-supervisor/intent.md). You can turn on the panel, the bot and Telegram separately. [Answering from the phone](docs/readme/install.md#phone) needs the Orca app, in beta, and your PC turned on.

</details>

<details>
<summary><strong>Who gets each task?</strong> Claude Sonnet if it can do it and has enough quota; if not, the provider with the most weekly quota to spare.</summary>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/quota-dark.svg"><img src="docs/readme/quota-light.svg" alt="A medium task that Claude Sonnet can do. Sonnet has 12% of its five-hour quota left and needs 24%, so it is too low. Codex has 60% of its weekly quota left and renews in 5 days. Antigravity has 50% left and renews in 1 day, so it has more to spare and gets the task."></picture></p>

*Example values, with enough five-hour quota in Codex and Antigravity. The real ones are read every five minutes once you turn on the [quota reader](docs/readme/install.md#quota-reader).*

There are several providers because each one has its own quota. With a fixed table, the orchestrator [found out that a quota was gone when the worker was cut off](intent/archivo/reparto-por-cuota/intent.md). Quota to spare is what is left of the week's quota compared with the time until it renews. Claude and Codex keep enough aside for an architecture review, and Codex also for a review of each finished feature, which is off by default. Harder tasks need more quota left and get more reasoning effort. The most expensive models never run as workers unless you or a written rule asks for them.

Plan and code reviews usually go to one Codex and one Antigravity model, and Claude Sonnet can replace one that is short of quota. That mix is a judgment call: the [project's own research](docs/investigacion/articulos-agentes-y-supervision-2026-12-30.md) rates the evidence for it as mixed. The agent that tries to break a change comes from a different model family than its author, if one has enough quota.

</details>

<details>
<summary><strong>What gets stopped?</strong> Merges that change the agents' rules or existing tests, and deleting unmerged branches.</summary>

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/brakes-dark.svg"><img src="docs/readme/brakes-light.svg" alt="Merging product code goes through. Merging a change to skills, hooks or CLAUDE.md is refused until you approve that exact change. Merging a change that edits or deletes tests is refused until the plan lists it or another agent clears it. Deleting an unmerged remote branch is refused."></picture></p>

You install these hooks in each repository with [`freno instalar`](docs/readme/install.md#git-hooks), from the plugin's `supervisar/skills/supervisar/scripts/` folder. They also cover the other [protected paths](supervisar/README.md#merging-by-hand). They run in your clone, so a merge made on the GitHub website does not go through them, and in focus mode they catch mistakes but do not contain an agent. Background mode adds containment: agents run inside a [bubblewrap](https://github.com/containers/bubblewrap) sandbox that hides the secret files you list, and only executors that pass a set of escape attempts can run there.

</details>

## Why Orca, and not Herdr

Long sessions get replaced on purpose: when the supervisor or an orchestrator reaches 30% of its context, a hook orders a handoff to a fresh session. Your answer has to arrive even if the session that asked is gone, and that depends on what the address is.

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/address-dark.svg"><img src="docs/readme/address-light.svg" alt="If the address is a terminal: a session asks you, a handoff closes its terminal, you answer, and nobody is there to read it. If the address is an Orca run: a session asks you, a handoff gives the run to a new session, you answer, and the new session reads it in the run's mailbox."></picture></p>

An Orca run is an address with its own mailbox, so the answer waits there for whoever takes over. In [Herdr](https://herdr.dev) the address is a live terminal, and its docs describe no stored mailbox. Herdr is better at showing the state of each agent, and its phone app connects over SSH without an account.

<details>
<summary>Full comparison, from the official docs of both on 30 December 2026</summary>

| The system needs | Orca 1.4.328 | Herdr app 0.1.21, core 0.1.23 |
| --- | --- | --- |
| An address that outlives the session | Yes, the run | A terminal's id or name, while that terminal lives |
| A mailbox that can be read again | Yes, one per run | None found in its docs; `hc send` types into the terminal |
| Waking an agent without polling | Yes | Yes; a parent also gets notes when a child finishes or gets stuck |
| Answering from the phone | Bot items with option buttons | You open the agent's real terminal and type |
| A panel of its own | Yes, through plugins | Yes, through mods |
| Knowing each agent's state | Enough for this system | **Better:** working, blocked, done or idle, in one list |
| Phone connection | Relay with an Orca account, or your local network | **Simpler:** direct over SSH, no account |


project-supervisor has not been tested on Herdr.

</details>

If you mainly want to see which agent needs you and answer in its terminal, Herdr does that on its own. If one Claude Code session with helpers is enough, look at [agent teams](https://code.claude.com/docs/en/agent-teams), which are built in, experimental and disabled by default. [Gas Town](https://github.com/gastownhall/gastown) also has a coordinator, mailboxes and handoffs, and says it scales to 20 to 30 agents; its authors now recommend running it as part of [Gas City](https://github.com/gastownhall/gascity).

## Traces, metrics and evals

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/panel-timeline-dark.png"><img src="docs/readme/panel-timeline-light.png" width="400" align="right" alt="Timeline of four features, each with a bar split into working, waiting for an answer, idle and unknown"></picture>

The timeline exists because [an orchestrator once sat idle for five hours](intent/archivo/observabilidad/intent.md) and nothing said so. *(Sample data. "Trabajando" is working, "espera respuesta" is waiting for an answer, "quieto" is idle, "sin causa" is time with no recorded cause.)*

The plugin's [`supervisar/skills/supervisar/scripts/`](supervisar/skills/supervisar/scripts/) folder has two commands for this:

- `traza <feature>` prints the phases, sessions, questions, time split, tokens and cost of one feature.
- `traza <feature> --exportar` sends it as an OpenTelemetry trace to a [local Langfuse](supervisar/langfuse/README.md) or another collector.
- `metricas --desde <date>` reports waiting times, cost per closed feature, review findings and regressions.

Antigravity sends no telemetry, so totals that miss its usage are marked "parcial" (partial). `metricas` reads part of that usage from Antigravity's local databases, as a floor; `traza` and Langfuse do not.

- **Tests:** every push and pull request runs the suites on GitHub from a clean copy. [The run on `main` of 30 December 2026](https://github.com/Ranteck/project-supervisor/actions/runs/52839408569) had 2,176 tests and no failures. It skipped 4, which need `fnm`, `uv`, Graphify and CodeGraph, and left out 13 that are [listed with their reason](tests/ci-exclusiones.txt).
- **Evals of the instructions:** [156 scenarios](supervisar/tests/escenarios.md) put a fresh agent in a situation and check what it decides. For example, one rule about writing task briefs took scenario E142 from 0 of 6 correct runs to 6 of 6 ([results](supervisar/tests/verde.md); each side is three runs on Sonnet and three on Opus). The samples are small: they show whether a rule works, not how two rates compare.

## Status

### Works on `main`

- Supervisor, orchestrators, handoffs and the final test
- Questions in the panel and in the Orca bot
- Holding a turn once when it ends with an unsent question
- Quota-based choice of provider, model and effort
- Git-hook brakes and the check on edited tests
- Timeline, traces, metrics and Langfuse export
- CI on every push
- Background mode, as a pilot

### Still missing

- An English version of the panel, the skills and most folder docs
- A Telegram test with a real account; so far it ran only against a simulated server
- Notices for questions asked in sessions outside the flow
- Full usage data from Antigravity: `metricas` has only a floor, and `traza` and Langfuse have none
- The Orca plugin's own tests in CI; they need the Orca app
- In background mode: the review of the pilot, support for Antigravity, and a way to update Claude Code without certifying it again
- The result of an experiment that is under way: [product questions](supervisar/README.md#product-questions) go out without a recommended option, to see whether the recommendation steers the answers

## Reference

<details>
<summary>Skills, with their folders and mirrors</summary>

- [`supervisar/`](supervisar/) ([mirror](https://github.com/Ranteck/supervisor-orchestrator))
  - [`supervisar`](supervisar/skills/supervisar/SKILL.md): runs the supervisor and the orchestrators' protocol.
  - [`repartir`](supervisar/skills/repartir/SKILL.md): picks provider, model and effort from the quota left, and launches the worker.
- [`orquestar/`](orquestar/) ([mirror](https://github.com/Ranteck/claude-orquestador))
  - [`orquestar`](orquestar/skills/orquestar/SKILL.md): keeps planning and review in the main session and sends reading, edits and checks to cheaper subagents.
- [`ai-native-sdlc/`](ai-native-sdlc/) ([mirror](https://github.com/Ranteck/ai-native-sdlc))
  - [`ai-native-sdlc`](ai-native-sdlc/skills/ai-native-sdlc/SKILL.md): templates and rules for `intent.md` → `spec.md` → `plan.md`.
- [`handoff-clear/`](handoff-clear/) ([mirror](https://github.com/Ranteck/handoff-clear))
  - [`handoff-clear`](handoff-clear/skills/handoff-clear/SKILL.md): writes a short prompt to continue in a fresh session, and opens it in Orca.
- [`jam-noctura/`](jam-noctura/) ([mirror](https://github.com/Ranteck/jam-noctura))
  - [`turno-noche`](jam-noctura/skills/turno-noche/SKILL.md): works unattended on approved tasks, with no push or merge.
  - [`apagado-seguro`](jam-noctura/skills/apagado-seguro/SKILL.md): shuts the PC down once no agent is working.
  - [`despertador-limite`](jam-noctura/skills/despertador-limite/SKILL.md): wakes a session when its usage limit resets.

</details>

<details>
<summary>Subagents</summary>

They come from [`orquestar/`](orquestar/) and are named `project-supervisor:<agent>`.

- [`explorador`](orquestar/agents/explorador.md) (Haiku, read-only): finds code and summarizes files or web pages.
- [`verificador`](orquestar/agents/verificador.md) (Haiku): runs tests, lint or builds and reports the result.
- [`mecanico`](orquestar/agents/mecanico.md) (Haiku): applies fully specified mechanical edits.
- [`ejecutor`](orquestar/agents/ejecutor.md) (Sonnet, medium effort): implements a bounded change with its tests.
- [`navegador`](orquestar/agents/navegador.md) (Sonnet, medium effort): drives Chrome, and stops before submitting anything.

</details>

<details>
<summary>Hooks and Orca plugin settings</summary>

The Claude Code plugin installs hooks that load the project's intent when a session starts, copy the code indexes to a new worktree if you use them, order the handoff at 30% of the context, and hold a turn once when it ends with a question you were not sent.

[`supervisar-orca/`](supervisar-orca/README.md) is installed in Orca, not in Claude Code. It adds the questions panel, the timeline, a status bar counter, the bot relay and the stall watchdog. Its settings are `thresholdMinutes` (15), `dryRun` (on) and `botName` (`Supervisor`). Mirror: [Ranteck/supervisar-orca](https://github.com/Ranteck/supervisar-orca).

</details>

## Contributing

Changes and pull requests go here. Each folder is published to its mirror from `main`, and a direct commit to a mirror breaks the sync.

The tests use what [the workflow](.github/workflows/chequeos.yml) installs: `PyYAML` 6.0.3, `bubblewrap`, `ripgrep`, `systemd` and `zsh`.

```sh
python3 tests/ci.py                    # everything CI runs
python3 tests/ci.py supervisar/tests   # one folder or file
```

A failed run is reported and does not block the merge.

To change a diagram, edit its `.mmd` file in [`docs/readme/`](docs/readme/) and run `docs/readme/draw.sh`.

## License

MIT
