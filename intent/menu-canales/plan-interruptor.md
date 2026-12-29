# Plan: interruptor de canales con otro nombre y en el acto (desde intent.md 2026-12-17)
Estado: borrador

Pedido de Denis (2026-12-29, `msg_31b9f00c406e`): «a) cambiarle el nombre y agregar el boton. Tiene que ser un
prender y apagado de codigo, no un mensaje que llegue al llm. Para que no tarde tanto».

## Causa, medida el 2026-12-29
Tocar el interruptor ya corre por código, sin LLM. La demora sale de dos esperas:

| Tramo | Tiempo | Dónde |
| --- | --- | --- |
| Abrir una terminal temporal para correr `canal` | 1,4 s (tres medidas) | `fuentes.ts`, `changeChannels` |
| Correr `canal` | 0,07 s | `scripts/canal` |
| Releer el estado de los proyectos, de a uno | 3,4 s solo `estado`, más el correo | `worker.ts`, `read` |

El worker contesta con el estado guardado sin esperar la relectura, pero `changeChannel` (`panel.tsx`) descarta esa
respuesta y pide una lectura completa; el interruptor queda bloqueado hasta que termina.

## Cambios
1. `panel.tsx`: «Diálogo en la PC» pasa a «Ventana en el chat del supervisor», también en «Avisos por:». La lista de
   preguntas del panel no cambia.
2. `panel.tsx`: el interruptor muestra el estado que devuelve el worker y se libera; la relectura llega después, sola.
   Si el guardado falla, queda como estaba y lo dice, como hoy (REQ-1).
3. `fuentes.ts`: `canal` corre como proceso directo, como ya hacen `estado` y el correo. La terminal temporal queda
   solo para un Orca sin ese comando.
4. `supervisar-orca/README.md`, la fila de `intent/deuda.md` y el release del catálogo.

Esperado: de 4 a 10 s a menos de medio segundo.

## Opcionales, no pedidos por Denis
Son de `intent/archivo/bot-como-panel/`: si los elige, se anotan ahí en `## Cambios`.
- **Aviso:** «Tu respuesta le llega a X, de Y.» suma «Si te contesta, llega en un ítem nuevo.» (`bot.ts`, `botBrief`).
  Es texto fijo al publicar: ningún turno más del bot. Un comentario al cerrar costaría un turno por respuesta.
- **Lectura cada 30 s:** hoy hay como máximo una por minuto (`worker.ts`, `schedule`). Ahorra hasta 30 s por tramo, sin
  tokens, a cambio de duplicar los comandos en la PC: cada vuelta ocupa unos 9 s entre `estado` y el bot.

## Tests
| Test, en rojo antes del cambio | REQ |
| --- | --- |
| Con la relectura sin terminar, el interruptor ya muestra el cambio y se puede volver a tocar | REQ-1 |
| Con el comando de Orca disponible, cambiar un canal no abre ninguna terminal | REQ-1 |
| El interruptor y «Avisos por:» muestran el nombre nuevo | REQ-1 |
| Si falla el guardado, vuelve y lo dice (ya existe, sin tocar) | REQ-1 |

Los tests que nombran «Diálogo en la PC» cambian solo ese texto, por el pedido.

## Orden de trabajo
1. Tests en rojo y cambios 1 a 4 (más los opcionales elegidos).
2. Adversario en contexto nuevo, y audits de Unslop y de Impeccable con captura.
3. Traer `main` con falso-terminado, refijar el release y prueba final.

## Riesgos
- Una lectura pedida antes del toque que llegue después y muestre el estado viejo: la cubre el adversario.
- Un proceso sin confirmar: se informa como error y la relectura muestra lo guardado.

## Entrega y vuelta atrás
Antes de la prueba final: suites, `orca plugin check`, y `commit` y `contentHash` del catálogo.
Después del merge: `orca plugin update local.supervisar-orca` y `orca plugin restart local.supervisar-orca`.
Comprobación: el `contentHash` instalado es el del catálogo y el worker registra `panel.refresh` con `success`.
Señal para volver atrás: el interruptor muestra algo distinto de `canal --json`, o el bot deja de recibir preguntas.
Cómo deshacer: `git diff --binary <previo> <nuevo> | git apply -R --index`, commit `revert: interruptor-canales`, push,
update y restart; comprobar que el hash sea el previo.
