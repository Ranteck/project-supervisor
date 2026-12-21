# Intención: saber si lo delegado llega bien a `main`
Autor: Denis · Estado: borrador · Fecha: 2026-12-20

## Problema
«hoy el pico de botella soy yo» (Denis, 2026-12-18). `segundo-plano` ya ataca eso. Sobre un informe
de cómo trabaja Anthropic, Denis pidió «analizar si vale la pena incorporarlo o no»: casi todo lo
que vale ya estaba ahí (`mapa.md`) y queda un hueco: nada dice si con la delegación llegan más
defectos a `main`. El piloto mide preguntas, decisiones revertidas y espera. Los reverts no sirven:
acá se arregla hacia adelante.

## Resultado esperado
- El arreglo de una regresión nombra el commit que la causó (regla 6.5, ya vigente), y `metricas`
  cuenta las regresiones por proyecto y por feature delegada.
- Medida: en la revisión del piloto, cada feature delegada tiene su cuenta de regresiones o dice por
  qué falta. Es un dato aparte de `metricas`, no una medida oficial del piloto (Denis, 2026-12-20).
- Una sola regresión importante o crítica de una feature delegada le trae a Denis una pregunta, con
  «volver el proyecto a foco» como recomendada (Denis, 2026-12-20).

## Usuarios y sistemas afectados
Denis; `metricas` y la revisión del piloto.

## Restricciones
- No cambia quién aprueba qué: eso es de `segundo-plano`. Lo que lo toque va como enmienda suya, con
  el OK de Denis.
- Arranca cuando `segundo-plano` esté en `main`: los dos tocan `metricas`.
- No agrega otras preguntas ni firmas para Denis.

## Fuera de alcance
- Lo que `mapa.md` marca «ya está» o «no entra».
- Las rutas sensibles por proyecto: ya están en `segundo-plano`.
- Cómo aprende el harness de sus fallas (doc. 2 de `mapa.md`): si se hace, es otro intent.
- Quitar pasos de revisión de las máquinas: se decide con datos del piloto.
- Tests y CI (Denis, 2026-12-20): el de trading-engine es un cambio aparte y project-supervisor queda
  sin pipeline.

## Preguntas abiertas
Ninguna.

## Cambios
Ninguno. Reescrito el 2026-12-20, antes de aceptarse: la primera versión proponía niveles de riesgo
que `segundo-plano` ya resuelve.
