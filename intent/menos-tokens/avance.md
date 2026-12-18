# Avance de menos-tokens

## 2026-12-18 · traspaso · sesión 921f57b4-32c7-42c6-a917-01d0853908c1
Traspaso por plan aceptado, con el contexto en 32 %. Es el primer traspaso real con las reglas nuevas (plan,
«Prueba»): anotar debajo si la sesión nueva nombró el paso, los workers y las preguntas sin repetir nada.

**Decisiones que no están en el spec ni en el plan**
- Sin revisión cruzada (8.4) ni consulta a Fable: no hay decisiones estructurales ni caras de revertir.
- `estado` decide `medium` por los pasos creados en el run, no leyendo `plan.md`: el intent raíz tiene un plan
  aceptado de antes y daría `medium` mientras se planea otra cosa.
- El hook de inicio se eligió sobre el de git porque los hooks de git no se versionan. Los worktrees de
  workers que no son de Claude dependen de que el orquestador corra `grafos`.

**Descartado, con motivo (pasarlo a los próximos revisores)**
- El plugin `code-review`: `/code-review <nivel>` viene con Claude Code.
- `disabledMcpServers`: obliga a editar `.claude.json`; `deniedMcpServers` se probó y anda.
- `graphify update` sí toma documentos nuevos, cambiados y borrados, sin LLM (probado).
- `id-brain` y `taskflowhub` en todo Flock: los usos por carpeta son todos de `flock-validate`.
- Riesgo aceptado: la sesión nueva puede caer justo después de tomar el run; `estado` la lista como caída.

**Estado**
- Revisiones de Codex registradas: `r_21f4fef56978` (spec) y `r_71e3318eb861` (plan y lista).
- Antigravity sin cuota: Claude y GPT hasta el 2026-12-19 20:30Z, Gemini hasta el 2026-12-20 13:19Z. Codex
  tenía usado el 22 % de la semana.
- Ninguna configuración real cambió.

**Lo próximo:** lanzar las cinco tareas en paralelo, cada una con su worker.

**Cómo salió** (sesión 91beb0f5-03a7-40dd-ba40-c0969ef2340e): bien. La nueva tomó el run, nombró los cinco pasos
sin despachar, vio que no había workers, gates ni preguntas abiertas y mandó el alta, sin consultar la sesión
vieja ni repetir trabajo.

## 2026-12-18 · ejecución · para mostrarle a Denis con la salida de `ver`
- `caveman@caveman` está prendido en el `.claude/settings.json` versionado de flock-agents-os y no figura en
  `lista.md`: queda prendido (REQ-8).
- `website-personal`, `strong-mode` y `strong-mode-tsconfig` versionan `.claude/settings.local.json`: el
  cambio va a aparecer en su `git status` (solo nombres de plugins y conectores).
- `whispy/.claude` es un enlace a `.agents`, así que el archivo queda en `.agents/settings.local.json`, sin ignorar.
- Son 26 los MCP sincronizados, no 23 (`lista.md` corregida después de la aprobación).
- Adversario de los pasos 1 y 3: `r_ceff7eabec74`. Tres hallazgos van en un arreglo del paso 3, dos son riesgo
  aceptado y dos se descartaron.
