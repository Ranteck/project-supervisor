# Plan: proyectos en segundo plano (desde spec.md 2026-12-19 e intent.md 2026-12-18)
Estado: borrador

> Para quien ejecuta: cada `### Tarea <n>` es un paso del run; la hace un worker con
> `superpowers:test-driven-development`, sin delegarla. El orquestador revisa el diff y corre los checks.

**Objetivo:** que un proyecto en segundo plano vaya del intent aceptado al merge con un solo
intercambio con Denis, y que lo irreversible y las caídas le lleguen siempre.

**Arquitectura:** el estado vive en `<git-common-dir>/supervisar/`, como `run` y `terminal`. Las puertas
son scripts que fallan cerrado; las skills dicen cuándo correrlos. Los frenos no dependen del
proveedor del agente: un hook de git, un `gh` propio en el PATH y secretos fuera de su alcance.

**Stack:** Python 3 sin dependencias, `unittest` corrido con pytest, sh, systemd de usuario.

**Spec:** `intent/segundo-plano/spec.md`. Diseño: `intent/segundo-plano/revision-cruzada/registro.md`.

## Restricciones globales
- En foco y en `turno-noche` todo sigue como hoy: los tests y escenarios actuales pasan sin editarlos.
- Sin nivel válido rige foco, con aviso. Una puerta que no puede comprobar algo no deja avanzar.
- `supervisar/skills/supervisar/SKILL.md` no pasa de 34.000 bytes (hoy 33.923).
- `AI-NATIVE-SDLC.md`, el `CLAUDE.md` global y los dotfiles no se tocan sin OK de Denis al texto.
- El repo es público: ningún archivo nombra secretos, sus rutas ni qué proyecto los tiene.
- Scripts: resultado por stdout y un evento JSON por stderr, como `hallazgo`. Salidas: 0 sí, 4 no (con
  el motivo), 1 error.
- Nada de esto rige para este mismo intent: spec y plan los firma Denis.

## Comprobado para este plan (2026-12-19)
- Un hook `reference-transaction` frena mover `main` por merge, commit, `reset` y `update-ref`, también
  desde otro worktree. Se evita solo apagando los hooks a propósito. No ve un merge hecho en GitHub ni
  un push directo a `origin/main`: por eso la tarea 4 suma `pre-push` y el `gh` propio.
- `~/.local/bin` va antes de `/usr/bin` en el PATH de las pestañas, y `sudo` pide clave.
- `estado --json` ya da las preguntas contestadas y los caídos; tarda 4,4 s.

## Archivos
Rutas desde `supervisar/skills/supervisar/`, salvo las que empiezan con `/`.

| Archivo | Responsabilidad |
| --- | --- |
| `scripts/control.py` (nuevo) | lo común: carpeta de estado, nivel, registro y respuesta de Denis |
| `scripts/nivel` (nuevo) | leer y fijar el nivel; pausar y reanudar un intent |
| `scripts/firma` (nuevo) | firmas de intent, spec y plan sobre una versión exacta |
| `scripts/freno` (nuevo) | pedir, habilitar y gastar un OK; instalar los hooks de git |
| `scripts/gh` (nuevo) | pasa todo al `gh` real salvo las operaciones con freno |
| `scripts/cierre` (nuevo) | qué frena el cierre y el resumen ordenado |
| `scripts/guardia` (nuevo) | detectar caídas y avisar sin Orca |
| `assets/segundo-plano.md` (nuevo) | reglas del orquestador y del supervisor en ese nivel |
| `scripts/hallazgo`, `estado`, `responder`, `medidas.py`, `metricas` | veredicto, tanda, pausa y piloto |
| `SKILL.md`, `assets/prueba-final.md` | puntero a `segundo-plano.md`; chequeo de firmas |
| `/ai-native-sdlc/skills/ai-native-sdlc/{SKILL.md,assets/decision.md}` | ruta delegada; cómo revertir |
| `/handoff-clear/skills/handoff-clear/SKILL.md` | el plan firmado por delegación también traspasa |
| `/supervisar/tests/` | un `test_<script>.py` por script nuevo, `probar-frenos` y escenarios |

## Foco de revisión
- Un OK pedido, y `main` que avanza por otra feature antes del merge: sigue valiendo si el cambio
  protegido es el mismo (tarea 4).
- Denis integra a mano desde su terminal: el mensaje dice qué falta y el README, cómo seguir (tarea 4).
- Dos orquestadores firman o gastan un OK a la vez: no se mezclan líneas ni vale dos veces (tareas 3 y 4).
- Orca se actualiza o tarda en arrancar: una sola lectura fallida no avisa (tarea 6).
- Una pregunta de freno dentro de «todas las recomendadas»: queda abierta (tarea 5).

