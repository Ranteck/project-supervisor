# Intención: línea de tiempo en el panel (observabilidad v2)
Autor: Denis · Estado: borrador · Fecha: 2026-12-14

## Problema
Denis (2026-12-13): "estaría bueno empezar a meter en el harness la idea de algo más visual en el
tema de los bucles. Por ahí estoy perdiendo tokens en exploraciones que no valen la pena", y "mayor
visibilidad en el movimiento de los bots".

La v1 (`intent/archivo/observabilidad/`) dejó la línea de tiempo en `traza <slug>`, que imprime
Markdown en la terminal, y en Langfuse a demanda. El panel de Orca no la muestra: fue una decisión
tomada en el turno noche en nombre de Denis (`msg_926159ad61f5`), marcada como revisable. Hoy, para
saber en qué anda un intent, hay que correr un comando o abrir Langfuse.

## Resultado esperado
Denis (2026-12-14): "la línea de tiempo en el panel, como v2 de observabilidad".

En el panel Supervisar de Orca, por cada intent en curso, y por los recién cerrados, se ve sin
correr comandos:
- sus fases, sesiones y workers, con su estado y su duración;
- el tiempo bloqueado (esperando respuesta o quieto);
- los tokens y el costo, cuando hay telemetría.

La vista se actualiza sola.

## Usuarios y sistemas afectados
Denis, en Orca. El plugin `supervisar-orca` (panel) y los scripts `traza` y `estado` de `supervisar`.

## Restricciones
- El panel toma los datos de `traza`: mismo `trace_id` y mismos cálculos, sin una segunda versión
  de la lógica.
- No muestra prompts ni secretos (el mismo filtro de privacidad de la v1).
- No rompe el panel de preguntas ni el vigía.
- Langfuse sigue siendo opcional.

## Fuera de alcance
- Reemplazar a Langfuse para el análisis en profundidad.
- Decidir o actuar por los orquestadores: el panel solo muestra.
- Telemetría de Antigravity, que sigue como "sin datos".

## Preguntas abiertas
Previas al spec (evidencia en `relevamiento.md`):
1. En segundo plano no llegan tokens ni costo, porque `aislado` no pasa la telemetría. ¿Se arregla en
   este intent?
2. Para "exploraciones que no valen la pena": ¿el panel marca algo o solo muestra el consumo?
3. ¿Qué intents se ven: los que están en curso, también los recién cerrados, o todos?

## Cambios
- 2026-12-15: Denis eligió "Panel en Orca" frente a un link a Langfuse por intent: la línea de
  tiempo va dentro del panel. Va después de `panel-claridad` (`msg_e5c55d64d2c8`, a).
- 2026-12-24: relevamiento. Nada del intent sobra; qué espera cada trabajo ya lo muestra
  `dormidas-motivo` y acá no se repite.
