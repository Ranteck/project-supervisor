# Enmienda propuesta al intent (borrador, sin aplicar)
Motivo: Denis eligió achicarlo a los textos (`msg_ee9c83436828`, a, sobre `msg_a09431f568e2`). Se borra este archivo al aplicarla.

## Resultado esperado (queda así)
- Cada falla anotada dice qué capa debió atraparla, y el arreglo va a la más fuerte que pueda:
  control, test y, recién al final, regla (H8, H12 y M13 del mapa).
- El informe de `turno-noche` tiene dónde reportar problemas del entorno (S12).
- Medida: en la revisión del piloto de `segundo-plano`, cada falla anotada en un `avance.md` después del merge dice su capa, o
  por qué falta.

Salen: «`hallazgo escape` guarda esa capa y la severidad (S8)», la corrida de prueba (M27) y la medida sobre los escapes.

## Usuarios y sistemas afectados (queda así)
Denis; las skills `ai-native-sdlc`, `supervisar` y `turno-noche`; `HOUSE-RULES.md`.

## Fuera de alcance (se agrega)
- Capa y severidad en `hallazgo escape`, su cuenta en `metricas` (S8) y la corrida sobre los `fix` y los escapes (M27). Hay 11
  escapes, que se leen a mano, y `review-md` ya agrupó los hallazgos repetidos. Si dejan de poder leerse a mano, va un intent nuevo.

## Preguntas abiertas (queda así)
Ninguna.

## Cambios (se agrega)
- 2026-12-24: se achica a los textos. Denis aceptó el plan completo y preguntó «si valía la pena hacer todo este lío o se seguía y
  se aceptaba como límite»; eligió «Achicarlo a los textos» (`msg_ee9c83436828`). Las tres preguntas previas al spec ya tenían
  respuesta (`msg_499420e7abdb`, `msg_000c8ed31a8c`, `msg_f8a96a59c9b2`); la tercera, sobre la severidad, deja de aplicar.

Problema y Restricciones no cambian.
