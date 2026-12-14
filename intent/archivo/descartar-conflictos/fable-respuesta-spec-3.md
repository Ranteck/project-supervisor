# Respuesta de Fable: "Ir a la pestaña" en el detalle de un conflicto

Sí, cambia REQ-4. Tu elección va bien, con una corrección: las salidas son dos, no tres. La
pestaña no es una salida.

## Por qué
Con REQ-6, cuando el orquestador pregunta en su pestaña cuál vale, el conflicto ya fue
reemplazado por una pregunta normal. Entonces un conflicto que sigue a la vista en el panel es
uno por el que el orquestador no está preguntando: lo da por resuelto (este caso: retiró la
pregunta) o todavía no lo procesó. Ir a la pestaña no encuentra nada esperando, que es lo que
describe Denis. La única excepción es un orquestador con reglas viejas, y ahí también alcanza con
responder en el panel.

- El aviso no manda a la pestaña. Dice las dos salidas: elegir la que vale (opción o texto, sale
  como definitiva) o "Ya resuelta".
- "Ir a la pestaña" se queda donde está en una pregunta normal, como botón secundario del
  encabezado, para mirar el contexto del orquestador. Sacarlo sería un caso especial más y es la
  única forma de llegar a la pestaña desde el panel.
- La forma más simple no es un orden de botones nuevo: el detalle de un conflicto es el de una
  pregunta normal más el bloque con las respuestas. En `panel.tsx` eso borra casos especiales (el
  botón sólido `tabButton(true)`, el pie oculto y el ternario que reemplaza las opciones por el
  bloque del conflicto) en vez de sumar otros.

## Cambios al spec (queda en 650 palabras, contado sobre una copia)
1. REQ-4 (reemplaza): «MUST: el detalle de un conflicto es el de una pregunta normal más las
   respuestas en desacuerdo, con su origen cuando se conoce; el aviso dice qué hacer ahí y no
   manda a la pestaña. Origen: Problema, "Puedo ir a la pestaña solamente".» (+5)
2. Concerns, primer punto: sacar «(hoy "sin reemplaza a")» (−4). Ya está en `concilio-spec.md`.

No vuelve al concilio: es redacción y disposición de REQ-4, sin contrato nuevo.

## Para el plan
- Texto del aviso, como punto de partida: «Tocá la respuesta que vale o escribí otra: le llega al
  orquestador como definitiva. Si ya está resuelto, "Ya resuelta" lo saca de acá sin avisarle.»
- Test en `panel.test.tsx`: en un conflicto están las opciones, el campo y "Ya resuelta"; el
  aviso no nombra la pestaña; "Ir a la pestaña" es el botón secundario del encabezado.

## El caso de la captura (`msg_ecf35103f48e`)
Con REQ-7 deja de ser conflicto y sale solo. Hoy Denis no tiene nada que hacer ahí: el
orquestador retiró la pregunta. Sigue en el panel hasta que esta feature se instale o
`orq-bot-supervisor` cierre su trabajo.
