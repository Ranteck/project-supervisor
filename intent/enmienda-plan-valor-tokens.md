# Enmienda al plan raíz: probar si el gasto de tokens vale (REQ-9 a REQ-14)
Estado: borrador · Fecha: 2026-12-17 · Para: `intent/plan.md` (aceptado; no se toca hasta tu OK)

Desde `intent/spec.md` `d7b05d0`. Diseño revisado por Fable 5.2 (8.3), «aprobado con cambios», ya
aplicados: `intent/respuesta-fable-plan-valor-tokens.md` (en adelante, R). Rutas sin prefijo:
`supervisar/skills/supervisar/`.

## Archivos que cambian
Existentes: `scripts/medidas.py`, `scripts/metricas`, `scripts/genai.py` (agente, origen, turno,
effort y tarifas de Gemini), `SKILL.md`, `supervisar/README.md`, `supervisar/tests/escenarios.md`,
`supervisar/tests/test_medidas.py`, `test_metricas.py`, `test_genai.py`.
Nuevos: `scripts/hallazgo`, `scripts/agy_uso.py`, `supervisar/tests/test_hallazgo.py`,
`test_agy_uso.py`.
No cambian `supervisar-orca/` ni `traza`: no hay que fijar otro release del plugin.

## Diseño
- **Registro (REQ-9, R §1).** Eventos solo agregados en `<git-common-dir>/supervisar/hallazgos.jsonl`,
  escritos solo por `hallazgo`: `revision` (con 0 o más hallazgos), `cambio` y `escape`. Se
  registra la revisión aunque no encuentre nada. Listas cerradas de paso, severidad y desenlace;
  clave de consumo `dispatch:`, `terminal:`, `agente:` o `workflow:`; base y commit con el SHA
  completo. Todo o nada, en una sola escritura.
- **Quién y cuándo.** El orquestador, después de verificar en el código: una sola llamada por
  verificación, con el desenlace ya decidido (unos US$ 1 por run, contra unos US$ 14 con tres
  llamadas por hallazgo). Él decide al anotar que dos revisores encontraron el mismo defecto.
  Confirmado = `aplicado` o `riesgo`, anotado por alguien que no es el revisor.
- **Arreglos.** Se enlazan en el título de su tarea (`arreglo paso 2: h_… …`); un id desconocido
  se avisa y no cuenta.
- **Únicos.** Entre todos los revisores del mismo commit; con uno solo, "sin comparación".
- **Antigravity (REQ-14, R §3).** `agy_uso.py` abre las bases con `mode=ro`, decodifica el campo
  `data` de `gen_metadata` y une con el dispatch por el preámbulo de Orca (`step_type = 14`),
  extrayendo en SQL solo el id, sin que el texto llegue a Python. Cada pedido va al último dispatch
  cuyo paso es menor o igual al primero que cubre. Si la salida no cierra con razonamiento +
  respuesta, "sin datos: formato de agy desconocido". El effort sale del `worker_done`.
- **Subagentes y turnos (REQ-12, REQ-14, R §4).** Subagentes por `query_source` `agent:` y
  `agent_id`; los de workflow, por `workflow.run_id`. El turno es `session.id` + `prompt.id` del
  hilo principal. El tamaño de contexto es la entrada total del primer pedido del turno, con la
  marca "frío" si más de la mitad es entrada nueva.
- **REQ-11.** Por paso aceptado: el total del run dividido por los pasos aceptados, con el costo
  directo de cada paso al lado; por intent, la suma de sus runs. La salida dice que el orquestador
  no se reparte por paso.

