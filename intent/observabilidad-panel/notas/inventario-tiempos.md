# Inventario de `traza`: tiempo bloqueado (esperando respuesta, quieto y sin causa)

Fecha: 2026-12-24 · Solo lectura · 16 trabajos · Foto de `/tmp/inventario-traza/` (19:52-19:58 UTC).

**Método (medido).** Se volvió a correr `_construir_modelo_traza` en los 16, capturando los argumentos de `_particionar_tiempo`
(`traza:1404`) y recortándolos al `fin` de la foto. El reparto reconstruido coincide con el de la foto en los 16 (±2 s).
«Medido» = retenido ya entregado o reacción vista en telemetría; «sin entregar» = lo cubre un mensaje sin `delivered_at`;
«solo cota» = el resto. «Calculado» = hora de escritura de cada JSON. «Noche» = 00-08 ART (supuesto). T/P/Q/S = trabajando,
pregunta, quieto, sin causa. Abreviados: `script:línea` en `supervisar/skills/supervisar/scripts/`.

## 1. Diferencias

| Palabra del intent | Qué da `traza` hoy | Diferencia (trabajos, número) | Contrato propuesto | Decisión que falta |
| --- | --- | --- | --- | --- |
| Reparto, total | Cuatro bloques que suman la duración (`traza:436-444`) | Sin diferencia: suman en 16/16 | `tiempos`, 4 campos | ninguna: la cubre el contrato |
| Bloques que se pisan | T > P Denis > P sin atribuir > Q retenido > Q avisado > S (`traza:423-434`) | **Nueva.** P real 126h12, se ven 105h46: 20h26 quedan dentro de T | no lo dice | Decir que la pregunta abierta gana a un T que es solo cota |
| Trabajando (cota) que tapa bloqueo | Sin telemetría, la tarea entera es T (`traza:1378-1380`) | **Nueva.** P bajo tareas sin telemetría: `segundo-plano` 15h41, `dormidas-motivo` 0h38, `panel-reabrir` 0h30, `telegram` 0h21 | solo `aproximado` | Una cota no tapa una espera medida |
| Esperando: abierta | Corre hasta el fin (`medidas.py:411-418`) | 3 abiertas, 44h30 en total (`telegram` 44h12) | hasta `calculado` | ninguna: la cubre el contrato |
| Corte en el último evento (ya hallada) | `t_fin=max(todas_fechas)` (`traza:1183`) | `telegram` faltan 174h24, `menu-canales` 48h28; los otros 5 abiertos, ≤3 min | hasta `calculado` | Ver §2: no aplicarlo a Q |
| Contestada | Termina en la primera respuesta válida (`medidas.py:178-286`) | Sin diferencia: 136 `respondida` | `respuesta_s` | ninguna: la cubre el contrato |
| Anulada | Espera hasta la anulación y va a «sin atribuir» (`traza:1213-1215`) | **Nueva.** 5 preguntas, 0h19: `reparto-por-cuota` 3, `review-md` 1, `menos-tokens` 1 | no lo dice | Contarlas (se esperó); decirlo |
| Reemplazada | Corre hasta que termina la cadena (`medidas.py:359-391`); el reparto une intervalos (`traza:401-402`) | **Nueva.** 10 preguntas. Sumadas, las 155 dan 147h12; unidas, 126h12 | no lo dice | El panel no suma preguntas: usa `respuesta_s` |
| En conflicto | Queda sin fin (`medidas.py:268-277`) | Sin casos en los 16 | no lo dice | ninguna |
| Contestada con otro texto | Un `Re:` que no es opción ni `definitiva:` se ignora (`medidas.py:191-205`) | **Nueva.** 10 preguntas siguen contando >60 s después: `observabilidad-panel` 943 s (abierta); `panel-reabrir`, `segundo-plano`, `review-md`, `hook-handoff`, `pestana-en-blanco`, 108-331 s | no lo dice | Aceptar la regla de `supervisar` y decirlo |
| Resuelta en el panel | `resuelta_panel` cierra la espera (`medidas.py:248-258`) | Sin diferencia: 1 caso, 0h07 | no lo dice | ninguna |
| Respuesta del panel sin atribuir (ya hallada) | Atribuye por `decisión:` o `answeredBy` (`traza:564-577`) | 92 preguntas por canal `panel`, 15h21; `pregunta_denis` > 0 solo en `pestana-en-blanco` y `segundo-plano` | solo total | ninguna: la cubre el contrato |
| Quieto: qué cuenta | Todo mensaje a run, sesión, worker o dispatch: desde creado hasta entregado, y hasta la primera reacción (`traza:1269-1318`) | **Nueva.** 722 mensajes, incluidos avisos al orquestador; no distingue si pedían algo | solo `quieto_s` | Definir qué mensaje puede dejar quieto a un agente |
| Quieto: mensajes retenidos (sin entregar) | Sin `delivered_at`, retenido hasta el fin (`traza:1283-1286`) | **Nueva.** 154h06 de 177h19 (87%): `menu-canales` 97h30, `segundo-plano` 48h21, `hook-handoff` 7h17, `dormidas-motivo` 0h48 | no lo dice | No contar quieto si el run siguió actuando |
| Quieto: cota por falta de telemetría (ya hallada) | Próximo mensaje del destinatario o el fin (`traza:1305-1315`) | 188/722 reacciones son cota; 22h34 de Q son solo cota: `pestana-en-blanco` 10h39, `dormidas-motivo` 10h11 | un `aproximado` | Separar `quieto_medido_s` de la cota |
| Quieto: medido | Sin campo propio (`traza:453-463`) | **Nueva.** 0h38 de 177h19 (0,4%), de ellos 0h34 en `segundo-plano` | no existe | Mostrar solo lo medido como «quieto» |
| Quieto: sesión ya traspasada | El destinatario es la sesión activa al entregar; si no vuelve a escribir, la cota llega al fin (`traza:1258-1264`, `1314`) | **Nueva.** Cotas que cruzan un alta posterior: `pestana-en-blanco` 9h26 de 10h40, `dormidas-motivo` 2h04, `revision-por-riesgo` 0h17; en `segundo-plano` cubren las 48h58 (solapadas con sin entregar) | no lo dice | Cortar la cota en el alta siguiente |
| Quieto: vigía | Un aviso del vigía es un mensaje más | 16/722; sacarlos no cambia Q en ningún trabajo (otros mensajes cubren lo mismo) | no lo dice | ninguna |
| Quieto y sin causa: noche (ya hallada) | No existe (`traza:387-463`) | Q de noche: `menu-canales` 32h00, `segundo-plano` 15h48, `pestana-en-blanco` 7h09, `dormidas-motivo` 6h30. S: ver abajo | no lo dice | ninguna: queda dicho en Concerns |
| Sin causa: cuarto bloque (ya hallada) | Lo que no cubre nada (`traza:433-434`) | 292h53 hoy; ver tabla siguiente | `sin_causa_s` aparte | ninguna: la cubre el contrato |
| Sin causa: cola previa (ya hallada) | El inicio es la marca más vieja, p. ej. el intent aceptado (`traza:1182`) | 233h35 de las 292h53 desaparecen con «inicio = primera alta» | `inicio` = primera alta | ninguna: la cubre el contrato (ver §2) |
| «En espera» de `dormidas-motivo` | `estado` lo calcula solo para el momento actual (`estado:1253-1269`); `traza` no lo lee | **Nueva.** No explica tiempo pasado: no hay historial | fuera del contrato | ninguna: el panel ya lo muestra |
| Tareas `espera: <motivo>` | `traza` no las hace participantes (no tienen worker, `traza:946-957`) | **Nueva.** En 7 trabajos; caen en S 0 min y en Q ≈17 min (`aprender-de-fallas` 7, `dormidas-motivo` 5, resto ≤2). En `dormidas-motivo` 32 min son T y 20 P. Las `ready` no tienen fin | no lo dice | No usarlas para explicar S; no alcanza el dato |

