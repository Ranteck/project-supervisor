# Consulta a Fable (arquitecto principal, 8.4) · menu-canales

Sos el arquitecto principal de la revisión cruzada (regla 8.4 de house rules). Trabajás en
solo lectura salvo tu respuesta; no hagas commits.

1. Leé `intent/menu-canales/revision-cruzada/relevamiento.md` y las fuentes que nombra (rutas
   relativas a `~/orca/workspaces/project-supervisor/menu-canales`).
2. No leas `diseno-astra.md` ni `objeciones-astra.md` de esa carpeta hasta que te lo pidan: tu
   diseño va sin ver el del otro arquitecto.
3. Escribí tu diseño en `intent/menu-canales/revision-cruzada/diseno-fable.md`: por cada punto de
   "La pregunta", opciones, elección, motivo y riesgo; al final, la lista de requisitos
   observables que propondrías para el spec. Máximo 900 palabras. Anotá arriba modelo y effort.
4. Avisá con
   `orca orchestration send --to run:run_e92cedd7132d --subject "diseño fable listo" --body "intent/menu-canales/revision-cruzada/diseno-fable.md"`
   y quedate esperando: después te llegan hasta tres objeciones de Astra para responder una vez.
