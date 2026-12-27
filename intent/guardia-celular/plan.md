# Plan: guardia-celular (desde spec.md 2026-12-27 e intent.md 2026-12-27)
Estado: borrador

## Archivos que cambian
- `supervisar/skills/supervisar/scripts/guardia` (existe): aviso por Orca de cada episodio, estado
  del push como pedido, retención del episodio de reinicio y campos del evento.
- `supervisar/tests/test_guardia.py` (existe): tests nuevos con los dobles que ya tiene (`orca`,
  `notify-send`, `claude`, `systemd-run`).
- `intent/guardia-celular/avance.md` (existe): registro.

## Cómo se manda (comprobado el 2026-12-27, Orca 1.4.323)
Desde una unidad de systemd, `orca orchestration send --to run:<run> --from <handle>` lo acepta
Orca con la pestaña del supervisor viva, cerrada o con un handle inexistente (`msg_4875d39b7664`,
`msg_be21829b3b6a`, `msg_e25a21a810a6`). Se reusa `_enviar_al_supervisor`, el envío de «chequeos
en rojo», con el handle del archivo `terminal` del supervisor; sin handle, se omite `--from`. No
hace falta la pestaña corta de otro proyecto.

## Tests a escribir
| Test (comportamiento observable) | REQ que cubre |
| --- | --- |
| Orquestador caído con Orca andando: un `send` a `run:<supervisor>` con asunto `pregunta: <aviso>` y cuerpo con `a) Visto`; además notify-send y push | REQ-1 |
| Lo mismo con la pestaña del supervisor `exited`: el `send` sale igual | REQ-2 |
| `send` que falla: notify-send y push salen; la pasada siguiente reintenta solo el `send` y, aceptado, no lo repite | REQ-3, REQ-4 |
| Reinicio: la primera pasada no manda por Orca; la siguiente, con Orca, manda una `pregunta:` por supervisor de los proyectos afectados, y el episodio no se retira antes | REQ-3, REQ-4 |
| Proyecto sin run de supervisor: sin `send`, evento `sin_supervisor` | REQ-3, REQ-6 |
| Episodio «Orca sin responder»: no intenta Orca | REQ-3 |
| Tres pasadas con el episodio abierto: un notify-send, un push y un `send` en total | REQ-4 |
| Push con «Mobile push requested»: el episodio queda `requested`, no `sent` | REQ-5 |
| El evento de la pasada trae, por episodio, el resultado de Orca (`accepted` o código), sin el texto del aviso | REQ-6 |

## Orden de trabajo
### Tarea 1: aviso de caída por Orca
TDD con los tests de arriba, en este orden: escribirlos, verlos fallar por la razón esperada y
después cambiar `guardia`:
1. Cada episodio guarda, por proyecto afectado, el estado del aviso por Orca: pendiente,
   `accepted`, `sin_supervisor` o el código de la última falla. El episodio `orca` no lo lleva.
2. En la rama donde Orca respondió, después de emitir episodios y reintentar pushes, manda la
   `pregunta:` de cada pendiente con el run y el handle del supervisor que trae esa pasada. Una sola
   vez por proyecto y episodio; ante falla queda pendiente para la pasada siguiente (REQ-1 a REQ-4).
3. El episodio de reinicio se retira solo cuando su push terminó y no le queda un aviso por Orca
   pendiente de un proyecto que tenga supervisor.
4. El push con «Mobile push requested» pasa de `sent` a `requested` en el estado y en el código
   que lo lee; `avisos_sin_entregar` sigue igual (REQ-5).
5. Campo `orca_avisos` en el evento de la pasada (REQ-6).

## Riesgos
- Un `send` colgado demora la pasada hasta 8 s por proyecto; la unidad tiene 90 s.
- Un estado guardado con `sent` de antes del cambio: se lee como terminado, igual que `requested`.
- Cada caída deja una `pregunta:` abierta en `estado` y en el bot hasta `a) Visto`.
- Que Orca empiece a validar `--from`: el `send` fallaría con código y quedaría en reintento; el
  evento lo muestra.

## Entrega y vuelta atrás
Antes de la prueba final: suite de `supervisar/tests` completa en verde en el commit, y los
audits que pide el repo solo si se toca `supervisar-orca/` (no se toca).
Después del merge: nada que instalar; el timer corre `guardia` desde la carpeta principal, que
queda en `main` con el merge.
Comprobación: la primera pasada después del merge termina `success` en
`journalctl --user -u supervisar-guardia` y su evento trae `orca_avisos`.
Señal para volver atrás: una pasada termina en error, o un mismo episodio manda más de una
`pregunta:` por proyecto.
Cómo deshacer: `git diff --binary <previo> <nuevo> | git apply -R --index`,
`git commit -m "revert: guardia-celular"`, push, y comprobar que la pasada siguiente termina
`success`.

## Prueba
- `python3 -m unittest discover -s supervisar/tests` (suite completa) y `test_guardia` aparte.
- Prueba real (en la prueba final, con Denis): una caída simulada con el estado de la guardia
  copiado a una carpeta descartable (`--estado-dir`), como el simulacro del 2026-12-22, contra el
  run del supervisor. Denis dice si le llegó la `pregunta:` por el bot y la contesta `a) Visto`;
  el evento muestra `accepted`. Demuestra REQ-1 y REQ-2 de punta a punta.
