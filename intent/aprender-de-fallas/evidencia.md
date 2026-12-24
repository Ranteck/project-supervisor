# Evidencia de cada requisito (anexo de `spec.md`)

I1 e I2: los dos informes, por línea de `pdftotext -layout` (rutas en `avance.md`). Filas H, M y S:
`intent/revision-por-riesgo/mapa.md`. «Criterio propio»: no sale de los informes.

| REQ | Falla que lo motiva y dónde está | En qué se apoya |
| --- | --- | --- |
| 1 | `intent/archivo/panel-reabrir/avance.md:239` y `:556`: las pestañas dormidas fallaron dos veces por no probarlas contra Orca real; el primer `cambio:` fue una frase. Ninguna de las 14 líneas `causa:` dice la capa | M13; I2 L418 |
| 1, 2 (causa confirmada) | `intent/archivo/pestana-en-blanco/prueba.md:35`: «la hipótesis 1 es falsa» | Fable, sección 4; criterio propio |
| 2 | `HOUSE-RULES.md` pasó de 156 líneas (`e7713e8`, 2026-11-12) a 236 (`3d10da7`, 2026-12-22) | H8, H12; I1 L429; I2 L864 y L921 |
| 3 | ídem | Denis, 2026-12-24: «podés ponerlo en algún lado ya establecido» |
| 4 | la hipótesis falsa de arriba | I2 L1009 para el test; el resto, Fable, sección 2, criterio propio |
| 5, 7 | los 11 escapes de `hallazgos.jsonl` (2026-12-19 a 2026-12-23) no guardan capa ni gravedad | S8 |
| 6 | ídem | criterio propio: sin esto, la medida del intent no se cumple con los viejos |
| 8 | `~/Documentos/turno-noche/2026-12-13-project-supervisor.md:14` (llavero bloqueado) y `2026-11-26-trading-engine_v3.md:14` (el MCP de Bybit pide confirmación a mano): quedaron en el texto general | S12; I2 L890 |
| 9 | 312 `fix` en 180 días que nadie miró en conjunto | M27; I1 L429 |
