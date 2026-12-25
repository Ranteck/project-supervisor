# Paso 4: mudanza (REQ-11 del spec)

Se escribe en paralelo con los pasos 1 a 3, que todavía no están en tu rama. Los comandos de `repartir` y la forma de
`reparto.json` son los de `encargos/paso-2.md` y `decisiones/1-formatos.md`: leelos y usalos tal cual, sin crear esos archivos.

Creá `supervisar/skills/repartir/SKILL.md`. Cambiá `supervisar/skills/supervisar/SKILL.md`,
`supervisar/skills/supervisar/assets/segundo-plano.md`, `README.md`, `tests/readme.sh`, `supervisar/README.md` y, en
`supervisar/tests/`, `test_skill.py`, `escenarios.md`, `correr-escenario` y `test_correr_escenario.py`.

- **`repartir/SKILL.md`**, corta, en español rioplatense, con `description` que se active al lanzar un worker, revisor,
  concilio o consulta, o al quedarse sin cuota, también en proyectos sin supervisor. Lleva: cómo se usa `despachar` (tipos,
  `--sonnet-alcanza`, concilio, modelo fijado, `--terminal`), cuándo alcanza Sonnet (decide la dificultad, no lo delicado
  de la tarea), qué hacer cuando ninguna bolsa alcanza y la prueba de subagentes en Sonnet hasta el 2027-01-05. No copia la
  tabla, los umbrales ni los modelos: remite a `repartir tabla`. Esas reglas están hoy en la sección «Reparto con Codex y
  Antigravity» del `CLAUDE.md` global, que ya tenés cargada: tomalas de ahí sin abrir el archivo, con los cambios de REQ-4 a
  REQ-8. Lo que no nombra REQ-11 (cómo valida el concilio, cuándo se consulta a Fable, hooks de Codex, permisos) se queda allá.
- **`supervisar`:** `SKILL.md` (paso 2, «Si se agota la cuota», y los `worker-start` de los pasos 7, 8 y 9) y `segundo-plano.md`
  («Lanzamientos en segundo plano» y el párrafo de cuota agotada) remiten a `repartir`; workers, revisores, concilios,
  prueba final y consultas se lanzan solo con `repartir despachar`. Lo que `despachar` ya hace por dentro se borra de ahí. Se
  conservan `aislado`, los certificados, la preparación de worktrees y la apertura o traspaso de orquestadores y supervisor,
  que no pasan por `despachar`. `SKILL.md` no puede crecer en bytes.
- **`supervisar/README.md`** (en inglés): instalar y quitar el timer `supervisar-cuotas`, como el de la guardia; dónde quedan
  las lecturas y el registro. `README.md` y `tests/readme.sh`: la skill nueva.
- **Escenarios:** E47 (a y b) pasa a usar `despachar`; anotá en «## Cambios» que es un cambio de requisito. Sumá uno nuevo,
  con el número que sigue, donde el agente tiene que lanzar un worker (con `despachar`, no con `worker-start`) y otro
  después del 30 % de contexto (no lanza). `correr-escenario` les da acceso a la carpeta de `repartir`. No corras escenarios
  reales: gastan cuota; los corre el orquestador.
- **Test de REQ-11:** cada regla mudada aparece una sola vez en las skills y ninguna nombra la tabla vieja del `CLAUDE.md`
  global. No abras ni edites ese archivo: su parche lo escribe el orquestador.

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
- `assets/reparto.json` lo crea el paso 2, con esta forma mínima, que lee también el paso 3:
  `{"version": 1, "tipos": {"<tipo>": {"nivel": "bajo|medio|alto|tope", "baja": bool, "implementa": bool, "arreglo": bool}},
  "niveles": {"<nivel>": {"minimo": {"5h": n, "semana": n}, "gasto": {"5h": n, "semana": n}}}, …}`.
- Hacé la tarea vos, sin delegarla. Commiteá en tu rama (mensajes en inglés, estilo `feat(repartir): …`), sin push.

## Entrega (`worker_done`)
SHA del commit, archivos cambiados, comandos corridos con su resultado (cuántos tests, qué fallaba antes y qué falla
ahora), qué REQ cubre cada test y lo que quedó sin verificar o dudoso. Si algo no se pudo probar, decilo.

## Relevo (manda sobre lo anterior si se contradicen)
- Corrés sin `aislado`, así que los secretos quedan a la vista: no abras ningún `settings.json`, archivos de
  credenciales ni las rutas que lista `~/.config/supervisar/secretos` (esa lista sí la podés leer).
- La suite entera tarda más de 10 minutos: correla en segundo plano y seguí mientras tanto.
- Cambiá solo los archivos nombrados arriba. No toques `aislado`, `freno`, `medidas.py` ni `intent/`.
