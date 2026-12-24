# Relevamiento: pestaña en blanco al despertarla desde el panel

Medido por el supervisor el 2026-12-23 (Orca 1.4.321). Horas en -03. Fuentes: `~/.config/orca/logs/daemon.log`
(`session-created`, `session-attached`) y `~/.config/orca/plugins-data/audit.log` (`terminal.focus`, `terminal.sendText`).

| Despertar | Sesión del daemon | `session-created` | `session-attached` | `terminal.focus` | `sendText` | Visto por Denis |
| --- | --- | --- | --- | --- | --- | --- |
| prueba-dormida | `@@61b708a5` | 16:31:00.3 | nunca | 16:31:02.5 | 16:31:03.3 | en blanco |
| segundo-plano | `@@2e89a9ac` | 18:28:27.5 | 18:28:29.9 | 18:28:29.8 | 18:28:30.8 | sin queja |
| panel-reabrir | `@@71e28475` | 19:55:16.5 | 19:55:18.8 | 19:55:18.8 | 19:55:19.7 | «mostro conversacion» (no dijo de cuál) |
| segundo-plano | `@@2e89a9ac` | 19:55:24.7 | 19:55:26.6 | 19:55:26.6 | 19:55:27.3 | ídem |
| panel-reabrir | `@@71e28475` | 21:47:28.8 | 21:48:08.2, al reabrir Orca | 21:47:40.5 | no figura | en blanco |
| segundo-plano | `@@2e89a9ac` | 21:48:41.4 | 21:48:43.5 | 21:48:43.4 | 21:48:44.2 | sin queja |

**Medido:** en los dos casos en blanco la sesión se creó y no hubo `session-attached`; en los otros cuatro llegó a los 2 o 3 s,
junto al `terminal.focus`. En los seis, `terminal.focus` devolvió `ok`. El agente trabajó igual.

**Diferencias del caso de las 21:47:** el foco llegó casi 12 s después de crear la sesión (en los demás, 2 o 3 s) y no hay
`sendText`. Medio segundo antes el daemon creó y cerró una sesión de otro proyecto.

**Deducido, sin comprobar:** la ventana de Orca no se conecta a la sesión despertada. No se sabe si lo causa Orca o la forma de
despertar del panel (`supervisar-orca/src/reabrir.ts`: Ctrl+U por CLI, espera y `terminal.focus`).

**Dicho por Denis:** «La desperté y quedó totalmente en blanco. Cerré Orca, volví a abrir y apareció que ya estaba corriendo.»
Eligió «a) Arreglo aparte, ya, empezando por encontrar la causa» (`msg_e6d993ccefb9` a `msg_4f80e970a3e5`).

**Antecedentes:** `intent/archivo/panel-reabrir/avance.md`, «Pantalla en blanco», que lo cerró como no repetido. `intent/deuda.md` tiene un
ítem que dice «no se repitió en los despertares siguientes»: quedó desactualizado.

## Causa (orquestador, 2026-12-23)

**Conclusión:** la falla está en Orca 1.4.321, no en `supervisar-orca/src/reabrir.ts`, y es intermitente. Se reprodujo el 2026-12-24 con
pestañas de prueba y el CLI, sin código del panel: 1 de 5 despertares (`prueba.md`, intentos 2 y 3). La causa dentro de Orca queda sin
determinar: se descartó una hipótesis y la otra no se confirmó.

**Corrección a la tabla:** a las 21:47 la pestaña no la despertó el panel. A las 21:47:28 Denis contestó una pregunta en el panel; esa
respuesta (`msg_52031e6a44f4`) iba al run de la pestaña dormida y Orca la despertó para entregarla. La sesión que se creó y cerró medio
segundo antes es la terminal temporal con la que el plugin manda la respuesta. A las 21:47:40 el panel solo la enfocó: por eso no hay
`sendText` ni un `terminal.send` lento, que sí aparece en los otros despertares por CLI.

**Medido, los despertares sin conexión al mostrar la pestaña:**

| Despertar | Quién la despertó | Minutos dormida | ¿Pasó por `reabrir.ts`? | ¿La vio Denis? |
| --- | --- | --- | --- | --- |
| 10:32:04 | CLI, plugin de prueba `sonda-despertar` | 8 | no | no se sabe |
| 10:33:42 | plugin de prueba `sonda-despertar` | 10 | no | no se sabe |
| 16:31:00 | CLI, desde el panel | 5 | sí | en blanco |
| 21:47:28 | correo de Orca | 6 | no | en blanco |
| 00:28:22, intento 2 | CLI, pestaña de prueba | 0,2 | no | en blanco, en la captura |

