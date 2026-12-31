# 2. Formato de `integridad.jsonl`
Estado: aceptado con el plan (Denis, `msg_a0ca65af8b48`, a) · Fecha: 2026-12-30 · Firmó: orquestador

## Contexto
La puerta, la corrida, los permisos y la cuenta comparten este registro. Vive en la carpeta de control del repo, que `aislado`
monta de solo lectura (`aislado:723` solo abre `hallazgos.jsonl` y `producto.jsonl`).

## Elegida
Una línea JSON por evento, escrita con `control.agregar`. `lista` es `[[ruta, anterior, nuevo], …]` ordenada, con blobs o null.
`huella` es el sha256 de la lista canónica.

| `evento` | Campos, además de `evento` y `fecha` |
| --- | --- |
| `modo` | `modo` (`apagado`, `ensayo`, `freno`), `sueltos` (bool), `referencia` (`msg_…`) |
| `aplazo` | `intent`, `lista`, `bytes`, `por` |
| `revision` | `id` (`i_…`), `intent` o null, `base`, `commit`, `lista`, `requisitos` (huella de intent, spec, planes y decisiones), `pasada`, `partes`, `resultado` (`completa`, `incompleta`, `fallida`, `sin_cuota`), `motivo`, `consumo` |
| `critico` | `id` (`k_…`), `revision`, `intent`, `ruta`, `linea`, `titulo`, `estado` (`abierto`, `arreglado`, `aceptado`, `refutado`), `referencia` |
| `replica` | `critico`, `worker` (`ctx_…`), `evidencia` |
| `permiso` | `que` (`aceptar`, `saltear`), `huella`, `critico` o null, `referencia` |
| `sin_revision` | `lista`, `motivo`: lo que entró en ensayo y con freno habría frenado |
| `ensayo` | `caso`, `esperadas`, `detectadas`, `criticos_falsos`, `consumo` |
| `evaluacion` | `desde`, `cierres`, `detectadas`, `unicos`, `falsos`, `preguntas`, `consumo` |

`consumo`: `entrada`, `cache`, `salida`, `antes` y `despues` (`{"5h", "semana"}`), `cortada`, `otra_sesion`.

Vale el último `modo` y el último `critico` de cada `id`; para saber si un suelto `arreglado` sigue abierto en una rama cuentan todos sus
cierres (`abierto_en`). Una línea inválida frena en `freno`, como en `pruebas-tocadas.jsonl`; con
el modo en apagado o ensayo, avisa y deja pasar, salvo que no haya un `modo` legible y la línea pueda ser uno. Sin archivo, el modo es apagado.

## Descartada
Sumar eventos a `pruebas-tocadas.jsonl`: las versiones instaladas de `pruebas.py` rechazan una línea que no conocen y frenarían
todo.

## Cómo revertirla
Nadie más lo lee: borrar el archivo deja el modo en apagado.

## Quién decidió
El orquestador, dentro del contrato 1 (archivo propio y lista entera, consulta a Fable `ctx_1c2635c7dfea`).
