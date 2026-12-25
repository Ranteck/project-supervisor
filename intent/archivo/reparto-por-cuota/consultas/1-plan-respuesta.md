# Respuesta de arquitectura (8.3): plan de reparto-por-cuota

Fable 5.2, 2026-12-24, solo lectura. Leí intent, spec, medición, avance, «Lanzamientos» y el código citado.

## Un dato que faltaba y cambia tres decisiones
El certificado de cada ejecutor guarda el hash de `aislado` y de `freno` (`aislado:328-330` y `:525`): cualquier
cambio en uno de los dos vence todos los certificados y pide repetir `probar-frenos`. Por eso propongo que este intent
**no toque `aislado` ni `freno`**. Descarta 1c y 2b, y decide la 6.

## 1. Cuotas adentro: a), lector propio con timer, cada 5 minutos
- Motivo: la guardia vigila caídas con 90 s y no debe fallar por un proveedor lento; `freno` es la frontera de
  permisos y además dejaría que una sesión aislada dispare lecturas con credenciales a pedido.
- Cada 5 minutos: con el tope de 15, una lectura fallida no alcanza para volverla «desconocida»; con 10, sí.
- Forma de `cuotas.json` (lo caro de cambiar después): por bolsa, la **última lectura buena** (libre y renovación de
  cada ventana, hora) y el **último intento** (hora y código). REQ-4 lo necesita: una bolsa bajo el umbral sigue así
  hasta su renovación aunque después no se pueda leer, y eso solo se sabe si la lectura buena no se pisa con el fallo.
- Escritura atómica por `rename`, como `guardia`: `supervisar-control` entra como carpeta, así que adentro se ve.
  Salida con campos elegidos (3.5): `agy usage` puede traer la cuenta.
- Los lectores corren en paralelo, cada uno con su corte. `uso-claude.sh` se reutiliza con `CLAUDE_CONFIG_DIR`
  explícito para los dos perfiles (sin él cae en `~/.claude`). El lector nunca renueva un token vencido: competiría con
  la sesión viva; esa bolsa queda «desconocida».
- Cambiaría la elección: un proveedor que limite las consultas (429 en el endpoint de uso de Claude, que no es
  público). Ahí esa bolsa pasa a 10 minutos; no todo el lector.
- Riesgo que el plan tiene que cubrir: una lectura de hasta 5 minutos no ve lo que se acaba de lanzar, y los pasos se
  lanzan en paralelo (un `gpt-6.2-sol` medium gasta 9 a 17 puntos de la ventana de 5 h). Tres workers lanzados juntos
  ven el mismo 40 %. Lo más chico: al elegir, descontar el gasto medido del nivel por cada despacho de esa bolsa
  registrado después de la hora de la lectura.

## 2. Quién registra: a), `despachar`, sin respaldo en `aislado`
- Motivo: es el único punto que conoce a la vez tipo, elección y despacho, y sirve igual en foco
  (`worker-start --agent --model`) y en segundo plano. La línea se escribe después de `worker-start`, con el id de
  despacho que devuelve; si la escritura falla, sale con error y nombra el despacho, sin tocar al worker.
- Lanzamiento a mano: de acuerdo, `metricas` lo cuenta como «sin registro» y nada más. El escenario «Registrar» del
  spec ya lo prevé («nombra lo no registrado»). `segundo-plano.md` deja `despachar` como único comando de lanzamiento.
- Respaldo que descarto por ahora: que `aislado` escriba ejecutor, modelo y terminal en cada lanzamiento. Sería lo único
  que de verdad no depende del agente, pero cuesta una recertificación y el 0 de 42 de hoy no viene de agentes que se
  saltean el paso, sino de que el camino documentado no puede llevar el modelo.
- Cambiaría la elección: que la primera medición muestre «sin registro» por encima de un 5 % de los despachos.
  Entonces se suma esa línea a `aislado`, junto con otro cambio que ya obligue a recertificar.
- Un handle con más de un despacho: `despachar --terminal <handle>` no elige de nuevo; copia modelo y esfuerzo de la
  línea anterior de ese handle (se fijan al lanzar, `fuentes-anthropic.md`) y registra el tipo nuevo.

## 3. Dónde y con qué forma: `~/.local/state/supervisar/despachos.jsonl`, alcanza
- Global y no por repo como `hallazgos.jsonl`: las bolsas y las esperas cruzan proyectos. Cada línea lleva proyecto y run.
- Escribir con `control.agregar` (`control.py:109`, append bajo `flock`), que ya existe; no un escritor nuevo.
- Que sea escribible desde cualquier sesión aislada alcanza con una condición: **Orca es la fuente de que un despacho
  existió, cuánto duró y cómo terminó; el archivo solo agrega etiquetas**. `metricas` usa una línea solo si su despacho
  existe en Orca para ese run. Una línea inventada se ignora y una borrada aparece como «sin registro». Ningún freno ni
  firma lee este archivo.
