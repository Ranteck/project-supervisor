# Intención: ir a la pestaña de un trabajo, o reabrirla, desde el panel
Autor: Denis · Estado: aceptado · Fecha: 2026-12-22

## Problema
- El panel dice «Pestaña cerrada», pero para seguir ese trabajo hay que pedírselo al supervisor.
- Mientras una respuesta se envía, no se puede ir a la pestaña: "cuando respondí se bloquea todo el
  panel, incluso la parte o el botón que dice ir a la pestaña" (Denis, 14:31).
- "Tarda muchísimo en contestar" (12:27). Tras la primera mejora son 3,57 s.

## Resultado esperado
1. "Avisar de que está suspendido o que la pestaña está cerrada, y si hago clic que me lleve
   directamente a la pestaña o que me la reabra" (12:22; aprobado, `msg_d1d83f82ef04`).
2. "Una vez que lo mandé, me gustaría poder ir, si tengo ganas, que no es que sea obligatorio, ir a
   la pestaña" (14:31).
3. Responder desde el panel tarda 2 s o menos (`msg_03312592ba59`), medido en el panel instalado
   desde que arranca la terminal hasta el envío confirmado, como los 3,57 s.

## Usuarios y sistemas afectados
Quien use el panel Supervisar para Orca, el plugin `supervisar-orca` y su release, y las sesiones de
los dos perfiles.

## Restricciones
- Reabrir gasta cuota: el clic es el OK de Denis para retomar.
- Dos clics no abren dos pestañas, y nunca se abre una sesión distinta de la de esa fila.
- Si no se puede reabrir, la fila lo dice y no abre nada.
- Antes de enviar se sigue comprobando que la pregunta esté abierta, y nada se envía dos veces.
- "Después de hacer una modificación siempre tiene que quedar con la auditoría de impeccable, unslop
  y unslop anything" (14:32): sobre el último commit que se instala, incluido `b6b8fef`.

## Fuera de alcance
- Reabrir trabajos o cambiar de pestaña sin un clic.
- Crear una sesión nueva para un trabajo que no tiene sesión guardada.
- Pausar o reanudar trabajos desde el panel.

## Preguntas abiertas
- Cómo se muestra lo del punto 2: propuesta en «Agregado» de
  `~/.claude-personal/plans/panel-explica.md`, con pregunta aparte. No frena los puntos 1 y 3.
- «Suspendido» necesita las pausas de `segundo-plano`: se hace cuando esa rama esté en `main`. Si no
  llega antes, queda en `intent/deuda.md`.
- Para el spec: si una sesión cuya carpeta ya no existe (hoy, `menu-canales`) se puede retomar desde
  la carpeta principal.

## Cambios
- 2026-12-22: suma el orden de las preguntas. "Las preguntas 1/4, 2/4, al panel llegaron desordenados.
  para fixear" (Denis, 14:42, vía supervisor, `msg_df822dcbf8e0`).
- 2026-12-22: excepción a "nunca se abre una sesión distinta de la de esa fila". Orca no dice qué
  sesión tiene una pestaña dormida, así que al tocar una fila puede despertarse una sesión vieja con
  el mismo título; el panel no le escribe ni va a ella (Denis, `msg_ec5d4d32f0d6`: "a) Aprobar el
  plan, con la excepción").
- 2026-12-23: suma avisar cuando otra pregunta reemplaza a la que Denis está contestando, con un botón
  para ir a la nueva que conserva su texto, sin enviarlo ni elegir opción (Denis, por el panel,
  `msg_f5867c5fad96`: "a) Enmendar el intent y sumarlo a la entrega 3").
- 2026-12-23: suma que el vigía le avise al supervisor cuando no puede leer sus datos (Denis, por el
  panel, `msg_25909677eb2c`: "b) El vigía le avisa al supervisor").
- 2026-12-23: suma que el vigía despierte al orquestador que no atendió una respuesta en texto libre y,
  si no reacciona, le avise al supervisor (Denis, por el panel, `msg_27a9c5919938`: "a) Despierta
  directo al orquestador y, si no reacciona, le avisa al supervisor").
