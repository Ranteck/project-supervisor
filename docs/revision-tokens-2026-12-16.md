# Revisión del gasto de tokens de Project Supervisor

Fecha: 2026-12-16 · Estado: diagnóstico, sin cambios aplicados · Rango: 2026-12-14T00:00Z a
2026-12-16T17:33Z

Pedido de Denis: ver si el gasto está justificado, separando el supervisor y la coordinación del
trabajo de los workers, y recomendar cambios solo con evidencia. Sin cambiar código ni
configuración y sin correr nada nuevo para medir.

## Cómo leer los números

- **Medido**: sale de la telemetría (`~/.local/state/supervisar/otel/*.jsonl`, colector OTLP).
- **Estimado**: un cálculo hecho sobre lo medido; se dice cómo se hizo.
- **Faltante**: no hay dato. No es cero.
- **Costo**: precio de lista. Para Claude es el `cost_usd` que calcula Claude Code; para Codex,
  la tabla de `genai.py`. No es lo que se paga con la suscripción, pero sirve para comparar. El
  recurso escaso real es la cuota de cada proveedor, y la coordinación gasta la de Claude.
- **Tokens**: entrada nueva / caché leída / salida. Mezclarlos en un total confunde: en Opus, leer
  caché cuesta 20 veces menos que la entrada nueva.

Precios de Opus 5.5 deducidos por mínimos cuadrados de 3.197 pedidos, en USD por millón: entrada
4, escritura de caché 5 (5 min) u 8 (1 h), lectura de caché 0,20, salida 20.

## 1. Qué está implementado

| Pieza | Dónde | Estado |
| --- | --- | --- |
| Colector OTLP a JSONL | `supervisar/.../colector`, servicio de usuario | activo |
| `traza <slug>`: línea de tiempo y consumo por intent | `main` | anda; atribuye mal al supervisor (ver 7) |
| Vigía que despierta orquestadores quietos | `supervisar-orca` en `main` | activo |
| Compose de Langfuse | `supervisar/langfuse/compose.yaml` | 7 contenedores arriba |
| `metricas` y `medidas.py`: separan supervisor, orquestador, consulta, tareas y vueltas, con caché aparte y "sin datos" con motivo | `feat/project-supervisor` | sin mergear, prueba final pendiente |
| `responder`: registra por qué canal se contestó cada pregunta | `feat/project-supervisor` | sin mergear |

El análisis usa `metricas` tal cual, en solo lectura, desde el worktree de esa rama.

## 2. Panorama del rango

| Bloque | Costo | Dato |
| --- | --- | --- |
| Run `panel-claridad` | $87,10 | medido, parcial (5 de 26 agentes con datos) |
| Run intent raíz (métricas) | $56,50 | medido, parcial (5 de 20) |
| Run `telegram` | $43,37 | medido, parcial (9 de 15) |
| Run `canales` | $11,32 | medido (2 de 2) |
| Run `panel-proyectos` | $8,29 | medido, parcial (2 de 3) |
| Supervisor, 26 sesiones | $89,65 | medido; no se reparte por run |
| Sin atribuir | $128,08 | medido; desglose en 6 |

Claude en los worktrees del repo, en el rango: $431,90. Por effort: `xhigh` $319,4 (74 %), `high`
$57,7, `medium` $29,8, `max` $19,0, `low` $6,0. Por origen del pedido: hilo principal $261,78,
subagentes `general-purpose` $89,84 (casi todo graphify, ver 6), subagentes propios $58,15,
sugerencias de prompt $10,38 (180 pedidos), `hook_prompt` $6,96 (46), resumen al volver $1,92
(30), compactación $1,89.

## 3. La corrida analizada: `panel-claridad` (`run_c32b1dc5f516`)

Es la corrida cerrada más cara del rango. Duró 35 h 23 min: 13 h 29 min trabajando, 12 h 10 min con
un agente quieto, 59 min con preguntas abiertas y 8 h 44 min sin causa. Tuvo 14 preguntas, con
una espera máxima de 9 h 43 min y una mediana de 4 min 38 s.

### Por capa

