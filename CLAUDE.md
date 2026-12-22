## CodeGraph y graphify

Los dos índices conviven y se reparten el trabajo:
- Preguntas de código (`supervisar-orca/src`, scripts `.py` y `.sh`: quién llama a qué, qué rompe un cambio): CodeGraph (`codegraph_explore`).
- Preguntas sobre skills, intents, specs, planes y escenarios, o que cruzan docs y código: graphify (`graphify query`, `explain`, `section`).
- Los hooks solo actualizan el código del grafo; los docs nuevos o cambiados entran con `/graphify --update`, que usa el LLM.

## graphify

This project has a knowledge graph at graphify-out/ with god nodes, community structure, and cross-file relationships.

Rules:
- When graphify-out/graph.json exists, use the graph before your first grep, search or source-file read for a codebase question, and put this rule in every subagent prompt that explores code. For a precise structural lookup, run a terse `file:line` command — `graphify def NAME`, `graphify callers NAME` / `graphify callees NAME` (add `--depth 3` for callers of callers), `graphify chain FROM TO`, `graphify importers FILE`, `graphify tests NAME`, or `graphify outline FILE`; `callers` already cross-checks with rg, so do not grep again to confirm. Use `graphify query "<question>"` for a broad question about how a feature spans files. Read raw files only for the lines these commands point to. Use `graphify path "<A>" "<B>"` for relationships and `graphify explain "<concept>"` for focused concepts. When the answer is under a Markdown heading, `graphify section "<heading>"` prints that section's text, so the .md need not be opened. These return a scoped subgraph, usually much smaller than GRAPH_REPORT.md or raw grep output.
- If graphify-out/wiki/index.md exists, use it for broad navigation instead of raw source browsing.
- Read graphify-out/GRAPH_REPORT.md only for broad architecture review or when query/path/explain do not surface enough context.
- After modifying code, run `graphify update .` to keep the graph current (AST-only, no API cost).
- A committed graphify-out/graph.json is rewritten whole on every build, so a large diff to it in a pull request is expected. Do not flag it as churn or suggest skipping the graph rebuild or its hooks.

## Entrega

- Si el cambio toca `supervisar-orca/`, antes del merge corré los audits de Unslop (`unslop-anything` y `unslop`) y de Impeccable (`impeccable`, audit) sobre el último commit que se instala.
- Si el cambio toca `supervisar-orca/`, volvé a fijar el release en `supervisar/orca-catalog.json` (`commit` = `git subtree split --quiet --prefix=supervisar-orca HEAD`; `contentHash` = el de `orca plugin release-entry supervisar-orca --json` sobre ese contenido commiteado; `supervisar/tests/test_catalogo.py` comprueba el `commit`, y el `contentHash` se comprueba tras el update con `orca plugin list --json`).
- Después del merge, en la carpeta principal `~/Proyectos/project-supervisor`: `orca plugin update local.supervisar-orca` y `orca plugin restart local.supervisar-orca`.
- Comprobación: `source.contentHash` de `orca plugin list --json` debe igualar el del último release de `supervisar/orca-catalog.json`.
- Deshacer: anotá el SHA de `main` antes del merge. Se revierte el cambio neto del rango, haya o no merges: `git diff --binary <previo> <nuevo> | git apply -R --index` y `git commit -m "revert: <slug>"`, push, update, restart y comprobá que el hash sea el previo.