## Tests a escribir
| Test (comportamiento observable) | REQ |
| --- | --- |
| `hallazgo revision` guarda revisión y hallazgos con listas cerradas; una línea inválida rechaza todo; dos escrituras simultáneas dejan dos líneas | REQ-9 |
| `cambio` y `escape` desde otro worktree; un arreglo enlazado por título cuenta como fruto de la revisión; un id desconocido se avisa | REQ-9, REQ-4 |
| Revisión sin hallazgos: "0 hallazgos" con su costo, sin cociente | REQ-9, REQ-10 |
| Dos revisores del mismo commit: únicos, confirmados, costo en dólares de lista con tokens y cociente; uno solo: "sin comparación"; dos revisiones con la misma clave suman el costo una vez | REQ-10 |
| Escape contra su paso; paso sin registro detectado por estructura, incluido el adversario 6.4 | REQ-10, REQ-6 |
| Resumen por rango de REQ-10 y REQ-11 con un escape de otro worktree | REQ-10, REQ-11 |
| Costo por paso aceptado y por intent; run abierto: "sin datos: intent sin cerrar" | REQ-11 |
| Costo por turno con tamaño de contexto, marca "frío", modelo y effort | REQ-12 |
| Subagente que sigue en el turno siguiente: queda entero en su revisión; subagentes con modelo y effort, fuera de "orquestador" y de "sin tarea" | REQ-14 |
| `agy`: dos dispatches en una conversación se reparten por paso; formato desconocido o base ilegible: "sin datos" solo para su dispatch; la salida y el `--json` no tienen texto de la conversación | REQ-14, REQ-6 |
| Partición con subagentes y `agy`: la suma da el total | REQ-14, REQ-3 |
| Arreglo cuyo padre no es un paso cuenta como vuelta | REQ-4 |

REQ-13 no se construye: corrida a mano con el OK de Denis. El plan deja el registro que la alimenta.

## Orden de trabajo
1. En paralelo, sin archivos en común: a) `agy_uso.py` (ids de dispatch → modelo, pedidos, entrada
   total, caché, salida y motivo); b) `genai.py` y `medidas.py`: subagentes, modelo, effort y
   turnos, con la clave del acumulador como (dueño, agente); c) `hallazgo` y `SKILL.md`.
2. `medidas.py` y `metricas`: une a, b y c; REQ-10, REQ-11, REQ-4 y la salida de REQ-12. Arregla
   aquí los arreglos sin paso padre (deuda) y reconoce el adversario 6.4.
3. Adversario (6.4): partición, doble conteo y privacidad. Después, las revisiones de cierre se
   anotan con `hallazgo`: es su primer uso real.

Workers de nivel medio, revisión 8.2 y prueba final, según la cuota del momento.

## Riesgos
- El formato de `agy` no está documentado y Orca puede cambiar su preámbulo: los avisos de
  formato y de "ningún worker unido" lo cubren. El consumo es un piso.
- El registro vive en `.git` sin versionar: se pierde si se borra.
- Langfuse no muestra Antigravity: su total queda por debajo del de `metricas` (va en el README).
- `medidas` sigue con el tope de 30.000 mensajes de `estado`.

## Entrega y vuelta atrás
Antes de la prueba final: `python3 -m pytest supervisar/tests` en verde, y guardar
`metricas --desde 2026-12-14 --hasta 2026-12-16 --json` de antes del cambio.
Después del merge: ninguno; la skill se lee desde la carpeta principal.
Comprobación: `metricas panel-claridad` da 19 dispatches de `agy`, 653 pedidos, 7.103.406 de
entrada nueva, 94.182.465 de caché y 853.742 de salida (unos US$ 24,1). El mismo rango cerrado
mantiene los totales de los runs sin Antigravity, salvo el reparto con los subagentes.
Señal para volver atrás: `metricas` falla en un run que antes andaba, o cambia el total de un run
sin Antigravity.
Cómo deshacer: `git diff --binary <previo> <nuevo> | git apply -R --index`,
`git commit -m "revert: valor-tokens"` y push.

## Prueba
La suite, y a mano: la comprobación de arriba; `metricas` sobre `run_e692f911affd` muestra las dos
sesiones de orquestador en Fable `xhigh`; una revisión anotada con `hallazgo` aparece en su run.

Con esta enmienda el plan pasa el tope de 750 palabras, como el spec.
