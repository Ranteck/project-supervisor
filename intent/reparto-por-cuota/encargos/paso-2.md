# Paso 2: elegir y lanzar (REQ-1, 2 y 4 a 9 del spec)

Creá en `supervisar/skills/repartir/`: `scripts/repartir` y `assets/reparto.json`; y `supervisar/tests/test_repartir.py`.
Cambiá `supervisar/skills/supervisar/scripts/traspaso` y `supervisar/tests/test_traspaso.py`.

**Datos (`reparto.json`)**: tipos, umbrales y gastos de la decisión 1 y el spec; edad máxima de una lectura; orden de las
bolsas; y modelo y esfuerzo por bolsa y nivel. Nada de eso queda escrito en el código. Modelos:

| Bolsa (ejecutor) | bajo | medio | alto |
| --- | --- | --- | --- |
| `claude-personal` (`claude-personal`) | `claude-sonnet-5-6`, low | `claude-sonnet-5-6`, medium | no cubre |
| `codex` (`codex`) | `gpt-6.2-sol`, low | `gpt-6.2-sol`, medium | `gpt-6.2-sol`, high; siguiente: xhigh |
| `gemini` (`antigravity`) | `gemini-helium-medium` | `gemini-helium-high`; siguiente: `gemini-4-carbon-medium` | `gemini-helium-xhigh` |
| `agy-claude-gpt` (`antigravity`) | `claude-opus-5-5-medium` | `claude-opus-5-5-medium` | `claude-opus-5-5-high` |

`siguiente` es a qué subir si el anterior se quedó corto: `tabla` lo muestra y no se elige solo. Topes, que se usan solo
fijados: `gpt-6.3-astra`, `gemini-4-neon-*`, `gemini-4-carbon-high`, `claude-fable-5-2`, y los esfuerzos `max` y `ultra`.

**Comandos**
- `repartir tabla`: imprime la tabla desde `reparto.json`.
- `repartir cuotas [--json]`: por bolsa, libre por ventana, renovación, hora de lectura y estado (con el descuento).
- `repartir elegir --tipo T (--sonnet-alcanza|--sonnet-no-alcanza) [--modelo M --esfuerzo E --fijado-por QUIÉN] [--proyecto
  RUTA] [--json]`: proveedor, modelo, esfuerzo y motivo. No reserva.
- `repartir despachar`, lo mismo más `--worktree SEL --titulo TXT --spec-file ARCHIVO [--parent ID | --task ID]
  [--retry-of CTX] [--terminal HANDLE]`.

**Elección**, en este orden:
1. Bolsas lanzables: en segundo plano (`nivel`, importado o llamado, no copiado), solo ejecutores con certificado
   vigente, comprobado con la lógica que ya tiene `aislado`, sin copiarla ni cambiarla; `antigravity` nunca. En foco,
   todas. `claude-principal` no se elige sola. `claude-personal` solo si Sonnet alcanza y el nivel no es alto.
2. En el nivel del tipo: primero las que alcanzan y después las desconocidas, siempre en el orden Claude personal, Codex,
   Gemini, Claude/GPT. Lo libre se compara después del descuento de la decisión 1.
3. Si no queda ninguna y el tipo baja, repetí 2 en `bajo`.
4. Si no, no se lanza: dice qué bolsa se renueva primero y cuándo. `despachar` registra `espera` solo si lo que faltó es
   cuota; si faltó certificado, lo dice y no registra.
- Modelo fijado: no se sustituye. Si es tope y no alcanza, no se lanza y la salida trae el asunto y el cuerpo de la
  `pregunta:` para Denis (formato `opciones: a) … · b) … · contexto: … · resumen: …`), con lo que queda y lo que gastaría;
  mandarla es del orquestador. Si está desconocida, se lanza. La bolsa sale del modelo.
- `concilio` y `concilio-chico`: Codex y Antigravity; Claude personal reemplaza al que falte; con uno solo, se lanza y avisa.
  En `despachar`, `--worktree` se repite, uno por miembro.

**Lanzamiento** (`despachar`): reserva bajo `despachos.lock`, abre, espera `tui-idle`, corre `worker-start` y registra, según
la decisión 1. Comandos exactos en `supervisar/skills/supervisar/assets/segundo-plano.md`, «Lanzamientos en segundo
plano». En foco, Claude se abre con `orca terminal create` y `--permission-mode auto`; los demás, con `worker-start --agent`.
Nunca un modo que saltee permisos. A Codex, en segundo plano, se le suma al encargo la frase de certificación de ese archivo.
- **Diálogos:** `tui-idle` da bien aunque un diálogo de Claude Code tape la pestaña («Try the new fullscreen renderer?»,
  «Teach auto mode…»), y el Enter de `worker-start` lo aceptaría. Antes de `worker-start` leé la pantalla
  (`orca terminal read --terminal <h> --screen --json`) y seguí solo si se ve la entrada normal, sin menú. Si no, o si no
  se pudo leer: no toques nada, dejá la terminal abierta, anulá la reserva y salí con un código propio que nombre el
  handle y diga que ese menú lo contesta una persona. No copies el texto de la pantalla a logs. Hay pantallas de
  ejemplo en `supervisar/tests/pantallas`.
