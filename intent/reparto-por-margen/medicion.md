# Medición para reparto-por-margen
**Vigente: «Enmienda de cuotas» y «Mínimos del spec», al final.** Las secciones anteriores suponían que un worker de Claude gasta 3 puntos; medido
son 0,6. Sus reservas (35/30 y 50/33) quedan como provisorias.

2026-12-30 · Orquestador (Claude Opus 5.6). Datos: 527 despachos de `repartir` (del 24 de diciembre a las 21:31 al 30 a
las 16:43, UTC) y el historial de cuotas, que se lee cada 5 minutos salvo huecos (la PC apagada). Se repite con `simular.py`.

## Qué pasa hoy con Codex
- Recibió 91 de 527 despachos (17 %). Motivo: 43, Claude personal no llegaba a su margen; 17, Sonnet no alcanzaba;
  17, modelo fijado; 14, concilios.
- Casi todo su gasto son esos workers. Las otras 299 sesiones del período son de la aplicación de escritorio y no
  gastaron.
- Desde que volvió a tener cuota (25 de diciembre, 22:52) gastó 204 puntos semanales en 4,8 días, el equivalente a 3
  cuotas por semana. Alcanzó porque la semana se renovó sola cinco veces, siempre antes de su fecha. No sé por qué.
- La semana nunca bajó de 30 %. La ventana de 5 horas estuvo bajo 35 % el 46 % del tiempo, y en 1 % o menos el 32 %.
  La revisión de integridad pide 35 % de la ventana y 10 % de la semana: hoy la frenaría la ventana, no la semana.

## Cuánto bajaría
Repetición de los mismos despachos con otra regla. No se mueven los fijados, los concilios ni los que reusan una
terminal. «Margen» elige la bolsa a la que le sobra más semana para el tiempo que falta hasta renovarse; «ritmo» compara
las dos ventanas. Las dos, con una reserva en Codex de 35 % de 5 horas y 30 % de la semana.

| | Orden fijo (hoy) | Margen | Ritmo |
| --- | --- | --- | --- |
| Codex | 90 | 69 | 70 |
| Claude personal | 263 | 233 | 218 |
| Gemini | 169 | 208 | 225 |
| Claude/GPT de Antigravity | 3 | 6 | 6 |
| Sin bolsa: esperan | 2 | 11 | 8 |
| Codex, ventana de 5 h bajo 35 % | 41 % del tiempo | 28 % | 32 % |
| Gemini, semana: mínimo | 51 % | 32 % | 27 % |
| Gemini, ventana de 5 h bajo 35 % | 4 % del tiempo | 11 % | 10 % |

- **Codex** baja 22 a 23 %. No baja más porque 31 de sus 91 despachos son fijados o concilios.
- **Gemini** absorbe la diferencia sin quedarse corta en la semana. Suponiendo que cada
  tarea gasta casi el doble (y entonces le llegan menos), su semana no baja de 34 % con «margen» ni de 18 % con «ritmo».
- **Claude/GPT de Antigravity** sí se queda corta: se vació esta semana, con tres despachos registrados.
- **Si las semanas se renovaran solo en su fecha** (450 despachos desde el 25 a las 22:52): Codex pasa de 88 a 76 o 77 y
  conserva cerca de 29 % de la semana. Las esperas suben de 6 a 14 con «margen» y a 31 con «ritmo». Gemini llega a 0 %
  con cualquier regla, también con la de hoy.

## Una variante mejor: Claude primero mientras tenga margen
Agregada después de que Denis aceptó el intent. Claude personal va primero si llega a su margen propio, como hoy; si no,
se elige entre las demás por «margen». Reserva en Codex de 50 % de 5 horas y 33 % de la semana (lo que pide la revisión
más lo que gasta el worker que sale), también para los concilios. Cada celda: despachos a Codex · esperas.

| Escenario | Hoy | Claude primero | Margen entre todas | Dos ventanas entre todas |
| --- | --- | --- | --- | --- |
| Renovaciones reales | 90 · 2 | 60 · 6 | 62 · 13 | 65 · 10 |
| Igual, Claude gasta 70 % más | 91 · 2 | 61 · 6 | 63 · 9 | 65 · 7 |
| Igual, Claude y Gemini gastan cerca del doble o más | 91 · 3 | 62 · 8 | 64 · 8 | 65 · 8 |
| Sin renovaciones adelantadas | 88 · 6 | 64 · 20 | 68 · 22 | 71 · 31 |
| Igual, Claude gasta 70 % más | 88 · 4 | 65 · 19 | 69 · 20 | 71 · 26 |
| Igual, Claude y Gemini gastan cerca del doble o más | 88 · 4 | 66 · 18 | 70 · 18 | 71 · 20 |

- En los seis, «Claude primero» es la que menos usa Codex y ninguna espera menos. Con renovaciones reales, la ventana de
  Codex está bajo 35 % el 20 % del tiempo (hoy, 41 %) y la semana de Gemini no baja de 41 % (con «margen», de 31 %).
