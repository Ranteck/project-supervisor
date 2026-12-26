# Review guide

Each question comes from a cause that has already broken this repo in at least two tasks. They are where to
look first, not the limit: report any other defect too. The files named are examples, not the scope.

## Serious here

- An approval that covers something other than what the user saw.
- A way around `freno` or `aislado`.
- A write that loses or replaces someone else's work.
- A guard that blocks legitimate use and leaves no way out.
- A check or certification that passes without having checked.

## What to ask

**Guards and signatures** (`freno`, `aislado`, `firma`, `cierre`, `control.py`)
- What other option, spelling, config or path gets the same effect? A list of known cases lets the rest through.
- Which exact operation, destination and version does this approval cover?
- Can another option, or an answer with a condition, count as a yes?
- Can every legitimate path produce the evidence this demands (a replaced question, an intent accepted before the
  level changed, a blocking review point with no quote)? If not, how does the user get out?

**Scripts that read state** (`estado`, `guardia`, `cierre`, `metricas`, `agy_uso.py`, `aislado`)
- Is absence valid here? If required input is missing, or a read fails or is cut short, can the caller tell that
  from a real zero, empty result or success?
- If a question gains a state (replaced, answered with free text), does every reader handle it: `estado`, `firma`,
  `freno`, `responder`, `telegram`, `sin-mandar`, `control.py`, `cierre`, the metrics (`medidas.py`, `traza`) and the
  Orca plugin?

**Scripts that write** (`traspaso`, `freno`, `firma`, `cierre`, `responder`, `control.py`, scripts that edit
settings files)
- What was there before, and who wrote it? Does the write keep what another session added in between?
- What is left if it dies between two steps, and does running it again recover?

**Tabs, sessions and notices** (`supervisar-orca/src/`, `traspaso`, `estado`)
- Does it match by id, or by something that repeats (title, free text, a reusable name)?
- What proves the session is running, and not asleep or gone? Being listed, `connected` or in the same folder is not
  enough alone.
- Can a second notice overwrite the first before anyone sees or cancels it?

**Skills and READMEs**
- What other skill, README or script says something about this, and do they still agree?
- Can the reader run what the text orders, at both levels (`foco` and `segundo-plano`) and with every tool it names?

**Tests and certifications** (`supervisar/tests/`, `probar-frenos`, `cierre`)
- Does it fail when the guard is removed? Did every case run, and is the verdict read from the result and not from a
  word in the output?

## Skip

- `supervisar-orca/scripts/`: copies of `supervisar/skills/supervisar/scripts/`. Only check that they match
  (`tests/supervisar-orca-copia.sh`).
- A missing feature that the accepted spec or plan does not ask for, or a wording choice that it settles, unless it
  causes something in "Serious here".
- A missing rule, until you have searched the whole text: it is often in another section.
