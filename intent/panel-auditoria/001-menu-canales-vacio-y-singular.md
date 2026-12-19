# 001 · Menú de canales: título sin contenido y textos en singular
Estado: aceptado (Denis, 2026-12-19: «Fix them all») · Blocking: ninguno (sin `REQUIRES-APPROVAL`, sin `TOUCHES-DS`)
Origen: auditoría `unslop` 1.0.3 del 2026-12-19 sobre `64512c4`, canon `public-2026.11.06-1`
(índice `2ff9cedd…`), leído por MCP sin verificar con su helper. Hallazgos por criterio; el detector dio 0.

## Problema
1. **XP-33 (importante)** · `supervisar-orca/src/panel.tsx:541`. El título «Acciones» sale siempre, pero su
   único botón aparece solo con el bot prendido. Con el bot apagado queda un título sin nada debajo.
   ```tsx
         <Heading level={2}>Acciones</Heading>
         {isBot && <>
   ```
2. **Texto (menor, sin regla del canon)** · `panel.tsx:527` y `:535`. Con una sola pregunta dice «¿Mandar las 1 anteriores a
   Telegram?» y «1 no se reenviaron»; con el bot, «a Bot de Orca».
   ```tsx
   <Text>{`¿Mandar las ${cantidad === null ? "" : cantidad + " "}anteriores a ${channelLabels[canal]}?`}</Text>
   <Text>{bot.stale.length} no se reenviaron: envío anterior sin confirmar</Text>
   ```

## Resultado
| Caso | Texto |
| --- | --- |
| bot apagado | sin título «Acciones» |
| bot prendido | «Acciones» y su botón, como hoy |
| 1 anterior, Telegram | ¿Mandar la anterior a Telegram? |
| 2 anteriores, bot | ¿Mandar las 2 anteriores al bot de Orca? |
| cantidad desconocida, Telegram | ¿Mandar las anteriores a Telegram? (igual que hoy) |
| 1 sin reenviar | 1 no se reenvió: envío anterior sin confirmar |
| 2 sin reenviar | 2 no se reenviaron: envío anterior sin confirmar (igual que hoy) |

## Convención del repo
Singular y plural con un ternario en el lugar, como `BotPending` (`panel.tsx:423-425`). Sin helper nuevo.

## Pasos
1. En `supervisar-orca/test/panel.test.tsx`, primero los tests (tienen que fallar):
   - nuevo: con `channelView('telegram')` y el menú abierto, no hay `{ type: 'Heading', text: 'Acciones' }`; con
     `channelView('bot')`, sí. Copiar el armado de «menu shows earlier question prompt when two are waiting».
   - nuevo: ese mismo test con `cantidad: 1` espera «¿Mandar la anterior a Telegram?».
   - `:2827`: «a Bot de Orca» pasa a «al bot de Orca». `:2849`: «1 no se reenviaron» pasa a «1 no se reenvió».
     Esos dos asserts fijaban el texto mal escrito; es el único cambio permitido en tests existentes.
2. `panel.tsx:541`: mover `<Heading level={2}>Acciones</Heading>` adentro de `{isBot && <>`, como primer hijo.
3. `panel.tsx:527`:
   ```tsx
   <Text>{`¿Mandar ${cantidad === 1 ? 'la anterior' : `las ${cantidad === null ? '' : cantidad + ' '}anteriores`} ${canal === 'bot' ? 'al bot de Orca' : 'a Telegram'}?`}</Text>
   ```
4. `panel.tsx:535`:
   ```tsx
   <Text>{`${bot.stale.length} no se ${bot.stale.length === 1 ? 'reenvió' : 'reenviaron'}: envío anterior sin confirmar`}</Text>
   ```
5. Volver a fijar `supervisar/orca-catalog.json` (`CLAUDE.md`, «Entrega»).

## No tocar
`channelLabels`, los interruptores, el aviso de error de canales (`:551`), «← Pendientes» (texto aprobado y con
test, R6), el borde de las opciones ni la tarjeta del contexto (aprobados en `panel-claridad` y
`responder-desde-panel`).

## Verificación
- `orca plugin test supervisar-orca`, `orca plugin check supervisar-orca --json` y
  `python3 -B -m unittest discover -s supervisar/tests -p test_catalogo.py`, los tres con salida 0.
- Con la ventana de Orca minimizada, captura del panel con el menú abierto y el bot apagado: no queda un
  título suelto. Los escenarios de `panel.check.ts` no abren el menú: usar `--act` sobre el panel en vivo.