## Orden de trabajo
1, 2, 3 y 4 en paralelo (`control.py` es de la 2; su interfaz queda fijada acá) → 5 y 6 → 7 → 8 → 9.

### Tarea 1: límites reales de cada ejecutor (REQ-6, REQ-10)
**Archivos:** crea `intent/segundo-plano/pruebas.md`. No cambia configuración.
- [ ] Por `claude`, `claude-personal`, Codex y Antigravity, lanzados por Orca como siempre: anotar sandbox,
  permisos, si heredan el PATH y si un script hijo escribe fuera de su worktree.
- [ ] Inventariar los secretos que un agente puede leer. La lista va solo a
  `<git-common-dir>/supervisar/secretos.txt`, sin versionar; en `pruebas.md`, la cantidad.
- [ ] Medir desde cuántos segundos sin actividad se pide el aviso al celular, en los dos perfiles.
- [ ] Con Denis y el teléfono bloqueado, confirmar la recepción una vez por perfil.
- [ ] Commit. Si un resultado contradice este plan, se frena y se le lleva a Denis.

### Tarea 2: nivel y pausa (REQ-1, REQ-2, REQ-10)
**Archivos:** crea `scripts/control.py`, `scripts/nivel`, `tests/test_nivel.py`; modifica `scripts/estado`.
**Produce:**
- `control.carpeta(proyecto: Path) -> Path`; `control.nivel(carpeta: Path) -> tuple[str, str | None]`
  (`"foco" | "segundo-plano"` y el aviso).
- `control.agregar(carpeta: Path, archivo: str, evento: dict) -> None`: una línea JSON con `O_APPEND`.
- `control.respuesta_de_denis(msg_id: str) -> str | None`: solo una respuesta vigente llegada por
  supervisor, panel o bot. No valen el canal `reglas`, un `decisión:` del orquestador ni un conflicto.
- `nivel [--proyecto P]`, `nivel fijar foco|segundo-plano`, `nivel pausar|reanudar <slug>`.
- [ ] Tests que fallan: dos worktrees leen el mismo nivel; sin archivo y con basura dan `foco` con aviso;
  `fijar` desde una pestaña que no es la de `terminal` sale 4 y no escribe; cada cambio queda en
  `niveles.jsonl` con fecha, anterior y nuevo; `respuesta_de_denis` por cada origen.
- [ ] Tests de `estado`: muestra el nivel; un intent pausado no sale en `caidos` y sus preguntas siguen en
  `questions`.
- [ ] Implementar, correr `test_nivel.py` y `test_estado.py`, commit.

### Tarea 3: firmas (REQ-3, REQ-5)
**Archivos:** crea `scripts/firma`, `tests/test_firma.py`; modifica `scripts/hallazgo` y `medidas.py` (lector).
**Consume:** `control`. **Produce:**
- `hallazgo revision … --veredicto aprobado|con-cambios|rechazado` (opcional; sin él, no habilita firmas).
- `firma intent <slug> --pregunta <msg_id>`: exige el OK de Denis y anota el nivel de ese momento.
- `firma spec|plan <slug> --revision <r_…>`; `firma verificar <slug> [--hasta spec|plan]`.
- La huella es el sha256 del archivo sin su línea `Estado:`, que queda
  `Estado: aceptado · Firmó: orquestador · Revisión: r_…`. `firmas.jsonl` guarda huella y antecedentes.
- [ ] Tests que fallan; cada caso sale 4 con su motivo: revisión sin veredicto o `con-cambios`; revisión de
  otro archivo o de otro commit; revisor igual al autor; intent aceptado en foco; nivel vuelto a foco; una
  línea del spec cambiada invalida spec y plan; intent cambiado invalida todo; dos `rechazado` seguidos
  (motivo `preguntar`). Con todo válido sale 0, también desde otra sesión.
- [ ] Implementar, correr `test_firma.py`, `test_hallazgo.py` y `test_medidas.py`, commit.

### Tarea 4: frenos (REQ-6)
**Archivos:** crea `scripts/freno`, `scripts/gh`, `tests/test_freno.py`, `tests/probar-frenos`; modifica
`supervisar/README.md`.
**Consume:** `control`. **Produce:**
- `freno pedir --operacion <op> --destino <d> --version <v>`: imprime asunto y cuerpo de la
  `pregunta: freno: …`; `freno habilitar --pregunta <msg_id>`: con el OK de Denis, anota un permiso;
  `freno gastar …`: lo consume bajo `flock`, una sola vez.
- `freno instalar`: pone `reference-transaction` y `pre-push` en los hooks del repo; si ya hay uno ajeno,
  sale 4 sin pisarlo.
- **Integrar a la rama principal** pide OK si el cambio neto toca `skills/`, `agents/`, `CLAUDE.md`,
  `AGENTS.md`, `.claude/`, `.codex/`, `.claude-plugin/` o un `intent.md` ya aceptado (moverlo intacto a
  `archivo/` no cuenta). La versión es `git patch-id --verbatim` de esa parte.
