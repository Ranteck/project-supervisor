# Registro de la revisión cruzada (8.4) · menu-canales

- **Arquitecto principal:** Fable, `claude-fable-5-2`, effort `max` → `diseno-fable.md`,
  `respuesta-fable.md`.
- **Segundo arquitecto:** Astra, `gpt-6.3-astra` en Codex, effort `max` → `diseno-astra.md`
  (fase 1, independiente) y `objeciones-astra.md` (fase 2, tres objeciones).
- Los dos recibieron solo `relevamiento.md`. Fable aceptó las tres objeciones; hallazgos
  `h_08db234809e4`, `h_eaa27e04951c`, `h_4706ee4b3af1` (revisión `r_23583f72f1ee`).

## Decisión resultante
- **Contrato:** `canales.json` (activos, y por activación un id, el instante y `anteriores`
  pendiente/sí/no) es la verdad. Sin él rige la palabra de `canal`; al primer cambio
  `scripts/canal` la importa y deja `panel\n`, para que un bot o Telegram viejos no envíen.
  Todo apagado es válido. El latido de Telegram lleva la versión del contrato.
- **Escritor único:** `scripts/canal`, bajo bloqueo. El menú se lo pide al worker (terminal
  temporal, como `responder`). El chat y `/canal` conservan «usá X» y suman prender o apagar uno.
- **`panel`:** prendido, el supervisor abre el diálogo; el panel siempre muestra todo.
- **Anteriores:** se pregunta donde se prendió; confirmar es una orden aparte que vale solo para la
  activación vigente y pendiente y nunca prende nada; sin respuesta o «No», solo las nuevas, que
  llegan desde la activación sin esperar la decisión.
- **Apagado:** sin envíos, reintentos ni avisos suyos; al reactivar no reaparece ninguno. Un envío
  incierto de una activación anterior se concilia y queda fuera del reenvío del «Sí».
- **Menú:** `IconButton` `more` junto a «Actualizar» abre un bloque con un `Switch` por canal, la
  entrega de cada prendido y la confirmación; solo se suman botones que Denis nombre.
- **Respuestas:** `estado` es la única verdad; cada conector prendido retira lo respondido en su
  ciclo.

## Desacuerdos que quedan (menores; los decide el orquestador)
| Punto | Fable | Astra | Decisión |
| --- | --- | --- | --- |
| Revisión vista en cambios del panel | No hace falta: prender/apagar fija un valor bajo bloqueo | Exigirla y devolver conflicto | Fable: las órdenes fijan un valor absoluto, repetirlas no cambia nada |
| Verificar la actualización conjunta antes de habilitar el menú | No: con `canal` en `panel` nadie viejo envía | Sí | Fable, con el aviso de «Updating together» del README |

## Para Denis
- Si un envío incierto de una activación anterior nunca aparece, esa pregunta no llega al bot
  aunque dijo «Sí». Fable propone una línea en el menú («N no se reenviaron: envío anterior sin
  confirmar») con «Reintentar», el único aviso anterior que volvería.

## Chequeo del constructor (subagente en contexto limpio) · decisiones del orquestador
1. Escritor viejo tras migrar: el `canal` nuevo y el menú advierten si `canal` deja de decir
   `panel` con `canales.json` presente, sin reimportarlo (Astra, fase 1; Fable, respuesta 1).
   Un `canal` viejo más un Telegram viejo a la vez queda cubierto por la actualización conjunta.
2. Canal apagado: lo ya publicado se sigue respondiendo (REQ-14 de `canales`; Fable, punto 5);
   Telegram apagado edita a «Pregunta respondida» sin notificar; fallas solo al log.
3. «Anteriores»: pendiente sin vencimiento mientras la activación siga vigente; el menú la
   muestra y acepta venga de donde venga la activación; un «sí» tardío vale para las que sigan
   abiertas y sean anteriores al corte.
4. Diálogo del supervisor abierto tras responder por otro canal: se acepta con la regla vigente
   de verificar antes de cada `reply`; el supervisor avisa una vez por cada externo que no entrega.
5. Tope de 12 del bot: se respeta; lo que sobra espera el reinicio del chat. «Reintentar» de
   REQ-9 es un pedido explícito de Denis (manda otro encargo, como hoy); la línea se va cuando la
   pregunta cierra, el ítem aparece o el reintento se confirma.

## Revisión de cierre y concilio · decisiones del orquestador
Hallazgos en el registro: `r_22e9be942273`, `r_3415013afdd9` y `r_90fa2cd0938c`.
1. Corte al segundo: Orca emite `created_at` en segundos; con milisegundos, una pregunta del mismo
   segundo de la activación no avisaba nunca. Costo: una de hasta 1 s antes cuenta como nueva.
2. Estado inválido: `canal` sale con 4 y solo `canal <canal>`, que es una elección explícita, lo
   reemplaza. Prender, apagar y «anteriores» lo siguen rechazando.
3. Las anteriores de un canal prendido por chat las pregunta solo el supervisor que lo prendió; si
   lo prendió Telegram, pregunta Telegram, también por el bot.
4. Riesgos aceptados: apagar el bot entre el último chequeo y el envío deja salir ese aviso
   (evitarlo pide un bloqueo compartido con el plugin); si falla solo la escritura del `canal`
   viejo, se informa error con el cambio guardado, y repetirlo lo corrige.
