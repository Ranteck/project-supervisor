# Plan: guardia-celular (desde spec.md 2026-12-27 e intent.md 2026-12-27)
Estado: borrador

## Archivos que cambian
- `supervisar/skills/supervisar/scripts/guardia` (existe): aviso por Orca de cada episodio, push
  como pedido, retención del episodio de reinicio y campos del evento.
- `supervisar/skills/supervisar/scripts/estado` y su copia `supervisar-orca/scripts/estado`, la que
  corren el panel y el bot (existen): una condición de `questions()`, idénticas (`test_adv2_7`).
- `supervisar/orca-catalog.json` (existe): release del plugin refijado.
- `supervisar/tests/test_guardia.py` y `supervisar/tests/test_estado.py` (existen): tests nuevos.

## Tests a escribir
| Test (comportamiento observable) | REQ que cubre |
| --- | --- |
| Orquestador caído: un `send` a `run:<supervisor>`, asunto `pregunta: <aviso>`, solo `a) Visto`, también con la pestaña del supervisor `exited`; además notify-send y push | REQ-1, REQ-2 |
| `estado`: una de solo `a) Visto` con remitente sin alta ni pestaña viva queda abierta, sin `terminal` (sin «Ir a la pestaña») ni caídos | REQ-2 |
| `estado`: con `a) Visto` y otra opción, o con otra única opción, sigue como `missing_tab`; la de solo `a) Visto` se cierra al contestarla y con `reemplaza a` | REQ-2, REQ-4 |
| `send` que falla: notify-send y push salen; la pasada siguiente reintenta solo el `send`; en tres pasadas hay un notify-send, un push y un `send` aceptado | REQ-3, REQ-4 |
| Reinicio: la primera pasada no manda por Orca; la siguiente, con Orca, manda una `pregunta:` por supervisor afectado, y el episodio no se retira antes | REQ-3, REQ-4 |
| Proyecto sin run de supervisor: sin `send`, evento `sin_supervisor`; episodio «Orca sin responder»: no intenta Orca | REQ-3, REQ-6 |
| Push con «Mobile push requested»: el episodio queda `requested`, no `sent` | REQ-5 |
| El evento trae, por episodio, el resultado de Orca (`accepted` o código), sin el texto del aviso | REQ-6 |

## Orden de trabajo
### Tarea 1: aviso de caída por Orca, visible sin pestaña
TDD: escribir los tests, verlos fallar por la razón esperada y después cambiar el código.
1. `estado` (las dos copias): la condición de `missing_tab` no se aplica cuando las opciones
   parseadas son exactamente una, `a` con texto `Visto`. `fuentes.ts` no cambia: solo recibe el
   motivo de cierre y acepta `terminal: null`.
2. `guardia`: cada episodio (salvo «Orca sin responder») guarda por proyecto afectado el aviso por
   Orca: pendiente, `accepted`, `sin_supervisor` o el código de la última falla.
3. En la rama donde Orca respondió, manda cada pendiente con `_enviar_al_supervisor`, el run y
   `--from` = handle del archivo `terminal` (aceptado desde systemd, `avance.md`); ante falla
   queda para la pasada siguiente. Visibilidad: `decisiones/1-aviso-visible-sin-pestana.md`.
4. El episodio de reinicio se retira solo cuando su push terminó y no le queda un aviso por Orca
   pendiente de un proyecto con supervisor.
5. El push con «Mobile push requested» pasa de `sent` a `requested` donde se escribe y se lee
   (un `sent` guardado de antes se lee igual).
6. Campo `orca_avisos` en el evento de la pasada.

## Riesgos
- Un `send` colgado demora la pasada hasta 8 s por proyecto (la unidad tiene 90 s).
- Cada caída deja una pregunta abierta hasta `a) Visto`, también las de otros proyectos.

## Entrega y vuelta atrás
Antes de la prueba final: suites de `supervisar/tests` y `supervisar-orca` en verde; audits de
Unslop (`unslop-anything`, `unslop`) e Impeccable (audit) sobre el último commit que se instala;
release refijado en `supervisar/orca-catalog.json` (`commit` del `subtree split`, `contentHash` de
`orca plugin release-entry`). Con bot-como-panel, que también cambia el plugin, el turno de `main`
lo da el supervisor y el segundo en mergear refija el release.
Después del merge: en `~/Proyectos/project-supervisor`, `orca plugin update local.supervisar-orca`
y `orca plugin restart local.supervisar-orca`.
Comprobación: `source.contentHash` de `orca plugin list --json` igual al del release; la primera
pasada de la guardia termina `success` con `orca_avisos`; y la prueba real de abajo.
Señal para volver atrás: una pasada termina en error, un episodio manda más de una `pregunta:`
por proyecto, o el panel muestra preguntas cerradas de antes.
Cómo deshacer: `git diff --binary <previo> <nuevo> | git apply -R --index`,
`git commit -m "revert: guardia-celular"`, push, update, restart y comprobar que el hash es el
previo y la pasada siguiente termina `success`.

## Prueba
- `python3 -m unittest discover -s supervisar/tests` y `test_guardia`/`test_estado` aparte.
- Prueba final (antes del merge): suites, y una caída simulada con el estado de la guardia en una
  carpeta descartable (`--estado-dir`) y `--from` de una pestaña cerrada: el `estado` de la rama
  la muestra abierta y el evento dice `accepted`.
- Prueba real (después del update): otra caída simulada igual; Denis dice si le llegó por el bot y
  contesta `a) Visto`, y `estado` la muestra cerrada.