**Sin causa por trabajo** (hoy → con inicio en la primera alta; S de noche con esa regla):

| Con telemetría | S hoy → alta | Sin telemetría (grupo del encargo) | S hoy → alta |
| --- | --- | --- | --- |
| `hook-handoff` | 0h03 → 0h03 | `aprender-de-fallas` / `reparto-por-cuota` | 52h44 → 0h00 / 48h58 → 0h00 |
| `segundo-plano` | 28h16 → 0h05 | `review-md` / `revision-por-riesgo` | 52h51 → 0h01 / 50h46 → 0h03 |
| `menos-tokens` | 8h25 → 8h24 | `panel-reabrir` (noche 7h33) | 21h59 → 21h59 |
| | | `panel-ya-respondida` (noche 8h00) | 20h47 → 20h47 |
| | | `prueba-dormida` / `dormidas-motivo` | 5h14 → 5h14 / 0h11 → 0h11 |
| | | `menu-canales` / `pestana-en-blanco` (noche 0h31) | 0h52 → 0h52 / 0h45 → 0h45 |
| | | `telegram` / `observabilidad-panel` / `panel-auditoria` | 0h32 → 0h27 / 0h05 → 0h05 / 0h18 → 0h18 |

**Con y sin telemetría** (suma de duraciones; los grupos son los del encargo):

