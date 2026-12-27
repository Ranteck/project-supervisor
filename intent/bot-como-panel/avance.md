# Avance: bot-como-panel

## 2026-12-27 · traspaso · sesión e582b598-93a5-400d-85a8-f8cf41b20c19

**Hecho:** intent aceptado por Denis en el bot (`msg_a9bd9021c679`, a; respuesta `msg_d3d3b83f514b`,
canal `bot`). Relevamiento de Orca 1.4.323 en `relevamiento.md`. `spec.md` en borrador, sin mandar a
aprobar.

**Decisiones del orquestador (técnicas, van en el spec):**
- La explicación va en el comentario del ítem y el proyecto dentro de la pregunta: la tarjeta de Orca
  no muestra el comentario.
- El tope real de la pregunta es 500 caracteres; los 140 son un consejo de Orca. El título del ítem
  tiene tope de 200, así que deja de ser igual a la pregunta. `matchesPublication` compara
  `made.title` con la pregunta: hay que cuidar los ítems viejos.
- El bot sigue cerrando el ítem al recibir la respuesta y el plugin lo reabre si no se pudo entregar.
  Orca pide dos pasos: `in-progress` y después `needs-you`.
- El texto libre llega como en el panel. Los frenos ya comparan con `_etiqueta_estricta`
  (`control.py`), que no acepta un comentario agregado.

**Condición de Denis después de aprobar** (`msg_e37684fc81e5`, ítem 93, evento e500 comprobado):
«También revisa que siga funcionando las preguntas como está ahora, sino voy por telegram». Está en
REQ-11, y su caso (comentar un ítem cerrado) en REQ-12. No obliga a enmendar el intent.

**Descartado:**
- Enlaces `orca://`: el ítem no los abre y no llevan a una pestaña.
- Copiar el criterio de Telegram: con opciones, también rechaza el texto propio.
- Mandar el correo al bot en nombre del orquestador para que su fila abra la pestaña: cambia quién
  figura como remitente.

**Abierto:**
- `msg_90538eb6f663`: Denis prueba en el celular la fila «Ir a la pestaña» del ítem 97. El supervisor
  pasa las capturas. Define REQ-10.
- El spec tiene unas 750 palabras; conviene recortarlo antes de mandarlo.

**Lo próximo:** con la respuesta, cerrar REQ-10, sacar «pendiente», mandar el spec como `pregunta:` y,
aceptado, escribir el plan con `superpowers:writing-plans`. Para el plan: cómo crea el plugin el
despacho desde su terminal temporal (el run queda atado a quien lo coordina: a otra terminal con run
propio le dio `consumer_fenced`; sin probar con una sin run), y que `estado` no cuente esas tareas.

**De la prueba, para limpiar después de la respuesta:** ítem 97 (lo cierra el bot al contestarlo),
pestañas «PRUEBA llegaste» (`term_ce81e055-773e-4577-9f49-a6219ad45009`) y «prueba-coord»
(`term_2a667054-3ac0-468e-8f66-dc50c824cd5f`), runs descartables `run_275091f8686d` y
`run_e790ddbffac2`, y la copia del código de Orca en `/tmp/orca-src-dcWv/orca`.

## 2026-12-27 · retomado · sesión 6a2e3c24-5504-46e4-bfcc-f311eec22408

- Caso nuevo (`msg_c8fdb1417c88`): lo que pasa con un comentario en un ítem cerrado depende hoy de lo
  que decida el bot, y Denis no sabe a quién le escribe. REQ-12 pide siempre el mismo aviso y REQ-13,
  nuevo, que el ítem diga quién recibe la respuesta. No obliga a enmendar el intent.
- El motivo de que el bot siga cerrando el ítem al recibir la respuesta, que salió del spec al
  recortarlo: cerrarlo recién al confirmar gastaría un turno más del bot por pregunta.
- Enfoques descartados, que también salieron del spec: poner todo en la descripción (Orca la pliega y
  no marca la recomendada) y poner la explicación en la pregunta (alarga mucho la tarjeta).
- El spec se recortó a 650 palabras o menos.
- Respuesta a `msg_90538eb6f663`: «a) Esto pasó. […] me mandó a la terminal. No sé si eso está bien o
  no». La fila sirve y REQ-10 queda cerrado. Caer en la terminal es lo normal; el detalle está en
  `relevamiento.md` y en los Concerns del spec.
- Concern que salió del spec al recortarlo: la fila usa un despacho de Orca ya cerrado, y una versión
  nueva podría cambiarlo.
- Para la prueba en el celular con Denis: tarjeta del chat, fila hacia un orquestador real (terminal y
  «Cambiar al chat») y fila hacia una pestaña dormida.
- Limpieza de la prueba: ítem 97 terminado y las dos pestañas cerradas. Los runs descartables quedan
  sin trabajo pendiente (Orca no los borra). La copia del código de Orca se borra al cerrar el intent.
- Spec aceptado por Denis en el bot (`msg_9d5d094b71df`, a; respuesta `msg_404b40e27b8c`, canal `bot`,
  ítem 99, evento e537). Después comentó el ítem ya cerrado (e540): «Igual no estoy viendo la pestaña ni
  el botón para ir». No cambia la aprobación: el botón todavía no existe, y hay que aclarárselo al
  pedirle el plan. Es otro caso de REQ-12.
