# Revisión de Fable: panel tras la crítica (d3b47a3 contra b618c42)

**Veredicto: aprobado con cambios.** Los 32 hallazgos y el `Separator` del anexo están en el código,
F11 y F15 quedaron sin cambio y F34 y F35 sin implementar, como se decidió. Piden cambio R1, R2 y
R3 antes de la prueba manual de Denis. El detalle no se pudo ver en pantalla: lo cierra Denis con
la lista de "Solo en pantalla".

## Qué verifiqué yo
- Leí `supervisar-orca/src/panel.tsx` completo en d3b47a3 y lo contrasté fila por fila con la tabla
  de `critica-panel.md`.
- Corrí `orca plugin test . --json`: 80 de 80. Corrí `orca plugin check . --json`: válido, 7
  escenarios sin errores ni advertencias.
- Tests: de 7 a 27 en `panel.test.tsx`, sin `skip`, `todo` ni `only`. Las aserciones que salieron
  corresponden a cambios pedidos (F1, F9, F19, F21, F23, F30); ninguna se aflojó. Están los tests
  mínimos que pedía el archivo (F1, F5, F9, F14, F26, F27).
- El texto del conflicto (F30) coincide con `scripts/estado`: un conflicto deja de listarse cuando
  la pregunta fue reemplazada o el run quedó excluido.
- `real-lista-final.png`: el nombre del proyecto aparece una sola vez, así que `List label` no se
  dibuja. Ese punto sale de "sin verificar".
- El worker agrupa eventos 5 s y hace como máximo una ronda por minuto, así que desarmar
  "Confirmar" en cada refresco no molesta en el uso normal.
- No corrí los tests de Python ni `tests/*.sh`: el diff no toca `supervisar/` ni `scripts/`.

## Hallazgos
| ID | P | Dónde | Qué pasa | Cambio |
|---|---|---|---|---|
| R1 | P2 | `panel.tsx:115-123` | El título corta en abreviaturas y numeración. La regla es la que escribí yo en `critica-panel.md`; el código la sigue al pie. Con `node`: "1. ¿Apruebo el plan? 2. …" da "1."; "¿Publico la versión nueva (p. ej. hoy a la tarde) o espero al lunes?" da "¿Publico la versión nueva (p."; "Plan de claude-marketplace, rev. 3: ¿lo apruebo?" da "Plan de claude-marketplace, rev.". | Un `.` cierra el título solo si le sigue el fin del texto, o un espacio y después una mayúscula, `¿` o `¡`. `?` y `!` cierran si les sigue espacio o fin. Un cierre antes del carácter 15 se ignora. El salto de línea y el tope de 90 siguen igual. Tests con esos tres textos: esperados "1. ¿Apruebo el plan?", y el texto entero en los otros dos. |
| R2 | P2 | `panel.tsx:252-258` | Con `Row justify="end"`, "Confirmar" es el último hijo y queda donde estaba "Ya resuelta": un doble clic arma y confirma, que es justo lo que el paso de confirmación tenía que evitar. | Invertir el orden: "Confirmar" primero y "Cancelar" al final, bajo el cursor. Test del orden de los dos botones. |
| R3 | P2 | `panel.tsx:18` | `selected` con `persist: 'plugin'` sobrevive a "every run of the plugin" (tipos del kit). Tras reiniciar Orca, el panel abre en el detalle de la última pregunta abierta y no en la lista "Te necesitan N" que pide el escenario "Abrir" de REQ-3. Pasa en uso normal: las preguntas quedan pendientes de un día para otro. | Guardar `{ id, at }` y respetarlo solo si `at` tiene menos de 30 minutos: un reinicio abre en la lista y un cambio de pestaña del lateral conserva la pregunta (F36). Los escenarios de `panel.check.ts` siembran `{ id, at: Date.now() }`. La alternativa, dejarlo como está, cambia el escenario de REQ-3 y necesita el OK de Denis. |
| R4 | P3 | `panel.tsx:140` | En la captura real el orquestador queda en "respo…": la caja se encoge junto con la pregunta. | `Box shrink={false} maxWidth="35%"`. Confirmar con una captura de la lista que el texto sigue truncando y que la pregunta conserva unos 25 caracteres; si no trunca, queda como está. |
| R5 | P3 | `panel.tsx:317`, `:198-199` | En la captura, "hace 20 s" se ve más fuerte que "Actualizado": `RelativeTime` no hereda `muted`. En el detalle, `RelativeTime` está fuera del `Text size="sm"` y sale en otro tamaño. | `<RelativeTime at={at} muted />` en la cabecera. En el detalle, meter el `RelativeTime` dentro del `Text muted size="sm"`. |
| R6 | P3 | `panel.tsx:189` | `icon="close"` junto a "Pendientes" sugiere descartar las pendientes. El mock que Denis aprobó y el panel de Orca usan una flecha. | Volver a "← Pendientes" como texto, sin ícono. Deshace el P3 de accesibilidad del concilio, que no se probó con un lector real; Denis es el único usuario. Actualizar el test de la línea 636 explicando por qué (6.2). |
| R7 | P3 | `panel.check.ts:17-18` | El comentario dice que `selected` "is unkeyed today" y que los escenarios de detalle "render the list": ya no es cierto. | Actualizarlo con lo que quede de R3, o borrarlo. |

