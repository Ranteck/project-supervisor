# 1. Formatos compartidos: cuotas y despachos
Estado: aceptada · 2026-12-24 · msg_56069272deb9 · Fecha: 2026-12-24 · Firmó: orquestador

## Contexto
El lector corre afuera de `aislado` y los demás scripts adentro; tres workers los escriben en paralelo. Lo que no se
guarde desde el primer día no se recupera. La respuesta de arquitectura (`../consultas/1-plan-respuesta.md`, 1, 3 y
5) fija dónde vive cada archivo y qué lleva; acá quedan los nombres.

## Opciones
- **Última lectura buena y último intento por separado.** Pros: una bolsa agotada sigue agotada aunque después no se
  pueda leer (REQ-4). Contras: dos horas por bolsa.
- **Solo la última lectura.** Pros: más simple. Contras: un fallo borra lo que se sabía.

## Elegida y por qué
La primera, porque la pide REQ-4.

**Bolsas:** `codex`, `gemini`, `agy-claude-gpt`, `claude-personal`, `claude-principal`.
**Niveles:** `bajo`, `medio`, `alto` y `tope`.
**Tipos** (los del spec):

| Nivel | Implementan | Verifican o consultan |
| --- | --- | --- |
| bajo | `arreglo`, `mecanico`, `docs` | `concilio-chico` |
| medio, baja | `implementar` | `analisis`, `concilio`, `revision` |
| medio, no baja | `arreglo-sin-causa`, `seguridad` | `adversario`, `prueba-final` |
| alto | `corto` (medio que quedó corto) | - |
| tope, modelo fijado | - | `arquitectura` |

Cuentan como arreglo `arreglo` y `arreglo-sin-causa`. Un modelo tope pedido con otro tipo usa el nivel `tope`.

**Ventanas:** `5h` y `semana`; la que el proveedor no informa se omite. `libre` es el porcentaje **restante**, de 0 a 100.
**Horas:** ISO 8601 en UTC.

`~/.local/state/supervisar-control/cuotas.json` (solo lo escribe `leer-cuotas`, atómico):

    {"version": 1, "bolsas": {"codex": {
      "buena": {"hora": "…", "ventanas": {"5h": {"libre": 60, "renueva": "…"}}},
      "intento": {"hora": "…", "codigo": "ok"}}}}

`buena` es `null` hasta la primera lectura buena; `renueva` puede ser `null`. `codigo`: `ok`, `sin_comando`,
`sin_sesion`, `tiempo_agotado`, `formato` o `fallo`. Ningún otro campo sale del proveedor.

`~/.local/state/supervisar-control/cuotas/<AAAA-MM-DD>.jsonl`: una línea por bolsa y lectura,
`{"hora", "bolsa", "codigo", "ventanas"}`, con `ventanas` en `null` si falló.

**Estado de una bolsa:** `alcanza`, `no_alcanza` o `desconocida`. Una ventana de la lectura buena bajo el umbral y sin
renovar da `no_alcanza`, por vieja que sea. Si no, una lectura de más de 15 minutos, o con una ventana ya renovada
desde que se leyó, da `desconocida`.

`~/.local/state/supervisar/despachos.jsonl`, con `control.agregar`; una línea por evento:
- `{"evento": "reserva", "hora", "id", "bolsa", "nivel"}`: se escribe al elegir, antes de abrir la terminal, con la
  lectura, la elección y la escritura bajo un mismo `flock` (`despachos.lock`). Así dos `despachar` a la vez no cuentan
  la misma cuota.
- `{"evento": "anulada", "hora", "id"}`: el lanzamiento falló y Orca no creó ningún despacho. Si `worker-start` falla pero
  devuelve un despacho, va su línea `despacho` y la reserva queda; si no se sabe (`outcome_unknown`), también queda.
- `{"evento": "despacho", "hora", "reserva", "proyecto", "run", "despacho", "tarea", "terminal", "tipo", "nivel",
  "sonnet_alcanza", "aislado", "bolsa", "ejecutor", "modelo", "esfuerzo", "motivo", "fijado_por", "libre", "leida"}`.
  `aislado` dice si la terminal se abrió con `aislado` (sin el campo, `false`); `fijado_por` es `null` si eligió la
  tabla; `libre` son las ventanas de esa bolsa y `leida`, la hora de esa lectura.
- `{"evento": "espera", "hora", "proyecto", "run", "tipo", "nivel", "bolsa", "renueva"}`: la que se renueva primero.

**Descuento:** a lo libre de la última lectura buena se le resta el gasto medido del nivel por cada reserva de esa bolsa
posterior a esa lectura y no anulada. Solo con una lectura fresca: sobre una vieja, una estimación no puede
bloquear la bolsa (REQ-4). `elegir` no reserva: solo muestra.

Quien lee ignora líneas y campos que no conoce, y cuenta las líneas inválidas.
El protocolo de Codex sale de `codex app-server generate-json-schema`, que anda adentro y sin credenciales
(`usedPercent`, `windowDurationMins`, `resetsAt`).

`leer-cuotas --muestra` imprime la respuesta de cada proveedor con su estructura, sus números y sus fechas, y tacha todo
texto que no sea un nombre de ventana o de modelo esperado. Con eso se corrige un formato mal supuesto; no se commitea.
El formato de `agy usage` salió de la muestra que corrió Denis (`msg_7ff2b0886257`).

## Consecuencias
Una lectura tomada con workers en marcha todavía no ve lo que van a gastar: el descuento baja los cortes, no los
elimina. Orca sigue siendo la fuente de que un despacho existió, cuánto duró y cómo terminó: una línea sin su despacho en Orca se
ignora. Si algún freno o firma pasa a leer `despachos.jsonl`, hay que mudarlo a `supervisar-control`.

## Cómo revertirla
Subir `version` y que el lector escriba el formato nuevo. El historial viejo queda, con su formato, en sus archivos.

## Quién decidió
Fable 5.2 propuso lugares y contenido; el orquestador, los nombres.
