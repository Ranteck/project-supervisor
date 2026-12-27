# Plan: guardia-celular (desde spec.md 2026-12-27 e intent.md 2026-12-27)
Estado: borrador

## Archivos que cambian
- `supervisar/skills/supervisar/scripts/guardia` (existe): aviso por Orca de cada episodio, push
  como pedido, retención del episodio de reinicio y campos del evento.
- `supervisar/skills/supervisar/scripts/estado` (existe): una condición de `questions()`.
- `supervisar/tests/test_guardia.py` y `supervisar/tests/test_estado.py` (existen): tests nuevos.

## Cómo se manda y cómo se ve
Se reusa `_enviar_al_supervisor` con `--from` = handle del archivo `terminal` del supervisor (Orca
lo acepta desde systemd, `avance.md`), y `estado` deja de ocultar por pestaña cerrada las preguntas
de solo `a) Visto` (`decisiones/1-aviso-visible-sin-pestana.md`).

## Tests a escribir
| Test (comportamiento observable) | REQ que cubre |
| --- | --- |
| Orquestador caído con Orca andando: un `send` a `run:<supervisor>` con asunto `pregunta: <aviso>` y cuerpo con solo `a) Visto`; además notify-send y push | REQ-1 |
| Lo mismo con la pestaña del supervisor `exited`: el `send` sale igual | REQ-2 |
| `estado`: una `pregunta:` de solo `a) Visto` con remitente sin alta ni pestaña viva queda abierta, sin `terminal` (sin «Ir a la pestaña») y sin dar a nadie por caído | REQ-2 |
| `estado`: con `a) Visto` y otra opción, o con otra única opción, sigue como `missing_tab`; la de solo `a) Visto` se cierra al contestarla y con `reemplaza a` | REQ-2, REQ-4 |
| `send` que falla: notify-send y push salen; la pasada siguiente reintenta solo el `send` y, aceptado, no lo repite | REQ-3, REQ-4 |
| Reinicio: la primera pasada no manda por Orca; la siguiente, con Orca, manda una `pregunta:` por supervisor afectado, y el episodio no se retira antes | REQ-3, REQ-4 |
| Proyecto sin run de supervisor: sin `send`, evento `sin_supervisor`; episodio «Orca sin responder»: no intenta Orca | REQ-3, REQ-6 |
| Tres pasadas con el episodio abierto: un notify-send, un push y un `send` en total | REQ-4 |
| Push con «Mobile push requested»: el episodio queda `requested`, no `sent` | REQ-5 |
| El evento trae, por episodio, el resultado de Orca (`accepted` o código), sin el texto del aviso | REQ-6 |

## Orden de trabajo
### Tarea 1: aviso de caída por Orca, visible sin pestaña
TDD: escribir los tests, verlos fallar por la razón esperada y después cambiar el código.
1. `estado`: la condición de `missing_tab` no se aplica cuando las opciones parseadas son
   exactamente una, `a` con texto `Visto`.
2. `guardia`: cada episodio (salvo «Orca sin responder») guarda por proyecto afectado el aviso por
   Orca: pendiente, `accepted`, `sin_supervisor` o el código de la última falla.
3. En la rama donde Orca respondió, después de emitir episodios y reintentar pushes, manda cada
   pendiente con el run y el handle de esa pasada; ante falla queda para la siguiente.
4. El episodio de reinicio se retira solo cuando su push terminó y no le queda un aviso por Orca
   pendiente de un proyecto con supervisor.
5. El push con «Mobile push requested» pasa de `sent` a `requested` donde se escribe y se lee
   (un `sent` guardado de antes se lee igual).
6. Campo `orca_avisos` en el evento de la pasada.

## Riesgos
- Un `send` colgado demora la pasada hasta 8 s por proyecto (la unidad tiene 90 s).
- Cada caída deja una pregunta abierta hasta `a) Visto`; también las de otros proyectos con ese
  formato, que hoy se ocultan.
- Si Orca empieza a validar `--from`, el `send` falla con código y queda en reintento.

## Entrega y vuelta atrás
Antes de la prueba final: suite de `supervisar/tests` completa en verde en el commit (no se toca
`supervisar-orca/`, así que no hay audits ni release del plugin).
Después del merge: nada que instalar; el timer corre `guardia` y `estado` desde la carpeta
principal, que queda en `main` con el merge.
Comprobación: la primera pasada después del merge termina `success` en
`journalctl --user -u supervisar-guardia` y su evento trae `orca_avisos`.
Señal para volver atrás: una pasada termina en error, un episodio manda más de una `pregunta:`
por proyecto, o el panel muestra preguntas cerradas de antes.
Cómo deshacer: `git diff --binary <previo> <nuevo> | git apply -R --index`,
`git commit -m "revert: guardia-celular"`, push y comprobar la pasada siguiente.

## Prueba
- `python3 -m unittest discover -s supervisar/tests` y `test_guardia`/`test_estado` aparte.
- Prueba real con Denis: caída simulada con el estado de la guardia en una carpeta descartable
  (`--estado-dir`), con `--from` de una pestaña cerrada. Denis dice si le llegó por el bot y
  contesta `a) Visto`; `estado` la muestra abierta y después cerrada; el evento dice `accepted`.
