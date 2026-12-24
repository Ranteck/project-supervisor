# Borrador del reporte para stablyai/orca

**Desactualizado:** el intento 2 descartó la causa que describe. Se reescribe con el intento 3.
Sin publicar: pide el OK de Denis sobre el texto final. Destino a decidir: comentario en #73557 o issue nuevo.

---

**Title:** Hibernated agent tab stays blank after a background wake when its pane was still mounted (1.4.321, Linux)

**What happens**

A hibernated Claude tab is woken in the background, either by `orca terminal send` or by orchestration mail. The agent resumes and keeps
working, but the tab stays blank when it is shown. Switching workspaces and coming back does not help. Restarting Orca does.

**Evidence from `daemon.log`**

The daemon logs `session-created` for the resumed session, but no `session-attached` until Orca restarts. `terminal.focus` returns ok.
In the wakes that render correctly, `session-attached` follows the focus within about 0.2 s.

- Blank: 2 confirmed on screen, asleep for 5 and 6 minutes. No other workspace was opened between sleep and wake.
- Fine: 4 wakes, asleep for 42 to 81 minutes. Other workspaces had been opened since, or Orca had restarted.

**Possible cause (from reading the bundled renderer, not confirmed)**

The most recently hidden view is kept mounted, so its pane can hibernate while mounted and hold a `hibernatedWakeTarget`. If the main
process then resumes the session, `consumeHibernatedAgentWake` runs on reveal. When the sleeping record is already gone and the pty id is
not in `ptyIdsByTabId`, it clears the target and returns without attaching, and nothing retries. An unmounted pane mounts fresh and
attaches normally.

**Related:** #73557 (fixed in 1.4.315) looks similar, but there the resumed session was killed. Here it stays alive.

**Environment:** Orca 1.4.321, Linux (Wayland), agent hibernation enabled.