- `--terminal HANDLE`: no elige; copia bolsa, modelo y esfuerzo de la última línea `despacho` de ese handle y reserva y
  registra con el tipo nuevo. Sin línea previa, falla y lo dice.
- Si `worker-start` falla, la decisión 1 dice cuándo va `anulada`, cuándo `despacho` y cuándo queda la reserva. Si el
  worker salió pero no se pudo registrar, salí con error nombrando el despacho, sin tocar al worker.
- Argumentos siempre como lista; en `--command`, comillas con `shlex.quote`.

**`traspaso`:** `_SUBCOMANDOS_ORCA` reconoce lanzamientos; sumá `repartir despachar` (con ruta absoluta, relativa o
`python3 <ruta>`), para que desde el 30 % de contexto lo bloquee como a `worker-start`. `tabla`, `cuotas`, `elegir` y `--help`
no se bloquean. Es un hook en cada comando: sin demoras nuevas.

**Tests:** cada fila de «Tests a escribir» del plan con REQ-1, 2 y 4 a 9 que toque elegir, lanzar o registrar; dos
`despachar` a la vez con procesos reales; y el escenario «Bajar» y «Tope» del spec, con sus números.

## Contexto y reglas (iguales en los pasos 1, 2 y 3, que corren en paralelo)
- Leé primero, en `intent/reparto-por-cuota/`: `plan.md`, `spec.md`, `decisiones/1-formatos.md` y `decisiones/2-medicion.md`.
  Los formatos de esas decisiones son el contrato entre los tres pasos: usalos tal cual. Si uno no alcanza, no lo
  cambies: avisá con `orca orchestration ask` y seguí con lo que no dependa de eso.
- Antes de explorar corré `python3 /home/denis/Proyectos/project-supervisor/supervisar/skills/supervisar/scripts/grafos` en
  tu carpeta y esperá que termine. Código: `codegraph explore "<símbolos>"`; docs: `graphify query "<pregunta>"`.
- Uso real: un solo desarrollador en una sola PC y sus agentes. Lo más chico que cumpla los REQ, sin opciones de más.
- Test primero: escribí cada test, vé que falla por lo que falta y después implementá. Corré la suite entera antes de
  empezar (`python3 -m unittest discover supervisar/tests`) y anotá lo que ya falla: esas fallas no son tuyas.
- Los tests no usan red, cuentas, Orca ni agentes reales: comandos falsos en una carpeta temporal puesta en `PATH`, y
  `HOME`/carpetas de estado temporales. No lances agentes, no consultes cuotas reales ni escribas en
  `~/.local/state`.
- No abras `~/.claude*`, `~/.codex`, `~/.gemini` ni archivos de credenciales: sus reglas ya están cargadas en tu sesión.
- Python de la biblioteca estándar, con el estilo de los scripts vecinos de `supervisar/skills/supervisar/scripts/`.
  Datos externos: validados al entrar, con campos elegidos. Logs: JSON por stderr como los vecinos, con operación,
  resultado y código; sin secretos ni cuentas. Resultados por stdout.
- Cambiá solo los archivos de tu paso. No toques `aislado`, `freno`, `medidas.py`, `SKILL.md` de `supervisar`,
  `segundo-plano.md`, los README, `escenarios.md` ni `intent/`: van en otro paso. Otro problema que veas, reportalo.
- `assets/reparto.json` lo crea el paso 2, con esta forma mínima, que lee también el paso 3:
  `{"version": 1, "tipos": {"<tipo>": {"nivel": "bajo|medio|alto|tope", "baja": bool, "implementa": bool, "arreglo": bool}},
  "niveles": {"<nivel>": {"minimo": {"5h": n, "semana": n}, "gasto": {"5h": n, "semana": n}}}, …}`.
- Hacé la tarea vos, sin delegarla. Commiteá en tu rama (mensajes en inglés, estilo `feat(repartir): …`), sin push.

## Entrega (`worker_done`)
SHA del commit, archivos cambiados, comandos corridos con su resultado (cuántos tests, qué fallaba antes y qué falla
ahora), qué REQ cubre cada test y lo que quedó sin verificar o dudoso. Si algo no se pudo probar, decilo.
