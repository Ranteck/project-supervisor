# Consulta de arquitectura (8.3) antes del plan de reparto-por-cuota

Solo lectura. Leé `../intent.md` y `../spec.md` (aceptados por Denis: mandan), `../medicion.md` y `../avance.md`; la
sección «Reparto con Codex y Antigravity» de `~/.claude-personal/CLAUDE.md`; y
`supervisar/skills/supervisar/assets/segundo-plano.md` («Lanzamientos»). Código: `codegraph explore` y `graphify query`;
`supervisar/skills/supervisar/scripts/{aislado,guardia,freno,hallazgo,medidas.py,metricas,agy_uso.py,colector}` y
`jam-noctura/skills/despertador-limite/scripts/uso-claude.sh`. No abras credenciales.

Usan esto Denis, un solo desarrollador en una sola PC, y los agentes que orquesta. Queremos lo más chico que cumpla el
spec, y nada que dependa de que Denis mire o de que un agente se acuerde.

## Datos comprobados
- Adentro de `aislado`, `agy usage` y `codex app-server` fallan. `~/.local/state/supervisar-control` entra en solo
  lectura; `~/.local/state/supervisar`, en escritura (ahí vive `traspaso/`), y `hallazgos.jsonl` tiene un montaje propio.
- Afuera corre `supervisar-guardia.timer` cada 3 minutos (oneshot, corte a los 90 s), y `freno servir` escucha en un
  socket que `aislado` monta adentro. `agy usage` tarda unos 3 s y Codex pide dejar stdin abierto unos segundos.
- En segundo plano se lanza en tres comandos: `terminal create` con `aislado -- <ejecutor> --model … --effort …`,
  `terminal wait` y `worker-start --terminal`. Orca no guarda el modelo: 0 de 42 despachos el 2026-12-24.
  En foco, `worker-start --agent --model` sí lo deja en el `workerSettings` del `worker_done`.
- `aislado` conoce ejecutor, modelo, esfuerzo y `ORCA_TERMINAL_HANDLE`; no conoce el despacho ni el tipo. Orca une
  terminal y despacho en `worker-list` (`agentTerminalHandle`), y un handle puede recibir más de un despacho.
- Las cinco worktrees aisladas que miré no dejaron ninguna línea en `otel/2026-12-24.jsonl`; `hook-handoff`, el 23, dejó
  9192. Las `OTEL_*` salen de `~/.zshenv`, y `aislado` limpia el entorno y no las incluye en su lista `ENV`: el ejecutor
  arranca sin telemetría (deducido del código, sin probar con el arreglo puesto).
- `metricas` ya deriva de Orca duración, vueltas y tareas de arreglo, y une Antigravity leyendo sus bases.
- `CLAUDE.md` global lo leen todos los proyectos, con o sin supervisor; las copias de Codex y Gemini se generan de él.
- `dormidas-motivo` (por integrar) toca `medidas.py`, `estado` y `SKILL.md`; `revision-por-riesgo` (plan aceptado) toca
  `medidas.py`, `metricas`, `freno`, `firma`, `SKILL.md` y `segundo-plano.md`.

## Decisiones
1. **Cómo llegan las cuotas adentro.**
   a) Un lector propio con su timer de usuario, afuera, que escribe `cuotas.json` en `supervisar-control`, normalizado y
   sin cuentas. (mi elección: no carga a la guardia, que tiene 90 s, y adentro nadie puede alterar la lectura)
   b) Sumarlo a la guardia.
   c) Un verbo nuevo en `freno servir`, que lea a pedido.
   ¿Cada cuánto? El spec da por vieja una lectura de más de 15 minutos.
2. **Quién registra el despacho.** El registro no puede depender del agente.
   a) Un comando único `despachar`, que elige, abre la terminal (con `aislado` en segundo plano), espera, corre
   `worker-start` y escribe la línea con tipo, modelo, esfuerzo y despacho. Duración y resultado se derivan de Orca al
   medir. (mi elección: elegir y registrar son el mismo acto)
   b) `aislado` escribe modelo y terminal; el tipo sale del título de la tarea.
   c) Todo se deriva al medir, de los registros de sesión de cada proveedor.
   Con a), ¿qué pasa con quien lance a mano? Propongo que `metricas` lo nombre como «sin registro» y nada más.
3. **Dónde se escribe y con qué forma.** Propongo `~/.local/state/supervisar/despachos.jsonl`, una línea por despacho,
   con el patrón de `hallazgos.jsonl`. ¿Alcanza, siendo escribible desde cualquier sesión aislada?
4. **Dónde vive la lógica.** Propongo una skill nueva `repartir` en el plugin, con la tabla y los umbrales en un archivo
   de datos que lee el script, y SKILL.md para lo que juzga el agente. Alternativa: adentro de `supervisar`. Una sola
   fuente: ¿el script imprime la tabla para quien la quiera leer?
5. **Cómo se reconoce un corte o una espera por cuota.** El spec pide contarlos. ¿Qué señal es confiable por proveedor:
   el texto de la terminal, el registro de sesión, la lectura de `cuotas.json` al terminar, o una declaración de quien
   cierra el despacho? ¿La espera la registra el script cuando responde «ninguna alcanza»?
6. **Telemetría de las sesiones aisladas.** ¿Entra acá pasar las `OTEL_*` por `aislado`, o es un arreglo aparte?

## Qué contestar
Por cada decisión: tu elección, el motivo y qué dato la cambiaría. Marcá si falta otra decisión cara de revertir y
cualquier choque con el spec. No reescribas el plan. Máximo dos páginas, en
`intent/reparto-por-cuota/consultas/1-plan-respuesta.md` de este mismo worktree, sin commitear. Al terminar:
`orca orchestration send --to run:run_c9edf4daf257 --subject "respuesta de arquitectura: plan" --body "<ruta>"`.
