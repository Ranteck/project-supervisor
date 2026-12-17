# Respuesta de Fable: plan de REQ-9 a REQ-14

**Veredicto: aprobado con cambios.** La estructura sirve. Cuatro puntos fallan con los datos reales, y
uno de ellos pide corregir una frase del spec, con OK de Denis.

| # | Qué dice el borrador | Qué pasa | Cambio |
| --- | --- | --- | --- |
| 1 | Registrar cada hallazgo | Una revisión que no encontró nada no deja rastro: sale "sin registro" y se pierde justo el gasto que se busca | Registrar la **revisión**, con 0 o más hallazgos |
| 2 | Separar subagentes por `parent_agent_id` | Ese atributo no aparece en ningún pedido: separaría cero | Usar `agent_id` |
| 3 | Leer columnas numéricas y `ctx_…` de `gen_metadata` | No hay columnas de tokens, y el id está en otra tabla | Decodificar el blob (sección 3) |
| 4 | Conversación con más de un dispatch a "sin atribuir" | Perdería cerca del 25 % de la salida de `agy` | Cortar por paso: es exacto |

**Dos errores míos de la consulta anterior:**
- Propuse unir las revisiones en subagentes por sesión y `prompt.id`, y así quedó en REQ-9. No sirve: 49
  de 139 subagentes (US$ 72 de 189) siguen en un turno posterior al que los lanzó.
- Los números de Antigravity quedaron cortos: mi lector salteaba los bloques de más de 4.000 bytes. Los
  corregidos están en la sección 5.

Medí sobre `~/.local/state/supervisar/otel` (desde 2026-12-14) y las 879 bases de `agy`, en solo lectura.

## 1. Registro de hallazgos (REQ-9, REQ-10)
De acuerdo con `<git-common-dir>/supervisar/hallazgos.jsonl`, solo agregado: lo comparten todos los
worktrees, que es lo que necesita un escape de otro intent, y ya hay precedente.

**Quién decide que dos hallazgos son el mismo: el orquestador, al anotar.** Ya lo hace cuando arma el
veredicto del concilio. El defecto se escribe una sola vez, con la lista de quienes lo encontraron. No hay
que comparar textos después.

```
hallazgo revision --run run_… --paso revision --sobre cierre --rango <base>..<commit> \
  --revisor tests=agente:a0e3… --revisor codex=dispatch:ctx_… <<'E'
importante | aplicado | tests,codex | src/x.ts:20 | cerrar el aviso borra el borrador
menor | descartado | codex | README.md:12 | nombre confuso
E
```

Imprime `r_…` y un `h_…` por línea. Otros dos comandos, para lo que llega después:
- `cambio --id h_… [--desenlace …] [--tambien r_…/<revisor>]`
- `escape (--de r_… | --run … --paso …) --donde paso|manual|otro-intent [--hallazgo h_…] <título>`

| Evento | Campos |
| --- | --- |
| `revision` | id, fecha, run, paso, sobre, base y commit (SHA completos), autor, revisores `{nombre, clave, modelo?, effort?}` |
| `hallazgo` | id, revisión, encontrado por, severidad, desenlace, ubicación, título |
| `cambio`, `escape` | id al que apuntan y lo que cambia |

- **Listas cerradas.** Paso: `concilio`, `adversario`, `revision`, `fable`, `prueba-final`. Severidad:
  `critico`, `importante`, `menor`. Desenlace: `aplicado`, `riesgo`, `descartado`. Sin esto, el resumen por
  rango no puede agrupar.
- **Clave de consumo:** `dispatch:ctx_…`, `terminal:term_…`, `agente:<agentId>` o `workflow:<id>`.
- **Modelo y effort** son opcionales al anotar: si faltan, `metricas` usa los observados con la clave.
- **Confirmado** = `aplicado` o `riesgo`, anotado por alguien que no es el revisor. El autor sale solo de
  `ORCA_TERMINAL_HANDLE`. No hace falta un comando `confirmar`.
- **Base además de commit:** sin ella, REQ-13 no puede rearmar el diff.
- **Todo o nada:** una línea inválida rechaza el comando entero. Se escribe con un solo `os.write`.
- **El arreglo se enlaza en el título de su tarea** (`arreglo paso 2: r_… …` o `h_…`). `medidas` ya clasifica
  por título, así que sobra el comando `arreglo`. Un id desconocido se avisa y no cuenta como enlace.

