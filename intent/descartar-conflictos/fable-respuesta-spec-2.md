# Respuesta de Fable (arquitecto): REQ-7 y revisión final del spec `descartar-conflictos`

Veredicto: **aprobado con cambios**, todos de redacción salvo el diseño de REQ-7. Revisé el spec
de `ad68679` contra el intent, `concilio-spec.md`, los dos reportes completos y bot-supervisor en
`67af841`. Con los cambios de abajo el spec queda en 649 palabras (lo conté sobre una copia).

## 1. REQ-7: (a), pero sin motivo nuevo. `anulada:` cierra como "Ya resuelta".
La forma fija es la correcta: el orquestador ya la usó sola en el caso real (`msg_6b885f9c6b35`,
15:50; el `Re:` `a` llegó a las 16:10). (b) obliga a preguntar sin nada que preguntar y (c)
cerraría como retiradas las `decisión:` de texto libre de los orquestadores viejos.

Lo que cambio de (a) es `withdrawn`. `anulada: <motivo>` es el "Ya resuelta" del orquestador: la
misma `decisión: <msg_id>` que cierra sin respuesta. `estado` la suma a la marca que hoy pone
`ya resuelta (panel)` y cierra con `reason: resolved`, `answers: []`. REQ-1 ya exige que esa
marca cierre con dos o más respuestas, así que "las respuestas posteriores no la hacen conflicto"
sale sin otra regla. Un motivo propio suma un valor a `closureReasons` (`fuentes.ts:476`; ante
un motivo que no conoce, responder esa pregunta falla con `invalid_report`), a `closureMessages`
de `worker.ts` y al mapeo de `bot-worker`, en archivos que bot-supervisor está editando. A cambio
da un mensaje distinto que solo se ve en una carrera; y en el celular no cambia nada, porque la
lista fija de motivos del bot no tiene "retirada". Si más adelante hace falta distinguirla, el
motivo se agrega sin romper nada.

Con una sola respuesta posterior (el caso real), `estado` de `8e4ea52` la deja `answered` con
`a`: cerrada igual. No hace falta cambiar esa precedencia.

**`definitiva:` después de `anulada:`**: de acuerdo, sigue cerrada y el orquestador la ignora; si
todavía le importa, repregunta. No pide texto en el spec ni una rama en `estado`: la regla de
REQ-3 va primero y la deja `answered` con esa respuesta, que también es cerrada. Distinguir
"retirada" de "respondida" en esa carrera pediría separar las dos fuentes de la marca; no lo vale.

Para el plan:
- `SKILL.md`, paso 4: una respuesta a una pregunta que retiraste no es "la primera respuesta
  válida"; no se aplica. Hoy el paso 4 de `d5ccf8b` la aplicaría.
- `SKILL.md`, paso 9: al retirar una pregunta con gate, resolvé ese gate con el mismo texto
  `anulada: <motivo>`. Si no, queda una tarea frenada sin ninguna pregunta a la vista, y un gate
  no avisa. Lo mismo al cerrar por una definitiva la pregunta que repreguntaste (REQ-3): su gate
  se resuelve con esa respuesta.
- Test de `estado` con el caso real: `decisión:` `anulada: …` y después `Re:` `a` → cerrada, fuera
  de `conflicts`.

REQ-7 entró después del veredicto del concilio y suma diseño (una forma de mensaje y una regla
de `estado`): le toca una ronda corta de concilio, de nivel Bajo, solo sobre REQ-7 como queda acá.

## 2. Revisión final
REQ-1 a REQ-6 y sus escenarios responden al intent y a los hallazgos del concilio; no encontré un
error de diseño. Verifiqué dos cosas que podían cambiarlos:
- Los separadores de REQ-5 salen de respuestas reales: en las 360 respuestas a preguntas con
  opciones del buzón, tras el rótulo aparecen `:` (35), `,` (11), `—` (10) y `.` (3), y ninguna es
  una respuesta a dos opciones mal leída. `-` y `–` no aparecen; quedan como variantes de `—`.
- `answer_label` de bot-supervisor sigue sin los separadores en `67af841` (solo cambió su plan,
  `bfb574b`). El Concern de dependencia ya lo cubre: REQ-5 no cierra hasta que eso mergee.

### Cambios concretos al spec (saldo de palabras: 0)
1. Encabezado: «Diseño: `fable-respuesta-spec.md` y `fable-respuesta-spec-2.md`; concilio: …» (+2).
2. REQ-7: «…con `decisión:` de cuerpo `anulada: <motivo>` e ignora las respuestas posteriores;
   queda cerrada.» en lugar de «; queda cerrada aunque llegue otra respuesta.» (+1). El
   escenario ya dice que sigue cerrada; faltaba que el orquestador no aplica la respuesta tardía.
3. Escenario de REQ-6: «WHEN llega `b` por la pestaña o por `Re:`» en lugar de «WHEN Denis dice
   `b` en la pestaña» (+2). El orden que deja un conflicto visible en el panel es el segundo
   (`decisión:` aplicada y después un `Re:` distinto), y hoy no está.
4. Concerns: «no conoce `definitiva:` ni `anulada:`» en lugar de «ignora `definitiva:` y
   `anulada:`» (+1): `anulada:` la manda el orquestador, no la recibe.
5. Concerns: sacar «; leer la transcripción cerraría de más» (−6). Es el motivo de una
   alternativa descartada y ya está en `fable-respuesta-spec.md`.

### Para el plan, sin texto en el spec
- La `decisión:` que el supervisor se manda tras `orca search` (paso 3) también empieza con el
  rótulo; si no, choca por texto con la del orquestador (Antigravity 5).
- Tests de REQ-6 en los dos órdenes (Codex 1).
- Cancelar la confirmación de "Ya resuelta" en un conflicto (Codex 7): el escenario salió del
  spec por el límite; que quede como test.
