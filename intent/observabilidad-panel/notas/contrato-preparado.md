# 1. Contrato entre `traza` y el panel
Estado: propuesta · Fecha: 2026-12-24 · Firmó: orquestador

## Contexto
El panel tiene que mostrar los números de `traza` sin repetir su lógica (REQ-8), sin textos de mensajes (REQ-11) y sin frenar las
preguntas (REQ-10). `traza` tarda de 2 a 17 segundos por trabajo y Orca corta un pedido del panel a los 30.

## Opciones
- **A. `traza` agrega una salida JSON con campos permitidos y el plugin la corre por trabajo.** Pros: un solo cálculo; un trabajo
  lento o roto no arrastra a los demás; sigue el patrón de `estado --json`. Contras: relee el correo de Orca en cada corrida.
- **B. Una sola corrida para todos los trabajos.** Pros: lee el correo y la telemetría una vez. Contras: nada aparece hasta que
  termina el más lento, y un fallo los tira a todos.
- **C. Leer los datos desde Langfuse.** Contras: deja de ser opcional (REQ-12) y tiene hasta una hora de atraso.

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
     "consumo": <consumo>, "marcas": {"sin_entregar": 0, "repetido": 0}, "consultas_sin_datos": 0,
     "agentes": [{"id": "…", "rol": "orquestador|worker|concilio|consulta|prueba final",
                  "titulo": "<título de la tarea>|null",
                  "estado": "trabajando|terminado|sin_entregar|en curso|traspasada|terminada|null",
                  "inicio": "<ISO UTC>|null", "duracion_s": 0, "aproximada": true, "consumo": <consumo>,
                  "marcas": ["sin_entregar", "repetido"]}]}

`<consumo>`: `{"entrada": 0, "cache": 0, "salida": 0, "costo_usd": 0.0, "parcial": false}`. Cada número puede ser `null`, que es «sin
datos». `entrada` no incluye la caché. `parcial` es cierto si a algún agente que trabajó le falta telemetría o tarifa.

Reglas:
- En un trabajo abierto, la duración y las esperas corren hasta `calculado`, no hasta el último evento: hoy `traza` las corta en
  `max(todas_fechas)`, y se corrige ahí, también en el Markdown. Un trabajo cerrado termina en su `cierre:`, aunque lleguen avisos después.
- Una fase dura desde que se aceptó la anterior (la primera, desde el inicio) hasta que se aceptó ella; la que está en curso, hasta
  `calculado`; `implementación` va del plan aceptado al cierre.
- Vale la última aceptación vigente: si se retiró, la fase vuelve a estar en curso. Cambiar el plan ya aceptado no abre otra fase ni cuenta
  como repetido.
- Una fase aceptada antes del inicio conserva su fecha, con duración `null`; la siguiente arranca en el inicio.
- Un trabajo cerrado tiene `fase_actual` en `null`, y la fase que nunca se aceptó va «no aplica».
- Los tiempos bloqueados del renglón son `respuesta_s` y `quieto_s`; `sin_causa_s` va aparte.
- Estado de un agente: `terminado` si su tarea quedó `completed`, porque alguien aceptó la entrega aunque después se haya parado al worker;
  `trabajando` si su dispatch sigue activo; si no, `sin_entregar` (parado, fallido, cancelado o bloqueado con el worker caído).
- Un agente es una tarea con dispatch, tenga hijas o no. Una tarea sin dispatch (paso contenedor, `espera:`, gate) no lo es.
- Un agente dura desde su primer dispatch hasta el fin del último, no desde que se creó la tarea hasta que se la aceptó.
- `repetido`: su tarea figura en las vueltas de `medidas.clasificar_tareas_y_vueltas` o tuvo más de un intento, o es la segunda revisión o
  posterior del mismo artefacto (dos revisores en paralelo sobre la misma versión no cuentan). `metricas` no cuenta esas revisiones
  como vueltas y sigue igual.
- `titulo` solo sale de una tarea. Sesiones y consultas van con `null` y el panel las nombra por su rol.
- Las consultas sin telemetría ni duración no van en la lista: se cuentan en `consultas_sin_datos`.
- Una sesión del orquestador es `en curso` (la última alta de un trabajo abierto), `traspasada` o `terminada`. Si está viva, caída o
  dormida ya lo dicen los grupos del panel. Su `duracion_s` es el tramo entre altas y el panel la rotula así, no como trabajo. La que está
  `en curso` se rotula «última sesión»: puede no haber nadie. Altas seguidas de la misma pestaña son una sola sesión.
- Otro orquestador que solo escribió al trabajo no es agente suyo.
- Un handle conocido solo por el correo no es agente del trabajo ni suma consumo: suele ser el supervisor. Cuenta como consulta solo
  quien corrió en un worktree dedicado del trabajo (`traza:1051-1082`). Vale también para el Markdown y lo que se exporta.
- `inicio` del trabajo es su primera alta. Las fases aceptadas antes conservan su fecha.
- El JSON no lleva asuntos, cuerpos, handles, rutas de disco ni el texto del cierre.
- Error: código de salida 1, stdout vacío y el evento de siempre en stderr.

Sin verificar: si alguna consulta lanzada a mano en la carpeta principal queda afuera por la regla del supervisor.

## Consecuencias
El plugin suma copias de `traza`, `genai.py`, `medidas.py` y `agy_uso.py`, que `tests/supervisar-orca-copia.sh` compara. Un campo nuevo
no rompe al panel; sacar o renombrar uno pide subir `version`, y el plugin rechaza una que no conoce.

## Cómo revertirla
Sacar `--json` y `--recientes` de `traza`, sus tests y las cuatro copias, junto con la sección del panel que los usa.

## Quién decidió
El orquestador, dentro del spec firmado. Denis eligió el panel de Orca (`msg_e5c55d64d2c8`) y qué trabajos se ven (`msg_626ad2d27879`).