- Claude personal recibe lo mismo que hoy (264 contra 263), así que no se pierde velocidad en esas tareas.
- En contra: no alivia a Claude personal. Su ventana sigue bajo 35 % el 40 % del tiempo, contra 31 a 37 % con las otras.

## Qué se pierde al usar menos Claude personal
Mediana en minutos y despachos entregados que necesitaron un arreglo. No recibieron las mismas tareas.

| Tipo | Claude personal (Sonnet) | Gemini | Codex |
| --- | --- | --- | --- |
| implementar | 10,6 · 22 de 56 | 14,1 · 21 de 44 | 15,7 · 2 de 12 |
| arreglo | 5,3 · 19 de 68 | 5,3 · 13 de 45 | 3,5 · 2 de 11 |
| adversario | 6,3 | 8,1 | 9,2 |
| revisión | 2,1 | 2,6 | 2,4 |

Implementar tardaría unos 3 a 4 minutos más por tarea en las que pasen a Gemini.

## Esperas de hoy
El registro tiene 14 esperas por cuota: 6 de consultas de arquitectura, que van con modelo fijado y este cambio no toca, y
8 de las demás tareas (1,5 % de los despachos).

## Límites
- La repetición con el orden fijo coincide con lo que pasó en 321 de 384 despachos que podían moverse (84 %). El resto
  difiere, entre otras cosas, por la hora de lectura y las reservas.
- El gasto por despacho es una estimación: Codex 12 puntos de 5 horas y 2,2 de semana, Gemini 3,4 y 1,05 (gasto total
  sobre despachos); Claude personal 3 y 0,25 (supuesto, porque comparte la bolsa con los orquestadores).
- Una tarea que espera no se vuelve a lanzar en la simulación.
- Son seis días, con fiestas en el medio.

