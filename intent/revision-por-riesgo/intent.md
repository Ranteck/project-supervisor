# Intención: saber si lo delegado llega bien a `main`
Autor: Denis · Estado: borrador · Fecha: 2026-12-20

## Problema
«hoy el pico de botella soy yo» (Denis, 2026-12-18). `segundo-plano` ya ataca eso. Sobre un informe
de cómo trabaja Anthropic, Denis pidió «analizar si vale la pena incorporarlo o no»: casi todo lo
que vale ya estaba ahí (`mapa.md`) y quedan dos huecos.

- Nada dice si con la delegación llegan más defectos a `main`. El piloto mide preguntas, decisiones
  revertidas y espera. Los reverts no sirven: acá se arregla hacia adelante.
- La prueba de cierre la corre y la anota un agente. Ningún repo del piloto tiene CI que corra sus
  tests.

## Resultado esperado
- El arreglo de una regresión nombra el commit que la causó (regla 6.5, ya vigente), y `metricas`
  cuenta las regresiones por proyecto y por feature delegada.
- project-supervisor y trading-engine tienen cada uno un solo comando de chequeo, y CI lo corre en
  cada push y PR.
- Medida: en la revisión del piloto, cada feature delegada tiene su cuenta de regresiones o dice por
  qué falta.
- Una sola regresión importante o crítica de una feature delegada le trae a Denis una pregunta, con
  «volver el proyecto a foco» como recomendada (Denis, 2026-12-20).

## Usuarios y sistemas afectados
Denis; `metricas` y la revisión del piloto; los repos project-supervisor y trading-engine.

## Restricciones
- No cambia quién aprueba qué: eso es de `segundo-plano`. Lo que lo toque va como enmienda suya, con
  el OK de Denis.
- Arranca cuando `segundo-plano` esté en `main`: los dos tocan `metricas`.
- No agrega otras preguntas ni firmas para Denis.
- CI no usa agentes ni credenciales.

## Fuera de alcance
- Lo que `mapa.md` marca «ya está» o «no entra».
- Las rutas sensibles por proyecto: ya están en `segundo-plano`.
- Cómo aprende el harness de sus fallas (doc. 2 de `mapa.md`): si se hace, es otro intent.
- Quitar pasos de revisión de las máquinas: se decide con datos del piloto.

## Preguntas abiertas
Previa al spec: ¿la cuenta de regresiones entra a las medidas del piloto (enmienda a REQ-11 de
`segundo-plano`) o queda como dato aparte de `metricas`?

Para el spec: si alcanzan los minutos de CI en trading-engine, que es privado.

## Cambios
Ninguno. Reescrito el 2026-12-20, antes de aceptarse: la primera versión proponía niveles de riesgo
que `segundo-plano` ya resuelve.