Riesgo aceptado, sin cambio: los borradores de preguntas que desaparecen sin que Denis las envíe
quedan guardados en `drafts` (500 caracteres como máximo cada uno).

## Solo en pantalla: para la prueba manual de Denis
`orca plugin shot --scenario` no funciona con la ventana en mosaico de Umbriel, así que esto lo ve
Denis en el panel real. Con tres capturas (detalle con opciones, detalle de conflicto y "Ya
resuelta" armada) cierro el puntaje.
1. Compositor fijo abajo: con una pregunta larga, el contenido hace scroll y el campo no se mueve.
   Si no queda fijo, aplicar el orden alternativo de `critica-panel.md`.
2. Los íconos de anterior y siguiente se leen como arriba y abajo. Si no, vuelven "↑" y "↓" como
   botones de texto con `tooltip`.
3. La opción con estrella queda alineada con las que no tienen ícono.
4. `Toolbar`: cómo se ven juntos el botón de vuelta, "1 / 4" y las flechas, y cuántos Tab hacen
   falta para llegar al campo.
5. Cambiar de pestaña del lateral y volver conserva la pregunta abierta y el borrador.
6. Un clic en "Ya resuelta" y otro en el mismo lugar no la confirma (R2).

## Puntaje con la tabla de heurísticas
Provisorio: sale del código, los tests y la captura de la lista; el detalle no se vio.

| # | Heurística | Antes | Ahora | Qué falta |
|---|---|---|---|---|
| 1 | Visibilidad del estado | 2 | 3 | "Confirmar" no dice que está marcando |
| 2 | Lenguaje del usuario | 3 | 3 | R1, R6 |
| 3 | Control y libertad | 2 | 3 | Una respuesta enviada no se deshace |
| 4 | Consistencia | 3 | 3 | R5, R6; íconos sin ver |
| 5 | Prevención de errores | 2 | 3 | R2 |
| 6 | Reconocer antes que recordar | 2 | 3 | R4 |
| 7 | Eficiencia | 2 | 2 | Sube si el `Toolbar` y el compositor fijo funcionan en pantalla |
| 8 | Diseño minimalista | 2 | 3 | R1; detalle sin ver |
| 9 | Recuperación de errores | 2 | 3 | El mensaje no propone el paso siguiente |
| 10 | Ayuda | 1 | 2 | — |
| | **Total** | **21/40** | **28/40** | "Bueno" (28 a 35) |

## Siguiente paso
Aplicar R1 a R7 con sus tests y avisarle a Denis que el panel está listo para su prueba manual con
la lista de "Solo en pantalla". No hace falta que R1 a R7 vuelvan a Fable, salvo que R3 cambie de
diseño.