| Capa | Tokens (nuevos / caché / salida) | Costo | Dato |
| --- | --- | --- | --- |
| Orquestador (3 sesiones Opus) | 3,57 M / 157,6 M / 0,64 M | $67,64 | medido |
| · revisiones en subagentes | | $21,15 | medido |
| · funciones automáticas de la interfaz | | $3,90 | medido |
| Arquitecto (Fable, 2 consultas) | 0,61 M / 17,0 M / 0,11 M | $17,66 | medido |
| Concilios de Codex (2) | 0,20 M / 1,72 M / 8,5 K | $0,62 | medido |
| 17 tareas y 2 concilios de Antigravity | | | faltante |
| Parte del supervisor en este run | | | faltante |

Las funciones automáticas de la interfaz son las sugerencias de prompt ($2,59), `hook_prompt`
($1,13) y el resumen al volver ($0,18).

Composición del costo del orquestador, estimada con los precios de arriba: lectura de caché 46 %,
escritura de caché 33 %, salida 19 %, entrada nueva 1 %. El effort pesa sobre la salida, que es
la parte chica.

Por origen del pedido: hilo principal $41,72 (425 pedidos), subagentes $21,15 (254), sugerencias
de prompt $2,59 (42), `hook_prompt` $1,13 (9), compactación $0,72 (3), resumen al volver $0,18 (3).

Por effort: `high` $7,30 (solo el tramo de intent y spec), `xhigh` $56,95 (desde la sesión
abierta en el traspaso de las 12:12 en adelante), `medium` $3,26 (subagentes).

### Orquestador por tramo de la línea de tiempo

| Tramo (UTC) | Costo | Pedidos | Salida | Caché leída |
| --- | --- | --- | --- | --- |
| 12-15 02:32 · intent y spec, con su concilio | $7,30 | 63 | 48,9 K | 9,8 M |
| 12-15 12:12 · plan, con su concilio | $5,23 | 46 | 36,5 K | 11,4 M |
| 12-15 12:46 · pasos 1 a 4, adversario, arreglos, primera revisión | $26,02 | 360 | 307,7 K | 61,9 M |
| 12-15 14:45 · espera de la captura y aceptación | $4,10 | 32 | 12,6 K | 8,2 M |
| 12-16 02:40 · opciones en filas, crítica de Fable, arreglos | $6,00 | 67 | 53,5 K | 21,2 M |
| 12-16 03:17 · orquestador quieto (worker abierto 9 h) | $0,00 | 0 | 0 | 0 |
| 12-16 12:39 · sesión nueva: N3, N9, opción A, Fable | $4,05 | 45 | 29,3 K | 8,9 M |
| 12-16 13:10 · revisiones de cierre y arreglo | $9,01 | 131 | 113,0 K | 15,3 M |
| 12-16 13:26 · 3 pruebas finales, pin, merge, cierre | $5,83 | 71 | 45,0 K | 21,8 M |

Las 9 h 22 min quieto no gastaron nada: esperar no es consumir.

### Paso por paso

| Paso | Medido | Resultado (fuente: `intent/archivo/panel-claridad/avance.md`) | ¿Valió? |
| --- | --- | --- | --- |
| Crítica Impeccable de Fable, antes del alta | $14,56 | 26 hallazgos (F1-F26) que definieron el intent | Sí |
| Intent y spec, orquestador en `high` | $7,30 | Los dos aprobados | Sí |
| Concilio del spec, Codex | 90,6 K / 605 K / 3,1 K · $0,26; Antigravity faltante | 10 cambios; entre ellos, un doble toque que contestaba a otro orquestador y un borrador que se perdía | Sí; el mejor costo por resultado del run |
| Plan y concilio del plan | $5,23 + Codex $0,36 | 8 cambios; detectó un test roto en `main` (copia de `estado`) | Sí |
| Pasos 1 a 4 | Workers faltantes | Entregados; el paso 2 tuvo 4 arreglos | Sin datos de costo |
| Adversario 6.4, Antigravity | Faltante | 4 defectos, uno con pérdida de datos (cerrar el aviso borraba el borrador) | Sí |
| Primera revisión (`/code-review` y `pr-review-toolkit`) | Unos $14,42 en subagentes Opus | Unos 7 defectos reales (REQ-11, REQ-13, REQ-6, umbral pisado) | Sí |
| Segunda crítica de Fable | $10,07 | Puntaje de 24 a 28 sobre 40; 17 de 21 resueltos; N1, un P1 que los tests no veían | Sí |
| Fable, opción A del control "Fuera de la PC" | $7,59 | El diseño que pidió Denis | Sí, era un pedido |
| Revisiones de cierre | $9,01 (subagentes $6,73) | `/code-review medium`: nada. `pr-review-toolkit`: 2 Important (tests, comentario) y 5 textos que fallan en el uso normal | Sí, con valor moderado |
| 3 pruebas finales, pin y merge | Orquestador $5,83; workers faltantes | La primera falló por el pin viejo del release (`test_catalogo.py`); la tercera hizo falta por traer `main` | Una vuelta se podía evitar |

