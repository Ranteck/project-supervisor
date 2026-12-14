# Consulta a Fable: revisión final del plan `descartar-conflictos` y dos decisiones de diseño

Sos el arquitecto (8.3). Solo lectura. Plan actual `intent/descartar-conflictos/plan.md` (813
palabras; límite 750), veredicto cerrado del concilio en `concilio-plan.md` (reportes completos:
`msg_48e29d39786e` y `msg_92e05f5fd0ce` en `orca orchestration inbox`). Spec aceptado `spec.md`;
tus respuestas `fable-respuesta-*.md`.

Respondé en `intent/descartar-conflictos/fable-respuesta-plan-2.md` y avisá a
`run:run_2c72f631e57a` con asunto "fable: respuesta plan 2".

## 1. Codex 1: definitiva sobre la original con la repregunta ya respondida distinto
Orden: conflicto en P1 → el orquestador repregunta P2 (`reemplaza a P1`) → Denis responde `a` en
P2 (Re:) → llega `definitiva: b` sobre P1 (supervisor o panel con vista vieja) → el orquestador,
por la Tarea 4, cierra P2 con `decisión: b` → P2 queda en conflicto (`a` y `b`).
Opciones: a) **mi elección**: el orquestador cierra P2 con `decisión:` de cuerpo `definitiva: <…>`
y `estado` acepta el prefijo también en `decisión:` (gana como en `Re:`); b) que la `definitiva:`
sobre una pregunta ya reemplazada no se aplique (P1 está cerrada como `replaced`): el orquestador
la ignora y vale P2; c) correlación P1→P2 en `estado`. ¿Cuál?

## 2. Codex 4: gate de la pregunta original al repreguntar (REQ-6)
Opciones: a) **mi elección**: al repreguntar con `reemplaza a <P1>`, el orquestador resuelve el gate
de P1 con `reemplazada por <P2>` y crea uno nuevo para P2 sobre la misma tarea; b) el gate de P1
queda y se resuelve con la respuesta de P2 (paso 9 busca por `msg_id`, habría que buscar por
cadena). ¿Cuál?

## 3. Revisión final
Revisá el plan entero y cerrá con veredicto y cambios concretos que lo dejen en 750 palabras o
menos, incluidos tus agregados por 1 y 2.
