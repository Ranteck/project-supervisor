# Medición para los umbrales

2026-12-24, desde una sesión `claude-personal` adentro de `aislado`.

## Qué cuotas se leen desde adentro

| Bolsa | Adentro | Por qué |
| --- | --- | --- |
| Codex | no | `codex app-server` sale con «unable to open database file», y `auth.json` está tapado |
| Gemini y Claude/GPT de Antigravity | no | `agy usage` responde «Please sign in» |
| Claude personal y principal | no se probó | el único lector (`uso-claude.sh`) abre el archivo de credenciales, y a un agente no se le pasan |

Afuera las cinco se leían el 2026-12-22 (`intent/revision-por-riesgo/reparto-workers.md`). Afuera ya corre la
guardia, cada 3 minutos.

Los registros de sesión de Codex sí se leen adentro, pero solo cambian cuando alguien usa Codex.

## Cuánta cuota consume una sesión de Codex

Cada sesión registra el porcentaje usado. `medir_codex.py` suma lo que subió entre la primera y la última lectura.
Son 236 sesiones del 17 al 24 de diciembre. La tabla cuenta las de 2 minutos o más que no se superponen con otra
(30 descartadas).

| Modelo y esfuerzo | n | 5 h: mediana / p90 / máx. | Semana: mediana / p90 / máx. |
| --- | --- | --- | --- |
| `gpt-6.2-sol` medium | 41 | 9 / 17 / 28 | 2 / 3 / 4 |
| `gpt-6.2-sol` low | 8 | 8,5 / 11 / 11 | 1 / 2 / 2 |
| `gpt-6.3-astra` max | 2 | 24 / 28 / 28 | 4 / 5 / 5 |

Límites (revisión del spec, 2026-12-24): sirve como orden de magnitud.
- El porcentaje es entero; lo gastado antes de la primera lectura no se ve; no separa tipos de tarea.
- Con 8 sesiones o menos, el p90 es el máximo.
- Dos sesiones a la vez gastan de la misma bolsa. Contando todas las de medium (80), el p90 de 5 h es 22, pero incluye
  gasto ajeno.
- Una sesión no es un despacho: 44 de las 236 tienen más de una tarea o turno. Dos de las 41 terminan con una
  ventana en 99 % o más, así que su gasto puede estar cortado.

## Cuánto tarda un despacho

Minutos entre crear la tarea y su `worker_done`, desde el 2026-12-10, solo tareas con un despacho y modelo
conocido. El tipo sale de palabras del título. Los modelos no recibieron las mismas tareas.

| Tipo | `gpt-6.2-sol` medium | Gemini (hydrogen o helium, high) |
| --- | --- | --- |
| implementar | 5,5 (n 30) | 9,9 (n 30) / 10,9 (n 4) |
| arreglar | 7,3 (n 14) | 8,1 (n 28) / 22 (n 4) |
| revisión | 2,1 (n 33) | 6,5 (n 18) / 4,1 (n 4) |
| prueba final | 11,1 (n 17) | 4,5 (n 6) / 8,3 (n 6) |

## Cuántos despachos tienen modelo

Desde el 2026-12-10: 310 de 623. El 2026-12-24: 0 de 42. En segundo plano el worker se lanza con `--terminal`, que
no admite `--model`, y Orca no se entera de qué modelo corre.

## Sin medir

- Cuánta cuota de Claude o de Antigravity consume una tarea: no encontré un historial de porcentajes.
- Cuánto tarda un worker de Claude: ninguna combinación con modelo registrado llegó a 4 despachos.
- `gpt-6.2-sol` high y xhigh: sin sesiones en el período.
- Horas perdidas esperando cuota.
