# Menú de canales · Diseño independiente de Astra

Modelo `gpt-6.3-astra` · effort `max` · fase 1 · 2026-12-17

## 1. Elección global y transición

Una lista en `canal` rompería lectores estrictos (`bot.ts:33`, `scripts/telegram:474`). Elijo `~/.local/state/supervisar/canales.json` privado, versión 2, revisión creciente y mapa de activos limitado a `panel`, `bot`, `telegram`. Cada activación guarda revisión inicial, instante UTC y, en bot y Telegram, decisión sobre anteriores (pendiente, sí o no). Mapa vacío significa cero avisos. Datos inválidos, ilegibles o versión desconocida suspenden avisos con diagnóstico, sin cambiar la elección.

Sin JSON rige la palabra de `canal`, por defecto `panel`. Actualizar juntos ambos perfiles, plugin y servicio, reiniciar y verificar antes de habilitar cambios múltiples. Al primer cambio, guardar atómicamente en JSON la elección previa (sin límite de antigüedad, respetando marcas), dejar `panel\n` en `canal` para silenciar emisores externos que leen esa palabra y aplicar el cambio. Si se interrumpe, retomar desde el JSON. Advertir futuras discrepancias con `panel\n` sin reimportarlas. Un supervisor viejo aún podría abrir diálogos y versiones que ignoran el archivo podrían enviar (`supervisar/README.md:242`).

## 2. Escritura

Escrituras independientes duplicarían validaciones. Solo escribe `scripts/canal`. El panel delega al worker por `orca.panels.handle` y terminal temporal con copia idéntica del script, como `responder`. Chat y `/canal` autorizado conservan la elección exclusiva por nombre y admiten `+bot` o `-bot` y equivalentes para cambiar uno solo. Sin argumentos muestran activos y entrega individual.

Bajo bloqueo común en `canal.lock`, releer, aplicar el valor deseado y reemplazar atómicamente. Repetir el valor conserva la activación. Exigir la revisión vista para cambios del panel y reemplazos del conjunto. Si cambió, devolver conflicto y estado actual. Ante timeout, releer antes de repetir porque pudo guardarse. Verificar entrega fuera del bloqueo.

## 3. Panel y supervisor

Ocultar el panel impediría responder sin avisos. Mantener lista completa y operable, incluidos conflictos. Tras resolver por reglas, el paso 3 abre `AskUserQuestion` solo para preguntas nuevas con `panel` activo, aunque haya otros activos. Así se evitan diálogos retrospectivos. Mantener el push de cierres y excluir las preguntas. Advertir una vez si un canal activo falla o su entrega es incierta, sin cambiar canales.

## 4. Enviar las anteriores

Usar la primera lectura como corte excluiría novedades durante una caída. Al prender bot o Telegram, guardar el instante y preguntar una vez donde se activó (menú, chat, `/canal` o CLI) «¿Querés enviar también todas las anteriores que sigan abiertas en todos los proyectos?». Aceptar una decisión por activación y canal (`/canal anteriores telegram 17 si`). Apagar invalida la consulta. Sin respuesta o con No llegan solo las nuevas, incluso tras reiniciar.

Cada emisor compara `created_at` de `estado` con el corte en milisegundos UTC. El empate cuenta como nueva. Telegram debe conservar ese campo (`scripts/telegram:279-282`). Con fecha inválida se informa el problema sin enviar. Sí habilita desde el próximo ciclo todas las anteriores aún en `questions`, respetando límites y omitiendo las ya publicadas allí. Las nuevas salen desde la activación sin esperar la decisión (`msg_a79e72f76052`).

## 5. Apagado y marcas

Solo filtrar `BotPending` haría reaparecer errores. Al apagar, invalidar por revisión de activación avisos, reintentos y reinicios pendientes, incluidos «Envío sin confirmar» y «Respuesta sin confirmar». Conservar vínculos y eventos procesados del bot, mapa y offset de Telegram para deduplicar y aceptar respuestas a publicaciones previas. Limpiar marcas de cerradas tras lectura fiable. Con bot pausado, omitir lectura de ítems y envíos. Telegram sigue atendiendo `/canal`. Sin nuevas colas ni errores visibles del canal apagado.

Revalidar la activación antes de enviar y tras esperas, incluso ante un 429. Un envío en curso puede llegar. Conciliar resultados inciertos con ítems y `estado` sin repetirlos a ciegas ni dar preguntas por resueltas. Al reactivar, solo mostrar incidencias de operaciones nuevas.

## 6. Menú

Orca no ofrece menú flotante. Junto a Actualizar, `IconButton` con icono `more` y etiqueta «Configuración» abre y cierra un bloque en línea. Mostrar tres `Switch` («Diálogos del supervisor», «Bot de Orca», «Telegram») y la confirmación junto al canal. Mantener visible el resumen de activos o «Sin avisos». Deshabilitar mientras guarda e ignorar revisiones viejas para evitar rebotes. Mantener «Reiniciar chat del bot» solo con bot activo. Añadir solo acciones que Denis nombre.

## 7. Cierre compartido

Las listas independientes pueden divergir. Releer `estado` por proyecto y `msg_id` antes de publicar o responder. Conservar rótulo exacto, `responder` y excepción de Telegram sin terminal (`--from run:<supervisor>`, `supervisar/README.md:300`). Al detectar cierre, retirar de panel y supervisor, quitar botones de Telegram y solicitar cierre del ítem del bot. Una lectura fallida no cierra preguntas. Rechazar acciones tardías, incluso en diálogos abiertos. Respuestas distintas simultáneas conservan el conflicto.

## Requisitos observables para el spec

- La migración interrumpida conserva la elección. Un archivo inválido no habilita envíos.
- Las ocho combinaciones sobreviven al reinicio. Solo `panel` habilita diálogos y todas permiten responder en el panel.
- Dos cambios simultáneos se conservan o informan conflicto, sin sobrescritura silenciosa.
- Con A anterior y B posterior, B llega mientras se decide. Solo Sí vigente libera A si sigue abierta.
- Apagar y prender entre lecturas no revive avisos ni duplica envíos. Una falla nueva del canal activo sí se ve.
- Cada cierre se refleja al siguiente ciclo sano. Un toque viejo no responde.
- Menú usable con teclado, Telegram limitado al chat autorizado y token fuera del repo y los logs.
