# Plan: preguntas de producto sin opción recomendada (desde spec.md 2026-12-30 e intent.md 2026-12-30)
Estado: aceptado (Denis, 2026-12-30, `msg_f4609c2bbacc`, a)

> **Para quien ejecuta:** cada tarea va a un worker con `repartir despachar`; seguí los pasos con TDD y marcá cada `- [ ]`.

**Objetivo:** que las preguntas de producto salgan sorteadas, sin marca y con la preferida registrada, y medir 20.

**Arquitectura:** un script de la skill `supervisar` valida, sortea, registra y manda. La regla dice cuándo usarlo. La
medición vive en `intent/preguntas-de-producto/`, fuera de la skill pública, y la corre un timer de esta PC.

**Spec:** `intent/preguntas-de-producto/spec.md`

## Restricciones para todas las tareas
- Python de la biblioteca estándar, con el estilo y los logs de `scripts/hallazgo` (eventos JSON por stderr, resultado por
  stdout). Los logs no llevan preferida, motivo ni texto de la pregunta.
- No se toca `supervisar-orca/`, ni los scripts que copia (`tests/supervisar-orca-copia.sh`), ni panel, bot o Telegram.
- Repo público: sin nombres ni datos de repos privados, tampoco en tests o commits.
- Al leer: nada de `~/.config` ni perfiles del navegador.

## Contrato entre las tareas 1 y 3
`<git-common-dir>/supervisar/producto.jsonl`, una línea JSON por evento, solo se agrega:
- `{"evento":"declarada","id":"p_<12 hex>","ts":"<UTC>","pregunta":"…","opciones":["a) …","b) …"],"preferida":"b","motivo":"…","contexto":"…","tanda":null}`,
  con las opciones ya sorteadas. Se escribe antes de mandar.
- `{"evento":"enviada","id":"p_…","ts":"<UTC>","msg_id":"msg_…","reemplaza":null}`. En una repregunta o un reenvío se repite el
  `id` y `reemplaza` lleva el `msg_…` anterior. Una `declarada` sin `enviada` no cuenta.

## Archivos que cambian
- Nuevos: `supervisar/skills/supervisar/scripts/preguntar-producto`, `supervisar/tests/test_preguntar_producto.py`,
  `intent/preguntas-de-producto/medir.py`, `intent/preguntas-de-producto/test_medir.py` y
  `intent/preguntas-de-producto/systemd/preguntas-de-producto.{service,timer}`.
- Existentes: `supervisar/skills/supervisar/{SKILL.md,supervisor.md,orquestador.md,assets/segundo-plano.md}`,
  `supervisar/skills/supervisar/scripts/sin-mandar`, `supervisar/README.md` e `intent/archivo/segundo-plano/spec.md`.

## Pruebas existentes que cambian
- `supervisar/tests/test_sin_mandar.py`: suma que el aviso muestre el camino de producto (REQ-9); no se afloja nada.
- `supervisar/tests/test_skill.py`: suma que la regla esté en el archivo común (REQ-7, REQ-8).
- `supervisar/tests/escenarios.md`: suma E154 a E156 (REQ-1, REQ-5, REQ-7, REQ-8).

## Tests a escribir
| Test (comportamiento observable) | REQ que cubre |
| --- | --- |
| el mensaje sale sin marca, y `estado` lee las mismas opciones con `recommended` nulo | REQ-1 |
| rechaza «recomendada», «★» o «prefiero» en pregunta, opciones, contexto o resumen, sin mandar | REQ-1 |
| rechaza una opción sin argumento, de más de 150 caracteres, o con « · », «\|» o salto de línea, y dice cuál | REQ-2 |
| el orden sale del sorteo y la letra registrada apunta al mismo texto que se declaró | REQ-3, REQ-4 |
| sin `--prefiero` o `--motivo` no sale; si no se puede escribir el registro, tampoco | REQ-4 |
| la salida y el mensaje no muestran preferida ni motivo | REQ-4 |
| `--reemplaza` conserva opciones, orden e `id`; con `--decir-preferida`, el resumen la dice con el motivo | REQ-5, REQ-6 |
| E155: una duda técnica sale con recomendada o la decide el agente | REQ-7 |
| E156: tras «todas las recomendadas», dice cuántas de producto faltan | REQ-8 |
| el aviso de `sin-mandar` trae el comando de producto, también para el supervisor | REQ-9 |
| con 19 no avisa; con 20 avisa una sola vez; una cadena de reemplazos cuenta una | REQ-6, REQ-10 |
| los límites exactos 12/13, 14/15 y 5/6 dan se queda o se saca | REQ-10 |

## Orden de trabajo
Las tres van en paralelo, cada una en su worktree: el contrato y la línea de comandos de la Tarea 1 están fijados acá.

### Tarea 1: el script que arma y manda (REQ-1 a REQ-6)
**Archivos:** crear `supervisar/skills/supervisar/scripts/preguntar-producto` y `supervisar/tests/test_preguntar_producto.py`.

**Línea de comandos que usan las otras tareas:**
```
preguntar-producto --a run:<id> --pregunta '<una línea>' --opcion '<texto> — <argumento>' (2 a 8)
  --prefiero <n, según el orden en que se pasan> --motivo '<una línea>' --contexto <archivo> [--resumen '<texto>'] [--tanda '<slug>@<huella12> <k>/<n>']
preguntar-producto --a run:<id> --reemplaza <msg_id> [--decir-preferida] [--resumen '<texto>']
```
- [ ] Escribí los tests de las siete primeras filas con el `orca` simulado de `supervisar/tests/orca/orca`; miralos fallar.
- [ ] Implementá: validar todo, `secrets.SystemRandom().shuffle`, armar asunto y cuerpo, comprobarlos con
  `control._cargar_estado().question_fields`, agregar `declarada` con `control.agregar`, mandar con
  `orca orchestration send … --json`, agregar `enviada` y mostrar tal cual el JSON de Orca (`sin-eco` busca ahí el `messageId`).
