# Revisión cruzada del menú de canales · Fase 2

Astra · `gpt-6.3-astra` · effort `max`

## 1. Apagar el bot puede disparar las atrasadas de Telegram

Denis condicionó el envío de anteriores a su elección (`relevamiento.md:16-19`, `msg_a79e72f76052`). Fable mantiene la ruta y propone versionar el latido (`diseno-fable.md:6-9,54`). El lector actual reconoce `telegram` solo y publica toda abierta sin marca, sin consultar la activación (`supervisar/skills/supervisar/scripts/telegram:483-487,610-629`).

**Comprobación realizada.** Ejecuté `proyectar` con una abierta anterior, el mismo mapa en memoria y la API simulada. Con `bot telegram` hubo cero envíos. Al apagar únicamente el bot y quedar `telegram`, hubo un `sendMessage` de esa anterior. El latido detectaría la versión vieja sin impedir ese envío.

**Cambio propuesto.** Separar el estado nuevo y dejar el selector antiguo en `panel` para los emisores que lo leen (`diseno-astra.md:7-9`). Verificar la actualización conjunta antes de habilitar el menú. Repetir la transición con el lector anterior y exigir cero envíos.

## 2. Un «Sí» debe pertenecer a una activación concreta

Los interruptores son independientes y Denis decide sobre las anteriores al prender cada canal (`relevamiento.md:13-19`). Fable divide elección y autorización entre dos archivos. Su orden `canal prender <c> --anteriores` identifica solo el canal (`diseno-fable.md:6,13,25`). El escritor viejo reemplaza únicamente `canal` (`supervisar/skills/supervisar/scripts/canal:85-103`).

Un «Sí» tardío podría volver a prender Telegram o liberar otro lote. Por ejemplo, si el escritor anterior pasa de Telegram a panel y de vuelta a Telegram entre lecturas, el «Sí» previo sigue en `activacion.json`. El `flock` nuevo no cubre a ese escritor ni hace atómicos dos reemplazos. Además, un booleano confunde «No» con silencio al reiniciar.

**Cambio y prueba.** Guardar juntos activos, identificador de activación por canal y decisión pendiente, sí o no. Confirmar solo la activación vigente y pendiente, sin prender nada (`diseno-astra.md:15,23`). Demorar el botón de Telegram, apagar desde el panel y tocarlo. Repetir tras reactivar y elegir No. En ambos casos debe conservarse la elección sin enviar atrasadas, incluso tras reiniciar. Una pregunta nueva debe llegar durante la segunda activación.

## 3. Un envío sin confirmar puede estar en camino

Reactivar debe evitar acumulaciones (`../intent.md:9-11,18-19`). Fable cuenta los envíos inciertos como no enviados (`diseno-fable.md:31,51`). El relé guarda la marca antes del envío y también declara incertidumbre si tras diez minutos falta el ítem vinculado (`supervisar-orca/src/bot-worker.ts:432-434,613-625`, `supervisar-orca/src/bot.ts:27-28`). Cada encargo pide crear un ítem nuevo (`supervisar-orca/src/bot.ts:141`).

**Riesgo y prueba.** Simular que Orca acepta el encargo, pierde el acuse y demora el ítem. Apagar, reactivar, elegir Sí y recién después mostrar el ítem original. Debe haber un solo encargo y una única respuesta posible. Conservar la marca y el chat para conciliar, retirar el aviso viejo y excluir intentos inciertos del reenvío masivo (`diseno-astra.md:29-31`).
