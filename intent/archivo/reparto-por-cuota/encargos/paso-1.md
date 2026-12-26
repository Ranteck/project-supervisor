# Paso 1: lector de cuotas (REQ-2, 3 y 4 del spec)

Creá en `supervisar/skills/repartir/`: `scripts/leer-cuotas`, `assets/supervisar-cuotas.service` y
`assets/supervisar-cuotas.timer`; y `supervisar/tests/test_leer_cuotas.py`.

- `leer-cuotas` consulta en paralelo, cada una con su propio corte de tiempo: `codex app-server` (bolsa `codex`),
  `agy usage` (`gemini` y `agy-claude-gpt`) y `jam-noctura/skills/despertador-limite/scripts/uso-claude.sh`, una vez por
  perfil con `CLAUDE_CONFIG_DIR` explícito: `~/.claude-personal` (`claude-personal`) y `~/.claude` (`claude-principal`).
  Reutilizá ese script sin cambiarlo y ubicalo por ruta relativa al plugin. Nunca renueves un token.
- Escribe `cuotas.json` (atómico, por `rename`) y el historial por día, en la carpeta de control que ya resuelve
  `control.py` (respeta `SUPERVISAR_CONTROL_DIR`). Un fallo actualiza `intento` y no pisa `buena`. Un proveedor colgado o
  con formato cambiado no demora a los otros ni pierde su lectura buena. Al matar un proveedor, matá su grupo de procesos.
- Cuidado con el sentido: los proveedores informan uso y acá se guarda lo **libre** (100 menos lo usado).
- Codex: el protocolo sale de `codex app-server generate-json-schema --out <carpeta temporal>`, que anda sin
  credenciales. Es JSON-RPC por stdio: `initialize`, `initialized` y la lectura de límites. Las ventanas se reconocen por
  `windowDurationMins` (300 y 10080), no por su posición.
- `agy usage`: el formato real no está verificado. Mirá solo su ayuda; parseá de forma estricta y, si no coincide, código
  `formato`. Dejalo en una función aparte, fácil de corregir con la muestra real. Suponé que puede traer la cuenta.
- `leer-cuotas --muestra`: como dice `decisiones/1-formatos.md`. Tacha por defecto y deja pasar solo lo permitido. No
  escribe archivos.
- Ningún correo, token, id de cuenta ni texto de error del proveedor llega a archivos, logs ni `--muestra`: probalo con
  respuestas falsas que los traigan en cada proveedor, también en stderr y en claves inesperadas.
- Unidades systemd como las plantillas `supervisar-guardia.*` de `supervisar/skills/supervisar/assets/`: mismos marcadores
  de ruta, cada 5 minutos, con un plazo mayor que la suma del corte más largo. No las instales. El `PATH` tiene que
  alcanzar para `codex`, `agy`, `jq` y `curl`: si uno vive fuera de lo habitual, dejá un marcador y documentalo ahí.
- Salida: 0 si pudo escribir, aunque fallen proveedores (queda en `codigo`); distinta de 0 si no pudo escribir.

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
