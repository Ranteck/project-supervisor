# Plan: aviso-frenada (desde spec.md e intent.md 2026-12-26)
Estado: borrador

**Contrato entre `estado`, worker y panel**
- `estado` suma `pide`, opcional, al aviso `permiso`: el texto ya armado, desde `toolName` y `toolInput`, no desde `message`.
- El worker suma `tocado: true`, opcional, a cada aviso tocado hace menos de 3 minutos. Sigue en la vista, pero `tabNoticesOf` y
  `updateQuestionsStatus` lo saltean: así el panel distingue «tocado» de «destrabado» para la pista, atada a `terminal + since`.
- `ir-a-pestana` acepta además `since`. Solo si Orca respondió `focused: true`, el worker anota `terminal + since`.

**`pide`:** Bash, «correr <programa> [subcomando]»: se saltean un `cd …` inicial y `rtk`; el programa es un nombre simple; subcomando solo si está en la lista
cerrada de `git`, `gh`, `orca` o `claude` (`claude palabra` es un prompt). Palabras del shell, asignaciones, rutas o comillas: «correr un comando». Edit, Write y NotebookEdit,
«editar un archivo»; Read, «leer un archivo»; WebFetch, «abrir una página web»; otra, «usar <nombre>» si es simple.

## Archivos que cambian (existen)
- `estado`, en `supervisar/skills/supervisar/scripts/` y `supervisar-orca/scripts/` (copias iguales).
- `supervisar-orca/`: `src/fuentes.ts`, `src/protocol.ts`, `src/worker.ts`, `src/vigia-worker.ts`, `src/panel.tsx`, `src/linea-panel.tsx`,
  `src/panel.check.ts`, `README.md`.
- `supervisar/orca-catalog.json`.
- Tests: `test_estado.py`, `worker.test.ts`, `vigia-worker.test.ts`,
  `panel.test.tsx`, `other-window.test.tsx`, `linea-panel.test.tsx`.

## Tests a escribir
| Test | REQ |
| --- | --- |
| Comandos y herramientas → `pide`, con `cd`, `rtk`, asignación, ruta, comillas, palabra del shell y `claude palabra` | REQ-1, REQ-2 |
| Un secreto en cada lugar del comando no sale en JSON ni registros | REQ-2 |
| `pide` llega al panel; sin él, el texto de hoy; uno inválido no tira el aviso | REQ-1 |
| Tocar: sale de lista, grupo, cuenta y barra, también al releer o responder; si Orca no abre, queda con el error | REQ-3 |
| A los 3 minutos vuelve sin otro evento; con lectura fallida, antes o al vencer, se ve; destrabada, no vuelve; dos plazos distintos | REQ-4 |
| Otro `since` se ve enseguida; worker nuevo, se ve; un evento pendiente no se pierde al tocar | REQ-5 |
| La pista queda al esconderse, aun sin filas; se va al destrabarse, volver o cambiar el cartel | REQ-6 |
| Filas sin aire propio arriba del texto | REQ-7 |
| Corte en 76 en la lista; los demás, 90 | REQ-8 |
| Sin trabajo anotado: lista, detalle, envío y cierre | REQ-9 |
| Al cambiar la hora, el reloj se remonta | REQ-10 |
| Filas medidas: no reanudada, caída, también con otra sesión en la carpeta; dormida, despertando, sin foco o traspasada, no; sin `agentIdentity` en ninguna, como hoy | REQ-11 |

## Orden de trabajo
Test primero. La 1 y la 2, en paralelo; la 3, después: comparte archivos con la 2.

### Tarea 1: `estado` dice qué pide y no da por viva una sesión caída (REQ-1, REQ-2, REQ-11)
Un run está caído si su propia pestaña (handle o pane del alta) tiene `ptyId`, no trae `agentIdentity` y no figura en `agents[]`, aunque haya otra sesión en
la carpeta y salvo alta más nueva. Si ninguna fila trae ese campo, como hoy. `is_live_terminal` no cambia: cuenta temporales y protege cierres. `guardia` lee
los caídos de `estado`. Antes de escribirlo, medir `aislado` y una sesión recién abierta.
### Tarea 2: tocar esconde el aviso y vuelve a los 3 minutos (REQ-1, REQ-3 a REQ-6)
Temporizador propio: no pisa la relectura pendiente. Al vencer relee (o usa una lectura de menos de un minuto) y publica. Mientras la
última lectura haya fallado, el panel ignora `tocado` y muestra el aviso. El test que conserva la pista al cambiar `since` cambia por REQ-6. Sin su fila, la pista va sobre los grupos.
### Tarea 3: ícono, corte, nombre y hora (REQ-7 a REQ-10)
«Sin trabajo anotado» en lista y detalle; «quien preguntó» en los envíos. `key` con la hora en `RelativeTime`.
### Tarea 4: release, README y captura antes y después

## Riesgos
- Dar por caído a uno que despierta abriría dos sesiones de una conversación. Tras un reinicio (sin medir) el panel espera antes de dar caídos, y
  retomar pide el OK de Denis.
- Si falla la lectura de un solo proyecto, sus avisos no se ven, como hoy: el panel dice «No pude leer todo».
- Un cartel sin hora de Orca reaparece en cada lectura. Dos en el mismo segundo comparten clave: el segundo vuelve a los 3 minutos.
- `toolName` y `toolInput` no están documentados; sin ellos, el texto de hoy.

## Entrega y vuelta atrás
Antes de la prueba final: `main` integrado; adversario; `/code-review medium`; `/pr-review-toolkit:review-pr tests errors comments types`; audits
`unslop`, `unslop-anything` e `impeccable`; release en el catálogo. Al integrar: turno de `main` y `freno`.
Después del merge: en la principal, `orca plugin update` y `restart`; `claude plugin update` en los dos perfiles.
Comprobación: `contentHash`; un permiso real se va y vuelve.
Señal para volver atrás: un aviso no vuelve, `estado` falla o uno vivo figura caído.
Cómo deshacer: `git diff --binary <previo> <nuevo> | git apply -R --index`, `git commit -m "revert: aviso-frenada"`, push y esos pasos; hash previo.

## Prueba
`python3 tests/ci.py`, también sin `orca` ni identidad de git; `tests/*.sh`; `orca plugin test` y `check` en `supervisar-orca/`: exit 0.
Captura a 371 y 320 px.
