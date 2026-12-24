# Intención: dormidas-motivo
Autor: Denis · Estado: aceptado · Fecha: 2026-12-23 · Firmó: Denis

## Problema
El panel lista los trabajos con la pestaña dormida, pero no dice qué espera cada uno. Denis despertó una
pestaña que no tenía nada que hacer. Hoy ningún orquestador informa ese dato, así que el panel no puede
mostrarlo. En segundo plano el hueco es mayor: las pestañas lanzadas con `aislado` no se duermen (comprobado
el 2026-12-23), así que un trabajo que espera algo ni siquiera aparece en «Dormida».

## Resultado esperado
- El panel dice qué espera cada trabajo que está esperando algo, "dormido o no" (Denis, `msg_209165a78a9b`), en
  sus palabras: "espera hasta que finalice X cosa".
- Con eso se sabe, sin abrir la pestaña, si hace falta despertarla o hacer algo.
- Cuando el trabajo retoma, el motivo viejo deja de verse.
- Si un trabajo quieto, dormido o no, no informó su motivo, la fila lo dice; no se inventa uno.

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
- Los trabajos sin pestaña (cerrados, pausados o dejados en el backlog): siguen como hoy. Lo que eligió Denis
  hablaba de «los trabajos quietos que siguen abiertos» (`msg_4cd6833b6b3f`).

## Preguntas abiertas
Ninguna.

## Cambios