- No es una línea por despacho sino por evento: `despacho` y `espera` (decisión 5). Campos de `despacho`: hora,
  proyecto, run, despacho, tarea, terminal, tipo, nivel, si Sonnet alcanza, bolsa, ejecutor, modelo, esfuerzo, motivo,
  si el modelo venía fijado, y lo que quedaba libre en la bolsa elegida con la hora de esa lectura.
- Cambiaría la elección: que una decisión de control pase a leerlo. Ahí va a `supervisar-control` con un escritor afuera.

## 4. Dónde vive: skill nueva `repartir`, en `supervisar/skills/repartir/`
- Motivo: la regla vale también en proyectos sin supervisor, y la skill `supervisar` solo se activa al orquestar un
  intent. Además, archivos nuevos no chocan con `dormidas-motivo` ni `revision-por-riesgo`, que tocan `SKILL.md` y
  `medidas.py`. Al lado de `supervisar` para importar `control`, `nivel` y `estado` sin copiar nada.
- Una sola fuente: sí. Tabla y umbrales en un archivo de datos; `repartir tabla` lo imprime; `SKILL.md` no la copia y
  el `CLAUDE.md` global solo nombra la skill.
- En `metricas` y `medidas.py`, lo de despachos va en un módulo nuevo, con una importación y una llamada en los
  existentes, para que el merge con los otros dos intents sea de pocas líneas.
- Cambiaría la elección: nada que yo vea; meterla en `supervisar` solo ahorra una carpeta.

## 5. Cortes y esperas: se derivan al medir, sin texto de terminal ni declaración
- Espera: sí, la registra el script cuando responde «ninguna alcanza» (evento `espera`, con la bolsa que se renueva
  primero y cuándo). `metricas` cuenta episodios: las esperas seguidas de un run hasta su próximo despacho son una, y
  duran de la primera a ese despacho. Así repetir la consulta no infla la cuenta.
- Corte: un despacho que Orca muestra sin cierre aceptado, cuya bolsa figura agotada en la lectura más cercana a su
  última actividad. Una regla para las cinco bolsas. El texto de la terminal cambia con cada versión; la declaración
  depende del agente; el registro de sesión solo lo tengo medido en Codex.
- Requiere lo que marco abajo como decisión que falta: el historial de lecturas.
- Cambiaría la elección: revisar a mano los primeros diez cortes y encontrar alguno con la bolsa por encima de cero
  (límites por modelo que `agy usage` o el endpoint de Claude no muestran). Ahí se suma la señal propia de ese
  proveedor: en Codex el porcentaje de su registro de sesión, en Claude el `api_error` 429 de la telemetría.

## 6. Telemetría de las sesiones aisladas: arreglo aparte, y pronto
- Motivo: ningún REQ la pide (con la 5 derivada de las lecturas), toca `aislado` y por lo tanto vence los
  certificados, y la lista `ENV` es una frontera de credenciales que merece su propia revisión. La causa está deducida,
  no probada: va como fix con su test de regresión.
- Comprobé la deducción en el código: `~/.zshenv` exporta `CLAUDE_CODE_ENABLE_TELEMETRY` y cinco `OTEL_*` solo con
  `ORCA_TERMINAL_HANDLE`, y `aislado:36-43` con `--clearenv` no pasa ninguna. La red no está aislada, así que el
  colector en `127.0.0.1:4318` se alcanza. El fix pasa esos nombres exactos, no el prefijo `OTEL_`:
  `OTEL_EXPORTER_OTLP_HEADERS` puede llevar credenciales.
- Conviene avisarle ya al supervisor: cada día en segundo plano pierde los tokens que miden `metricas` y Langfuse.
  `revision-por-riesgo` toca `freno` y ya obliga a recertificar; si este fix entra con él, se recertifica una vez.

## Decisión que falta
**Guardar el historial de lecturas.** El lector agrega cada lectura a un archivo por día en `supervisar-control`.
Sin eso no hay cómo contar cortes (5) ni medir cuánto gasta una tarea en Claude y Antigravity, que `medicion.md` da
por «sin medir»; el spec revisa los umbrales con 30 despachos por nivel y el primer mes es la base. Lo que no se
guarda desde el primer día no se recupera.

## Choques con el spec
Ninguno que pida cambiarlo. Dos lecturas mías, para que el plan las diga:
- REQ-9, «sin depender del agente»: lo leo como «registrar no es un paso aparte de lanzar», no como «imposible lanzar
  sin registro». Si Denis lo lee de la segunda forma, hace falta el respaldo en `aislado` y su recertificación.
- REQ-7: lo mecánico es que `despachar` no lanza el modelo tope y devuelve la pregunta armada; mandarla al panel
  sigue siendo del orquestador.
