# Paso 3: medir (REQ-9 y 10 del spec)

Creá `supervisar/skills/repartir/scripts/despachos.py` y `supervisar/tests/test_despachos.py`. Cambiá
`supervisar/skills/supervisar/scripts/metricas` y `supervisar/tests/test_metricas.py`.

- `despachos.py` une `despachos.jsonl`, lo que muestra Orca y el historial de lecturas (`cuotas/<día>.jsonl`), con las reglas
  de `decisiones/2-medicion.md`, en ese orden. Orca es la fuente de que un despacho existió, cuánto duró y cómo terminó:
  una línea sin su despacho en Orca (mismo run) se ignora; un despacho sin línea sale como «sin registro».
- `metricas` lo usa con una importación y una llamada: los otros intents tocan ese archivo y el merge tiene que ser de pocas
  líneas. La lógica y el texto de la sección van en `despachos.py`. Sale en Markdown y en `--json`, por slug y por rango.
- Muestra: cobertura (y cuáles faltan, por run), resultado por despacho y en total, cortes, esperas (cantidad y duración)
  por cuota, y duración por tipo y modelo con su cantidad de casos. Sin datos, lo dice; nunca un cero que parezca medido.
- Por rango cuentan todos los runs de Orca (`run-list`), con o sin `alta:`; hoy `metricas` solo mira los que tienen `alta:`,
  y sus otras secciones no cambian. Si Orca no devuelve algo o pagina, que se note: no lo cuentes como cero.
- Los formatos reales de `orca orchestration run-list`, `worker-list` y `task-list` (`--full --json`) los podés mirar en vivo,
  solo lectura; en los tests van recortados, sin textos de encargos.
- Qué tipos implementan y cuáles son arreglo sale de `assets/reparto.json`; los tests usan uno propio en una carpeta
  temporal, porque el real llega del paso 2. Si falta o no se puede leer, `metricas` lo dice y no se cae.
- Líneas inválidas: se cuentan y se muestran. Campos o eventos desconocidos se ignoran.
- **Tests:** los cuatro resultados y «en curso»; cada regla de fin y duración; corte solo con lectura de 1 % o menos entre
  despacho y fin; arreglo con y sin tarea padre; cobertura con runs sin `alta:`; esperas seguidas como una; reintento en la
  misma tarea; línea inventada ignorada; y que la salida de `metricas` sin registro siga siendo la de hoy más el aviso.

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
