# Arreglo del paso 4: hallazgos de las revisiones de código (`r_aca8a3dc3379`)

Leé primero `encargos/comun.md` (misma carpeta) y cumplilo. Después, `decisiones/1-interfaz-integridad.md` y, de `avance.md`, desde «concilio sobre el
código». Código: `supervisar/skills/repartir/scripts/repartir`. No toques `reglas.md`, los escenarios ni la sección «Sin cuota» de
`SKILL.md`: su texto está aprobado palabra por palabra.

## 1. El adversario tiene que reconocer a quien implementó con `--task` (REQ-12, `h_a18a5adc8615`)
Hoy un despacho con `--task` y sin despacho previo queda con `paso` nulo: `adversario --parent <paso>` no ve a su autor y puede salir por la
misma familia. Test primero, y miralo fallar por eso.

- `despachar --task <id>`, si el registro no tiene un despacho previo de esa tarea, toma el paso del padre de la tarea en Orca
  (`orca orchestration task-list --run <run> --full --json`, campo `parent_id`). La consulta va fuera del candado, como `run_actual`.
  Si la tarea ya tiene un despacho, sigue valiendo su `paso`, sin consultar; si ese `paso` es nulo, consultá igual.
- Sin padre, sin run o si la consulta falla, el despacho sale igual, con `paso` nulo, como hoy. Si falló, dejalo en el log como aviso
  (`WARNING`, con su código), sin cambiar la salida.
- `familias_de_autores` cuenta también la línea cuya `tarea` es el paso pedido: cubre a quien implementó una tarea sin padre.
- Tests: autor con `--task` y padre en Orca; autor de una tarea sin padre atacada por su id; dos autores del mismo paso, uno con `--parent` y otro con
  `--task`; Orca que falla.
- En `SKILL.md`, «Adversario» y «Sin padre» tienen que decir lo que haga el código, sin sumar líneas si alcanza con cambiar palabras.

## 2. Tests que faltan (el código está bien: tienen que pasar sin tocarlo y fallar con el mutante)
- `despachar` guarda `retry_of` en la reserva: falla la primera parte de una cruzada, se relanza con `--retry-of`, sale la segunda y la
  siguiente vuelve a pedir 45. Mutante: no guardarlo.
- Con las dos ventanas cortas, `reservar` y `elegir` informan la renovación más tardía. Mutante: `min` en lugar de `max`.
- `--tipo adversario --terminal <la del autor>` avisa que es la misma familia. Mutante: no devolver los avisos.

## 3. Textos
- `SKILL.md`, «Salida de emergencia», paso 1: `elegir` lleva también el mismo `--parent`, si lo tenía.
- `SKILL.md`, «Reserva de integridad»: `sin_cuota` y `cuota_desconocida` salen con 3; 1 es un error propio. Hoy se lee cruzado.
- `SKILL.md`, «Modelo fijado»: el 10 % semanal de Claude personal es un piso que en cruzada y consulta no rige; no «se suma».
- Docstrings de `Cuotas` (una reserva de integridad abierta descuenta aunque sea anterior a la lectura) y de `candidatas` (ese orden vale
  solo con `por_margen=True`).
- `tabla`: una línea que explique `(p)`: umbral provisorio.
- `intent/reparto-por-margen/correr_suite.sh`: el comentario nombra otro archivo.
- `intent/reparto-por-margen/medir_resultado.py`: el docstring de `_contar_fixes_git` dice «trailer» y cuenta cualquier línea `Fixes:`.

## 4. `medir_resultado.py`: entregas que faltan
Un despacho de `implementar` o `arreglo` del período sin `run`, o que Orca no devolvió, sale de la tasa sin aviso. Informá cuántos quedaron
afuera de la cuenta por eso, en la salida de texto y en la de JSON. No cambies la tasa ni los umbrales. Sumalo a `--probar`.

## Ya decidido, no lo toques
La clase de una cruzada sin pareja (`clase_cruzada`) y relanzarla en otra bolsa quedan como están.

Verificación: los tests de `repartir`, `intent/reparto-por-margen/correr_suite.sh <carpeta>` (unos 3 minutos; «NO TESTS RAN» en clases base no es falla),
`medir_resultado.py --probar` y, si tocaste el README, `readme.sh`. En `worker_done` contá qué mutantes probaste.
