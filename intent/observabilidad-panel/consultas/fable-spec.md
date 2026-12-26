# Consulta a Fable: por qué el spec no converge

Sos analista y arquitecto (house rules 8.3 y 8.6). Solo lectura del código, el spec y el intent: no los edites, no commitees y no
delegues. El repo es público: nada de datos personales. Primero corré `python3 supervisar/skills/supervisar/scripts/grafos`;
después, `codegraph explore` para el código y `graphify query` para los docs.

**Lo pidió Denis** (2026-12-24, `msg_111c324aebcd`), cuando el spec no pasó la tercera revisión: que un modelo mayor «revise qué es lo
que está fallando, por ahí algo que está mal encaminado».

## Qué decidir
1. Cuál es la causa de que tres revisiones seguidas, cada una con un revisor nuevo, encuentren fallas importantes, distintas y ciertas.
2. Si lo planteado está bien encaminado: el intent, el spec, la forma de construirlo (contrato y plan) o el modo de revisarlo. Decí
   cuál falla, si falla alguno. «Está bien, falta poco» es una respuesta posible, con su evidencia.
3. Qué hacer ahora, concreto: qué se cambia, se saca o se parte, y cómo se sabe que esta vez converge.

## Qué leer
- `intent/observabilidad-panel/intent.md`: firmado por Denis. Manda; si creés que hay que cambiarlo, decilo como propuesta para él.
- `spec.md`, con las tres revisiones ya aplicadas, y `relevamiento.md`, con lo medido. `git log -p -- intent/observabilidad-panel/spec.md`
  muestra las versiones.
- `consultas/revisiones-del-spec.md`: las tres revisiones enteras.
- `notas/contrato-preparado.md` y `notas/plan-preparado.md`: borradores de lo que seguiría. Si tu respuesta cambia el contrato entre
  `traza` y el panel, decidilo acá: es la misma consulta.
- Código: `traza`, `medidas.py`, `metricas`, `estado` y `aislado` en `supervisar/skills/supervisar/scripts/`; `supervisar-orca/src/`.
  `traza <slug>`, `metricas <slug>` y `estado --json` se pueden correr: solo leen.

## Hechos
- Uso: una persona, Denis, mira el panel de Orca (unos 390 px) para ver en qué anda cada trabajo y dónde se pierde tiempo o consumo.
  Corre varios orquestadores a la vez, casi todos dentro de `aislado`.
- El spec tiene 12 REQ y 650 palabras, que es el tope. Cada corrección obligó a recortar otra cosa.
- Hallazgos `importante` por ronda: 4, 4 y 2. Los comprobé en el código o en datos reales y los apliqué todos.
- `traza` se hizo para mirar un trabajo a pedido y para exportar a Langfuse. Tarda de 2 a 26 s por trabajo.
- Varios de los hallazgos piden cambiar qué calcula `traza`: supervisor, tiempos en curso, fases.
- El arreglo de la telemetría de `aislado` (REQ-1 y REQ-2) no depende de la vista y va primero, por decisión de Denis. Hoy lo que corre en
  segundo plano no tiene tokens ni costo.
- `dormidas-motivo`, ya en `main`, muestra en el panel qué espera cada trabajo quieto.

## Explicaciones posibles, sin orden ni preferencia
Son de quien consulta y ninguna está probada: el alcance es grande para un solo spec; el spec define mal o de más; `traza` no es la base
adecuada para una vista en vivo; el tope de palabras deja afuera definiciones; revisores nuevos sin un criterio de cierre siempre
encuentran algo; o es la convergencia normal de un tema difícil. Puede ser otra.

## Límites
- Lo que Denis ya eligió, salvo que muestres con evidencia que ahí está la falla: el panel de Orca y no un link a Langfuse, arreglar la
  telemetría acá y primero, marcar hechos sin tope de gasto, y mostrar lo que está en curso más 7 días.
- Preferí lo más chico que cumpla el Resultado esperado.

## Respuesta
Hasta una página y media, en `intent/observabilidad-panel/consultas/fable-spec-respuesta.md` de tu worktree: la causa con su evidencia
(archivo:línea o comando y salida), si está bien encaminado, qué hacer y con qué criterio de cierre, qué descartaste y por qué, y qué no
pudiste verificar. Si propusieras cambiar el intent, el texto exacto del cambio y qué pierde Denis. Cerrá con un `worker_done` cuyo
cuerpo lleve la respuesta entera.
