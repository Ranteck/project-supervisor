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

## 2026-12-27 · traspaso · sesión a857860e-ecaf-479f-a840-b5d5c3cb999a
**Hecho:** Denis aprobó el plan con a) (`msg_c0cade5befc2`, respuesta `msg_144571f11227`). Plan marcado y commiteado
(`7b4321e0`). Pasos creados en el run, con el texto del plan; ninguno se lanzó:

| Paso | Tarea de Orca | Espera a |
| --- | --- | --- |
| 1 corredor y lector de registros | `task_b1cc1884e9e9` | nada |
| 2 el corte | `task_3b85be01b1ce` | nada |
| 3 corridas «antes» | `task_9bfed344c13f` | 1 |
| 4 revisión del texto | `task_30f7b2c2b673` | 1 y 2 |
| 5 corridas «después» | `task_1470921e8b55` | 3 y 4 |
| 6 cierre | `task_30f14433bc53` | 5 |

Orca los muestra todos como `ready`: el orden lo da esta tabla, no Orca.

**Decisiones y descartes nuevos:** ninguno. **Hallazgos abiertos:** ninguno. **Preguntas abiertas:** ninguna.

**Lo próximo:** lanzar los workers de los pasos 1 y 2 a la vez, cada uno en su worktree con base en `feat/dividir-supervisar`.

## 2026-12-27 · ejecución · sesión a0432823-6d7a-4ff8-bbe4-f2fecbde409d
**Pasos 1 y 2 lanzados a la vez**, los dos en Sonnet medium con la cuenta personal, desde `b166174e`:

| Paso | Despacho | Worktree y rama |
| --- | --- | --- |
| 1 | `ctx_865d2bd25fd3` | `dividir-supervisar-p1` |
| 2 | `ctx_e093e79a4b70` | `dividir-supervisar-p2` |

Comprobado: `supervisar/` y `.claude-plugin/` son iguales en `63185a82` y en la base, así que esa versión sirve para
`comparar-corte` y para las corridas «antes». El freno ya protege los archivos nuevos: cubre todo lo que está en `skills/`.

**Lo próximo:** revisar cada entrega, integrarla en `feat/dividir-supervisar` y, con el paso 1 aceptado, lanzar las corridas «antes».