## 4. Comparación con los otros runs que tienen datos

| Run | Total medido | Orquestador | Consulta | Tareas con datos | Tareas sin datos |
| --- | --- | --- | --- | --- | --- |
| `panel-claridad` | $85,92 | $67,64 | $17,66 | $0,62 | 19 |
| `telegram` | $42,61 | $25,66 | $12,54 | $4,41 | 6 |
| Intent raíz (`run_e692f911affd`) | $55,70 | $47,10 | $7,61 | $0,98 | 15 |
| Suma | $184,23 | $140,40 (76 %) | $37,81 (21 %) | $6,01 (3 %) | 40 |

En `telegram` se midieron 5 workers y un concilio de Codex: $2,44 en total. La revisión cruzada
8.4 de Astra costó $1,97. El 3 % de las tareas está sesgado hacia abajo porque Antigravity no se
mide, pero con lo medido la coordinación cuesta varias veces lo que cuestan los workers.

## 5. Supervisor

Unos $90 medidos en 26 sesiones (desglose sobre $88,18 al momento del cálculo).

- **Composición, estimada:** lectura de caché 51 %, escritura de caché 37 %, salida 10 %, entrada 2 %.
- **El tamaño del contexto define el costo por turno.** Hilo principal por tamaño de contexto:

  | Contexto | Pedidos | Costo | Por pedido |
  | --- | --- | --- | --- |
  | 100-200K | 159 | $12,2 | $0,077 |
  | 200-300K | 191 | $14,5 | $0,076 |
  | Más de 300K | 282 | $47,4 (63 %) | $0,168 |

- **Cada despertar reescribe la caché.** Después de más de 1 h quieto, la caché de 1 h expira. Hubo
  19 reescrituras grandes por $25,93 (29 %), hasta $4,05 cada una con contextos de 505K
  (`term_96f8db47`).
- **Effort:** `xhigh` $71,89 y `medium` $16,29. En `medium`, 330 tokens de salida por pedido; en
  `xhigh`, 557. La diferencia vale unos $0,005 por turno: no es lo que encarece.
- **Trabajo:** al menos 36 preguntas de los runs del rango, además de merges, altas, traspasos y
  limpieza. El costo por pregunta no se puede aislar.
- **Canales:** 34 de esas 36 preguntas figuran "canal sin datos". No se sabe cuántas contestó el
  supervisor por reglas y cuántas Denis.

## 6. Sin atribuir ($128,08)

| Terminal | Costo | Qué es | Evidencia |
| --- | --- | --- | --- |
| `term_93b66bf7` | $96,79 | Construcción inicial del grafo de graphify | Empezó 2026-12-15T02:28:06Z; `graphify-out/.graphify_python` es de 02:28:47Z (23:28:47 -03); 146 archivos de caché del grafo creados en esa ventana; $86,64 en subagentes `general-purpose` de Opus en `xhigh` |
| `term_ca614c86` | $14,56 | Crítica Impeccable de Fable que originó `panel-claridad` | 02:03-02:33Z del 15; Fable $10,6; commit `77bc8ef` "add the Impeccable critique" |
| Otras 8 | $18,6 | Sesiones chicas sin vínculo con run | — |

Graphify es un costo único de herramientas, no del flujo de supervisión; sus actualizaciones son
incrementales. La crítica de Fable cae acá porque fue anterior al alta del run.

## 7. Langfuse y `traza` de `main`: hoy no sirven para juzgar el costo

Traza `4d9dd3bd8659e0d46db57412a049ae96` (`panel-claridad`) en Langfuse:

| Observaciones | Tokens | Costo según Langfuse |
| --- | --- | --- |
| 293 `chat` | 61.206.807 | $243,58 |
| 5 participantes (`orquestador:…`, `consulta:…`, `concilio:…`) | 61.206.807 | $247,54 |
| Total | 122.413.614 | $491,12 |

1. **Cuenta los tokens dos veces.** Los participantes suman exactamente lo mismo que sus `chat`.
   Es el hallazgo F3 del plan de métricas, arreglado en `feat/project-supervisor` y sin mergear.
   Nadie comprobó si volver a exportar pisa las trazas viejas.
