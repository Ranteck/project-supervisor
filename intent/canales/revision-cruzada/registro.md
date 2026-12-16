# Registro de la revisión cruzada (8.4) · canales

- **Arquitecto principal:** Fable, `claude-fable-5-2`, effort `max` → `diseno-fable.md`.
- **Segundo arquitecto:** Astra, `gpt-6.3-astra` en Codex, effort `max` → `diseno-astra.md`
  (fase 1, independiente).
- **Fase 2 (comparación y hasta tres objeciones): no se hizo.** Codex quedó sin cuota hasta el
  2026-12-19 09:41. Denis eligió seguir solo con Fable y poder aceptar el spec sin ella
  (`msg_da62a2e197f6`, b: "en este caso se usa solo fable"). Tampoco hubo respuesta de Fable a
  objeciones.

## Coincidencias
Elección global en un archivo con una palabra, escrito solo por un script `canal` que valida;
sin archivo rige `panel`; el plugin y Telegram la releen en cada ciclo y antes de cada envío; se
quitan umbral del bot y «Fuera de la PC» y se siguen leyendo las marcas viejas; al cambiar, el
nuevo canal recibe las abiertas una vez y lo ya enviado se responde donde está; advertir un canal
caído sin cambiar solo; push quitado para preguntas y conservado para `cierre:`.

## Diferencias (sin resolver por objeción; rige Fable como principal)
| Punto | Fable | Astra |
| --- | --- | --- |
| Ruta | `~/.local/state/supervisar/canal` | `~/.config/supervisar/canal`, 0600 en dir 0700, sin enlaces |
| Telegram entrega | latido tras cada ciclo sano; 3 min sin latido = no entrega | `systemctl --user is-active` con tiempo acotado; «sin verificar» si falta evidencia |
| Push | alarma si llega una pregunta y el canal no entrega | sin push por preguntas en ningún caso |
| Diálogo del supervisor | solo con `panel` | no anuncia preguntas espontáneamente en el chat |

Las de ruta y latido se resuelven en el plan. Push y diálogo pasaron a Denis: diálogo solo con
`panel` (`msg_37c98759a98e`, a); la alarma queda como REQ-11 a confirmar al aprobar el spec.

## Decisiones de Denis tomadas en la revisión
- Se quitan «Fuera de la PC», «Volví» y el umbral del bot (`msg_39aab45872af`, a).
- Telegram suma `/canal` (`msg_e471d79267a7`, b).
- Enmienda de `intent/telegram`: aprobada y aplicada (`msg_0b6ad6758e46`, a).