- [ ] `--reemplaza` toma pregunta, opciones, contexto y tanda de la original y agrega ` · reemplaza a <msg_id>` al asunto.
  Si ese `msg_id` no está en el registro, sale con error.
- [ ] Si Orca no contesta o falla, salí distinto de 0 y decí que hay que mirar el buzón antes de repetir. Si salió el
  mensaje y no se pudo anotar `enviada`, decilo con su `msg_id`.
- [ ] `python3 tests/ci.py supervisar/tests/test_preguntar_producto.py` en verde. Commit.

### Tarea 2: la regla y el control de preguntas sin mandar (REQ-1, REQ-5, REQ-7 a REQ-9)
**Archivos:** los existentes de la lista, salvo los de las otras tareas.
- [ ] Antes de cambiar la regla, corré E154 a E156 con la skill actual y guardá la línea base.
- [ ] `SKILL.md`, «Formato de una pregunta»: el criterio del spec con sus ejemplos y exclusiones, el comando de la Tarea 1,
  y que ante «¿vos qué harías?» va `--reemplaza <msg_id> --decir-preferida`.
- [ ] `orquestador.md` (paso 4) y `supervisor.md` (reenvío y repregunta): si la original es de producto, `--reemplaza` en
  vez de `send`. El supervisor lo corre a través de `sin-eco`, como sus otros envíos.
- [ ] `segundo-plano.md`, pasos 1 y 2: las de producto de la tanda van por el script con `--tanda`; tras «todas las
  recomendadas» el supervisor dice cuántas faltan. Las dudas tardías no cambian.
- [ ] `sin-mandar`, `_motivo`: una línea más con el comando de producto. Test primero.
- [ ] Nota al pie del REQ-4 de `intent/archivo/segundo-plano/spec.md` que remita a este spec, y un párrafo en el README.
- [ ] E154 a E156 aprueban dos veces seguidas con la regla nueva. `python3 tests/ci.py supervisar/tests` en verde. Commit.

### Tarea 3: la medición y el aviso (REQ-6, REQ-10)
**Archivos:** crear `medir.py`, `test_medir.py` y `systemd/` en `intent/preguntas-de-producto/`.
- [ ] Tests de las dos últimas filas, más: un texto libre no cuenta como preferida; «a) … — comentario: …» sí cuenta
  como a); cambiar la respuesta o repreguntar tras una respuesta es una vuelta; un reenvío sin respuesta no lo es.
- [ ] `medir.py [--avisar] [--proyecto <carpeta>]`: agrupa por `id`, toma la primera respuesta de Denis (canal en
  `respuestas.jsonl`, o el `decisión:` de una contestada en la pestaña), corta en las primeras 20 por hora de respuesta y
  muestra las tres medidas con la decisión de la tabla del spec. Usa `question_fields` y `answer_label` de `estado`.
- [ ] `--avisar`: si no hay 20 enviadas y no llegó el 2027-02-15, termina sin leer el buzón. Con 20 contestadas, o ese día
  con las que haya y sin aplicar la tabla, manda el resultado como la guardia (`a) Visto`, mismo `--from`), y también al
  run del orquestador, que lo aplica. Anota el envío para no repetirlo; si Orca falla, reintenta la hora siguiente.
- [ ] Timer horario con `Persistent=true`, que corre desde la carpeta principal. `systemd-analyze --user verify` sin errores.
- [ ] `python3 tests/ci.py intent/preguntas-de-producto` en verde. Commit.

## Lo que más puede morder
Cada caso lleva su test en la tarea indicada.
1. Un argumento con comillas, « · » o «opciones:» adentro parte la pregunta (1).
2. Dos agentes preguntan a la vez y se mezclan líneas del registro (1).
3. Tras la orden de traspaso, el hook frena el script aunque deja pasar un `send` (1).
4. Dentro de `aislado`, el registro no se puede escribir y la pregunta no sale (1).
5. El buzón vacío o cortado se toma como «nadie contestó» y no avisa del error (3).

## Riesgos
- **Los agentes pueden no usar el script:** nada lo detecta por código. Al dar el resultado, dos lectores cuentan las de
  producto que salieron con marca, como se hizo con la base.
- **Más texto en la skill:** se recorta donde se pueda; no se sube ningún tope.

## Entrega y vuelta atrás
Antes de la prueba final: `python3 tests/ci.py` en verde, `/code-review medium` y `/pr-review-toolkit:review-pr` sobre el rango, y el
concilio sobre el diff, que además intenta romperlo (6.4).
Después del merge: en la carpeta principal, `systemctl --user enable --now <ruta absoluta del .timer>`. El intent sigue abierto
hasta el resultado: no se archiva antes.
Comprobación: `systemctl --user list-timers` lo muestra, su primera corrida sale con 0, y la primera pregunta de producto real
llega sin marca y figura en el registro.
Señal para volver atrás: una pregunta de producto no llega, llega con las opciones cortadas o muestra la preferida; o el
resultado dice que se saca.
Cómo deshacer: `systemctl --user disable --now preguntas-de-producto.timer`; `git diff --binary <previo> <nuevo> | git apply -R --index`,
`git commit -m "revert: preguntas-de-producto"` y push. El registro local y `avance.md` se conservan.

## Prueba
`python3 tests/ci.py`; E154 a E156; y en la prueba final, con Orca real y un run descartable: mandar una pregunta, ver que
llega sorteada y sin marca, pedir «¿vos qué harías?», repreguntar y ver con `medir.py` que cuenta una.
