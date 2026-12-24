# Intención: aprender de las fallas
Autor: Denis · Estado: aceptado · Fecha: 2026-12-20

## Problema
Sobre un segundo informe de cómo trabaja Anthropic, Denis quiso «ver cómo puede servirme esta
investigación sobre mis proyectos» y preguntó por qué no entraba «lo del loop de aprendizaje». El
mapa (`intent/revision-por-riesgo/mapa.md`) y una segunda lectura a ciegas coinciden: las fallas ya
se registran (`hallazgo`, `causa:` y `cambio:`), pero nada dice a dónde va el arreglo ni mira lo que
se repite. Mucho termina en otra regla: `HOUSE-RULES.md` pasó de 156 a 216 líneas en cinco semanas.

## Resultado esperado
- Cada falla anotada dice qué capa debió atraparla, y el arreglo va a la más fuerte que pueda:
  control, test y, recién al final, regla (H8, H12 y M13 del mapa).
- El informe de `turno-noche` tiene dónde reportar problemas del entorno (S12).
- Medida: en la revisión del piloto de `segundo-plano`, cada falla anotada en un `avance.md` después del merge dice su capa, o
  por qué falta.

## Usuarios y sistemas afectados
Denis; las skills `ai-native-sdlc`, `supervisar` y `turno-noche`; `HOUSE-RULES.md`.

## Restricciones
- Sin registro, base de datos, repo ni rutina nuevos: sale de lo que ya se escribe.
- No agrega preguntas ni firmas para Denis.
- Los cambios de reglas y skills pasan por el concilio y después por el OK de Denis.
- Contra el sobreajuste: el control o el test entra con la primera falla y se prueba como pide 6.3. Una regla
  entra cuando la misma causa, confirmada, aparece en dos tareas distintas y ningún control ni test puede
  atraparla (H8, H12); dice cuándo aplica y no cubre más que esos casos. Una falla grave que no admite control
  puede proponer una regla con un solo caso, y lo dice. Sin causa confirmada no sale regla ni control. Cada
  propuesta dice contra qué casos se contrastó, o «sin contrastar».
- «Los cambios con evidencia y siguiendo los 2 documentos» (Denis, 2026-12-24): cada cambio cita la falla que lo
  motiva, dónde está registrada y en qué se apoya (fila del mapa, o informe y línea). Lo que no sale de los
  informes se marca como criterio propio.

## Fuera de alcance
- Lo que el mapa marca «no entra»: evals propias a gran escala, retiro de reglas por plazo,
  optimización automática.
- `REVIEW.md` por repo (M5), `/eval-builder` (M26) y el corte del piloto (M12): se deciden aparte.
- Contar regresiones y CI: es `intent/revision-por-riesgo/`.
- Capa y severidad en `hallazgo escape`, su cuenta en `metricas` (S8) y la corrida sobre los `fix` y los escapes (M27). Hay 11
  escapes, que se leen a mano, y `review-md` ya agrupó los hallazgos repetidos. Si dejan de poder leerse a mano, va un intent nuevo.

## Preguntas abiertas
Ninguna.

## Cambios
- 2026-12-22: Denis lo aceptó en la pestaña del supervisor («si, tal cual»), después de que se le
  explicara qué implica (decisiones del mensaje `msg_0607da370d36`).
- 2026-12-24: se suman las dos últimas restricciones. Denis avisó «ojo con caer en un overfitting», pidió «los
  cambios con evidencia y siguiendo los 2 documentos» (`msg_35bcbbe25244`) y consultar antes a Fable
  (`respuesta-fable-sobreajuste.md`).
- 2026-12-24: se achica a los textos. Denis aceptó el plan completo y preguntó «si valía la pena hacer todo este lío o se seguía y
  se aceptaba como límite»; eligió «Achicarlo a los textos» (`msg_ee9c83436828`). Las tres preguntas previas al spec ya tenían
  respuesta (`msg_499420e7abdb`, `msg_000c8ed31a8c`, `msg_f8a96a59c9b2`); la tercera, sobre la severidad, deja de aplicar.
  Aceptó esta enmienda en `msg_ac406d240b78`.
