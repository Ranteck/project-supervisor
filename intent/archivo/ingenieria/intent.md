# Intención: ingenieria (prácticas de ingeniería en el flujo)
Autor: Denis · Estado: aceptado · Fecha: 2026-12-16

## Problema
Denis incorporó el plugin `engineering` y pregunta "si en el proceso de crear algo, en este caso
este producto, si no conviene pasarle algo de lo que es de engineering". "Soy autodidacta asi que
no conozco el proceso normal de creacion": no sabe qué pasos del proceso habitual le faltan al
flujo de supervisión.

## Resultado esperado
Las skills del flujo suman "todo lo que pueda funcionar y seguir en el proceso creacion de un
software, si es formato, checklist, etc." que hoy les falte. La comparación por etapa está en
`relevamiento.md`. Candidatas confirmadas en el repo:
- Un checklist de entrega: fijar el pin y correr `orca plugin update` antes de la prueba final
  y después del merge. Hoy ningún paso del flujo lo pide, y esa vuelta es evitable
  (`docs/revision-tokens-2026-12-16.md`, §8, «Menor»). Con rollback: cómo deshacer el cambio si
  falla después del merge o de actualizar el plugin (Denis, por el supervisor,
  `msg_e6488432fe79`).
- Un formato fijo para registrar las decisiones de diseño (ADR) de 8.3 y 8.4.
- Una revisión periódica de deuda técnica, por ejemplo al cerrar cada intent
  (`msg_e6488432fe79`).

## Usuarios y sistemas afectados
Denis y quien instale el plugin `project-supervisor`: "para el que lo necesite". Las skills
`ai-native-sdlc` y `supervisar` (y sus `assets/`), y el README si cambia el release.

## Restricciones
- Las ideas útiles se copian a las skills del flujo, sin depender del plugin `engineering`
  (decidido con Denis, 2026-12-16).
- Lo que el flujo ya cubre no se duplica.

## Fuera de alcance
- Lo que el plugin hace con conectores (CI, monitoreo, trackers, PagerDuty, Datadog).
- La enmienda de tokens (`msg_c6e1c82914ef`), que va al intent raíz.

## Preguntas abiertas
Ninguna.

## Cambios
- 2026-12-16: cerradas las preguntas abiertas (Denis, por el supervisor). La revisión de código
  y la depuración quedan en las house rules y el `CLAUDE.md` global (`msg_caa8b15abb9a`, b). La
  guía de tipos de prueba no entra. Entra una "versión liviana del informe tras una falla: cada
  falla anotada en avance.md suma una línea «causa y qué cambiamos para que no se repita»; si la
  causa necesita trabajo, pasa a la lista de deuda (intent/deuda.md). Sin formato de postmortem
  aparte" (`msg_7993b98aeda9`, b).
