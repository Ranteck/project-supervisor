# Plan: qué espera cada trabajo (desde spec.md 2026-12-23 e intent.md 2026-12-23)
Estado: borrador

Diseño: `decisiones/1-canal-del-motivo.md`. `estado` arma el texto y el panel lo muestra.

**Contrato**, con campos opcionales:
- Cada fila de `dormidas` suma `waiting`, un texto.
- Lista nueva `quietas`: los quietos despiertos, con los campos de `dormidas`.

**Texto de `waiting`**, el primero que valga:
1. Sin contestar o en conflicto, la más vieja: «Espera tu respuesta: <pregunta>» o «Espera que elijas cuál
   de tus respuestas vale: <pregunta>». Si hay más, « (y N más)».
2. Solo contestadas con otro texto: «Espera que el orquestador lea tu respuesta a: <pregunta>».
3. Motivo vigente: «Espera <motivo>», en una línea, hasta 200 caracteres.
4. «No avisó qué espera».

## Archivos que cambian
Todos existen:
- `estado`, en `supervisar/skills/supervisar/scripts/` y `supervisar-orca/scripts/` (copias iguales); `medidas.py`.
- `supervisar-orca/src/`: `protocol.ts`, `fuentes.ts`, `worker.ts`, `panel.tsx`, `panel.check.ts`; su `README.md`.
- `supervisar/skills/supervisar/SKILL.md`, `supervisar/tests/escenarios.md`, `supervisar/orca-catalog.json`.
- Tests: `test_estado.py`, `test_medidas.py`, `test_skill.py`, `worker.test.ts`, `panel.test.tsx`.

## Tests a escribir
| Test (comportamiento observable) | REQ que cubre |
| --- | --- |
| Quieto con motivo: sale en `quietas`, igual en texto y JSON | REQ-1, REQ-6 |
| Orden de `waiting`: pregunta y motivo; pregunta vieja contestada con otro texto y nueva sin contestar; conflicto; varias; solo texto libre | REQ-2 |
| `working` no sale; `mainAgent` `done` con `working` arriba, sí; otro agente de la carpeta no lo tapa | REQ-1, REQ-3 |
| Motivo 5 min anterior a la quietud, vale; 5 min y 1 s, no; `created_at` es UTC aunque la zona local sea otra; vale la hora más nueva de las dos; completada, no vale | REQ-3 |
| Sin motivo, vacío o vencido: «No avisó qué espera» | REQ-4 |
| `SKILL.md` trae el comando, en los dos niveles; escenario: lanza workers y avisa al final | REQ-5 |
| Una dormida se despierta igual y suma el texto, también bloqueada; tocar una quieta pide `ir-a-pestana` | REQ-7 |
| Sin pestaña (cerrado, pausado, backlog): igual que hoy; pausado con pestaña, como cualquier quieto | REQ-8 |
| Con `quietas`, el contador y «Nadie te necesita» no cambian | REQ-9 |
| `estado` sin los campos: el panel anda como hoy | REQ-7 |
| Tareas `espera:` no cambian avance, cierre ni métricas | REQ-6 |

## Orden de trabajo
En paralelo, con test primero; el contrato es la interfaz.
1. `estado` y `medidas.py` (REQ-1 a REQ-4, REQ-6 a REQ-8). Busca al agente por el `sender_pane_key` del alta o su
   terminal vigente, en el `worktree ps` que ya lee. Margen en una constante. Despierto y sin
   agente a la vista, no se lista. El evento final cuenta `quietas`.
2. Panel (REQ-1, REQ-7, REQ-9). Grupo plegado «En espera · N», fuera del contador; la fila muestra `waiting` y lleva a la
   pestaña. En «Dormida», `waiting` va antes de la ayuda.
3. Regla en `SKILL.md`, «Si reportás a uno» (REQ-5), con cualquier nivel. Al terminar un turno esperando algo que no
   depende de Denis (también sus workers), el último comando es un `task-create` en su run con título `espera: <motivo>`,
   que se lea «Espera <motivo>» («hasta que finalice la revisión del plan»). Sin secretos ni datos personales. No se
   completa. Lo que depende de Denis va como `pregunta:`.

## Riesgos
- Cerrar un diálogo o despertar una dormida puede renovar la hora: el motivo pasa a «No avisó qué espera».
- Una aislada con algo de fondo figura trabajando; Denis lo ve en el cierre.
- Muchas tareas `espera:`: la prueba final crea 30 en un run descartable y mira que Orca ande.

## Entrega y vuelta atrás
Antes de la prueba final: `main` integrado; suites completas; adversario nuevo; `/code-review medium`;
`/pr-review-toolkit:review-pr tests errors comments types`; los audits `impeccable`, `unslop` y `unslop-anything`; release
fijado en el catálogo.
Al integrar: `freno`, con el OK de Denis a la regla.
Después del merge: en la principal, `orca plugin update` y `restart` de `local.supervisar-orca`; `claude plugin update` en los
dos perfiles.
Comprobación: `contentHash` igual al del catálogo; un orquestador real avisa, su fila lo dice y, al retomar, sale.
Señal para volver atrás: `estado` falla, una dormida no despierta o una pregunta deja de verse.
Cómo deshacer: `git diff --binary <previo> <nuevo> | git apply -R --index`, `git commit -m "revert: dormidas-motivo"`, push,
`update`, `restart` y hash previo.

## Prueba
Los módulos de `supervisar/tests`, `tests/*.sh`, y `orca plugin test` y `check` en `supervisar-orca/`: exit 0.
Capturas del panel a 320 px con una quieta, una dormida y una sin motivo.
