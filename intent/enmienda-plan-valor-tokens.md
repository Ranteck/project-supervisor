# Enmienda al plan raíz: probar si el gasto de tokens vale (REQ-9 a REQ-14)
Estado: borrador · Fecha: 2026-12-17 · Para: `intent/plan.md` (aceptado; no se toca hasta tu OK)

Desde `intent/spec.md` `d7b05d0`. Rutas sin prefijo: `supervisar/skills/supervisar/`. Las
decisiones marcadas «(Fable)» esperan la revisión del arquitecto (8.3).

## Archivos que cambian
Existentes: `scripts/medidas.py`, `scripts/metricas`, `SKILL.md`, `supervisar/README.md`,
`supervisar/tests/escenarios.md`, `supervisar/tests/test_medidas.py`, `test_metricas.py`.
Nuevos: `scripts/hallazgo`, `scripts/agy_uso.py`, `supervisar/tests/test_hallazgo.py`,
`test_agy_uso.py`.
No cambian `supervisar-orca/` ni `traza`: no hace falta fijar otro release del plugin.

## Decisiones (Fable)
1. **Registro de hallazgos (REQ-9).** Mi elección: eventos de una línea, solo agregados, en
   `<git-common-dir>/supervisar/hallazgos.jsonl`, escritos solo por `scripts/hallazgo` (`nuevo`,
   `confirmar`, `desenlace`, `escape`, `arreglo`), como `responder` con `respuestas.jsonl`.
   Alternativas: `intent/<slug>/hallazgos.jsonl` versionado (trazable, pero da conflictos entre
   ramas y un escape escribe en un intent ajeno o archivado); líneas `hallazgo · …` en el cuerpo
   de `worker_done` (sin archivo nuevo, pero la confirmación y el escape llegan después y no
   tienen dónde ir).
2. **Quién escribe.** Mi elección: el orquestador, al revisar cada entrega de verificación (8.2).
   Así la confirmación en el código es de alguien distinto del revisor, y sirve también para
   las revisiones en subagentes, que no escriben archivos. El escape lo anota quien lo encuentra.
3. **Antigravity (REQ-14).** Mi elección: `agy_uso.py` abre las bases de
   `~/.gemini/antigravity-cli/conversations/` en solo lectura y lee solo las columnas numéricas y
   el id `ctx_…` de `gen_metadata`. Si una conversación nombra más de un dispatch, va a "sin
   atribuir". Si falta una columna esperada, sale "sin datos: formato de agy desconocido".
4. **Subagentes y turnos (REQ-12, REQ-14).** Mi elección: separar los subagentes por
   `parent_agent_id`, definir el turno por `prompt.id` y tomar como tamaño de contexto la entrada
   total (nueva + caché) del último pedido del turno. Falta confirmar qué atributo usó Fable en su
   medición.

## Tests a escribir
| Test (comportamiento observable) | REQ |
| --- | --- |
| `hallazgo nuevo` guarda paso, revisor, modelo, effort, severidad, desenlace, commit y clave de consumo; rechaza campos faltantes o una severidad desconocida | REQ-9 |
| `confirmar` del mismo revisor se rechaza; `escape` exige el paso que debió atraparlo; `arreglo` enlaza una tarea a su hallazgo | REQ-9 |
| Dos escrituras simultáneas dejan dos líneas; una línea corrupta se salta y suma "sin datos" | REQ-9, REQ-6 |
| Dos revisores del mismo commit: únicos 2 y 1, solo cuentan los confirmados, costo en dólares de lista con tokens y cociente | REQ-10 |
| Un escape cuenta contra su paso; un paso sin registro dice "sin datos: sin registro" | REQ-10, REQ-6 |
| Arreglo enlazado a un hallazgo: "fruto de la revisión", aparte de las vueltas evitables | REQ-9, REQ-4 |
| Costo por paso aceptado y por intent cerrado; un run abierto dice "sin datos: intent sin cerrar" | REQ-11 |
| Costo por turno de supervisor y orquestador con tamaño de contexto, modelo y effort | REQ-12 |
| Base de `agy` de prueba: tokens del dispatch, una conversación con dos dispatches va a "sin atribuir", un formato desconocido da "sin datos", y la salida y el `--json` no contienen el texto de la conversación | REQ-14, REQ-6 |
| Subagentes fuera de "orquestador" y de "sin tarea", con modelo y effort por agente | REQ-14 |

REQ-13 no se construye: es una corrida a mano (por ejemplo, con `eval-builder`) que pide el OK de
Denis. El plan solo deja el registro que la alimenta.

## Orden de trabajo
1. `agy_uso.py` y, en `medidas.py`, el consumo de Antigravity, los subagentes aparte y el modelo
   y effort por agente (REQ-14). Se prueba sobre runs cerrados sin gastar tokens de modelos.
2. `hallazgo`, su registro y en `SKILL.md` cuándo se anota cada evento (REQ-9). Va en paralelo
   con 1: no comparten archivos.
3. `medidas.py` y `metricas`: rendimiento, únicos, escapes y fruto de la revisión; costo por paso
   aceptado y por intent (REQ-10, REQ-11, REQ-4). Va después de 1 y 2.
4. Costo por turno (REQ-12), después de 3, porque toca los mismos archivos.

Workers de nivel medio, revisión 8.2 y prueba final, según la cuota del momento.

## Riesgos
- El formato de `agy` no está documentado y puede cambiar: el consumo es un piso y se avisa.
- Si se elige la decisión 1 a, el registro no se versiona: se pierde si se borra el `.git`.
- Anotar hallazgos gasta tokens del orquestador: el formato tiene que ser de una línea.
- `medidas` sigue con el tope de 30.000 mensajes de `estado`.

## Entrega y vuelta atrás
Antes de la prueba final: `python3 -m pytest supervisar/tests` en verde.
Después del merge: ninguno (no toca el plugin de Orca); la skill se lee desde la carpeta principal.
Comprobación: `metricas panel-claridad` muestra el consumo de Antigravity (Fable midió unos
US$ 23,6) y los subagentes aparte; `metricas --desde 2026-12-14` mantiene los totales de los runs
sin Antigravity, salvo el reparto entre orquestador y subagentes.
Señal para volver atrás: `metricas` falla en un run que antes funcionaba, o cambia el total de un
run sin Antigravity.
Cómo deshacer: `git diff --binary <previo> <nuevo> | git apply -R --index` y
`git commit -m "revert: valor-tokens"`, push.

## Prueba
La suite, y a mano: `metricas panel-claridad` contra los números de Fable (7,0 M de entrada
nueva, 90,6 M de caché, 836 K de salida en Antigravity); `metricas` sobre `run_e692f911affd`
muestra las dos sesiones de orquestador en Fable `xhigh`; un hallazgo de prueba anotado con
`hallazgo` aparece en `metricas` de su run.

Nota: el plan aceptado ya está cerca del tope de 750 palabras; con esta enmienda lo pasa, igual
que el spec.
