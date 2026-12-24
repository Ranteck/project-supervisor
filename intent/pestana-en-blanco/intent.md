# Intención: que una pestaña despertada no quede en blanco
Autor: Denis · Estado: borrador · Fecha: 2026-12-23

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
- Lo que se haga en el panel, si algo, según la respuesta a la pregunta 1.

## Usuarios y sistemas afectados
Denis, al volver a una pestaña dormida. Orca 1.4.321 y, según la pregunta 1, el plugin `supervisar-orca`.

## Restricciones
- Publicar en GitHub pide el OK de Denis sobre el texto exacto.
- El repo y el reporte son públicos: sin datos personales, rutas ni nombres de otros proyectos.
- No reiniciar Orca ni cerrar o despertar pestañas ajenas.
- No dar un caso por resuelto sin contrastarlo con `session-attached`.
- Ningún remedio depende de que Denis mire una pestaña para darse cuenta.

## Fuera de alcance
- Modificar Orca o su instalación.
- El intent `dormidas-motivo`.
- Cambiar cuándo se duermen las pestañas.

## Preguntas abiertas
Las dos se responden antes del spec.
1. ¿Reportamos a Orca, hacemos un rodeo en el panel o las dos cosas? El rodeo no cubriría las pestañas que despierta un mensaje, como la
   última, y no está comprobado que se pueda hacer.
2. ¿Se reproduce la falla con una pestaña de prueba? Tiene que ser una pestaña común, fuera de `aislado`, porque las aisladas no se
   duermen: es una excepción a la regla de lanzamientos.

## Cambios
