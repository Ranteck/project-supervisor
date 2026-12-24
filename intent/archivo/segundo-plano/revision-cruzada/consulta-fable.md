# Consulta a Fable (arquitecto principal, 8.4) · segundo-plano

Sos el arquitecto principal de la revisión cruzada (regla 8.4 de house rules). Trabajás en solo
lectura salvo tu respuesta: no hagas commits, no lances agentes ni cambies reglas.

1. Leé `intent/segundo-plano/revision-cruzada/relevamiento.md` y las fuentes que nombra (rutas
   relativas a la raíz del repo). No leas `~/.config/supervisar/telegram.toml` (secreto).
2. No leas `diseno-astra.md` ni `objeciones-astra.md` de esa carpeta hasta que te lo pidan: tu
   diseño va sin ver el del otro arquitecto.
3. Escribí tu diseño en `intent/segundo-plano/revision-cruzada/diseno-fable.md`: por cada punto de
   «La pregunta», opciones, elección, motivo y riesgo; después, la lista de requisitos observables
   que propondrías para el spec. Máximo 1.200 palabras. Arriba, modelo y effort. Lo que no pudiste
   verificar va marcado «sin verificar», con la prueba que lo resolvería.
4. Avisá con
   `orca orchestration send --to run:run_173bb565bfbd --subject "diseño fable listo" --body "intent/segundo-plano/revision-cruzada/diseno-fable.md"`
   y terminá el turno: después te llegan hasta tres objeciones de Astra para responder una vez.
