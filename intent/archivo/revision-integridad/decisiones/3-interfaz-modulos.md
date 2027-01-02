# 3. Interfaz entre `integridad.py` e `integridad_correr.py`
Estado: aceptada · Fecha: 2026-12-30 · Firmó: orquestador

## Contexto
Las tareas 1 y 2 se escriben a la vez. El registro (decisión 2) no dice quién expone cada función, cómo se cruza un aplazo con un
recibo ni cuándo una corrida es la segunda pasada de otra.

## Elegida
`integridad.py` es dueño del registro y del alcance. `integridad_correr.py` lo importa y nunca lee ni escribe `integridad.jsonl` por
su cuenta. Un commit puede ser también un árbol.

| Función de `integridad.py` | Qué da |
| --- | --- |
| `leer() -> list[dict]` | los eventos, en orden; una línea inválida es `freno.Failed` |
| `anotar(evento: dict) -> None` | agrega `fecha`, valida los campos de la decisión 2 y usa `control.agregar` |
| `huella(lista) -> str` | sha256 de la lista canónica |
| `alcance(anterior, nuevo) -> dict` | `lista` `[[ruta, anterior, nuevo], …]` ordenada, `suelto` (bool), `intents` (carpetas, p. ej. `intent/x`) |
| `a_revisar(anterior, nuevo, intent=None, eventos=None) -> list` | `alcance` fusionado con lo aplazado y pendiente de ese intent |
| `requisitos(commit, intents) -> str` | huella de los blobs de `intent.md`, `spec.md`, `plan*.md` y `decisiones/**` |
| `diff(fila) -> bytes` | diff unificado entre los dos blobs, sin driver externo; es lo que se mide y lo que lee Codex |
| `repetidas(lista) -> dict` | lo que no hace falta leer y la ruta que lo cubre: el mismo par (anterior, nuevo), o un archivo nuevo cuyo contenido ya se leyó |
| `tamano(lista) -> int` | suma de `diff`, sin lo que omite `repetidas` |
| `criticos(eventos) -> dict` | el último `critico` de cada `id` |
| `TOPE_BYTES` | 240_000, por parte; la más grande que leyó Codex en el ensayo tenía 226 KB |

`integridad_correr.correr(rama, intent=None, pedido=None) -> int` da 0, 4 o 1. `integridad.py correr` la importa recién ahí y le
pasa los argumentos.

- **Intent activo:** carpeta bajo `intent/`, fuera de `archivo/` y sin contar la raíz, con `intent.md` aceptado en el árbol anterior o
  en el nuevo. Un borrador no cuenta: no hay nada aprobado contra qué comparar.
- **Varios intents tocados:** `requisitos` los cubre a todos; `correr` pide `--intent` para saber cuál se cierra.
- **Fusión:** por ruta, el `anterior` del aplazo más viejo y el `nuevo` de lo que entra (o del último aplazo). Si quedan iguales, la
  ruta sale.
- **Recibo:** una `revision` `completa` vale si su `lista` es igual a `a_revisar` calculado con los eventos anteriores a ella, y
  `requisitos` no cambió. Un aplazo deja de estar pendiente con la primera `completa` posterior de su intent que trae la ruta.
- **Rama al día:** `correr` rechaza si la principal no es ancestro de la rama. Así lo revisado, el CI y las citas son del mismo commit
  que entra.
- **Pasada:** es la siguiente de la última `completa` del mismo intent (en un suelto, de la que comparte alguna ruta y cuyo commit
  está en la historia de la rama) mientras no haya entrado en la principal, como commit o como contenido. `fallida`, `sin_cuota` e `incompleta` no suman pasada. `lista` va siempre entera, aunque
  Codex lea solo la diferencia; una ruta que salió de la lista va en la diferencia como vuelta a su contenido anterior.
- **Sin repetir:** si lo que entra ya tiene un recibo que vale y no hay críticos abiertos, `correr` lo dice y no gasta cuota.
- **Citas:** pueden ser de cualquier archivo del commit, no solo de la parte. La cita tiene que existir en el archivo; si está en otra
  línea, el programa corrige el número. Un requisito omitido se cita en el spec.
- **Respuesta:** la de Codex queda en `integridad/<id>.json` de la carpeta de control, también si la revisión es `incompleta`, y ahí
  dice qué falló. El registro solo lleva los críticos confirmados, como `critico` `abierto`, anotados antes que su `revision`: si se
  corta en el medio, no queda un recibo sin su crítico.
- **Saltear:** suple la revisión que falta y los aplazos pendientes. Un crítico abierto no: para eso está `aceptar`.
- **Crítico abierto:** frena si entra código o se archiva el intent. Un avance de solo documentos pasa.
- **Módulos:** `freno`, `_comprobando`, `_causa` y la carga de scripts se toman de `pruebas.py`, para que haya una sola clase `Denied`.

## Pasos 3 y 5, en paralelo
Cada paso tiene su módulo, para no escribir los dos en `integridad.py`. Los comandos siguen siendo de `integridad.py`, que importa el
módulo recién al usarlos, como `correr`.

| Paso | Módulo propio | También cambia |
| --- | --- | --- |
| 3 | `integridad_permisos.py`: `refutar`, `pedir`, `habilitar` | `integridad.py` |
| 5 | `integridad_medir.py`: `ensayo`, `cuenta`, `evaluar` | `integridad_correr.py`, `hallazgo`, `medidas.py`; de `integridad.py`, solo sus líneas en `main` |

El 5 expone lo que el 3 lee para armar las preguntas del modo:

| Función de `integridad_medir.py` | Qué da |
| --- | --- |
| `resumen_ensayo(eventos, desde=None) -> dict` | `corridas` (casos distintos, vale el último evento de cada uno), `sembradas`, `detectadas`, `criticos_falsos` (enteros) y `aprobado` |
| `consumo_medio(eventos) -> dict` | `corridas` con cuota medida antes y después, y puntos medios de `5h` y `semana`, o null si no hay ninguna |

- **Ensayo aprobado:** seis casos, las cuatro fallas sembradas entre lo esperado, tres o más detectadas y ningún crítico falso. Las
  fallas de los rangos viejos se informan y no cuentan para el 3 de 4.
- **Evento `ensayo`:** `esperadas`, `detectadas` y `criticos_falsos` son listas de textos. Las sembradas se llaman `funcion_quitada`,
  `requisito_omitido`, `resultado_simulado` y `error_ocultado`.
- **La salida en tres grupos** (REQ-10) la hace el 5, porque está en `integridad_correr.py`.
- **Saltear con aplazos:** `habilitar` anota un `permiso` `saltear` por la huella de lo que entra y otro por la de los aplazos
  pendientes del intent, con la misma `referencia`. Un aplazo deja de estar pendiente también con un `saltear` posterior cuya huella
  es la de todos los pendientes hasta ahí. Uno nuevo vuelve a contar. Así, archivar después del merge no le pregunta dos veces a Denis.

## Descartada
Que `correr` calcule su propio alcance: la puerta y la corrida podrían no coincidir y ningún recibo valdría.

## Cómo revertirla
Son dos archivos nuevos del mismo cambio, sin otros lectores: se edita acá y en los dos.

## Quién decidió
El orquestador, dentro de los contratos 1 y 2. No fue a Fable (8.3): cambiarla cuesta poco.
