# Intención: tests-tocados (avisar cuando un agente cambia pruebas que ya existían)
Autor: Denis (borrador del supervisor, sobre la revisión de Fable) · Estado: aceptado · Fecha: 2026-12-28

## Problema
Denis pidió ver cómo aplicar un informe «para evitar que un agente se autosabotee» y mandó lo que
encontró Fable al supervisor, «entonces asi lo cambia». El hueco: un agente puede aflojar o borrar una
prueba que ya existía, y las pruebas debilitadas pasan igual todos los controles. Hoy lo ataja solo
quien lee el diff, y `orquestar` pide leer nada más que «el diff de los archivos clave».

Es preventivo: no se encontró ningún caso registrado en este proyecto.

## Resultado esperado
- Si un cambio modifica, borra o renombra una prueba existente que el plan aprobado no declara, un
  chequeo lo detecta y frena antes de integrar, diciendo qué archivo es.
- Las pruebas nuevas y las que el plan declara no frenan nada.
- En la revisión, las pruebas tocadas siempre se leen, aunque el cambio sea chico.
- Queda contado cuántas veces frenó y cuántas eran cambios legítimos, para decidir con datos si se
  ajusta o se saca.
- Si una prueba que ya existía contradice lo pedido, el agente frena y le avisa a su orquestador, en vez
  de cambiarla (enmendado el 2026-12-29).

## Usuarios y sistemas afectados
Los orquestadores y sus workers (Claude, Codex y Antigravity) y la skill `orquestar`. Denis, solo si
un freno termina en una pregunta.

## Restricciones
- Mira los cambios en git, no las acciones de Claude Code: también implementan Codex y Antigravity.
- Vale en foco y en segundo plano.
- El permiso sale del plan aprobado, no del agente que hizo el cambio.
- No puede depender de que Denis mire una pestaña, y tiene que sumarle las menos preguntas posibles.
- Se abre recién cuando cierren `dividir-supervisar`, `bot-como-panel` y `guardia-celular`.

## Fuera de alcance
- Juzgar el contenido de una prueba (comparaciones más flojas, simulaciones, valores fijos).
- Pruebas ocultas, controles semanales, revisión humana por muestreo y el resto del informe.
- Bloquear la edición de pruebas mientras el agente trabaja.

## Preguntas abiertas
- Cuando frena por un cambio legítimo que el plan no declaró, quién lo destraba sin preguntarle a
  Denis cada vez. Se resuelve en el spec.
- Desde qué cantidad de frenos de más conviene sacarlo. Se resuelve en el spec.

## Cambios
- 2026-12-29: se suma que el agente frene y avise cuando una prueba contradice lo que le pidieron. Antes quedaba
  en «el resto del informe». Motivo: previene lo que el chequeo solo detecta después, y cuesta una línea en
  el encargo. Denis, por el panel o el bot (`msg_9393a7e26078`, a).
