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
- `hallazgo escape` guarda esa capa y la severidad (S8).
- El informe de `turno-noche` tiene dónde reportar problemas del entorno (S12).
- Una corrida de prueba sobre los `fix` y los escapes de un repo lista lo que apareció dos veces (M27).
- Medida: en la revisión del piloto de `segundo-plano`, cada escape tiene capa y severidad, o dice
  por qué falta.

## Usuarios y sistemas afectados
Denis; las skills `ai-native-sdlc` y `turno-noche`; `hallazgo` y `metricas`; `HOUSE-RULES.md`.

## Restricciones
- Sin registro, base de datos, repo ni rutina nuevos: sale de lo que ya se escribe.
- No agrega preguntas ni firmas para Denis.
- Los cambios de reglas y skills pasan por el concilio y después por el OK de Denis.

## Fuera de alcance
- Lo que el mapa marca «no entra»: evals propias a gran escala, retiro de reglas por plazo,
  optimización automática.
- `REVIEW.md` por repo (M5), `/eval-builder` (M26) y el corte del piloto (M12): se deciden aparte.
- Contar regresiones y CI: es `intent/revision-por-riesgo/`.

## Preguntas abiertas
Previas al spec:
1. ¿Se hace como intent o como cambios sueltos? Son pocas líneas de reglas y skills, más un cambio
   chico en `hallazgo`. El resultado de arriba sale del mapa; Denis todavía no lo confirmó.
2. ¿El orden de destino va como regla de house rules o en las skills?
3. ¿Quién pone la severidad de un escape: quien lo anota o el revisor?

Para el spec: en qué repo se hace la corrida de prueba.

## Cambios
- 2026-12-22: Denis lo aceptó en la pestaña del supervisor («si, tal cual»), después de que se le
  explicara qué implica (decisiones del mensaje `msg_0607da370d36`).
