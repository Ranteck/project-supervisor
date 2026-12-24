# Intención: que una pestaña despertada no quede en blanco
Autor: Denis · Estado: aceptado · Fecha: 2026-12-23 · Firmó: Denis

## Problema
Una pestaña dormida a veces vuelve en blanco: el agente retoma y trabaja, pero no se ve nada hasta reabrir Orca. Denis: «La desperté y
quedó totalmente en blanco. Cerré Orca, volví a abrir y apareció que ya estaba corriendo.» Pidió «Arreglo aparte, ya, empezando por
encontrar la causa».

La causa apunta a Orca, no al panel (`relevamiento.md`, «Causa»): si la vista de la pestaña seguía montada al dormirse, Orca puede no
reconectarla al despertar. El último caso lo despertó un mensaje, sin pasar por el código del panel que despierta pestañas.

## Resultado esperado
- Queda dicho si la falla es de Orca, con una reproducción o con la constancia de que no se logró.
- Hay un reporte para Orca listo para publicar, y se publica si Denis lo aprueba.
- `intent/deuda.md` deja de decir que «no se repitió» y apunta a la causa y al reporte.

## Usuarios y sistemas afectados
Denis, al volver a una pestaña dormida. Orca 1.4.321.

## Restricciones
- Publicar en GitHub pide el OK de Denis sobre el texto exacto.
- El repo y el reporte son públicos: sin datos personales, rutas ni nombres de otros proyectos.
- No reiniciar Orca ni cerrar o despertar pestañas ajenas.
- No dar un caso por resuelto sin contrastarlo con `session-attached`.
- La prueba usa pestañas comunes, fuera de `aislado`, que abre el supervisor: excepción de Denis solo para esta prueba
  (`msg_40ac4dfc7a78`).

## Fuera de alcance
- Modificar Orca o su instalación.
- Un rodeo en el panel: Denis eligió «Solo reportarla a Orca y no tocar el panel» (`msg_24c267eddbad`). Hasta que Orca lo arregle,
  puede volver a pasar.
- El intent `dormidas-motivo`.
- Cambiar cuándo se duermen las pestañas.

## Preguntas abiertas
Ninguna.

## Cambios
