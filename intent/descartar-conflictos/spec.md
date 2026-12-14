# Spec: descartar conflictos desde el panel (desde intent.md 2026-12-13)
Estado: aceptado

Parte de REQ-11 de `bot-supervisor`. Diseño: `fable-respuesta-spec.md` y `fable-respuesta-spec-2.md`; concilio: `concilio-spec.md`.

## Requisitos
- REQ-1 MUST: en el detalle de un conflicto, "Ya resuelta", con la confirmación de hoy, lo
  saca del panel, del contador, de la barra y de `estado`. Origen: Resultado esperado, "lo
  descarta […] y deja de verlo en la lista y en el contador".
- REQ-2 MUST: descartar no le manda nada al orquestador. Origen: Restricciones.
- REQ-3 MUST: en el detalle de un conflicto, Denis responde con un toque en una opción o con texto
  propio. Sale como `Re:` del hilo con cuerpo `definitiva: <respuesta>`. El orquestador la aplica por encima de las anteriores y, si ya había repreguntado, cierra esa
  pregunta con `decisión:` (respuesta sin el prefijo, con el rótulo de esa pregunta si lo tiene).
  En `estado` queda respondida con esa respuesta; con varias definitivas, vale la última. El
  supervisor usa la misma forma si el conflicto sigue abierto.
  Origen: Resultado esperado, "esa respuesta le llega al orquestador como la que vale".
- REQ-4 MUST: el detalle de un conflicto es el de una pregunta normal más las respuestas en
  desacuerdo, con su origen cuando se conoce; el aviso dice qué hacer ahí y no manda a la pestaña.
  Origen: Problema, "Puedo ir a la pestaña solamente".
- REQ-5 MUST: una pregunta respondida en otro chat sale del panel, del contador y de `estado` al
  refrescar tras su señal: un `Re:` o la `decisión:` del orquestador si Denis respondió en su pestaña (directo o por Remote Control). Con opciones,
  esa `decisión:` empieza con `<rótulo>) `, y `estado` reconoce el rótulo seguido de `)`, fin o
  separador (`—`, `–`, `-`, `:`, `.`, `,`). Origen: Resultado esperado, "desaparece del panel";
  caso `msg_8af722a9c189`.
- REQ-6 MUST: si el orquestador recibe una respuesta distinta de la que aplicó, repregunta con
  `reemplaza a <msg_id>` y las respuestas en desacuerdo: queda una sola, normal. Origen: Cambios
  2026-12-13, "resolve it in the case in the future appear any conflict questions".
- REQ-7 MUST: el orquestador retira una pregunta con `decisión:` de cuerpo `anulada: <motivo>` e
  ignora las respuestas posteriores; queda cerrada. Origen: Problema, "sigue en la lista […] aunque ya
  esté resuelto"; caso `msg_ecf35103f48e`.

## Escenarios
### Descartar (REQ-1, REQ-2)
- GIVEN un conflicto WHEN Denis confirma "Ya resuelta" THEN sale de todo y el orquestador no
  recibe nada
- GIVEN un conflicto que otro canal cierra WHEN Denis responde o descarta THEN avisa que ya no
  está abierto y no envía nada

### Responder (REQ-3, REQ-4)
- GIVEN `a) sí · b) no` en conflicto WHEN Denis toca `b) no`, o escribe "pará" THEN llega
  `definitiva: b) no` o `definitiva: pará` y sale
- GIVEN dos `Re:` distintos WHEN Denis abre el detalle THEN ve las dos con su origen
- GIVEN una definitiva del panel y otra del supervisor WHEN llegan las dos THEN vale la última
- GIVEN el orquestador ya repreguntó WHEN llega `definitiva: b) no` THEN cierra la nueva con
  `decisión:` sin el prefijo
- GIVEN que pasa a conflicto mientras Denis la mira WHEN responde THEN va como definitiva
- GIVEN un envío fallido THEN el conflicto sigue y el panel muestra el error
- GIVEN un conflicto WHEN Denis elige desde el bot THEN no se envía (REQ-5 de bot-supervisor)

### Otro chat (REQ-5, REQ-6, REQ-7)
- GIVEN un `Re:` `a — aprobado` WHEN llega `decisión:` `a) Permission granted…` THEN respondida;
  con `b) …`, conflicto
- GIVEN `a` aplicada WHEN llega `b` por la pestaña o por `Re:` THEN una pregunta nueva con `a` y `b`
  reemplaza a la original
- GIVEN `decisión:` `anulada: …` WHEN después llega `Re:` `a` THEN la pregunta sigue cerrada

## Concerns
- Va después del merge de `bot-supervisor`, que cambia `estado`, `responder`, `SKILL.md` y
  `escenarios.md` y suma el rótulo `a — …` (`msg_ba4635f96e7d`).
- Riesgos aceptados: un orquestador con reglas viejas no conoce `definitiva:` ni `anulada:` (se
  responde o descarta); un texto normal que empieza con `definitiva: ` cierra igual.
- Una respuesta en la pestaña sin `decisión:` sigue hasta "Ya resuelta" o el `orca search` del
  supervisor (18 de 164).
