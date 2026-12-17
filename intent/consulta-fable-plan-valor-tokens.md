# Consulta a Fable: plan de REQ-9 a REQ-14 (si el gasto de tokens vale)

Sos el arquitecto (8.3). **Solo lectura:** no edites archivos del repo salvo tu respuesta, ni
lances agentes ni workers. Repo: `/home/denis/orca/workspaces/project-supervisor/project-supervisor`,
rama `feat/project-supervisor`.

- Intent: `intent/intent.md` (aceptado).
- Spec: `intent/spec.md` (aceptado, `d7b05d0`). REQ-9 a REQ-14 salen de tu consulta anterior
  (`msg_f347e0b92c83`), aprobada por Denis.
- Plan aceptado: `intent/plan.md` (cubre REQ-1 a REQ-8).
- Borrador a revisar: `intent/enmienda-plan-valor-tokens.md`.
- Código: `supervisar/skills/supervisar/scripts/` (`medidas.py`, `metricas`, `genai.py`,
  `responder` como precedente del registro compartido).

Respondé en `intent/respuesta-fable-plan-valor-tokens.md` y avisá con
`orca orchestration send --to run:run_e692f911affd --subject "fable: respuesta plan valor-tokens" --body "<ruta y veredicto en una línea>"`.

## Decisiones
1. **Registro de hallazgos (REQ-9):** formato y ubicación. Mi elección: eventos JSONL solo
   agregados en `<git-common-dir>/supervisar/hallazgos.jsonl`, escritos por `scripts/hallazgo`.
   Las alternativas y sus contras están en el borrador.
   - ¿Qué campos y qué id tiene un hallazgo para que REQ-10 compare únicos entre revisores del
     mismo commit? Dos revisores no van a redactar igual el mismo defecto: ¿quién decide que es
     el mismo, y cómo queda registrado?
2. **Quién escribe:** mi elección es el orquestador, al revisar la entrega (8.2). Tené en cuenta
   el costo en tokens de anotar: es justo lo que se quiere medir.
3. **Antigravity (REQ-14):** lectura en solo lectura de `gen_metadata`, solo números e id
   `ctx_…`. Una conversación con más de un dispatch va a "sin atribuir". ¿Qué columnas usaste y
   cómo uniste la conversación al dispatch?
4. **Subagentes y turnos (REQ-12, REQ-14):** ¿con qué atributo separaste los subagentes del hilo
   principal en tu medición (`parent_agent_id`, `agent_id`, `query_source`)? ¿El turno es
   `prompt.id`? ¿Qué medida de tamaño de contexto sirve para decidir cuándo traspasar?
5. Revisá el borrador entero: orden y paralelismo, un test por cada REQ MUST, riesgos, entrega
   y la decisión de no construir REQ-13. Cerrá con un veredicto (aprobado, aprobado con cambios o
   rechazado) y los cambios concretos.

Ya descartado: medir "turnos sin acción" (lo reemplazó tu cambio 3) y correr la retrospectiva sin
el OK de Denis. Los umbrales los decide Denis.
