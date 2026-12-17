# Canales · Diseño independiente de Astra · Fase 1

Modelo `gpt-6.3-astra` · effort `max`

## 1. Una elección por usuario y máquina

Frente a guardarla junto a cada `supervisar/run` o en el plugin, elijo `~/.config/supervisar/canal`. Denis cambia de contexto para todos sus proyectos. Ambos perfiles y el servicio comparten la elección incluso con Orca cerrado. La CLI de Orca no permite escribir en el storage del plugin.

Archivo regular propio 0600 en directorio propio 0700, sin enlaces. Una línea ASCII exacta (`panel`, `bot` o `telegram`, seguida de LF). Si falta el archivo, rige el panel. Solo el servicio lee las credenciales de Telegram. Ante permisos inseguros, error de lectura o contenido inválido, bloquear avisos externos, mostrar el problema y registrar solo operación y código. Releer en el próximo ciclo. El riesgo de reutilizar el último valor es avisar por un canal descartado.

## 2. Del chat al archivo

Prefiero un comando de la skill a que cada supervisor improvise la escritura. Ante «usá el bot» o «estoy usando el bot», cualquier supervisor ejecuta `python3 <skill>/scripts/canal bot`. Admite también `panel` y `telegram`. Sin argumento consulta. Solo una indicación directa de Denis autoriza el cambio. Pedir aclaración ante dudas. Inferir la elección de «estoy afuera» o texto citado activaría Telegram por error.

Validar antes de escribir, reemplazar atómicamente desde un temporal privado contiguo y confirmar en el chat el valor releído y su alcance global. Si falla el reemplazo, queda la elección anterior. Entre pedidos simultáneos gana el último reemplazo. Guardar la preferencia no acredita entrega.

## 3. Autorizar cada publicación

Filtrar `estado --json` ocultaría preguntas y simularía cierres. Mantengo su contrato. El worker local lee el archivo al arrancar y en cada actualización, incluso sin proyectos, con `node:fs/promises` (`fuentes.ts:2`). Conserva eventos y sondeo por minuto mientras haya abiertas o marcas, incluso con el panel cerrado y otro canal elegido. Telegram lee con Python en cada ciclo de 30 segundos y proyección parcial, sin depender del plugin.

Cada emisor verifica que siga elegido al iniciar cada aviso nuevo. Relee tras las esperas, dentro del Python del `handoff --chat` y justo antes de la petición HTTP tras `retry_after`. Incluye reintentos, reposición de mensajes y reproyección por «Más» o respuesta (`telegram:446–538,600–653`). Si cambió la elección, omitir sin crear marcas ni consumir reintentos o cupo. Solo si está elegido, Telegram anuncia caídas de Orca. Un envío ya iniciado puede llegar después del cambio.

## 4. Controles anteriores

Convertir «Fuera de la PC» en selector competiría con el chat. Retirar interruptor, «Volví», resumen y `botThresholdMinutes`. Ignorar `bot:away` y el umbral anterior. El bot elegido envía en el primer ciclo apto, sin esperar por antigüedad. Conservar nombre del bot, rotación segura y umbral del vigía. Reintentar o reiniciar exige bot elegido, también en el worker. Seguir leyendo marcas históricas `fuera` y `umbral` (`bot-worker.ts:46–70`). Rechazarlas rompería la asociación con respuestas pendientes.

## 5. Preguntas que atraviesan un cambio

Un corte por fecha dejaría pendientes en la PC al salir. El nuevo canal publica las abiertas que aún no tenga, respetando las marcas, ítems y mapa existentes. Así interpreto «cada pregunta abierta» del intent Telegram mientras esté elegido. Al cambiar expresamente, Denis puede recibir un aviso de la misma pendiente en cada destino. Volver conserva la deduplicación.

El canal anterior sigue atendiendo respuestas, «Más», ediciones y cierres de ítems existentes, sin publicar preguntas nuevas. Verificar identidad, proyecto, `msg_id`, vigencia y opciones contra estado fresco. Respuestas simultáneas distintas conservan el protocolo de conflicto y decisión definitiva. Cambiar de canal no habilita repetir un envío sin confirmar.

## 6. Panel y disponibilidad

Prefiero informar la falla a cambiar de canal automáticamente. Al abrir o actualizar, mostrar todas las preguntas, contador, controles de respuesta, canal elegido y hora de lectura. Distinguir panel por defecto de elección ilegible. Para bot, consultar Inicio y distinguir «sin chat» de consulta fallida. Para Telegram, consultar `systemctl --user is-active supervisar-telegram.service` con tiempo acotado. Mostrar detenido o fallido si consta, «sin verificar» si falta evidencia. Una unidad activa tampoco garantiza entrega. Mantener la elección y retomar pendientes al recuperarse.

## 7. PushNotification

Es un aviso adicional, incompatible incluso con panel. Eliminarlo para `pregunta:` en las tres modalidades (`supervisar/skills/supervisar/SKILL.md:36–55`). Conservarlo para `cierre:`. El chat sigue conciliando, recibe respuestas y lista preguntas a pedido. Anunciarlas espontáneamente allí duplicaría el canal.

## Requisitos observables para el spec

- **R1.** Con dos proyectos y ambos perfiles, sin elección se ven todas en el panel y no hay avisos externos. La elección persiste tras reiniciar. Un valor inválido o escritura fallida se informa.
- **R2.** Con ambos emisores activos, verificar para cada elección que solo el destino elegido recibe preguntas, incluso con ajustes heredados. Cero push de preguntas y push de cierre intacto.
- **R3.** Cambiar durante un lote, espera HTTP y reintento manual. Ninguna publicación iniciada después sale por el anterior, tampoco desde una actualización parcial.
- **R4.** Probar bot → Telegram → bot con una abierta y otra resuelta. La abierta aparece una vez por destino y admite respuesta desde el mensaje original. La resuelta no reaparece.
- **R5.** Con servicio parado o bot sin Inicio, el panel permite responder. Al recuperar, solo se anuncian pendientes válidas. Ningún secreto aparece en salida ni logs.
- **R6.** Los README explican alcance, usos recomendados y actualización conjunta de skill, plugin y servicio. Versiones anteriores pueden seguir enviando por fuera de la elección.
