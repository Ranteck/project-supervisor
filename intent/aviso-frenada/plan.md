# Plan: aviso-frenada (desde spec.md e intent.md 2026-12-26)
Estado: borrador

**Contrato entre `estado`, worker y panel**
- `estado` suma `pide`, opcional, al aviso `permiso`: el texto ya armado («correr git push»). Sale de `toolName` y `toolInput`, no de `message`.
- El worker suma `tocado: true`, opcional, a cada aviso tocado hace menos de 3 minutos. No lo saca de la vista: `tabNoticesOf`
  y `updateQuestionsStatus` lo saltean, y así el panel distingue «tocado» de «destrabado» para la pista, que se ata a `terminal + since`.
- `ir-a-pestana` acepta además `since`. Solo si Orca respondió `focused: true`, el worker anota `terminal + since`.

**`pide`:** Bash, «correr <programa> [subcomando]»: se saltean un `cd …` inicial y `rtk`; el programa es un nombre simple; subcomando solo si está en la lista
cerrada de `git`, `gh`, `orca` o `claude` (`claude palabra` es un prompt). Palabras del shell, asignaciones, rutas o comillas: «correr un comando». Edit, Write y NotebookEdit,
«editar un archivo»; Read, «leer un archivo»; WebFetch, «abrir una página web»; otra, «usar <nombre>» si es simple.

## Archivos que cambian (existen)
- `estado`, en `supervisar/skills/supervisar/scripts/` y `supervisar-orca/scripts/` (copias iguales). Si la medición lo confirma, la regla de pestaña viva
  también en `guardia` y en las dos copias de `responder`.
- `supervisar-orca/`: `src/fuentes.ts`, `src/protocol.ts`, `src/worker.ts`, `src/vigia-worker.ts`, `src/panel.tsx`, `src/linea-panel.tsx`,
  `src/panel.check.ts`, `README.md`.
- `supervisar/orca-catalog.json`.
- Tests: `test_estado.py`, `test_guardia.py`, `test_responder.py`, `worker.test.ts`, `vigia-worker.test.ts`,
  `panel.test.tsx`, `other-window.test.tsx`, `linea-panel.test.tsx`.

## Tests a escribir
| Test | REQ |
| --- | --- |
| Tabla de comandos y herramientas → `pide`, con `cd`, `rtk`, asignación, ruta, comillas, palabra del shell y `claude palabra` | REQ-1, REQ-2 |
| Un secreto en cada lugar del comando no sale en JSON ni registros | REQ-2 |
| `pide` llega al panel; sin él, el texto de hoy; uno inválido no tira el aviso | REQ-1 |
| Tocar con foco: sale de lista, grupo, cuenta y barra, también al releer o responder; sin foco: queda con el error | REQ-3 |
| A los 3 minutos vuelve, sin otro evento o con la lectura fallida; destrabada, no vuelve; dos avisos con plazos distintos | REQ-4 |
| Otro `since` se ve enseguida; worker nuevo, se ve; un evento pendiente no se pierde al tocar | REQ-5 |
| La pista queda al esconderse, aun sin filas; se va al destrabarse, volver o cambiar el cartel | REQ-6 |
| Filas sin aire propio arriba del texto | REQ-7 |
| Corte en 76 en la lista; los demás usos siguen en 90 | REQ-8 |
| Sin trabajo anotado: lista, detalle, envío, «Ya resuelta» y cierre | REQ-9 |
| Al cambiar la hora, el reloj se monta de nuevo | REQ-10 |
| Filas reales medidas: no reanudada, caída; dormida, despierta sin foco y despertando, no | REQ-11 |

## Orden de trabajo
Test primero. La 1 y la 2, en paralelo; la 3, después de la 2: comparten archivos.

### Tarea 1: `estado` dice qué pide y no da por viva una sesión caída (REQ-1, REQ-2, REQ-11)
### Tarea 2: tocar esconde el aviso y vuelve a los 3 minutos (REQ-1, REQ-3 a REQ-6)
Temporizador propio: no pisa la relectura pendiente. Al vencer relee (si la última lectura tiene menos de un minuto, usa esa) y publica; si falla,
publica la última vista sin la marca. El test que conserva la pista al cambiar `since` cambia por REQ-6. La pista se muestra sobre los grupos cuando su fila no está.
### Tarea 3: ícono, corte, nombre y hora (REQ-7 a REQ-10)
«Sin trabajo anotado» en lista y detalle; «quien preguntó» en los envíos. `key` con la hora en `RelativeTime`.
### Tarea 4: release, README y captura antes y después

## Riesgos
- Dar por caído a uno que está despertando: abriría dos sesiones de la misma conversación.
- Un cartel sin hora de Orca reaparece en cada lectura: lado seguro. Dos carteles en el mismo segundo comparten clave: vuelve a los 3 minutos.
- `toolName` y `toolInput` no están documentados: sin ellos, el texto de hoy.

## Entrega y vuelta atrás
Antes de la prueba final: `main` integrado; adversario; `/code-review medium`; `/pr-review-toolkit:review-pr tests errors comments types`; audits
`unslop`, `unslop-anything` e `impeccable`; release en el catálogo. Al integrar: turno de `main` del supervisor y después `freno`.
Después del merge: en la principal, `orca plugin update` y `restart` de `local.supervisar-orca`; `claude plugin update` en los dos perfiles.
Comprobación: `contentHash` del catálogo; un permiso real se va y vuelve.
Señal para volver atrás: un aviso no vuelve, `estado` falla o un orquestador vivo figura caído.
Cómo deshacer: `git diff --binary <previo> <nuevo> | git apply -R --index`, `git commit -m "revert: aviso-frenada"`, push, esos pasos y hash previo.

## Prueba
`python3 tests/ci.py`, también sin `orca` en el PATH ni identidad de git; `tests/*.sh`; `orca plugin test` y `check` en `supervisar-orca/`: exit 0.
Captura a 371 y 320 px.