2. **Cobra la caché como entrada nueva.** Los `chat` llevan solo entrada y salida. Ejemplo: un
   `chat` de 323.749 tokens de entrada figura a $1,29, es decir, todo a $4 por millón, aunque casi
   todo es caché leída a $0,20. Por eso, la mitad que no está duplicada todavía muestra $243,58
   sobre 61 M tokens, cuando `metricas` da $85,92 para el run completo, de 181 M.
3. **La exportación es parcial.** Se hizo a mitad del run: 61 M de 181 M tokens.
4. **La atribución está mal.** `consulta:term_96f8db47` es una sesión del supervisor. `traza` de
   `main` comete el mismo error en 4 sesiones; `metricas` lo corrige.

Dividir por dos corrige los tokens, no el costo. Hasta que se mergee el arreglo y el exportador
mande la caché aparte, la fuente para juzgar el gasto es `metricas`.

## 8. Recomendaciones

### Conservar

Concilios, adversario 6.4, las dos rondas de revisión, las consultas a Fable, la prueba final y la
verificación de diffs del orquestador. Todos produjeron hallazgos reales, varios con pérdida de
datos o errores de lógica que los tests no veían, y, salvo las revisiones, cuestan poco al lado del
orquestador. Una sola corrida en que `/code-review medium` no encontró nada no alcanza para
sacarlo: en la primera ronda sí encontró.

### Cambiar, con evidencia

1. **Traspasar el supervisor antes de los 250-300K de contexto.** Por encima de 300K, el turno
   cuesta 2,2 veces más. Estimado: 282 turnos × $0,09 de diferencia ≈ $25 menos sobre unos $90 en
   este rango, menos $1-2 por cada traspaso extra. El estado ya se reconstruye desde Orca con
   `estado`. Riesgo: perder matices en el traspaso. En el orquestador no se ve el mismo efecto
   ($0,087 por turno por encima de 300K), así que no aplica ahí.
2. **Apagar las sugerencias de prompt en las pestañas de supervisor y orquestadores.** Costaron
   $10,38 en 180 llamadas para sugerir texto en pestañas donde Denis casi no escribe (1 respuesta
   por pestaña en `panel-claridad`). No se verificó el nombre exacto del ajuste.

### Coherencia con las reglas propias

`modelSettings` en `~/.claude-personal/settings.json` fija `effortLevel: "xhigh"` para Opus 5.5,
Sonnet 5, Sonnet 5.5 y Fable 5.2. Las pestañas se lanzan sin `--effort`, así que ese valor le gana
a la regla del CLAUDE.md global (supervisor en medium; orquestador en high para intent, spec y
plan, y en medium para ejecutar). Los datos no muestran que eso encarezca mucho: el orquestador
escribió 717 tokens por turno en `xhigh` y 776 en `high`. El efecto sobre la cantidad de turnos no
está medido. Hay que decidir entre pasar `--effort` al lanzar o actualizar la regla.

### Menor

Volver a fijar el pin del release (`orca-catalog.json`) antes de lanzar la prueba final. En
`panel-claridad` hizo fallar la primera prueba final, y el mismo choque apareció en
`feat/project-supervisor`. El costo de esa vuelta en los workers es faltante.

### Sin cambio

Graphify: es un costo único y no hay evidencia de que otro modelo dé el mismo grafo.

## 9. Evidencia mínima que falta

| Falta | Para qué | Lo mínimo |
| --- | --- | --- |
| Tokens de Antigravity | Comparar workers con coordinación en los runs que lo usan | `agy` solo muestra la cuota en porcentaje: tomar `agy usage` antes y después de cada worker, o encontrar un registro local con tokens (no revisado) |
| Parte del supervisor por run | Saber cuánto coordinar cuesta cada intent | Atribuir cada turno al run cuyo mensaje lo despertó |
| Canal de cada respuesta | Saber cuántas preguntas resolvió el supervisor por reglas | Mergear `responder` |
| Resultado de cada paso | Juzgar si valió sin leer `avance.md` a mano | Hallazgos aceptados y descartados por revisión, como números; es la enmienda que Denis propuso en `msg_031ba21669b6` |
| Effort contra resultado | Saber si `xhigh` vale lo que cuesta | Una comparación A/B; no se corrió por pedido de Denis |
| Origen de `hook_prompt` ($6,96) | Saber si sobra | La telemetría filtra el nombre del hook |