En las dos de la mañana se supone que el foco fue a la pestaña recién despertada: el registro no une los dos ids.
Sí se conectaron los otros cuatro de la primera tabla, dormidos entre 42 y 81 minutos, y otros cuatro de prueba, dormidos entre 1 y 13
segundos (`prueba.md`, intentos 2 y 3). El tiempo dormida, solo, no explica la falla.

**Hipótesis 1, descartada:** que fallaran las pestañas que se duermen con la vista montada. En el intento 2 esa se conectó y falló la otra.

**Hipótesis 2, no confirmada** (en el intento 3 predecía dos en blanco y no hubo ninguna)**:** falla la que ya tenía la vista desmontada al dormirse. En el código de la ventana
(`out/renderer/assets`):
1. Al ocultarse, una vista se desmonta a los 5 minutos, salvo la oculta más reciente (`App-*.js`, `hotRetainMs`).
2. Una pestaña sin proceso no cumple la condición para seguir desmontada (`B2`, `V2`): al dormirse, Orca la vuelve a montar, oculta y sin
   terminal, con el pedido de despertar en espera.
3. Si el despertar viene por detrás, al mostrarla `consumeHibernatedAgentWake` puede descartar ese pedido sin conectar, y nada lo reintenta.

**A favor:** en el intento 2, 26 ms después de dormirse `montada`, Orca conectó sola otra pestaña oculta. Es lo que hace el punto 2: al
salir una de la cuenta, otra pasa a ser la oculta más reciente y se monta.

**El intent quedó atrás en un punto:** su «Problema» nombra la hipótesis 1, que se descartó después de aceptarlo. Vale lo de acá.

**GitHub** (búsqueda del supervisor, `msg_66d7c3b80181`; por texto, sin Discussions): ningún issue igual y ninguna versión posterior a la
1.4.321. El más parecido es stablyai/orca#73557, cerrado en la 1.4.315: ahí Orca mataba la sesión; acá sigue viva y sin vista.

## Datos para el reporte

Solo estos pueden ir en el texto público. Las horas son del 2026-12-24 en UTC-3; `daemon.log` las guarda en UTC.
- **Qué pasa:** el agente despierta, retoma su conversación y sigue trabajando, pero la pestaña queda vacía, a lo sumo con el cursor.
  `terminal.focus`, que pide un plugin, devolvió `ok` en los dos casos fuera de las pruebas.
- **Entorno:** Orca 1.4.321 (AppImage), Linux x86_64 con Wayland, Claude Code 2.1.357 instalado, hibernación de agentes activada con
  el umbral por defecto de 30 minutos.
- **Reproducción (intento 2):** dos workspaces, cada uno con una pestaña de Claude con su turno terminado y otra de consola. Se mostró la
  primera, 6 s después la segunda y 6 s después un tercer workspace. A los 32 minutos hibernaron las dos.

  | Pestaña | `session-exited` | `session-created` | Mostrada | `session-attached` |
  | --- | --- | --- | --- | --- |
  | primera | 00:28:09.1 | 00:28:22.0 | 00:28:41 | nunca: en blanco |
  | segunda | 00:28:10.5 | 00:28:23.9 | 00:28:30 | 00:28:30.9: se ve bien |

- **Cómo se despertaron y mostraron:** `orca terminal send` con Ctrl+U y sin Enter; `orca terminal switch`. Los `session-*` son de
  `daemon.log`.
- **Lo que no la arregla:** ir a otro workspace y volver. La vista previa de `orca terminal list` seguía mostrando la interfaz de Claude
  completa. **Lo que la recuperó** en el caso de las 21:47: reabrir Orca.
- **Frecuencia:** 1 de 5 en las pruebas de los intentos 2 y 3. El 3 usó tres pestañas, una por workspace, y no falló, pero no fue una
  repetición exacta: hibernaron en el orden 1, 2, 3, se despertaron en el orden 3, 2, 1, entre 1 y 8 s después de hibernar (en el 2, unos
  13 s), y se mostraron en el orden 1, 3, 2. Fuera de esas pruebas se vio dos veces más: una pestaña despertada con `orca terminal send` desde un plugin, y
  una de uso normal, despertada por un mensaje de orchestration, sin que el plugin la despertara.
- **Parecido:** #73557, cerrado y corregido en la 1.4.315: una pestaña de Codex hibernada en Linux que parecía congelada al despertar. Ahí
  Orca mataba la sesión retomada; acá sigue viva. No se encontró un issue igual.
