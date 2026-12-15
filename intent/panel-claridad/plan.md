# Plan: claridad del panel Supervisar (desde spec.md 2026-12-15 e intent.md 2026-12-14)
Estado: borrador

Base: `feat/panel-claridad` con `main` integrado (`dbeb79b`, trae `fix-bot-timeout-2`).

## Archivos que cambian
Existentes, bajo `supervisar-orca/`.
- `src/protocol.ts`: `BotStatus.thresholdMinutes: number`; `ConflictAnswer.label: string | null`;
  salida de `responder`: `{ ok: true } | { ok: false; uncertain: true; message: string }`.
- `src/bot-worker.ts`: el estado del bot lleva el umbral vigente.
- `src/worker.ts`: `responder` devuelve `uncertain` cuando la entrega quedó incierta (una
  respuesta, no "Ya resuelta") y no lanza `timeout` para un envío que seguro no salió.
- `src/fuentes.ts`: el puente de Python carga la copia de `estado` y anota cada respuesta de un
  conflicto con `answer_label`, sin tocar `estado` (REQ-14 de RDP).
- `src/panel.tsx`: todo lo visible.
- `src/panel.check.ts`: nuevos `incierta`, `cerrada-afuera` y `bot-pendientes`; el resto al día.
- `test/worker.test.ts`, `test/bot.test.ts`, `test/panel.test.tsx`; `README.md:72-76`.

## Tests a escribir
| Test (comportamiento observable) | REQ |
| --- | --- |
| "Ya resuelta": consecuencia y "Sacar sin avisar"; cancelar no envía | 1 |
| Aviso de envío entre datos y opciones, con destino y posición | 2 |
| Toque a menos de 1 s de avanzar: no envía; a 1 s, sí | 2 |
| Opciones como botones, texto literal, ★, grupo con nombre accesible | 3 |
| Fila de dos líneas | 4 |
| ≤200 de una línea: título entero sin repetir; 300 sin punto: 200 en palabra; multilínea: primera línea | 5 |
| Modo apagado: nada del bot arriba; plegable abajo con `Switch` y umbral 0 y 10 | 6 |
| Modo encendido: "Volví" lo apaga; su error, arriba | 6 |
| `bot-worker` informa el umbral, también el por defecto | 6 |
| Pendientes en un aviso; abre la pregunta si está, si no, motivo; "Reintentar" | 7 |
| Reinicio: tooltip y aviso de pedido o de falla | 8 |
| Opción tocada (aun igual al borrador) dice "Enviando…", habilitada, sin segundo envío; el pie no | 9 |
| Incierto o `timeout`: "Puede que haya llegado", borrador y pestaña; falla: "No se envió" | 10 |
| `worker`: `uncertain` solo en respuestas inciertas | 10 |
| Cerrada afuera: aviso con borrador hasta cerrarlo; con error o envío propio, nada | 11 |
| La más vieja en el último proyecto: su grupo primero, "i / n" igual | 12 |
| `fuentes` anota `label` como `estado` (rótulo, separador, texto, ambiguo) | 13 |
| Conflicto: quién eligió cada opción; las sin rótulo, aparte | 13 |
| "sí↵pero" → "sí pero"; "a  b" igual; contador en 450, no en 449 | 14 |
| Sin pestaña: deshabilitado con "Pestaña cerrada" | 15 |

El de "sí↵pero" se escribe primero y se ve fallar con el código de hoy (6.3).

## Orden de trabajo
### Tarea 1: contrato del worker (REQ-6, REQ-10, REQ-13)
Los cuatro archivos del worker y sus tests, con el contrato de arriba; el panel solo compila.

### Tarea 2: detalle y envío (REQ-1, 2, 3, 5, 9, 10, 11, 13, 14, 15)
`panel.tsx` y su test. El nombre del grupo va en un componente que acepte `label` (`Stack` no).
Si un `Button` no hace salto de línea, las opciones siguen en filas (REQ-3, Concerns).

### Tarea 3: lista y bot (REQ-4, 6, 7, 8, 12)
`panel.tsx`, su test y `README.md`. "Reintentar" va fuera de la fila (`ListItem` con `onPress`
no admite controles).

### Tarea 4: escenarios
`panel.check.ts` con los escenarios de arriba; `orca plugin test . --json` y
`orca plugin check . --json` en verde.

En serie: 2 y 3 escriben el mismo archivo y 2 usa el contrato de 1. Nombres inventados (repo público).

## Riesgos
- Doble toque: la guarda de 1 s (REQ-2) y la opción habilitada (REQ-9) se prueban juntas.
- El handler `bot` cambió con `fix-bot-timeout-2` (compuerta de 12 s, tope de 20 s): la tarea 1
  agrega el umbral sin tocar esos tiempos.
- `responder` cambia de forma; el bot no pasa por el handler, sino por la función compartida.

## Prueba
- Por tarea: el worker corre la suite; yo leo el diff y la repito (8.2).
- Al terminar: agente adversario en contexto nuevo (6.4), `/code-review medium main...feat/panel-claridad`
  y `/pr-review-toolkit:review-pr tests errors comments types`.
- Capturas `orca plugin shot . --scenario <s> --theme dark --width 390` de `lista`, `detalle`,
  `conflicto`, `vacio`, `error`, `modo-fuera`, `incierta` y `bot-pendientes`: Denis minimiza Orca.
- Fable repite la crítica; después, prueba final y prueba manual de Denis.
