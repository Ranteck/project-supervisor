# Intención: decirle al revisor dónde se rompe cada repo
Autor: Denis · Estado: aceptado · Fecha: 2026-12-20

## Problema
Denis pidió dejar escritos «los intents que salen de tu análisis (guardarraíl de resultado,
REVIEW.md por proyecto)». El primero es `intent/revision-por-riesgo/`; este es el segundo.

Ningún repo tiene `REVIEW.md`: cada revisión arranca sin saber qué ya falló ahí. El mapa (M5) lo
dejó para «cuando un hallazgo se repita», y ya se repite. Agrupados por título, sin reabrir cada
uno, en `hallazgos.jsonl` (214 hallazgos, desde el 2026-12-17):

- Una aprobación o firma que vale para algo distinto de lo aprobado: 12, en 7 revisiones.
- Un corte a mitad, o pisar lo que escribió otro: 13, en 7.
- Un dato que falta y sale como cero o completo: 10, en 5.

En trading-engine, los `fix` de 180 días repiten formatos reales de Bybit y BingX distintos de los
supuestos, y rechazos confundidos con resultados inciertos.

## Resultado esperado
- project-supervisor y trading-engine tienen un `REVIEW.md` corto en la raíz: qué es grave ahí, qué
  mirar cuando cambia cada parte y qué saltear.
- Cada línea sale de una falla que apareció al menos dos veces.
- Lo siguen todos los revisores, no solo `/code-review`.
- Medida: en la revisión del piloto de `segundo-plano`, cuántos hallazgos y escapes caen en una
  clase escrita ahí.

## Usuarios y sistemas afectados
Denis; los revisores (concilio, `/code-review`, `pr-review-toolkit`); los dos repos.

## Restricciones
- No agrega preguntas, firmas ni pasos de revisión.
- Lo que pueda atrapar un control o un test va ahí, no a `REVIEW.md`.
- No repite `HOUSE-RULES.md` ni el `CLAUDE.md` del repo.

## Fuera de alcance
- Que la skill `ai-native-sdlc` lo cree en cada proyecto: su intent deja `REVIEW.md` afuera.
- La corrida de `/eval-builder` (M26), que gasta cuota.
- A dónde va cada arreglo: es `intent/aprender-de-fallas/`.

## Preguntas abiertas
Previas al spec:
1. ¿Vale la pena si el concilio no lo lee? `/code-review` lo toma solo, pero encontró 12 de los 214
   hallazgos; Codex, 102. Propuesta: que el encargo del concilio nombre el archivo.
2. ¿Los dos repos a la vez, o primero project-supervisor? Trading-engine no tiene registro de
   hallazgos: sus líneas saldrían de los `fix`.

Para el spec: `/code-review` lo lee de la rama por defecto de `origin` (`main` acá, `develop` en
trading-engine), así que rige recién después del merge.

## Cambios
- 2026-12-22: Denis lo aceptó en la pestaña del supervisor («si, tal cual»), después de que se le
  explicara qué implica (decisiones del mensaje `msg_0607da370d36`).
