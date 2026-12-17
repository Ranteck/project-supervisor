# Plan: un canal elegido (desde spec.md 2026-12-16 e intent.md 2026-12-16)
Estado: aceptado (enmendado 2026-12-16: tarea 7, `msg_d86b3526da04`; tarea 8, `msg_9644a61d6694`; entrega, `msg_ed24507ccc8d`)

## Contrato común (lo fijan todas las tareas)
- Archivo `~/.local/state/supervisar/canal` (diseño de Fable): una palabra, `panel`, `bot` o
  `telegram`, seguida de LF. Sin archivo rige `panel`; otro contenido o error de lectura = inválido:
  nadie avisa por bot ni Telegram y se advierte.
- Único escritor: el script `canal`, con escritura atómica. Los lectores (plugin, Telegram) parsean
  el archivo con esa regla en cada ciclo y otra vez justo antes de cada envío.
- Latido de Telegram: `~/.local/state/supervisar/telegram/latido`, reescrito tras cada ciclo sin
  errores de su API; más de 3 min sin latido = "no entrega".

## Archivos que cambian
Existentes: `supervisar/skills/supervisar/scripts/telegram`, `supervisar/skills/supervisar/SKILL.md`,
`supervisar/README.md`, `supervisar/tests/test_telegram.py`, `supervisar/tests/escenarios.md`,
`supervisar/orca-catalog.json`, `supervisar-orca/orca-plugin.json`, `supervisar-orca/src/bot.ts`,
`bot-worker.ts`, `worker.ts`, `panel.tsx`, `panel.check.ts`, `supervisar-orca/README.md`,
`supervisar-orca/test/bot.test.ts`, `worker.test.ts`, `panel.test.tsx` (y los `adversario*` que
fallen por el cambio). Nuevos: `supervisar/skills/supervisar/scripts/canal`,
`supervisar/tests/test_canal.py`. Fuera del repo: la memoria del supervisor que pide el diálogo
para toda pregunta (`preguntas-con-askuserquestion.md`) se ajusta a REQ-8.

## Tests a escribir
| Test (comportamiento observable) | REQ |
| --- | --- |
| `canal telegram` guarda, informa anterior → nuevo y otro proceso lo lee igual tras releer | REQ-1 |
| `canal` sin archivo dice `panel`; con contenido inválido lo informa sin reescribirlo | REQ-4, REQ-10 |
| `canal` dice "no entrega" con latido viejo o bot sin Inicio | REQ-10 |
| Escenario: "usá Telegram" → corre `canal telegram` y confirma; "estoy afuera" → pregunta | REQ-1, REQ-2 |
| Relé: reenvía al instante solo con `bot`; con `panel`, `telegram`, inválido o sin archivo no reenvía | REQ-3, REQ-4 |
| Relé: cambio a `bot` manda las abiertas no enviadas una vez en ≤1 min; volver no reenvía | REQ-6 |
| Relé: marcas viejas `fuera`/`umbral` se leen sin darlas por corruptas | REQ-7 |
| Telegram: publica solo con `telegram`, también en reposiciones, "Más" y aviso de error | REQ-3 |
| Telegram: un cambio durante un lote o espera `retry_after` corta lo que no empezó; lo publicado se responde | REQ-6 |
| Telegram: `/canal` y `/canal bot` desde el chat de Denis; otro chat rechazado sin cambio | REQ-9 |
| Panel: muestra todas las abiertas con cualquier canal y "Avisos por: …", con advertencia si inválido o no entrega | REQ-5, REQ-10 |
| Panel y manifiesto: sin «Fuera de la PC», «Volví» ni `botThresholdMinutes` | REQ-7 |
| Escenarios: con `bot`/`telegram`, sin AskUserQuestion ni push por `pregunta:`; con `panel`, diálogo; push de `cierre:` igual | REQ-8 |
| Prueba final: los README traen uso recomendado, cómo elegir y actualización conjunta | REQ-11 |
| Relé: una marca en envío sin confirmar de una pregunta cerrada no figura en los pendientes del panel | REQ-12 |
| Panel: tocar una opción pasa a la siguiente sin esperar y avisa si el envío falla | REQ-13 |
| Worker: la respuesta del panel no espera lecturas del bot de otras preguntas | REQ-13 |
| Relé: con otro canal no lee ítems de preguntas cerradas; con el bot pausado, ninguno | REQ-14 |