## Enmienda de cuotas: costos medidos por cuenta
Se repite con `medir_claude_1.py`, `medir_claude_2.py` y `simular.py`. En Claude personal, los tokens de cada mensaje,
pesados con los [precios de Anthropic](https://platform.claude.com/docs/en/about-claude/pricing), se compararon con los
puntos usados en 19 ventanas de 5 horas: 0,51 puntos por dólar (R² 0,65; en 17 de las 19, entre 0,45 y 0,58).

**Quién gasta la cuenta de Fable** (25 al 30 de diciembre):

| Orquestadores y chats en Opus | Workers Sonnet | Fable | Subagentes |
| --- | --- | --- | --- |
| 69 % | 12 % | 12 % | 7 % |

**Cuánto gasta cada cosa** (puntos de 5 horas / de semana):

| | Claude personal | Codex |
| --- | --- | --- |
| Un worker | media 0,6, máximo 2,8 / 0,05 | 12 / 2,2 |
| Una consulta de Fable xhigh | 2 a 6 / hasta 0,5 | |
| Una revisión cruzada entera (n 2) | 10 y 16 / 0,9 y 1,4 | 22 y hasta 38 / 4 y hasta 6 |
| Una revisión de integridad, Astra High (n 3) | | 8, 12 y 14 / 1 a 2 |

«Hasta»: había otras sesiones de Codex a la vez. Si se usa el peso propio de Fable en el ajuste (0,67), su máximo es 21.

**Por qué esperó Fable.** En las 6 esperas quedaba entre 27 y 58 % de la ventana, más que las revisiones cruzadas medidas.
Frenó el umbral: pide 35 % y además descuenta 11 a 17 puntos por cada worker recién lanzado. Las dos cifras se midieron en
Codex. En esas ventanas, los workers Sonnet habían gastado 4 a 15 puntos y los orquestadores, 27 a 67.

**Simulación** con esos costos. Reserva en Codex: 64 % de 5 horas (38 de la cruzada, 14 de integridad y 12 del worker) y
40 % de la semana (provisorio). Entre paréntesis, sin las renovaciones adelantadas.

| | Hoy | Claude primero, deja 22 % | Claude primero, deja 50 % | Por cuota, deja 22 % |
| --- | --- | --- | --- | --- |
| Codex | 90 (88) | 47 (53) | 58 (62) | 52 (59) |
| Claude personal | 271 (225) | 325 (273) | 225 (182) | 270 (252) |
| Gemini | 161 (129) | 149 (115) | 225 (146) | 186 (127) |
| Esperan | 2 (3) | 2 (3) | 13 (53) | 14 (6) |
| Codex bajo 35 % de 5 horas | 41 % (45) | 2 % (9) | 2 % (9) | 2 % (9) |
| Claude sin lugar para una cruzada (21 %) | 25 % (25) | 27 % (27) | 24 % (24) | 26 % (27) |

- Sacar workers de Claude personal casi no ayuda a Fable: 100 despachos menos mejoran 3 puntos la última fila.
- Lo que la deja sin lugar cerca de un cuarto del tiempo son los orquestadores, y `repartir` no los controla.
- La reserva de 22 % alcanza para las dos revisiones cruzadas medidas. Con dos casos, es provisoria.

## Mínimos del spec: solo costos medidos
**Vigente.** La simulación anterior usaba 64 % de 5 horas para cualquier nivel y 40 % de la semana, que no salía de una
medición. El spec suma los costos de cada cuenta: cruzada, integridad y worker de ese nivel (70, 76 y 87 % de 5 horas; 11, 12
y 14 % de semana). En Claude personal, 21 de la cruzada con el peso propio de Fable y 3 del worker más caro. Entre
paréntesis, sin las renovaciones adelantadas.

| | Hoy | Claude deja 24 % | Claude deja 35 %, como hoy |
| --- | --- | --- | --- |
| Codex | 90 (88) | 45 (48) | 46 (51) |
| Claude personal | 271 (225) | 317 (264) | 273 (227) |
| Gemini | 161 (129) | 157 (126) | 194 (137) |
| Esperan | 2 (3) | 4 (6) | 9 (28) |
| Codex bajo 35 % de 5 horas | 41 % (45) | 2 % (8) | 2 % (8) |
| Claude sin lugar para una cruzada (21 %) | 25 % (25) | 26 % (26) | 25 % (25) |
| Gemini, semana: mínimo | 52 % (2) | 49 % (7) | 43 % (0) |

- **Cruzada en Codex: 45 / 7, no 38 / 6.** Faltaba contar la de `canales`, que quedó sin segunda parte: su primera parte gastó
  34 / 6 casi sola en la cuenta. Las otras dos gastaron 15 / 3 y hasta 27 / 5. La segunda parte, 7 / 1 y hasta 11 / 1.
- **Integridad: 14 / 2.** De las tres sesiones, dos terminaron con el medidor en 100 %. La del 29 de diciembre llegó ahí en sus
  dos últimas lecturas, así que gastó 14 o 15 puntos. La del 24 pudo gastar más de 2 de semana. Falta medir cambios grandes: se
  corrige con el ensayo de la revisión de integridad.
- **Fijados.** La simulación no los mueve. De los 12 que salieron por Codex sin ser de arquitectura, 4 estaban bajo el mínimo
  nuevo.
- **Segundo plano.** Los 527 despachos son de foco; sin Gemini, las esperas no están medidas.

## Base para comparar
Comando corrido el 2026-12-30 desde la raíz del repo:

```sh
python3 intent/reparto-por-margen/medir_resultado.py --desde 2026-12-24T21:31:00Z --hasta 2026-12-30T16:43:53Z
```

```text
Período (UTC): 2026-12-24T21:31:00Z a 2026-12-30T16:43:53Z

| Medida | Valor | Umbral | Cumple |
| --- | --- | --- | --- |
| Despachos a Codex / todos | 91 de 527 (17,3 %) | <= 14,0 % | no |
| Tiempo con 5 h de Codex bajo 35 % | 29,5 h de 71,8 h (41,0 %) | <= 32,0 % | no |
| Esperas sin arquitectura / despachos | 6 de 527 (1,1 %) | <= 3,0 % | sí |
| Entregas de implementar y arreglo con arreglo | 79 de 237 (33,3 %) | <= 43,0 % | sí |
| Commits con Fixes: en main | 45 (de 866 sin merge) | sin umbral | - |

Primeros 100 despachos (hasta 2026-12-26T01:37:22Z): 2 esperas sin arquitectura (señal de vuelta atrás: > 3; cumple: sí)
- Esperas agrupadas con despachos._esperas; eventos crudos sin arquitectura: 8 (arquitectura excluidas: 6).
- Codex 5 h: 861 lecturas, 8 huecos (> 15 min) descontados.
- Runs no legibles en Orca: 4 de 40.
```

Diferencias con los números citados arriba (no se ajustó la definición para forzar coincidencia):
- **Codex 5 h bajo 35 % (41,0 % vs 46 %):** entre el 24/12 a las 21:31 y el 25/12 a las 22:52 hubo 88 lecturas con 5 h en 100 % y semana en 0 %. El 46 % de arriba parte del 25/12 a las 22:52 (45,6 % con el mismo cálculo); sobre todo el período coincide con `simular.py` (41 %).
- **Esperas sin arquitectura (6 vs 8):** `despachos._esperas` agrupa las esperas consecutivas de un mismo run hasta su próximo despacho (dos pares: dos `implementar` en `claude-personal` el 26/12 y `arreglo` + `prueba-final` en `gemini` el 29/12). Crudos siguen siendo 8 eventos.
- **Entregas con arreglo (79 de 237 vs 79 de 236):** una entrega más de `implementar` en `claude-personal` (22 de 57 en vez de 22 de 56; las otras cinco celdas coinciden). Cuatro de los 40 runs del período ya no los devuelve Orca.