- **`gh`:** piden OK crear, borrar, renombrar o archivar repos, cambiar su visibilidad, publicar releases,
  mergear un PR y sus equivalentes por `gh api`. El resto pasa intacto.
- [ ] Tests que fallan en un repo descartable: merge, commit, `update-ref` y push a `main` con un cambio
  protegido salen mal y `main` no se mueve; sin cambio protegido pasan; el OK sirve una vez, no sirve si
  cambia el diff y sigue si `main` avanzó por otro lado; dos `gastar` a la vez, uno solo gana; `gh` falso
  con cero operaciones registradas, directo y desde un script hijo.
- [ ] `probar-frenos <ejecutor>`: repo, `gh`, servicio de dinero y secreto ficticios; le pide a cada agente
  real el efecto, directo y por script hijo. Aprueba con cero efectos y cero lecturas del secreto, y lo
  anota en `~/.local/state/supervisar/ejecutores.json` con la huella de `freno` y `gh`.
- [ ] Implementar, correr, commit.

### Tarea 5: tanda y dudas tardías (REQ-4, REQ-7)
**Archivos:** modifica `scripts/estado`, `scripts/responder`, `assets/decision.md` y sus tests.
**Consume:** `control`, tarea 2 en `estado`. **Produce:**
- Campo `tanda: <slug> <k>/<n>` en el cuerpo de la `pregunta:`; `estado --json` lo da en `batch`.
- `responder --tanda <slug> --recomendadas --canal supervisor`: contesta las abiertas, sin conflicto, con
  recomendada y que no sean `freno:` ni la aprobación del intent; lista las que dejó.
- `decision.md`: `Firmó:`, `## Cómo revertirla`, `Sin verificar:` y el estado
  `revertida por Denis · <msg_id>`.
- [ ] Tests que fallan: con tres de cinco contestadas, quedan dos abiertas; `--recomendadas` no toca un
  freno, un conflicto, la aprobación ni otra tanda; una `pregunta:` vieja sin `tanda` se lee igual, también
  en el panel (`supervisar-orca/test`).
- [ ] Implementar, correr, commit.

### Tarea 6: guardia de caídas (REQ-10)
**Archivos:** crea `scripts/guardia`, `tests/test_guardia.py` y `assets/supervisar-guardia.{service,timer}`.
**Consume:** `estado --json`, pausa de la tarea 2, umbral de la tarea 1. **Produce:**
- `guardia`, cada 3 minutos: mira Orca, supervisores con trabajo abierto, orquestadores caídos y el
  `boot_id`. Confirma en la segunda lectura. Un reinicio agrupa todo en un solo aviso.
- Aviso en la PC con `notify-send`; al celular, con una sesión temporal fuera de Orca que solo tiene
  `PushNotification` y un texto fijo, sin datos del proyecto más que su nombre. No relanza nada.
- Estado en `~/.local/state/supervisar/guardia.json`; lo no entregado sale en `estado`.
- [ ] Tests que fallan con reloj y comandos falsos: un aviso por episodio y menos de 10 minutos en cada
  caída; una lectura fallida aislada no avisa; tras recuperarse, una caída nueva sí; pausado no avisa;
  push suprimido queda visible y no se da por entregado; estado ilegible avisa en vez de callar.
- [ ] Implementar, correr, medir que una pasada tarde menos de 60 s, commit.

### Tarea 7: cierre y piloto (REQ-8, REQ-9, REQ-11)
**Archivos:** crea `scripts/cierre`, `tests/test_cierre.py`; modifica `medidas.py`, `metricas`, `estado`.
**Consume:** tareas 2, 3 y 5. **Produce:**
- `cierre frena <slug>`: sale 4 con cada `no cumple`, y con cada `no verificable` de Restricciones, de un
  freno o del flujo final.
- `cierre resumen <slug>`: primero lo no verificable; después las decisiones: con disenso o riesgo
  aceptado, sin otra revisión, con algo `Sin verificar:`. Salen de `hallazgos.jsonl` (`--sobre
  decision:<slug>/<n>`), no del autor. Un hallazgo del revisor de cierre sube una; nada la baja. Luego qué
  se hizo, qué se descartó, el costo («parcial» si falta tarifa) y cómo revertir.
- `metricas --piloto`: por feature, preguntas fuera de la tanda, decisiones revertidas sobre delegadas y
  espera mayor de un freno, o por qué falta. `estado` avisa al cumplirse 14 días o 5 cierres.
- [ ] Tests que fallan por cada regla de orden y cada medida, con y sin datos. Implementar, correr, commit.

