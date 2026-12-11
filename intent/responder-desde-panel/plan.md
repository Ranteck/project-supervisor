# Plan: responder desde el panel (desde spec.md 2026-12-11 e intent.md 2026-12-11)
Estado: borrador

## Archivos que cambian
Existentes (verificados):
- `supervisar/skills/supervisar/scripts/estado`: `fields()` corta opciones; `questions()` filtra.
- `supervisar/tests/test_estado.py`.
- `supervisar-orca/src/protocol.ts`, `fuentes.ts` (parseo de preguntas, `withTemporaryTerminal`),
  `worker.ts` (handlers), `panel.tsx` (rediseño), `vigia-worker.ts` (barra de estado).
- `supervisar-orca/test/worker.test.ts`, `panel.test.tsx`, `vigia-worker.test.ts`,
  `test/fixtures/estado.json`.
- `supervisar-orca/README.md` (comportamiento y permisos), `orca-plugin.json` solo si
  `terminal.focus` pide una capacidad nueva.
Nuevos: ninguno.

## Contratos fijos entre pasos
- Fila de pregunta de `estado --json`: se agregan `options: list[str]` (una por opción, en lugar
  del string), `context: str` (vacío si no hay) y `terminal: str | null` (pestaña viva del
  remitente). El texto del supervisor sigue mostrando `a) … · b) …`.
- Pedidos del panel al worker: `responder` con `{ project, msg_id, action: 'reply' | 'resuelta',
  body? }` → `{ ok: true }` o error con `code` y mensaje; `ir-a-pestana` con `{ terminal }` →
  `{ focused }`.
- "Ya resuelta" = `orca orchestration send --to run:<supervisor> --subject "decisión: <msg_id>"
  --body "ya resuelta (panel)"`; responder = `orca orchestration reply --id <msg_id> --body …`.

## Tests a escribir
| Test (comportamiento observable) | REQ |
| --- | --- |
| `estado` devuelve todas las opciones separadas por ` · ` y el contexto (escrito antes del arreglo; falla por el bug) | REQ-2 |
| `estado` excluye la pregunta de un run reemplazado y conserva la del nuevo | REQ-1 |
| `estado` excluye `orq-?` con pestaña cerrada y conserva `orq-?` con pestaña viva | REQ-1 |
| una `decisión:` de otro remitente cierra la pregunta en `estado` (texto y JSON) | REQ-7, REQ-11 |
| `responder` relee y rechaza si ya no está abierta, sin correr comandos | REQ-8 |
| `reply` exitoso: la pregunta no vuelve en la próxima vista aunque `estado` la siga trayendo; falla: error con código y sigue | REQ-5, REQ-8 |
| `resuelta` manda `decisión:` al run del supervisor y nada al orquestador | REQ-7 |
| texto libre con caracteres de control o sobre el tope se rechaza | REQ-6 |
| un evento de log por envío con `msg_id`, acción, resultado y código, sin el texto | REQ-12 |
| panel: "Te esperan N", estado vacío único, sin proyectos vacíos | REQ-3 |
| barra con el mismo número y oculta en cero | REQ-3 |
| panel: proyectos plegables con contador, filas de una línea, una expandida | REQ-4 |
| panel: expandida muestra texto, contexto, orquestador, opciones y "Enviar" | REQ-5 |
| panel: controles deshabilitados al enviar; con error, texto conservado | REQ-8 |
| panel: "Ir a la pestaña" deshabilitado sin `terminal` | REQ-9 |
| panel: conflictos y caídos como filas compactas del proyecto | REQ-10 |

## Orden de trabajo
Los pasos 1, 2 y 3 corren en paralelo con los contratos de arriba; cada uno en su worktree.
1. `estado`: test del bug de opciones (6.3) y arreglo; exclusiones de REQ-1; campos `context` y
   `terminal`. REQ-1, REQ-2, REQ-7 (lectura), REQ-11.
2. Worker y protocolo: parseo de los campos nuevos (con la fixture), handlers `responder` e
   `ir-a-pestana` sobre `withTemporaryTerminal`, relectura previa, validación del texto, filtro
   del `msg_id` enviado, log. Primero comprobar a mano que `reply` funciona desde una terminal
   temporal y qué capacidad pide `terminal.focus`. REQ-5 a REQ-9, REQ-12.
3. Panel y barra: rediseño de `panel.tsx` según el boceto de Fable (Collapsible por proyecto con
   `persist: 'plugin'`, filas expandibles, `RadioGroup` + "Enviar", "Otra respuesta", "Ya
   resuelta", "Ir a la pestaña"), barra oculta en cero, README. REQ-3, REQ-4, REQ-5, REQ-8 a
   REQ-10.
4. Integración en `feat/responder-desde-panel`, suites completas y concilio (6.4) sobre el
   envío y las exclusiones.

## Riesgos
- `reply` desde una terminal temporal puede no valer como el del supervisor: se verifica al
  empezar el paso 2; si falla, se frena y se pregunta.
- `terminal.focus` puede pedir un permiso nuevo: queda esperando tu OK en Orca.
- Cambiar `options` a lista rompe a quien lea el string (`fuentes.ts`, vigía): lo cubren los tests
  de los pasos 2 y 3.
- REQ-1 oculta preguntas de runs paralelos a propósito sobre el mismo intent.

## Prueba
- `python3 -m unittest discover -s supervisar/tests` en verde.
- En `supervisar-orca/`: `orca plugin test . --json` y `orca plugin check . --json` en verde.
- Manual en Orca, instalando el plugin desde el worktree (con tu OK): abre compacto con el número
  real; una pregunta de un run de prueba se responde con opción y con texto y llega como `Re:`;
  "Ya resuelta" la saca también del resumen del supervisor; "Ir a la pestaña" enfoca la pestaña.