| Grupo | Participantes sin telemetría | Q hoy → alta | S hoy → alta | Q medido |
| --- | --- | --- | --- | --- |
| 3 con | `hook-handoff` 5/35, `menos-tokens` 1/43, `segundo-plano` 48/153 | 34% → 42% | 22% → 6% | 1% de Q |
| 13 sin | de 0/5 (`panel-auditoria`) a 27/30 (`dormidas-motivo`) | 26% → 46% | 55% → 19% | ≈0% de Q |

La frontera no es limpia: `panel-auditoria` (0/5) y `menu-canales` (1/18) tienen más telemetría que `segundo-plano`.

## 2. Casos donde el contrato propuesto falla o no alcanza

1. **«Las esperas corren hasta `calculado`»** (`contrato-preparado.md:42-43`) aplicado a Q: `menu-canales` pasa de 97h31 a
   145h59 «quieto» sobre 165h33, por un solo mensaje sin entregar (`msg_f4f496f25ac2`) con dos altas y una pregunta posteriores.
2. **`quieto_s` entra en «tiempo bloqueado»** (`:46`): `segundo-plano` mostraría 65h47 bloqueadas de 125h14, con 48h58 de Q
   de las que 0h34 son medidas; tras esos mensajes sin entregar hubo hasta 66 tareas, 23 preguntas y 32 altas.
3. **Un solo `aproximado`** (`:30`): `dormidas-motivo` (11h00 Q, 0 medido) y `menu-canales` (97h31 Q, 0 medido) se leen como
   un número algo impreciso, cuando es una cota o un mensaje sin marca de entrega.
4. **`inicio` = primera alta** (`:57`) con «la primera fase dura desde el inicio» (`:44`): la duración del intent sale negativa
   donde se aceptó antes del alta: `review-md` 52h50, `aprender-de-fallas` 52h49, `revision-por-riesgo` 50h46,
   `reparto-por-cuota` 49h02, `segundo-plano` 28h11, `telegram` 6 min, `menos-tokens` 81 s, `panel-auditoria` 14 s (también su plan).
5. **La misma regla borra trabajo previo al alta:** `aprender-de-fallas` y `reparto-por-cuota` pierden 4 min de T, `revision-por-riesgo` 2.
6. **`respuesta_s` de una pregunta ya contestada con texto libre** (`observabilidad-panel`, 943 s): Denis la vería esperando.
7. **`trabajando_s` por cota** esconde esperas: `segundo-plano`, 15h41 de preguntas bajo tareas sin telemetría.

## 3. Sin verificar

- Por qué esos mensajes no tienen `delivered_at`. **Deducido:** se leyeron con `check` sin marca de entrega; lo apoya que el run
  siguió actuando, no se comprobó en Orca.
- Si la pregunta abierta de `telegram` (`msg_1360f5db278b`, sin respuestas en el correo) se resolvió por fuera de Orca.
- El contenido de los `Re:` con texto libre: no se evaluó si eran una respuesta o un comentario.
- El horario real de Denis: «noche» es un supuesto.
- Las reglas de supervisor, consultas, fases y consumo: son de las otras dos partes. No se probó `--json`: no existe.
- Los intervalos crudos salen de datos vivos recortados a la foto; el recorte reproduce el reparto, no prueba cada intervalo.