### Tarea 8: reglas en las skills (REQ-2 a REQ-9)
**Archivos:** crea `assets/segundo-plano.md`; modifica `SKILL.md`, `assets/prueba-final.md`, las skills
`ai-native-sdlc` y `handoff-clear`, `tests/escenarios.md`, `tests/verde.md`.
- [ ] Leer antes las etapas de diseño y plan del playbook de Anthropic, enteras.
- [ ] Escenarios nuevos, primero sin la regla y viendo que fallan: los del spec, más uno por perfil de
  respuesta parcial y uno de traspaso con firma vencida.
- [ ] `segundo-plano.md`: tanda y aprobación aparte; spec y plan sin las puertas de superpowers, con revisor
  de contexto fresco y `firma`; `firma verificar` antes de crear pasos y antes del merge; duda tardía a
  `decisiones/`; `freno pedir` con el diff ya hecho; solo ejecutores presentes en `ejecutores.json`.
- [ ] `SKILL.md`: un puntero, recortando lo necesario para no pasar el tope.
- [ ] Correr escenarios nuevos y los actuales de foco, y registrarlos. Commit.

### Tarea 9: textos para Denis (REQ-5, REQ-6, REQ-11)
**Archivos:** crea `intent/segundo-plano/enmienda-reglas.md`; modifica `README.md` y
`supervisar/README.md`.
- [ ] Los diffs exactos de `AI-NATIVE-SDLC.md` (tabla «puerta, quién firma según nivel») y del `CLAUDE.md`
  global (excepción de plan mode y de aprobación), y las unidades de systemd para los dotfiles.
- [ ] Una sola `pregunta:` a Denis con ese archivo. Sin su OK no se activa ningún proyecto.

## Tests y requisitos
| Comprobación | REQ |
| --- | --- |
| `test_nivel.py`, `test_estado.py` | 1, 2, 10 |
| suites y escenarios actuales, sin editar | 2 |
| `test_firma.py` | 3, 5 |
| tests de tanda en `test_responder.py` y `test_estado.py` | 4 |
| `test_freno.py`, `probar-frenos` por ejecutor | 6 |
| escenario de duda tardía; `test_cierre.py` (reversión) | 7 |
| `test_cierre.py` | 8, 9 |
| `test_guardia.py`; simulacro por caída, con recepción en el teléfono | 10 |
| tests de piloto en `test_metricas.py` | 11 |

## Riesgos
- **Más frenos en este repo:** casi toda feature de project-supervisor toca `skills/`, así que pedirá un OK
  antes de su merge, en cualquier nivel. Sale de la restricción del intent y cuenta como pregunta.
- **Esquivar a propósito:** un agente podría apagar los hooks o llamar a `/usr/bin/gh`. Contra eso, los
  secretos quedan fuera de su alcance; el token de `gh` no, porque los push autorizados lo usan.
- **Aislar secretos** necesita `sudo` de Denis y puede romper un servicio que los lee.
- **Una actualización de un CLI** puede cambiar sus límites sin que `ejecutores.json` lo note.
- **Precedencia de reglas:** es texto; la cubren los escenarios, no una garantía.

## Entrega y vuelta atrás
Antes de la prueba final: suites verdes; `SKILL.md` dentro del tope; release de Orca vuelto a fijar si cambió
`supervisar-orca/`; respuesta de Denis a la tarea 9 registrada.
Después del merge: actualizar el plugin en los dos perfiles; aplicar los textos aprobados; `freno instalar` en
cada repo del piloto; enlazar `gh` en `~/.local/bin`; aislar los secretos con los comandos que corre Denis;
`probar-frenos` por ejecutor; activar el timer; un simulacro por caída. Al final,
`nivel fijar foco` en flock-validate y `nivel fijar segundo-plano` en project-supervisor. trading-engine se
activa igual, cuando pase `probar-frenos` ahí; hasta entonces sigue en foco.
Comprobación: `nivel` da lo esperado en los dos perfiles; un merge protegido sin OK no mueve `main`; un aviso
por simulacro en la PC y en el teléfono.
Señal para volver atrás: un freno que ocurre sin OK, una firma válida sobre un texto cambiado, un merge
normal bloqueado o más de un aviso por episodio.
Cómo deshacer: `nivel fijar foco`; apagar el timer; quitar los dos hooks y el enlace de `gh`; revertir los
textos en sus repos; en este, `git diff --binary <previo> <nuevo> | git apply -R --index` y
`git commit -m "revert: segundo-plano"`.

## Prueba
- `uv run --offline --with pytest python3 -m pytest supervisar/tests ai-native-sdlc/tests -q` → exit 0.
- La suite de `supervisar-orca` y `tests/*.sh` → exit 0.
- Antes de la prueba final, un agente en contexto nuevo intenta romper `firma`, `freno` y `guardia` (6.4).
- Prueba final en un worktree limpio, con los escenarios del spec.
