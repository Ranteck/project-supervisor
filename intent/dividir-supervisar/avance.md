# Avance: dividir-supervisar

## 2026-12-27 · traspaso · sesión a84c99e3-4d1d-4dbc-bf2a-e756fa58eed0
**Hecho:** spec aceptado (`msg_8e6c05ee44d6`), con `decisiones/1-corte.md` y `2-pruebas.md`. Plan en borrador, revisado
por Codex y Antigravity y corregido (`e77e985c`). La skill no se tocó. No hay pasos creados en el run.

**Pregunta abierta:** `msg_c0cade5befc2`, si Denis aprueba el plan: a) Apruebo · b) Quiero cambiar algo.

**Pedido de Denis después de aprobar el spec** (llegó por otra sesión, `msg_b3fe1752cf76`): «Que haga pruebas o que
busque si ya hizo algo así antrhropic. Quiero decisión basado en evidencia». La respuesta está en «Evidencia» de
`decisiones/1-corte.md` y en la pregunta del plan.

**Descartes, con motivo**
- Pasar el paso 9 (gates) a lo común: el supervisor nunca usó un gate (0 en su run).
- Que el supervisor lea la parte del orquestador para sus propias preguntas: las hace a diario y se perdería el ahorro.
  Por eso el formato de `pregunta:` va en lo común.
- Tope de tamaño por archivo: Denis eligió dejarlo sin tope.

**Comprobado para el corredor**
- `claude -p --plugin-dir <worktree> --setting-sources project --tools "Skill,Read,Grep,Glob"
  --add-dir <carpeta de la skill>` carga la skill del worktree, no la instalada. Sin `--add-dir`, Read se rechaza.
- `--output-format stream-json --verbose` muestra cada lectura.
- Un resumen real se provoca con `--input-format stream-json`, mandando `/compact` como mensaje en el mismo proceso:
  dispara el hook `SessionStart:compact` y vuelve la skill entera, pero no el archivo leído. Con `--resume` y `/compact`
  en otro proceso, la skill no vuelve.
- `claude-personal` es una función de la shell: en scripts va `CLAUDE_CONFIG_DIR=~/.claude-personal claude`.
- El porcentaje de `repartir cuotas` es lo que queda libre.

**Hallazgos abiertos:** ninguno. Riesgos aceptados: instalación suelta sin hook, y corridas de resumen en un solo proceso.

**Lo próximo:** con el plan aceptado, marcarlo, crear los pasos 1 a 6 y traspasar en medium antes de lanzar. Las Tareas 1 y 2
van a la vez.
