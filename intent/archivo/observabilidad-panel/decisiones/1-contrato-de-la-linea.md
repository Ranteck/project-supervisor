# 1. Contrato entre `traza` y el panel
Estado: aceptada con el spec · Fecha: 2026-12-24, revisada el 2026-12-26 · Firmó: orquestador

## Contexto
El panel tiene que mostrar los números de `traza` sin repetir su lógica (REQ-6), sin textos de mensajes (REQ-9) y sin frenar las
preguntas (REQ-8). `traza` tarda de 2 a 17 segundos por trabajo y Orca corta un pedido del panel a los 30.

## Opciones
- **A. `traza` agrega una salida JSON con campos permitidos y el plugin la corre por trabajo.** Pros: un solo cálculo; un trabajo
  lento o roto no arrastra a los demás; sigue el patrón de `estado --json`. Contras: relee el correo de Orca en cada corrida.
- **B. Una sola corrida para todos los trabajos.** Pros: lee el correo y la telemetría una vez. Contras: nada aparece hasta que
  termina el más lento, y un fallo los tira a todos.
- **C. Leer los datos desde Langfuse.** Contras: deja de ser opcional (REQ-10) y tiene hasta una hora de atraso.

## Elegida y por qué
A. Dos órdenes, las dos solo leen y escriben un objeto JSON en stdout:

`traza --recientes --json`: los abiertos, con el mismo criterio que `estado`, y los cerrados en los últimos 7 días. Un trabajo por
intent: el de su última alta.

    {"version": 1, "trabajos": [
      {"run": "run_…", "intent": "intent/x/intent.md", "estado": "abierto|terminado|abandonado", "cerrado": "<ISO UTC>|null"}]}

`traza <ruta del intent> --json`:

    {"version": 1, "run": "run_…", "intent": "…", "trace_id": "…", "estado": "abierto|terminado|abandonado",
     "calculado": "<ISO UTC>", "inicio": "<ISO UTC>", "duracion_s": 0,
     "fase_actual": "<fase>|null",
     "fases": [{"fase": "intent|spec|plan|implementación", "estado": "aceptada|en curso|pendiente|no aplica", "fecha": "<ISO UTC>|null", "duracion_s": "0|null"}],
     "tiempos": {"trabajando_s": 0, "respuesta_s": 0, "quieto_s": 0, "sin_causa_s": 0, "aproximado": true},
     "consumo": <consumo>, "marcas": {"sin_entregar": 0, "repetido": 0},
     "agentes": [{"id": "…", "rol": "orquestador|worker|concilio|consulta|prueba final",
                  "titulo": "<título de la tarea>|null",
                  "estado": "trabajando|terminado|sin_entregar|en curso|traspasada|terminada|null",
                  "inicio": "<ISO UTC>|null", "duracion_s": "0|null", "aproximada": true, "consumo": <consumo>,
                  "marcas": ["sin_entregar", "repetido"]}]}

`<consumo>`: `{"entrada": 0, "cache": 0, "salida": 0, "costo_usd": 0.0, "parcial": false}`. Cada número puede ser `null`, que es «sin
datos». `entrada` no incluye la caché. `parcial` es cierto si a algún agente que trabajó le falta telemetría o tarifa.
En un agente, `parcial` es cierto si parte de su uso no tiene tarifa o su telemetría está incompleta, aunque haya un subtotal; en el trabajo, si lo es en
alguno. El objeto `<consumo>` va siempre: sin ningún dato, sus números son `null` y `parcial` es cierto.
El consumo del trabajo es la suma de sus agentes: hoy `traza` no calcula ese total, y se agrega también al
Markdown. El de Codex ya se estima por el modelo de cada pedido desde `telemetria-aislado` (`_costo_codex`).

Reglas:
- En un trabajo abierto, la duración y las esperas corren hasta `calculado`, no hasta el último evento: hoy `traza` las corta en
  `max(todas_fechas)`, y se corrige ahí, también en el Markdown. Un trabajo cerrado termina en su `cierre:`, aunque lleguen avisos después.
- Una fase dura desde que se aceptó la anterior (la primera, desde el inicio) hasta que se aceptó ella; la que está en curso, hasta
  `calculado`; `implementación` va del plan aceptado al cierre.
- Vale la última aceptación vigente: si se retiró, la fase vuelve a estar en curso. Cambiar el plan ya aceptado no abre otra fase ni cuenta
  como repetido.
- Una fase aceptada antes del inicio conserva su fecha, con duración `null`; la siguiente arranca en el inicio.
- `terminado` es lo que dijo el `cierre:`. El panel lo muestra como «cerrado»: si la prueba final lo respalda (`sin verificar`, `no verificable`) ya
  lo informa `estado`, y no se repite.
- Un trabajo cerrado tiene `fase_actual` en `null`, y la fase que nunca se aceptó va «no aplica».
- `implementación` no tiene firma: en un trabajo `terminado` con el plan aceptado va `aceptada`, con la fecha del `cierre:` y su duración. Toda fase «no aplica»
  (también la `implementación` de un abandonado) lleva `fecha` y `duracion_s` en `null`. Un trabajo abierto siempre tiene `fase_actual`. (Precisado el
  2026-12-26, al revisar la tarea 1.)
- Los tiempos bloqueados del renglón son `respuesta_s` y `quieto_s`; `sin_causa_s` va aparte. Los cuatro suman `duracion_s`.
- Cuando dos se pisan gana, en este orden: trabajo medido, pregunta abierta, quieto, trabajo estimado por falta de telemetría. Hoy lo estimado
  tapa 20 h 26 min de preguntas abiertas.
