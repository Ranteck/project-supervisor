# Spec: observabilidad del ciclo de agentes (desde intent.md 2026-12-13)
Estado: aceptado

Diseño y revisión cruzada (8.4): `diseno.md`.

## Requisitos
- REQ-1 MUST: un comando muestra, por intent, la línea de tiempo de punta a punta: fases, sesiones con
  rol, workers, consultas, concilios, preguntas y aprobaciones, con quién y cuánto duró. Origen:
  Resultado esperado 1.
- REQ-2 MUST: cada intent tiene un único `trace_id` estable entre procesos y sesiones; exportar dos
  veces no duplica spans. Origen: Restricciones 1.
- REQ-3 MUST: el tiempo del intent se reparte en trabajando, pregunta abierta, agente quieto y sin
  causa, y las partes suman el total. Una pregunta se atribuye a Denis solo con evidencia; si
  respondió el supervisor, queda "sin atribuir". Agente quieto separa lo retenido por Orca de lo
  avisado sin reacción. Sin telemetría, la duración es una cota marcada.
  Origen: Resultado esperado 2.
- REQ-4 MUST: un orquestador quieto con mensajes sin leer a su run por más del umbral recibe un
  mensaje de Orca que lo despierta, y el supervisor un aviso por episodio con el resultado (leído,
  retenido con el motivo de Orca, o sin efecto), aunque ningún agente cambie de estado. Origen: Resultado
  esperado 2; Cambios 2026-12-13.
- REQ-5 MUST: los envíos reales del vigía se habilitan solo tras una prueba en la que su mensaje
  deja leído el correo pendiente de una sesión descartable en 60 s.
  Origen: Resultado esperado 2.
- REQ-6 MUST: por agente, tokens y costo (Claude Code medido, Codex estimado con tarifa
  versionada), latencia y reintentos; lo que falta dice "sin datos", nunca 0, con la cobertura
  listada.
  Origen: Resultado esperado 3.
- REQ-7 MUST: nada guardado ni exportado contiene prompts, respuestas, argumentos o salida de
  herramientas, secretos, emails ni ids de cuenta; un filtro por lista permitida descarta el resto.
  Origen: Restricciones 4.
- REQ-8 MUST: los nombres `gen_ai.*` y de proveedores viven en un solo módulo. Origen:
  Restricciones 3.
- REQ-9 MUST: los componentes nuevos loguean eventos estructurados con `trace_id`, resultado y
  código.
  Origen: Restricciones 2.
- REQ-10 MUST: el trace se exporta por OTLP a un colector local que escribe a archivo, sin
  necesitar Langfuse.
  Origen: Restricciones 1; Cambios 2026-12-13.
- REQ-11 SHOULD: un docker compose con versión fija levanta Langfuse local a demanda, y exportarle
  el trace solo cambia el destino.
  Origen: Resultado esperado 4; Cambios 2026-12-13.

## Capacidades y escenarios
### Línea de tiempo (REQ-1 a REQ-3)
- GIVEN un intent con un traspaso, un worker y una pregunta respondida
- WHEN Denis corre el comando con el slug
- THEN ve un solo trace con las dos sesiones, el worker y la pregunta, y el reparto suma el total
- GIVEN una pregunta que respondió el supervisor por regla
- THEN su espera figura "sin atribuir"

### Vigía (REQ-4, REQ-5)
- GIVEN un orquestador en `done` con un mensaje sin leer hace más de 15 min, sin cambios de estado
- WHEN pasa el latido
- THEN el orquestador recibe un mensaje y el supervisor, un aviso con el resultado
- GIVEN un borrador sin enviar en su pestaña
- THEN el aviso dice "retenido: borrador" y nadie escribe en la pestaña

### Costo y privacidad (REQ-6, REQ-7)
- GIVEN Fable lanzado sin tarea y Astra por dispatch
- THEN los dos figuran con tokens y costo, o en la cobertura como sin datos
- GIVEN un evento con email, prompt o salida de herramienta
- THEN lo guardado no los contiene

### Langfuse (REQ-10, REQ-11)
- GIVEN Langfuse levantado
- WHEN un trace se exporta dos veces
- THEN aparece una sola vez

## Concerns
- Decisiones de Denis vía supervisor (2026-12-14, ids en `diseno.md`): latido, aunque cambia el
  REQ-5 de `supervisar-orca`; sin marca de procedencia; Antigravity "sin datos"; panel sin cambios;
  activación en `umbriel-dotfiles-desktop`.
- La espera de Denis es una cota superior: incluye el relevo del supervisor.
- `delivered_at` y el motivo de retención son internos de Orca. Sin verificar: que Codex respete
  el atributo de recurso. El trace se rearma mientras Orca conserve sus registros.
