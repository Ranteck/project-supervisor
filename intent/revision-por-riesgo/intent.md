# Intención: revisión por riesgo
Autor: Denis · Estado: borrador · Fecha: 2026-12-20

## Problema
Denis (2026-12-18, `intent/segundo-plano`): «hoy el pico de botella soy yo». Cada cambio le pide la
misma revisión, sea cual sea su riesgo. Un informe del 2026-12-19 muestra que Anthropic escala la
revisión humana por el riesgo del cambio y la mide por regresiones. Denis (2026-12-19): «Sirven para
reglas de house rules, sirven para metodología y la mayoría me parece que pueden servir en el
project supervisor»; «iría por todo de una […] y analizar si vale la pena incorporarlo o no».

## Resultado esperado
- Tres niveles de riesgo definidos una vez, por lo que toca el cambio y no por quién lo hizo; cada
  repo lista sus rutas de riesgo alto.
- El nivel de cada cambio y de cada pregunta decide cuánta aprobación de Denis pide y quién
  contesta: el supervisor, una tanda o Denis.
- Antes de bajar una revisión se miden, por proyecto y nivel, las regresiones que llegaron a `main`
  y el tiempo bloqueado esperando a Denis.
- `mapa.md` decide cada idea del informe y su destino: entra, entra después o no entra.

## Usuarios y sistemas afectados
Denis. Fuera del monorepo: `HOUSE-RULES.md`, `AI-NATIVE-SDLC.md` y el `CLAUDE.md` global. Adentro:
las skills `supervisar`, `orquestar` y `ai-native-sdlc` y el panel `supervisar-orca`. En cada
proyecto: instrucciones, permisos y hooks.

## Restricciones
- Con cualquier nivel esperan el OK de Denis el intent y los frenos de `segundo-plano` (REQ-6).
- No contradice `intent/segundo-plano`, que da autonomía por nivel de proyecto.
- House rules: genéricas, mínimas, sin redundancia y con concilio antes del plan.
- Codex y Antigravity tienen poca cuota.
- Propuesta, sin confirmar: no se baja ninguna revisión antes de medir.

## Fuera de alcance
Propuesto, sin confirmar:
- Un supervisor o revisor que mire cada paso de los agentes.
- Claude Approvals como producto: corre solo en planes Team o Enterprise.
- Lo que `mapa.md` marca «no entra».

## Preguntas abiertas
Previas al spec:
1. ¿Arranca junto con el piloto de `segundo-plano` o después?
2. ¿Qué resultado diría que sirvió, con qué umbral y cuándo se mira?
3. ¿El concilio corre solo en riesgo alto?
4. ¿Una pregunta de riesgo bajo sin respuesta toma su opción por defecto al vencer? Hoy: «nunca
   tomes el silencio como aprobación».
5. ¿Dónde están las plantillas de Python y TypeScript del informe?

## Cambios
Ninguno.
