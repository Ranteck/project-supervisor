# Encargo: /code-review de lo nuevo de reparto-por-cuota (solo lectura)

Corré la skill `/code-review medium e4de484...adca030b83b561f04675aa9516af3a74b5640c0a` en tu carpeta. Lo anterior a `e4de484` ya se revisó. Lanzá sus subagentes con
`model: sonnet`. Mirá con más cuidado: el margen propio de la cuenta personal (REQ-5) en `repartir`; la «Salida de emergencia» de
`supervisar/skills/repartir/SKILL.md`, contra lo que `repartir` devuelve de verdad y contra `orca … --help`; `leer-cuotas`, `despachos.py` y
`traspaso`; y `intent/reparto-por-cuota/entrega/claude-md.patch`, contra la skill.

- Contexto en `intent/reparto-por-cuota/`: `spec.md`, `plan.md`, `decisiones/`. Lo usan orquestadores de Claude en la PC de Denis; no hay usuarios externos.
- Ya descartado o aceptado, no lo repitas: prefijos raros que `traspaso` no reconoce; reusar una pestaña de Antigravity da salida 4; un diálogo de
  Codex sin opción numerada; un hijo de `codex` con `setsid`; números cortos en `--muestra`; Claude no reemplaza en un concilio si Sonnet no
  alcanza; un tope rechazado por el margen no lo nombra (su mínimo ya es 35 y 10); E22.
- Un hallazgo pide cambio si falla en el uso normal o si pierde datos o expone secretos. Confirmá cada uno leyendo o ejecutando el código.
- No edites, commitees ni lances workers, y no corras `repartir despachar` ni `leer-cuotas` reales. No abras ningún `settings.json`, credenciales ni las
  rutas que lista `~/.config/supervisar/secretos`. No contestes por AskUserQuestion.

Entrega (`worker_done`): veredicto (aprobado, aprobado con cambios o rechazado) y una línea por hallazgo: `importante|menor · archivo:línea · qué falla y con
qué entrada`. Si no hay, decilo.