- `respuesta_s` une los tramos de todas las preguntas, sin sumar dos veces los que se pisan. Cuenta las anuladas y las reemplazadas. Termina en la
  primera respuesta válida según `supervisar`: una contestada con otro texto sigue contando hasta que se cierra.
- Cualquier mensaje dirigido al run, a una sesión, a un worker o a un dispatch puede abrir un tramo quieto, desde que se creó. Las tareas
  `espera:` no explican tiempo: no guardan cuándo terminó la espera.
- `quieto_s` es solo lo medido: un mensaje sin entregar, hasta que se entrega o el trabajo da otra señal (mensaje propio, alta, tarea nueva o
  telemetría), y uno entregado, hasta que su destinatario reacciona según su telemetría. Si nada pasó después, corre hasta `calculado`. Si el
  destinatario no tiene telemetría, su demora en reaccionar va a `sin_causa_s`. Un alta posterior corta siempre la espera de la sesión
  anterior. Hoy 154 de 177 horas «quieto» son mensajes sin marca de entrega en trabajos que siguieron andando.
- Estado de un agente: `terminado` si su tarea quedó `completed`, porque alguien aceptó la entrega aunque después se haya parado al worker;
  `trabajando` si su dispatch sigue activo; si no, `sin_entregar` (parado, fallido, cancelado o bloqueado con el worker caído).
- Un agente es una tarea con dispatch, tenga hijas o no. Una tarea sin dispatch (paso contenedor, `espera:`, gate) no lo es.
- Un agente dura desde su primer dispatch hasta el fin del último, no desde que se creó la tarea hasta que se la aceptó. Sin `inicio`,
  su `duracion_s` es `null`; `tiempos`, `marcas` y la duración del trabajo nunca lo son.
- `repetido` lleva: lo que `medidas.clasificar_tareas_y_vueltas` da en sus tres listas (vueltas, frutos y arreglos sin padre); toda tarea cuyo
  título empieza con «arreglo»; la que tuvo más de un intento; y una tarea `revisión intent/…` si otra con el mismo título terminó antes de
  que empezara. Lo cancelado que nadie rehízo lleva solo `sin_entregar`: de las tres listas no se toma `worker_parado_o_relanzado` si la tarea
  tuvo un solo intento. Una tarea que nunca se lanzó no lleva marca.
- `titulo` solo sale de una tarea. Sesiones y consultas van con `null` y el panel las nombra por su rol.
- Una sesión del orquestador es `en curso` (la última alta de un trabajo abierto), `traspasada` o `terminada`. Si está viva, caída o
  dormida ya lo dicen los grupos del panel. Su `duracion_s` es el tramo entre altas y el panel la rotula así, no como trabajo. La que está
  `en curso` se rotula «última sesión»: puede no haber nadie. Altas seguidas de la misma pestaña son una sola sesión.
- Otro orquestador que solo escribió al trabajo no es agente suyo.
- Las filas sin tarea son consultas solo si su telemetría corrió en un worktree dedicado del trabajo y suma 1.000 tokens o más (las consolas que
  apenas abrieron Claude suman 9 o menos; la consulta real más chica, 21.731). Un handle conocido solo por el correo no es agente ni suma:
  casi siempre es el supervisor. Una terminal viva sin telemetría tampoco, porque al cerrarla cambiaría el número. Vale también para el
  Markdown y lo que se exporta, y no toca a una tarea cuyo título la haga ver como consulta.
- Una consulta suma lo que gastó su sesión dentro de la ventana del trabajo, y el panel la rotula «sesión entera». Dura desde su primer evento
  hasta el último, y su `estado` es `null`.
- `inicio` del trabajo es su primera alta. Las fases aceptadas antes conservan su fecha.
- `incompleto` (booleano, opcional; sin él vale `false`), al nivel del trabajo: Orca ya no guarda las tareas o los workers del run (`run_not_found`). Con él,
  `consumo.parcial` es cierto y el panel dice que faltan los workers. También es `parcial` si alguna línea de telemetría no se pudo leer. (Agregado el
  2026-12-26, tras la revisión: 2 de 18 trabajos recientes ya no tienen su run.)
- El JSON no lleva asuntos, cuerpos, handles, rutas de disco ni el texto del cierre.
- Error: código de salida 1, stdout vacío y el evento de siempre en stderr.

Límites conocidos, para los Concerns del spec:
- Una consulta lanzada a mano fuera de los worktrees del trabajo no cuenta. En la foto del 2026-12-24 parecen ser cuatro terminales; una sola,
  19,21 USD de los 39,15 de `pestana-en-blanco`.
- Lo que corrió antes de la primera alta no cuenta, aunque sea del trabajo: en `telemetria-aislado`, una revisión del spec de 2,87 millones de tokens.
- `metricas` puede dar otro total: usa otras ventanas y sí lee a Antigravity, que acá queda «sin datos».
- Mientras falte telemetría, mucho tiempo cae en «sin causa»: puede ser trabajo, noche o una sesión parada.
- Una revisión repetida con otro título (p. ej. «concilio plan, ronda 2») no se detecta.

## Consecuencias
El plugin suma copias de `traza`, `genai.py`, `medidas.py` y `agy_uso.py`, que `tests/supervisar-orca-copia.sh` compara. Un campo nuevo
no rompe al panel; sacar o renombrar uno pide subir `version`, y el plugin rechaza una que no conoce.

## Cómo revertirla
Sacar `--json` y `--recientes` de `traza`, sus tests y las cuatro copias, junto con la sección del panel que los usa.

## Quién decidió
El orquestador, dentro del spec firmado. Denis eligió el panel de Orca (`msg_e5c55d64d2c8`) y qué trabajos se ven (`msg_626ad2d27879`).
