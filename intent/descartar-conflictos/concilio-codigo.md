# Concilio de código y prueba adversarial (6.4), 2026-12-14, sobre bce024d

Revisores en worktrees propios: Antigravity `gemini-4-hydrogen-high` (`msg_c5625cd30d60`, tests en
`a3b1601`) y Antigravity `claude-opus-5-5-medium` (`msg_7eeec19e4215`, relanzado tras agotarse la
cuota de Gemini; 4000 casos de hypothesis contra un oráculo del spec, tests en `48437fa`). Codex
sin cuota. Ambos: **aprobado con cambios**.

## Veredicto: aprobado con cambios (aplicado)
- Pide cambio (los dos revisores): un conflicto que nace después de una respuesta normal desde el
  panel quedaba oculto e incontestable (`answered` filtraba `conflicts`). Arreglado en `c656f1a`
  (conjunto `settled` aparte; el panel usa otra clave para lo enviado sobre conflictos), con los
  tests del revisor de `a3b1601` sin editar: 206/206.
- Descartado (revisor 2, punto 2; revisor 1, punto 2): `definitiva:` posterior a `anulada:`, y
  marca + `replaced`/`closed`, salen `answered` con respuestas en vez de `resolved`. Fable lo
  decidió así (`fable-respuesta-spec-2.md` §1 y `fable-respuesta-plan.md` §4): la pregunta queda
  cerrada igual y REQ-7 se cumple; solo cambia el mensaje de cierre en una carrera.
- Riesgo aceptado (preexistente): `Re:` vacío en pregunta sin opciones (revisor 1, punto 3) y
  detección de `reemplaza a` dependiente del orden del buzón, que `inbox()` ya ordena (revisor 2,
  punto 3).
- No se integran los property tests de `48437fa`: dependen de `hypothesis`, que la suite no
  instala, e incluyen el caso descartado.
