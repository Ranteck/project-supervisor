# Intención: dormidas-motivo
Autor: Denis · Estado: borrador · Fecha: 2026-12-23

## Problema
El panel lista los trabajos con la pestaña dormida, pero no dice qué espera cada uno. Denis despertó una
pestaña que no tenía nada que hacer. Hoy ningún orquestador informa ese dato, así que el panel no puede
mostrarlo.

## Resultado esperado
- Cada fila de «Dormida» dice qué espera ese trabajo, en palabras de Denis: "espera hasta que finalice X cosa".
- Con eso se sabe, sin abrir la pestaña, si hace falta despertarla.
- Cuando el trabajo retoma, el motivo viejo deja de verse.
- Si un trabajo no informó su motivo, la fila lo dice; no se inventa uno.

## Usuarios y sistemas afectados
Denis, en el panel de Orca. Las reglas de `supervisar` (el orquestador avisa al quedarse esperando), el script
`estado` y el plugin `supervisar-orca`.

## Restricciones
- "Intent nuevo y chico" (Denis, `msg_6845fe8afe62`).
- Una vez implementado y antes del merge, pasan los tres audits sobre lo construido: Impeccable, Unslop y
  Unslop Anything (Denis, 2026-12-23).
- Cambiar las reglas de los agentes pide el OK de Denis.

## Fuera de alcance
- La pestaña que queda en blanco al despertar: va en `intent/pestana-en-blanco/`.
- Cambiar cuándo se duerme o se despierta una pestaña.

## Preguntas abiertas
- Antes del spec: las pestañas lanzadas con `aislado` no se duermen (comprobado el 2026-12-23), y en segundo
  plano todos los orquestadores van así. La sección «Dormida» va a estar casi siempre vacía. ¿El motivo se
  muestra también en los trabajos quietos que esperan algo sin estar dormidos, o la idea se deja para más
  adelante?

## Cambios
