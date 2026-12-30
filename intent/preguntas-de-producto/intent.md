# Intención: preguntas de producto sin opción recomendada
Autor: Denis (borrador de una sesión de consulta) · Estado: aceptado · Fecha: 2026-12-30

## Problema
Denis (2026-12-29): «lo que autorizo lo hago por inercia porque practicamente no veo nada». El 2026-12-30, tras
comparar nueve artículos con sus informes, pidió este borrador («si, a todo»).

En un experimento de Anthropic, la gente siguió la preferencia de su agente en el 86 % de las decisiones sin
respuesta única. Acá, del 16 al 30 de diciembre, 254 de 352 preguntas traían una opción marcada, casi siempre la
a), y Denis eligió esa en 205 (81 %). No prueba arrastre: puede ser acuerdo.
Fuente: `docs/investigacion/articulos-agentes-y-supervision-2026-12-30.md`.

## Resultado esperado
- Las preguntas sobre qué quiere Denis del producto llegan sin marca, con el mejor argumento de cada opción y en un
  orden que no delata la preferida.
- Las técnicas siguen con su recomendada.
- Si Denis pregunta qué haría el agente, se lo dice.
- Medida: a las 20 preguntas de producto, cuántas veces eligió la opción que el agente prefería, anotada antes de
  preguntar, contra el 81 % de hoy. Si no baja o le lleva más vueltas, se saca.

## Usuarios y sistemas afectados
Denis; los orquestadores y el supervisor; la skill `supervisar` (formato de una pregunta y `segundo-plano.md`).

## Restricciones
- Cambia el REQ-4 aprobado de `intent/archivo/segundo-plano/spec.md` («cada una con su recomendada»).
- No suma preguntas: las técnicas las sigue decidiendo el agente.
- Arranca cuando `tests-tocados` esté en `main`: los dos tocan `segundo-plano.md`.
- Cambia reglas de agentes: concilio y OK de Denis.

## Fuera de alcance
- Los frenos, la aprobación de intent, spec y plan, y `permisos-por-riesgo`, que Denis canceló.
- Cambiar el panel, el bot o Telegram.

## Preguntas abiertas
Para el spec:
- Cómo distingue el agente una pregunta de producto de una técnica.
- Dónde anota su preferida para medir, sin que Denis la vea antes de contestar.

## Cambios
- 2026-12-30: Denis lo aceptó como prueba («si», en la sesión de consulta), después de ver que sin marca también elige la
  a) en 77 de 98 preguntas (79 %) y que nadie probó este remedio. Con eso responde la pregunta previa al spec, si valía
  la pena aunque le lleve algo más de lectura.
- 2026-12-30: las de producto van sin marca aunque sean fáciles de deshacer; antes esas conservaban la recomendada. Casi
  todas las de cómo se ve el panel son así, y sin ellas la prueba tardaría demasiado (Denis, `msg_316b278059e0`, a).