**Únicos:** entre todos los revisores del mismo commit. Si hubo uno solo, muestra "sin comparación"; si no,
quien corre solo siempre parece imprescindible.

## 2. Quién escribe
El orquestador, después de verificar en el código (8.2). Lo que cuesta es **cada llamada**, no el largo del
texto: un pedido más con la caché tibia sale entre US$ 0,07 y 0,13 según el contexto.

Estimado para un run como `panel-claridad` (unos 60 hallazgos en unas 12 verificaciones):

| Diseño | Llamadas | Costo |
| --- | --- | --- |
| Borrador: `nuevo`, `confirmar` y `desenlace` por separado | unas 180 | unos US$ 14 |
| Una por verificación | unas 12 | alrededor de US$ 1 |

En `SKILL.md`: una sola llamada por verificación, con el desenlace ya decidido y, si se puede, en el mismo
Bash que ya iba a correr.

## 3. Antigravity (REQ-14)
`gen_metadata` tiene `idx`, `data` (protobuf) y `size`. Campos que usé, deducidos:

| Ruta en `data` | Qué es |
| --- | --- |
| `1.4.2` · `1.4.5` · `1.4.4` | entrada nueva · caché leída · caché escrita (en `panel-claridad`, siempre 0) |
| `1.4.3` | salida; es igual a `1.4.9` (razonamiento) + `1.4.10` (respuesta) |
| `1.19` | modelo, sin effort |
| `2` | lista de pasos (`steps.idx`) que cubre el pedido |

**Unión con el dispatch.** El id está en `steps.step_payload`, en las filas con `step_type = 14` (lo que
recibe el agente), como `--dispatch-id ctx_…` del preámbulo de Orca. Buscar cualquier `ctx_` no sirve: 308 de
735 conversaciones nombran más de uno. Con el patrón del preámbulo no hubo ninguna entrada ambigua.

**Corte.** Cada pedido va al último dispatch cuyo paso es menor o igual al primero de su campo `2`. En 40.717
filas los pasos nunca retroceden y ninguna cae antes del primer dispatch. A 131 les falta el campo: van con
la fila anterior o, si son la primera (54), con el primer dispatch.

**Para el implementador:**
- **Privacidad:** el texto no tiene por qué llegar a Python. `substr(step_payload, instr(…) + 14, 16)`
  devuelve solo el id; da los mismos 874 ids que leer el texto.
- **Abrir con `mode=ro`, sin `immutable=1`:** las bases usan WAL, e `immutable` ignora lo que un worker vivo
  todavía no volcó.
- **Control de formato:** si `1.4.9 + 1.4.10 ≠ 1.4.3`, "sin datos: formato de agy desconocido". Hoy cierran
  todas. Si el run tiene workers de `agy` y no se une ninguno, también se avisa.
- **Entrada total = nueva + caché**, porque `_finalizar_bucket` resta la caché.
- **Effort:** sale de `workerSettings.configured.model` del `worker_done` (`gemini-4-hydrogen-high`). Está en 90
  de 104 dispatches recientes; si falta, "sin datos". La etiqueta `…-tiered-xhigh` de la base no es el effort
  pedido.
- **Tarifas:** agregar Gemini a `genai.py`, con fuente y fecha. Un modelo sin tarifa deja el costo parcial.

## 4. Subagentes y turnos (REQ-12, REQ-14)
**Subagentes.** Separé por `query_source` con prefijo `agent:`, que coincide con tener `agent_id`. El nombre
está en `agent.name`, pero falta en los forks. El orquestador ve ese mismo id como `agentId` en el resultado
de `Agent`: coincide en los 91 que no son de workflow. Los 48 de workflow se unen por `workflow.run_id`.

**Turno.** Sí, `prompt.id` junto con `session.id`, solo con los pedidos que no son de subagentes. En 550 turnos,
modelo y effort nunca cambian dentro de uno.

**Tamaño de contexto: la entrada total del primer pedido del hilo principal**, no la del último. Es lo que el
turno hereda, o sea, lo que un traspaso habría ahorrado. Además, en 360 de 550 turnos el último pedido no es
del hilo principal, sino una sugerencia o un subagente.

**El tamaño solo no alcanza para decidir.** Importa si la caché venció:

| Contexto heredado | Primer pedido, caché tibia (mediana) | Caché fría (mediana) |
| --- | --- | --- |
| 100-200K | US$ 0,04 | US$ 1,17 |
| 200-300K | US$ 0,06 | US$ 1,84 |
| Más de 300K | US$ 0,09 | US$ 3,21 |

