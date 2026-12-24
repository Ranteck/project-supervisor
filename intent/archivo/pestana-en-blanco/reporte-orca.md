Hibernated Claude tab can stay blank after being woken, although the agent resumes and keeps working (1.4.321, Linux)

## What happens

A hibernated Claude Code tab is woken. The agent resumes its conversation and keeps working, but the tab stays empty when shown, at most with the cursor. It does not happen on every wake, and the cause has not been determined.

## Steps to reproduce

Agent hibernation is enabled, with the default threshold of 30 minutes. The failure is intermittent (see Frequency).

1. Create two workspaces. In each one, open a Claude tab and let its turn finish, plus a plain shell tab.
2. Show the first workspace, 6 seconds later the second, and 6 seconds after that a third workspace.
3. Wait until both Claude tabs hibernate (in this run, after 32 minutes).
4. Wake both tabs with `orca terminal send`, sending Ctrl+U without Enter.
5. Show each tab with `orca terminal switch`. In the run below, the second tab was shown first and the first tab after it.

## Expected

Each woken tab shows the Claude interface with its conversation.

## Actual

The second tab rendered correctly. The first tab, woken in the same way, was blank.

## Frequency

- 1 blank tab in 5 wakes across two test runs.
- The failure was in the first run (the steps above). The second run used three tabs, one per workspace, and did not fail, but it was not an exact repeat: tabs 1, 2 and 3 hibernated in the order 1, 2, 3, were woken in the order 3, 2, 1, between 1 and 8 seconds after hibernating, and were shown in the order 1, 3, 2. In the failing run, the blank tab was the first to hibernate and to be woken and the last to be shown, and it was woken about 13 seconds after hibernating. It is not known whether any of these differences matters.
- It was also seen twice outside these tests: once on a tab woken with `orca terminal send` from a plugin, and once in normal use, on a tab woken by an orchestration message, not by the plugin. In both, `terminal.focus`, requested by a plugin, returned `ok`.

## Log evidence

From the run above, on 2026-12-24. Times here are UTC-3; `daemon.log` stores them in UTC. The `session-*` events come from `daemon.log`; "Shown" is when the tab was displayed.

| Tab | `session-exited` | `session-created` | Shown | `session-attached` |
| --- | --- | --- | --- | --- |
| first | 00:28:09.1 | 00:28:22.0 | 00:28:41 | never: blank |
| second | 00:28:10.5 | 00:28:23.9 | 00:28:30 | 00:28:30.9: renders correctly |

## What does and does not recover it

- Does not recover it: switching to another workspace and back. The preview in `orca terminal list` still showed the complete Claude interface.
- Recovers it: reopening Orca (observed in one occurrence).

## Environment

- Orca 1.4.321 (AppImage)
- Linux x86_64, Wayland
- Claude Code 2.1.357 installed
- Agent hibernation enabled, default threshold (30 minutes)

## Possibly related

#73557 (closed, fixed in 1.4.315): a hibernated Codex tab on Linux that appeared frozen on wake. It looks similar but is not the same failure: there Orca killed the resumed session, while here the session stays alive. No issue matching this one was found.