## Orden de trabajo
### Tarea 1: script `canal` y sus tests (REQ-1, 4, 10)
Leer, validar y escribir el contrato; informar canal vigente y si entrega (latido; `orca bot chats`
con el nombre del bot configurado). Sin secretos en la salida.
### Tarea 2: Telegram (REQ-3, 4, 6, 9, 10)
Filtrar los tres caminos de publicación y el aviso de error; latido; `/canal` llamando a `canal`.
### Tarea 3: plugin (REQ-3 a 7, 10)
Relé por canal con relectura por minuto mientras haya abiertas; quitar umbral, away y su control;
panel con "Avisos por"; manifiesto sin el ajuste.
### Tarea 4: skill del supervisor y escenarios (REQ-1, 2, 8)
Correr `canal` solo si Denis nombra uno; confirmar; diálogo solo con `panel`; push solo para
`cierre:`.
### Tarea 5: README (REQ-11), después de 1 a 4.
### Tarea 6: traer `main`, re-pinear `orca-catalog.json` y correr suites completas.
### Tarea 7: arreglo del envío sin confirmar de preguntas cerradas (REQ-12)
Primero un test que lo reproduzca; después, que los pendientes del bot omitan el envío sin
confirmar de una pregunta ya cerrada.

### Tarea 8: respuesta rápida del panel y lecturas del relé (REQ-13, 14)
Primero tests que reproduzcan la espera y las lecturas de más; después, que el panel avance sin
esperar y el relé lea solo lo que pide REQ-14.

Las tareas 1 a 4 corren en paralelo con el contrato de arriba: Antigravity
(`gemini-4-hydrogen-high`; Codex sin cuota hasta el 19/12), una por worker, cada una en su
worktree hijo de `feat/canales`.

## Riesgos
- `feat/panel-proyectos` cambia `panel.tsx` y `panel.test.tsx`; `feat/project-supervisor` cambia
  `SKILL.md`, `telegram` y `test_telegram.py`: conflictos al integrar. La tarea 6 trae `main` antes
  de la prueba final.
- Una skill, plugin o servicio sin actualizar sigue mandando todo (README y `orca plugin update`).
- Releer cada minuto suma lecturas del archivo; es un archivo local chico.
- Las marcas viejas mal leídas reenviarían o perderían respuestas pendientes.

## Entrega y vuelta atrás
Antes de la prueba final: el pin de `supervisar/orca-catalog.json` corresponde a `supervisar-orca/`
de ese commit.
Después del merge: el merge se hace en la carpeta principal (`~/Proyectos/project-supervisor`, de
donde Orca instala el plugin); después `orca plugin update local.supervisar-orca --json` y
`systemctl --user try-restart supervisar-telegram` (reinicia solo si está activo).
Comprobación: el pin pasa `test_catalogo.py`; `orca plugin update` sale con 0; `canal` sin
argumentos responde «Canal vigente: …»; el servicio de Telegram queda en el mismo estado que antes.
Señal para volver atrás: el panel deja de mostrar las preguntas abiertas, o publica por un canal
no elegido.
Cómo deshacer: en `main`, `git diff --binary <previo> <nuevo> | git apply -R --index` y
`git commit -m "revert: canales"`, push, y otra vez `orca plugin update` y el `try-restart`.

## Prueba
En `supervisar-orca`, `orca plugin test . --json` y `orca plugin check . --json`; `python3 -m pytest supervisar/tests`;
escenarios nuevos con `correr-escenario`. Manual (Denis): elegir `bot`, luego `telegram` por el
chat y por `/canal`, con una pregunta abierta, y ver que llega solo al elegido y el panel la
muestra.
