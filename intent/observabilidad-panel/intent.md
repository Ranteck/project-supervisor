# Intención: línea de tiempo en el panel (observabilidad v2)
Autor: Denis · Estado: aceptado · Fecha: 2026-12-14 · Firmó: Denis

## Problema
Denis (2026-12-13): "estaría bueno empezar a meter en el harness la idea de algo más visual en el
tema de los bucles. Por ahí estoy perdiendo tokens en exploraciones que no valen la pena", y "mayor
visibilidad en el movimiento de los bots".

La v1 (`intent/archivo/observabilidad/`) dejó la línea de tiempo en `traza <slug>` y en Langfuse. El
panel no la muestra (`msg_926159ad61f5`, revisable): para saber en qué anda un intent hay que correr
un comando o abrir Langfuse.

## Resultado esperado
Denis (2026-12-14): "la línea de tiempo en el panel, como v2 de observabilidad".

En el panel Supervisar de Orca, por cada intent en curso y por los cerrados en los últimos 7 días, se
ve sin correr comandos:
- sus fases, sesiones y workers, con su estado y su duración;
- el tiempo bloqueado (esperando respuesta o quieto);
- los tokens y el costo, cuando hay telemetría;
- una marca en lo que terminó sin entregar y en lo que hubo que repetir.

La vista se actualiza sola. Primero se arregla que los trabajos en segundo plano informen tokens y
costo.

Primera entrega, aparte de la línea de tiempo y sin esperar la telemetría. Denis (2026-12-24): "que me empiecen a aparecer por qué están
las pestañas cerradas". En el panel, cada trabajo con la pestaña cerrada, pausado o no, muestra el último motivo que avisó o la pregunta
que espera respuesta. Si no avisó ninguno, la fila lo dice; no se inventa uno.

Es para que Denis sepa si le toca hacer algo: "muchas veces me pasó que no sabía que tenía que correr un link, por ejemplo, o un script".
Vale para las cerradas y las dormidas. Cuando le toca, la fila lo marca y dice qué.

## Usuarios y sistemas afectados
Denis, en Orca. El plugin `supervisar-orca` (panel) y los scripts `traza`, `estado` y `aislado` de `supervisar`.

## Restricciones
- El panel toma los datos de `traza`: mismo `trace_id` y mismos cálculos, sin una segunda versión
  de la lógica.
- No muestra prompts ni secretos (el mismo filtro de privacidad de la v1).
- No rompe las preguntas ni el vigía.
- Langfuse sigue siendo opcional.
- Antes del merge, audits de Impeccable, Unslop y Unslop Anything (Denis, 2026-12-24).

## Fuera de alcance
- Reemplazar a Langfuse para el análisis en profundidad.
- Decidir o actuar por los orquestadores: el panel solo muestra.
- Telemetría de Antigravity, que sigue como "sin datos".

## Preguntas abiertas
Ninguna.

## Cambios
- 2026-12-15: Denis eligió "Panel en Orca" frente a un link a Langfuse por intent: la línea de
  tiempo va dentro del panel. Va después de `panel-claridad` (`msg_e5c55d64d2c8`, a).
- 2026-12-24: nada sobra; qué espera cada trabajo lo muestra `dormidas-motivo`.
- 2026-12-24: Denis eligió arreglar acá la telemetría de `aislado`, y primero (`msg_351cd74493cb`, a);
  marcar hechos, sin tope de gasto (`msg_038261c854b8`, a); y en curso más 7 días
  (`msg_626ad2d27879`, a).
- 2026-12-24: la telemetría de `aislado` pasa a `intent/telemetria-aislado/` y va primero. Este intent queda con la vista; su spec se
  escribe cuando haya trabajos aislados con tokens y costo en `traza`. Reemplaza el «acá» de `msg_351cd74493cb`.
- 2026-12-24: se suma, como primera entrega, por qué está cerrada cada pestaña (`msg_fdcc0747a5b4`, a). Deja corto el «qué espera cada
  trabajo lo muestra `dormidas-motivo`»: ese trabajo dejó afuera las pestañas cerradas.
- 2026-12-24: la primera entrega marca lo que le toca a Denis, suma las pestañas dormidas y cambia la regla de los orquestadores para que
  avisen esos pedidos y el motivo antes de cerrar (`msg_5026eb528802`, a).
- 2026-12-25: la primera entrega separa, en el panel, las preguntas de los trabajos quietos: «me gustaria que haya una mayor distincion en
  la separacion entre los que son los proyectos y sus preguntas de las tabs que estan en espera, domidas, etc» (`msg_9ef95fe72dbe`; diseño y
  textos, `msg_e37d550a3bbf`, a).
- 2026-12-26: se suma una entrega de aspecto, después de la línea de tiempo: la lista de preguntas con más aire, un ícono por fila y el nombre del proyecto como rótulo chico
  (`msg_9ca1fd0a3ab4`). Deshace «preguntas en letra más chica» (`msg_6dbad793c77e`). Aprobada por Denis (`msg_7a281fe9e326`, a).
