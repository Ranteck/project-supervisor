# Prueba: provocar la pestaña en blanco

Autorizada por Denis (`msg_40ac4dfc7a78`): pestañas comunes, sin `aislado`, que abre el supervisor, solo para esta prueba.

**Hipótesis:** una pestaña que se duerme con la vista montada no se conecta al despertar por detrás; una con la vista desmontada, sí.
Orca deja montada la última vista ocultada y desmonta las otras a los 5 minutos.

1. Crear dos workspaces descartables, `prueba-blanco-control` y `prueba-blanco-montada`, con una pestaña común de Claude en cada uno,
   en un modelo barato. Pedirle a cada una que conteste «listo», sin herramientas.
2. Con los dos turnos terminados: mostrar `control`, después `montada` y después el workspace donde vaya a quedar Denis. Anotar las horas.
3. No cambiar de workspace hasta el paso 6. Si alguien cambia, `montada` deja de ser la última oculta y la prueba no vale: se repite.
4. Esperar el `session-exited` de las dos en `daemon.log` (unos 31 minutos). No mandarles correo ni leerlas: las despierta.
5. Despertar las dos con Ctrl+U y sin Enter, como hace el panel: `orca terminal send --terminal <handle> --text $'\x15'`. Esperar el
   `session-created` de cada una y 5 segundos más.
6. Mostrar `montada`, esperar 10 segundos, sacar una captura y después hacer lo mismo con `control`.
7. Buscar en `daemon.log` el `session-attached` de cada id, desde su `session-created`.

| Resultado | Qué dice |
| --- | --- |
| `montada` sin `session-attached` y en blanco; `control` conectada y visible | hipótesis confirmada, sin código del panel |
| las dos conectadas | no se reprodujo: el reporte sale como no confirmado |
| las dos sin conectar | falla al despertar por CLI, pero no por la vista montada: rehacer la causa |
| `montada` conectada y `control` no | hipótesis falsa: rehacer la causa |

Al terminar, cerrar solo esas dos pestañas y borrar esos dos workspaces. Si se confirma, conviene repetirla una vez.

**No se puede acortar:** Orca cuenta los 30 minutos desde la última vez que la pestaña se vio, no solo desde que terminó su turno
(`agent-hibernation-host-evidence-*.js`, `effectiveIdleStart`). El umbral es un ajuste global: bajarlo dormiría también las pestañas de
Denis. Conviene correrla cuando Denis deje la PC, prendida y sin suspender.

## Intentos
- **1, 2026-12-23 23:31, no válido:** a las 23:44 alguien cambió de workspace, antes de que las pestañas se durmieran
  (`msg_ff3922366faa`). No dice nada sobre la hipótesis.
- **2, 2026-12-23 23:56 a 2026-12-24 00:28, válido** (`msg_5fbfef27b57c`): `montada` se conectó 49 ms después de mostrarla y se vio bien;
  `control` quedó en blanco, sin `session-attached`. La falla se reproduce sin el panel y la hipótesis 1 es falsa. `control` fue la primera
  en mostrarse, en dormirse y en despertar, y la última en volver a mostrarse: esos órdenes quedaron mezclados.
  Ir a otro workspace y volver a `control` no la arregló: siguió en blanco y sin `session-attached`, con la sesión viva
  (`msg_bdec9e868562`).

## Intento 3
**Hipótesis 2:** falla la que tenía la vista desmontada al dormirse, sin importar el orden en que se despierta o se muestra.

Igual que antes, con tres workspaces nuevos (`prueba-blanco-a`, `-b` y `-c`) y estos órdenes:
1. Mostrar `a`, `b`, `c` y después el workspace del supervisor. `c` queda como la oculta más reciente.
2. Con las tres dormidas, despertarlas al revés, `c`, `b`, `a`, dentro de los dos minutos.
3. Mostrar `a`, `c`, `b`, 10 segundos cada una, con captura.

| Resultado | Qué dice |
| --- | --- |
| `a` y `b` en blanco, `c` bien | hipótesis 2 confirmada |
| solo `c` en blanco | falla la primera en despertar, no depende de la vista |
| solo `b` en blanco | falla la última en mostrarse |
| otro | sin explicación: se reporta la reproducción sin causa |

No hay intento 4 para buscar el mecanismo: Orca tiene su código fuente y el reporte alcanza con la reproducción.

**Resultado, 2026-12-24 00:32 a 01:04, válido** (`msg_8ee8b404587b`): las tres se conectaron al mostrarlas y se vieron bien. Es la fila
«otro»: la hipótesis 2 no se confirma. No la refuta del todo, porque acá se despertaron entre 1 y 8 segundos después de dormirse, y en
el intento 2, a los 13. Se reporta la reproducción sin causa.