## 10. Límites de este análisis

- `panel-proyectos` y `canales` no se miraron por dentro.
- El ahorro de traspasar antes al supervisor es una estimación sobre turnos que se suponen del mismo
  tipo a cualquier tamaño de contexto. Se confirma comparando con `metricas` las corridas
  posteriores al cambio.
- Los totales del rango y por run difieren un poco ($87,10 contra $85,92 en `panel-claridad`)
  porque las ventanas de tiempo no son iguales.

## Cómo reproducirlo

Desde el worktree de `feat/project-supervisor`, todo en solo lectura:

```sh
S=supervisar/skills/supervisar/scripts
$S/metricas --desde 2026-12-14            # resumen del rango, con supervisor y sin atribuir
$S/metricas panel-claridad                 # por run: tareas, roles, vueltas y cobertura
$S/traza panel-claridad                    # línea de tiempo y reparto del tiempo (sin --exportar)
```

Los desgloses por origen del pedido, effort, tramo y tamaño de contexto salen de los eventos
`claude_code.api_request` del colector (`query_source`, `effort`, `cache_read_tokens`,
`cache_creation_*_tokens`, `output_tokens`, `cost_usd`), agrupados por `orca.terminal.handle`.

## 11. Propuesta: probar si el gasto vale

Candidata a enmienda del spec raíz (`intent/spec.md`, en `feat/project-supervisor`). Ese spec
mide consumo y vueltas, pero no lo que se obtuvo a cambio. Su apartado Concerns deja fuera
explícitamente "sesiones que gastan tokens sin aportar".

Denis, 2026-12-16: "Mi gran duda es cómo vamos a hacer las pruebas de que esos tokens sirvan o
termina siendo un gastadero. De que todos los procesos realmente valgan la pena o no." Sobre esta
propuesta: "Sí, mandásela al supervisor como enmienda". Retoma lo que había anotado en
`msg_031ba21669b6`: "si mayor consumo significa mejores cosas o no. Tal vez no es lineal".

### Qué medir

- **Pasos de verificación** (concilio, adversario, revisiones, Fable, prueba final):
  - **Rendimiento:** hallazgos aplicados, por severidad, divididos por los tokens del paso.
  - **Hallazgos únicos:** lo que solo ese paso encontró. Si siempre lo encuentra otro, el paso es
    redundante.
  - **Escapes:** lo que pasó de largo y apareció después (en un paso posterior, en la prueba
    manual o como bug en otro intent). Cuenta en contra del paso que debió atraparlo.
- **Coordinación** (supervisor y orquestador):
  - **Costo por paso aceptado y por intent cerrado.**
  - **Turnos sin acción:** un `prompt.id` de la telemetría que no deja ningún mensaje de Orca,
    commit ni tarea. Si se repite, es el gastadero más claro.

### Cómo probarlo sin corridas nuevas de producción

1. **Prospectiva, casi gratis.** Cada verificación anota sus hallazgos en un formato fijo: paso,
   revisor, modelo y effort, severidad, desenlace (aplicado, riesgo aceptado o descartado) y si
   otro paso también lo encontró. Los escapes se anotan cuando aparecen. `metricas` los cruza con
   los tokens. Hoy esos datos existen, pero como texto en `avance.md`.
2. **Retrospectiva, con pocos tokens y sin riesgo.** Se toman diffs pasados cuyos defectos ya están
   confirmados y se pasa la variante más barata del mismo paso (medium en vez de `xhigh`, Sonnet en
   vez de Opus, un revisor en vez de dos). Si encuentra lo mismo, el gasto extra no compraba nada.
   `eval-builder` sirve para code review. Gasta tokens, así que antes de correrla hace falta el OK
   de Denis.

### Orden sugerido

1. El registro fijo de hallazgos: sin él no se puede juzgar nada.
2. Una retrospectiva sobre las revisiones en subagentes Opus `xhigh`, la línea de verificación
   más cara (unos $21 por run en `panel-claridad`).

Los umbrales ("cuántas corridas sin aporte para sacar un paso") los decide Denis; son la pregunta
abierta del intent raíz. El intent ya pide "se ve si los tokens están bien o hay cosas que no
sirven", así que probablemente alcance con enmendar el spec. El texto de la enmienda vuelve a
Denis para su aprobación.
