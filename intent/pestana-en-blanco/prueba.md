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
