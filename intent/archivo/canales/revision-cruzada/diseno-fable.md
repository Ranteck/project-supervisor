# Diseño de Fable: canales
Modelo `claude-fable-5-2`, effort max, 2026-12-16

**Principio:** la elección decide quién *avisa*. Mostrar la pregunta, recibir respuestas y cerrar lo
publicado no dependen de ella.

## 1. Dónde vive
- **Opciones:** archivo global; por proyecto, junto a `run`; storage o ajustes del plugin.
- **Elección:** global: `~/.local/state/supervisar/canal` con una palabra, `panel`, `bot` o
  `telegram`. Sin archivo rige `panel`. Con otro contenido nadie avisa, y el panel y el supervisor
  lo advierten.
- **Motivo:** "si estoy afuera" describe a Denis, no a un proyecto: así no lo repite en cada
  supervisor.
- **Riesgo:** un supervisor cambia el canal de todos los proyectos; su confirmación lo dice.

## 2. Quién la escribe
- **Opciones:** que el modelo edite el archivo; un mensaje de Orca; un script.
- **Elección:** script `canal` en la skill, único escritor. `canal bot` valida, escribe de forma
  atómica y muestra anterior → nuevo; sin argumentos, dice el vigente y si entrega. El supervisor
  cambia el canal solo si Denis nombra uno; "el bot" es el de Orca.
- **Motivo:** valida el código, no el modelo.
- **Riesgo:** entender mal el pedido; por eso confirma el canal.

## 3. Cómo la leen
- **Opciones:** dentro de `estado --json`; vigilar el archivo; leerlo en cada ciclo.
- **Elección:** en cada ciclo y otra vez antes de cada envío. El plugin no necesita terminal:
  `fuentes.ts` ya usa `node:fs/promises`.
- **Motivo:** `estado` es por proyecto y puede fallar; el canal es global.
- **Riesgos:** Telegram publica por tres caminos (`telegram:621`, `:653`, `:769`): el filtro va en
  el envío (`:525`), y otro en su aviso de error de lectura (`:761`). El plugin lee por eventos: con
  otro canal y preguntas abiertas, debe releer cada minuto para ver el cambio.

## 4. Umbral y «Fuera de la PC»
- **Opciones:** subordinarlos al canal; que el interruptor escriba el canal; quitarlos.
- **Elección:** quitar los dos, no el umbral del vigía.
- **Motivo:** deciden lo mismo que el canal: con `bot` y umbral 10, una pregunta pasa 10 minutos sin
  avisar.
- **Riesgo:** las marcas guardadas con disparador `fuera` o `umbral` deben seguir leyéndose o el
  plugin las da por corruptas (`bot-worker.ts:52`).

## 5. Al cambiar de canal
- **Opciones:** retirar lo enviado al anterior; avisar en el nuevo solo las futuras, o todas
  las abiertas.
- **Elección:** todas las abiertas, una vez por canal. Lo enviado al anterior se
  responde y se cierra ahí.
- **Motivo:** lo habitual es salir con preguntas pendientes. Retirar mensajes puede perder un toque
  en camino y, en el bot, cuesta un despertar por ítem.
- **Riesgo:** una pregunta queda en dos chats; vale la primera respuesta válida, como hoy.

## 6. Panel y canal caído
- **Opciones:** ignorarlo; cambiar solo de canal (fuera de alcance); advertir.
- **Elección:** advertir. El panel dice "Avisos por: …". Telegram marca un `latido` tras
  cada ciclo sin errores de su API; a los 3 minutos sin latido, el panel y `canal` dicen que no
  entrega. Para el bot, `canal` busca un Inicio abierto y el panel conserva sus avisos de envío
  sin confirmar, ocultos con otro canal.
- **Motivo:** hoy el servicio de Telegram está parado: "usá Telegram" debe decirlo.
- **Riesgos:** la CLI de Orca no informa si el celular perdió conexión. Con otro `botName`, `canal`
  da falsa alarma.

## 7. Push del supervisor
- **Opciones:** cuarto canal; dejarlo; quitarlo de las preguntas.
- **Elección:** quitarlo de las preguntas y dejarlo como alarma si llega una y el canal elegido no
  entrega. El de `cierre:` sigue igual.
- **Motivo:** hoy suena con cualquier canal.
- **Falta en el relevamiento:** `AskUserQuestion` también empuja al celular
  (`inputNeededNotifEnabled` activo en los dos perfiles), y Denis pidió hoy mostrar así todas las
  preguntas. Además espera respuesta: si contesta por Telegram, el supervisor queda trabado.
  Propongo diálogo solo con `panel`.

## Decide Denis
1. Diálogo solo con `panel`: cambia lo que pidió hoy, y ahí aún puede sonar el celular. Lo estricto
   es no usarlo para preguntas de orquestadores.
2. Desaparecen «Fuera de la PC» y «Volví», aprobados en `panel-claridad`.
3. Si sale sin elegir y el supervisor no responde (cuota, Remote Control), no puede cambiar. ¿Lo
   acepta, o Telegram admite `/canal`?

## Requisitos propuestos
- REQ-1: nombrar un canal en el chat del supervisor lo elige para todos los proyectos, con
  confirmación.
- REQ-2: una pregunta nueva avisa solo por el canal elegido; panel y chat la muestran igual.
- REQ-3: sin elección, ni el bot ni Telegram mandan nada.
- REQ-4: en un minuto, las abiertas empiezan a llegar al canal nuevo, una vez por canal, y el
  anterior calla (el bot puede esperar el reinicio de su Inicio).
- REQ-5: lo enviado al canal anterior se responde y se cierra ahí.
- REQ-6: el panel muestra el canal y advierte si es inválido o no entrega.
- REQ-7: elegir un canal caído lo guarda y lo advierte; si cae después, la próxima
  pregunta dispara la alarma. Nunca cambia solo.
- REQ-8: no quedan umbral del bot ni interruptor; actualizar no reenvía lo enviado.
- REQ-9: con `bot` o `telegram`, el supervisor no abre diálogos ni manda push por preguntas, salvo la
  alarma.
- REQ-10: los README traen el uso recomendado de cada canal y cómo actualizar skill, plugin y
  servicio: el que falte sigue mandando todo.
- Enmienda: REQ-1 y REQ-10 de `intent/telegram/spec.md` rigen solo con `telegram` elegido.
