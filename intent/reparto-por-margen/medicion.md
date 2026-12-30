# Medición para reparto-por-margen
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
