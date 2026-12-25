# Intención: saber si lo delegado llega bien a `main`
Autor: Denis · Estado: aceptado · Fecha: 2026-12-20

## Problema
«hoy el pico de botella soy yo» (Denis, 2026-12-18). `segundo-plano` ya ataca eso. Sobre un informe
de cómo trabaja Anthropic, Denis pidió «analizar si vale la pena incorporarlo o no»: casi todo ya
estaba ahí (`mapa.md`) y quedan dos huecos.

- Nada dice si con la delegación llegan más defectos a `main`. El piloto mide preguntas, decisiones
  revertidas y espera; los reverts no sirven, porque acá se arregla hacia adelante.
- trading-engine, que mueve dinero, no tiene un pipeline que corra sus chequeos: dependen de que un
  agente los corra y lo informe. strong-mode, whispy y website-personal ya lo tienen.

## Resultado esperado
- `metricas` cuenta las regresiones por proyecto y por feature delegada, con el commit que nombra cada
  arreglo (regla 6.5). En la revisión del piloto es un dato aparte, no una medida oficial.
- Una sola regresión importante o crítica de una feature delegada le trae a Denis una pregunta, con
  «volver el proyecto a foco» como recomendada.
- trading-engine tiene un pipeline de chequeo «como haría alguien de devops»: en cada push y PR, desde
  una copia limpia, corre los chequeos y tests que ya existen, y si algo falla le avisa a Denis.
- project-supervisor tiene un pipeline de chequeo: en cada push y PR, desde una copia limpia, corre
  las pruebas que ya existen y pasan ahí, y si algo falla le avisa a Denis. Las que no pueden correr
  en GitHub quedan nombradas en el pipeline, con el motivo, y se siguen corriendo en la PC.
- House rules pide ese pipeline en los proyectos de código con tests («ya debería serlo»).

## Usuarios y sistemas afectados
Denis; `metricas` y la revisión del piloto; trading-engine; project-supervisor;
`HOUSE-RULES.md`.

## Restricciones
- No cambia quién aprueba qué ni agrega otras preguntas o firmas para Denis.
- Lo de `metricas` arranca cuando `segundo-plano` esté en `main`; el pipeline no espera.
- El pipeline no usa agentes ni credenciales: lo que instala o corre no puede leer las claves
  versionadas en trading-engine.

## Fuera de alcance
- Lo que `mapa.md` marca «ya está» o «no entra».
- Desplegar algo desde un pipeline.
- Cómo aprende el harness de sus fallas: es `intent/aprender-de-fallas`.
- Quitar pasos de revisión de las máquinas: se decide con datos del piloto.

## Preguntas abiertas
Para el spec: si un chequeo en rojo bloquea el merge y si el plan de GitHub lo permite en un repo
privado.

## Cambios
- 2026-12-22: Denis lo aceptó en la pestaña del supervisor («si, tal cual»), después de que se le
  explicara qué implica (decisiones del mensaje `msg_0607da370d36`).
- 2026-12-24: Denis reabrió la decisión de dejar afuera las pruebas de project-supervisor en GitHub
  (`msg_f532f7f74303`, a): el proyecto ya tiene más de mil pruebas y dependen de que un agente las
  corra. Entra su pipeline, con las que pasan en una copia limpia.
- 2026-12-25: Denis aprobó que un rojo de `chequeos` en la `main` de project-supervisor lo tome el
  supervisor, sin depender de que Denis lo mire, y lo delegue a otro agente u orquestador, según
  corresponda. No bloquea el merge ni cambia quién aprueba el arreglo (`msg_7207f5c2e135`, a).
