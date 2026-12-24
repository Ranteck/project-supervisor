# Avance: observabilidad-panel

## 2026-12-24 · traspaso · sesión d4be4d70-f161-4d7a-ad95-00411f829ae6

**Hecho.** Alta, relevamiento (`relevamiento.md`), tanda de 3 preguntas contestada por el panel (las tres, a), intent firmado
(`msg_db1504f3573a`, huella `e8c3700413d6`) y spec en borrador, sin revisar. No se tocó código.

**Lo próximo.**
1. Comprobar que el spec tenga como mucho 650 palabras y lanzar un revisor fresco en `observabilidad-panel-p1/revision-spec`
   (worktree nuevo, dentro de `aislado`), tarea `revisión intent/observabilidad-panel/spec.md`; después `firma spec`.
2. Plan, revisión y `firma plan`. Código, solo cuando `dormidas-motivo/orq` esté en `main` (límite del encargo; vale también
   para el arreglo de `aislado`). Al integrarse, traer `main` y releer panel, `fuentes.ts`, `protocol.ts` y `estado`.

**Decisiones del orquestador.** Al escribir el plan, pasarlas a `decisiones/`.
- Sin revisión cruzada 8.4 ni consulta 8.3: `traza --json` leído por el panel sigue el patrón de `estado --json` (script copiado
  en el plugin, JSON validado en `fuentes.ts`). Si el plan se aparta de ese patrón, consultar a Fable.
- En curso = `open` en `estado --json` (hoy 8 trabajos); cerrado = fecha de su `cierre:`.
- «Repetido» sale de `medidas.clasificar_tareas_y_vueltas`; «Sin entregar», de `_es_dispatch_parado` y tareas fallidas.

**Ideas para el plan, sin probar.**
- Telemetría: que `aislado` ponga valores fijos (colector `127.0.0.1:4318`, logs sí, métricas y trazas no, handle y worktree como
  recurso) en vez de dejar pasar las variables del entorno, que podrían cambiar el destino o sumar prompts. Los de
  hoy están en `zsh/.zshenv` de los dotfiles. Codex exporta por `~/.codex/config.toml`; le falta el recurso.
- Lectura: pedido propio del panel, aparte de `pendientes`, solo con la sección abierta; caché por trabajo en el worker, los
  cerrados una sola vez. `traza` tarda 2,0-2,7 s, y 16-17 s en `segundo-plano`: bajar el recorrido repetido de telemetría.
- Entregas: primero `aislado` (vence los certificados; `probar-frenos` por ejecutor, afuera) y después la vista.

**Pasos fijos del plan.** Audits de Impeccable, Unslop y Unslop Anything sobre el último commit que toca `supervisar-orca/`,
repetidos tras cada retoque (Denis lo recordó el 2026-12-24); adversario; `/code-review`; `pr-review-toolkit`; release en
`supervisar/orca-catalog.json`; `freno` con OK de Denis (`supervisar-orca/scripts/` y `skills/` son rutas protegidas).

**Descartado.** Tope de gasto como marca (no hay datos para fijarlo); mostrar todos los intents (38 corridas).

**Pendientes.** Sin preguntas abiertas, workers, gates, despertadores ni procesos de fondo. En `traza`, una respuesta dada en el
panel sale «sin atribuir» y `metricas` la cuenta como de Denis: anotado en el relevamiento, fuera de este alcance.