Son todas las sesiones de Claude de la máquina, no solo las de supervisión. 49 arranques en frío con más de
100K sumaron US$ 93 de 444 (21 %). Mostrá cada turno como "frío" si más de la mitad de su primer pedido es
entrada nueva: el dato ya está. La decisión que habilita es traspasar **antes de una pausa larga**.

## 5. El borrador entero

### Archivos
Faltan `scripts/genai.py` y `test_genai.py`: `uso()` tiene que devolver agente, origen, turno y effort, y ahí van
las tarifas. No se copia a `supervisar-orca`, así que es cierto que no hay que fijar otro release.

### Orden, con más paralelismo
1. En paralelo, sin archivos en común:
   - a. `agy_uso.py`. Interfaz: ids de dispatch → modelo, pedidos, entrada total, caché, salida y motivo.
   - b. `genai.py` y `medidas.py`: subagentes, modelo, effort y turnos, en la misma pasada. `resolver_dueno` no
     cambia; la clave del acumulador pasa a (dueño, agente).
   - c. `hallazgo` y `SKILL.md`.
2. `medidas.py` y `metricas`: unir a, b y c; REQ-10, REQ-11, REQ-4 y la salida de REQ-12.
3. Adversario (6.4), que el borrador no menciona: partición, doble conteo y privacidad. Después, las
   revisiones de cierre, anotadas con `hallazgo`: son su primer uso real.

### Definiciones que faltan
- **REQ-11:** por paso aceptado = total del run ÷ pasos aceptados, con el costo directo de cada paso al lado.
  Por intent = suma de sus runs. El orquestador no se puede repartir por paso, y la salida lo dice.
- **Paso sin registro:** se detecta por estructura (tareas, consultas y subagentes). Hoy "adversario 6.4" se
  clasifica como construcción (`_CONCILIO_RE`): hay que reconocerlo.
- **Arreglos cuyo padre no es un paso** (deuda, 18 casos): arreglalo en el paso 2. Si no, "vueltas evitables"
  nace mal contada, y es la misma función.

### Tests que faltan
| Test | REQ |
| --- | --- |
| Revisión sin hallazgos: "0 hallazgos" con su costo, sin cociente | REQ-9, REQ-10 |
| Un solo revisor del commit: "sin comparación" | REQ-10 |
| Dos revisiones con la misma clave: el costo se suma una vez | REQ-10 |
| Resumen por rango de REQ-10 y REQ-11, con un escape anotado desde otro worktree | REQ-10, REQ-11 |
| Subagente que sigue en el turno siguiente: queda entero en su revisión | REQ-14 |
| Partición con subagentes y `agy`: la suma da el total | REQ-14, REQ-3 |
| `agy`: dos dispatches en una conversación se reparten por paso (reemplaza el de "sin atribuir") | REQ-14 |
| `agy`: una base ilegible deja "sin datos" solo a su dispatch | REQ-14, REQ-6 |

### Riesgos y entrega
- "Si se elige la decisión 1 a" no remite a nada: el borrador no tiene opción a.
- Sumá el riesgo de que Orca cambie el preámbulo: lo cubre el aviso de la sección 3.
- Langfuse no va a mostrar Antigravity, así que su total queda debajo del de `metricas`. Decilo en el README.
- **Comparación:** guardá `metricas --desde 2026-12-14 --hasta 2026-12-16 --json` antes del merge. Con el rango
  abierto, los totales cambian solos.
- **Números a verificar en `panel-claridad`:** 19 dispatches, 653 pedidos, 7.103.406 de entrada nueva,
  94.182.465 de caché y 853.742 de salida; unos US$ 24,1. Reemplazan a 7,0 M, 90,6 M, 836 K y US$ 23,6.

### REQ-13
De acuerdo con no construirlo. Es MAY, y todavía no hay datos que digan sobre qué paso correrlo.

## Qué necesita el OK de Denis
Una frase de REQ-9, ya aprobada: donde dice "sesión y turno si corrió en subagentes", poner "**id del subagente
o del workflow** si corrió en subagentes". Lo demás es diseño y entra con la aprobación del plan.

## Qué no verifiqué
- Los campos de `agy` son deducidos; que las sumas cierren no prueba que coincidan con lo que cobra Google.
- El precio de Gemini es el de la consulta anterior; no lo volví a mirar.
- El costo de anotar es una estimación.
- No corrí la suite ni escribí código del plan.
