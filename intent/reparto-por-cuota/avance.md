# Avance: reparto-por-cuota

## 2026-12-24 · arranque · run run_c9edf4daf257
- Denis aceptó el intent por el panel el 2026-12-22 17:45Z (`msg_d14a5b8a3812`, a, sobre `msg_2fd8136db480`), antes
  del primer paso a segundo plano (2026-12-23 02:36Z, `niveles.jsonl`): spec y plan los firma Denis.
- Después de esa aceptación, `2e09122`, `e85591f`, `937eea0` y `3d0b4e7` sumaron al intent textos de Denis (lo que
  desaconseja Anthropic, bolsas separadas, velocidad, pestaña Sonnet) sin anotarlos en `## Cambios`. Anotarlos se le
  pide a Denis junto con el spec.
- Medición en `medicion.md`. Codex tiene la semana agotada hasta el 2026-12-26 19:05.
- Para el plan: `dormidas-motivo` cambia `medidas.py`, `estado` y `SKILL.md`; `revision-por-riesgo` cambia
  `medidas.py`, `metricas`, `freno`, `firma`, `SKILL.md` y `segundo-plano.md`. Traer `main` antes de tocarlos y antes
  de integrar.
- Para el plan, consulta 8.3 a Fable: cómo llegan las cuotas de afuera hacia adentro de `aislado` y dónde se guarda el
  registro de despachos.

## 2026-12-24 · spec, primera revisión · run run_c9edf4daf257 · task_ee6bf78d175f
- Veredicto sobre `c1ea649`: con cambios (ocho importantes, siete menores), aplicados tras comprobarlos en las reglas y
  la medición. La reserva de Claude personal se sacó: no sale del intent, que pide llenar esa cuota.
- Quedan sin aplicar: «Quién aplica» sigue en el spec porque lo pidió el supervisor.
- Para el plan: referencias a la tabla vieja en `SKILL.md:227`, `segundo-plano.md:157` y `:226`, y
  `tests/escenarios.md:775`; el certificado de Codex no guarda la versión de `git`.

## 2026-12-24 · spec, segunda revisión · run run_c9edf4daf257 · task_50c0a4d0541f
- Veredicto sobre `83bb9f5`: con cambios (siete importantes, seis menores), todos aplicados. Sin tercera pasada: los
  arreglos toman la redacción que propuso el revisor, salvo dos elecciones propias.
- Lectura desconocida: se siguió el intent («se lanza como hoy») también para los modelos tope.
- Reglas vigentes que el spec cambia, para mostrarle a Denis: Sonnet pasa al primer lugar; seguridad, adversario, prueba
  final y arreglos sin causa ya no bajan de nivel por cuota.
- Para el plan: `~/.codex/AGENTS.md` y `~/.gemini/GEMINI.md` copian la tabla vieja y se regeneran fuera de `aislado`.

## 2026-12-24 · spec aceptado
- Denis lo aceptó por el panel (`msg_c1367c61a8b4`, a, sobre `msg_d1c61fb88974`), con los riesgos y las dos reglas que
  cambian a la vista.
