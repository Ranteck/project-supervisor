# Preguntas por Telegram · Diseño independiente

## 1. Proceso y recuperación

Propongo un servicio Python 3 con biblioteca estándar en `supervisar-telegram/`, con una sola instancia por usuario y sin sesión de Claude, Remote Control ni LLM. `systemd --user` lo inicia y reinicia ante fallos. Usa `getUpdates` con espera larga y consulta proyectos en paralelo con concurrencia limitada. Descarto alojarlo en el plugin porque su vida depende de la ventana y carece de red declarada (`relevamiento.md:37-39,57-64`).

Supongo una PC encendida con servicios de usuario activos. Si `orca status --json` indica que el runtime es inaccesible, el servicio intenta levantar `orca serve` sin duplicar un runtime existente. Mientras falta el runtime guarda respuestas pendientes y avisa que esperan verificación. Sin red reintenta con espera creciente y límite. Al volver, reconcilia antes de publicar o responder. Sin runtime tampoco se generan preguntas nuevas (`relevamiento.md:15-24`).

## 2. Preguntas y respuestas

Asumo que Orca registra los proyectos. Periódicamente recorro `orca repo list --json`, deduplico por directorio Git común canónico y exijo `supervisar/run`. Invoco `estado --json` por ruta fija de confianza desde cada raíz, con plazo y validación por proyecto. Descarto reconstruir el inbox porque duplicaría las reglas de reemplazos, bajas y conflictos (`supervisar-orca/src/fuentes.ts:27-74`, `supervisar/skills/supervisar/scripts/estado:264-373`).

Publico solo `questions`, con proyecto, orquestador, pregunta y un botón por opción. Solo marco con ★ la opción indicada por `recommended`. Un toque envía el rótulo original anterior a `)`. El bot actual devuelve la opción entera (`supervisar-orca/src/bot.ts:112-118`). Con `options` vacío muestro `options_text` si existe y acepto texto literal solo en respuesta al mensaje vinculado mediante `reply_to_message`. Nunca adivino entre preguntas. Uso argumentos separados, sin shell, para `orca orchestration reply --id <msg_id> --body <respuesta>`, con `--body=<respuesta>` si empieza con guion (`fuentes.ts:895-899`).

## 3. Más

En `supervisar/skills/supervisar/SKILL.md:131-140` pediría al orquestador agregar al final del cuerpo de cada pregunta ` · resumen: <situación y consecuencia de elegir>`, una línea breve sin secretos ni separador interno. `estado:205-238,354-360` ya separa claves. Extiendo esa lectura para exponer `summary` opcional. «Más» muestra ese texto al editar el mensaje y conserva las opciones. Si falta, omito el botón. Descarto reutilizar `contexto` porque identifica un archivo. Supongo convivencia de versiones antiguas y nuevas.

## 4. Consistencia

SQLite local vincula bot, chat y mensaje de Telegram con directorio común, run supervisor, `msg_id` y huella de pregunta y opciones. Guardo únicamente datos de entrega en un directorio privado y borro el texto pendiente tras resolverlo. Cada botón lleva una clave aleatoria y acción de hasta 64 bytes en total. Valido mensaje y acción, deduplico por `update_id` y guardo en una transacción el siguiente offset y, si corresponde, la respuesta pendiente. «Más» jamás reserva una respuesta. Confirmo el toque con `answerCallbackQuery` sin prometer entrega.

Reservo una respuesta por pregunta, releo `estado` y exijo que coincidan supervisor y huella y que la pregunta siga abierta antes de enviar. Registro el intento antes de invocar Orca. Tras caída o resultado incierto consulto el estado y aviso si sigue incierto, sin reenvío automático. Descarto confiar en memoria porque un reinicio permitiría repetir el envío.

En cada ciclo edito los mensajes que dejaron de estar abiertos, retiro botones e indico el motivo según `closed_questions`, `conflicts` o `caidos`. Si un caído vuelve a estar abierto, reactivo su mensaje. Una lectura fallida o ausencia inexplicada suspende el envío y conserva la vinculación. El panel y el supervisor ven el `Re:` al refrescar. La pestaña requiere `decisión:` o la recuperación del supervisor (`estado:264-280`, `SKILL.md:53-68,139`).

Asumo convergencia eventual. El candado del plugin es local (`supervisar-orca/src/worker.ts:274-294`). Dos canales aún pueden enviar a la vez. El orquestador aplica la primera válida, ignora coincidencias y eleva discrepancias. Telegram nunca agrega `definitiva:` (`SKILL.md:164-187`). Si Denis escribe ese prefijo, se transmite literal y conserva su efecto especial.

## 5. Seguridad

Supongo que Denis conoce sus identificadores y controla la cuenta local. Uso un archivo de Denis con permisos 0600 en `~/.config/supervisar-telegram/` con permisos 0700. Al iniciar valido permisos, token contra Telegram e identificadores numéricos de chat privado y usuario. En cada interacción verifico el chat privado configurado y el ID del autor del mensaje o toque. Fijo el destino saliente. Descarto autorizar al primer remitente porque podría apropiarse del bot. El token queda fuera de argumentos y entorno de hijos. Logs estructurados con operación, correlación, resultado y código, sin URL, cuerpos ni excepciones crudas.

## 6. Trabajo paralelo

Limito cambios al servicio, protocolo, campo opcional de `estado` y sus pruebas. Descarto extraer código del plugin porque solaparía los cambios de `feat/panel-claridad`. Supongo que mantiene su selección explícita de campos, que ignora `summary` (`fuentes.ts:52-66`, `relevamiento.md:66-71`). Probaría el mismo JSON con ambos consumidores antes y después de integrar esas ramas.

## Riesgos y pruebas del plan

Primero hay que demostrar con entorno limpio, ventana cerrada y sin Claude que `estado` conserva una pregunta viva y un `reply` llega al hilo correcto. El relevamiento solo demuestra lecturas aisladas y el plugin envía desde una terminal temporal (`relevamiento.md:18-22`, `fuentes.ts:764-774,895-904`). Probar varios proyectos y worktrees, resumen ausente, ★, texto multilínea y prefijo reservado `definitiva:`, chat ajeno, botón adulterado, doble toque, carreras entre canales, reemplazo, caída, truncamiento del inbox (`estado:97-101`), reinicio alrededor del envío y cortes de red. Simular publicación sin acuse, que puede dejar una copia sin vincular, comprobar que rechace toques y respuestas y revisar logs ante errores.

Modelo: gpt-6.3-astra · effort: max
