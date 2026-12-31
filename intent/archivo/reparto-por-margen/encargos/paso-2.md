# Paso 2: reserva de integridad (REQ-8)

Leé antes `intent/reparto-por-margen/encargos/comun.md` y `decisiones/1-interfaz-integridad.md`, y cumplilos. La interfaz de esa
decisión es un contrato con otro componente: nombres, campos y salidas van exactos, sin campos de más en el JSON.

Cambiá `supervisar/skills/repartir/scripts/repartir`, `assets/reparto.json`, `SKILL.md` (sin tocar «Sin cuota») y
`supervisar/tests/test_repartir.py`. Los tests van primero: escribilos y miralos fallar por el motivo esperado. En un commit
aparte, antes, van los tres arreglos de «De paso».

## `reservar --para integridad --proyecto <carpeta> [--json]`
- Clase nueva `integridad` en `gasto_de` (14 / 2) y `minimo_de` (cruzada + integridad = 59 / 9, sumado por el código, sin mínimo
  propio). `tabla` hoy hace esa suma aparte: que use `minimo_de`.
- El modelo y el esfuerzo de la salida (`gpt-6.3-astra`, `high`) y la bolsa van en `reparto.json`, no en el código.
- Comprobar y anotar van dentro de `candado()`, como en `despachar`: `Cuotas` se lee adentro. El id se imprime solo después de
  anotar; si no se pudo anotar, sale 1.
- Sale 3 con `cuota_desconocida` y `renueva: null` si la lectura falta, es vieja, le falta una de las dos ventanas o alguna ya
  pasó su hora de renovación. Eso se mira **antes** que el mínimo: hoy `Cuotas.estado` da `no_alcanza` con una lectura vieja y
  baja. No cambies `estado` para los workers.
- `sin_cuota()` agrega `nivel` a la salida, y el contrato no lo tiene: que no aparezca en la de `reservar`.
- `libre` en la salida 0 lleva las reservas ya descontadas, sin la nueva.
- Un rechazo no anota una línea `espera`: `metricas` cuenta esas esperas como de workers y es la medida del intent. Quien llama
  registra las suyas.

## `cerrar --id <id> --resultado terminada|anulada [--json]`
- También con candado. `anulada` escribe el evento que ya existe; `terminada`, uno nuevo con el id.
- Repetirlo con el mismo resultado sale 0 y no agrega otra línea. Sale 1 con un id que no existe, uno cerrado con otro resultado
  o uno que no es de integridad (la reserva de un worker no se cierra por acá).
- Cerrar una reserva ya vencida es válido.

## Cuánto descuenta (en `Cuotas`, para todos los que miran Codex)
| Estado | Descuenta 14 / 2 |
| --- | --- |
| Abierta | siempre, aunque haya lecturas posteriores, hasta que vence |
| Abierta y vencida | nada |
| `terminada` | hasta la primera lectura posterior al **cierre** |
| `anulada` | nada |

- Vence a la hora en que se renovaba la ventana de 5 horas al reservar: guardala en la línea. Sin esa hora, a las 5 horas.
- `Cuotas.libre` hoy solo cuenta las reservas posteriores a la lectura y lee `reserva["nivel"]`: una línea sin ese campo se
  saltea en silencio y no descontaría. Con lectura vieja sigue sin descontar, como hoy.
- Las clases del paso 1 no cambian de comportamiento.

## De paso, sin cambiar comportamiento
- `max(mínimo, propio)` está repetido en `Cuotas.estado`, `comprobar_cuota` y `tabla` (dos veces): un solo helper.
- El aviso y la nota de adversario con modelo fijado están repetidos en `elegir_fijado` y `plan_de_terminal`: un solo helper.
- La introducción de `SKILL.md` repite lo que ya dice `tabla`: dejá lo que `tabla` no muestra (cómo se elige y cuándo avisa).

En `SKILL.md`, los dos comandos van en pocas líneas: quién los usa, que las salidas 1 y 3 son no arrancar, y que quien reserva
cierra.

## Casos reales que caen con esto (simulados)
7 de 18 corridas de integridad no arrancan al primer intento, porque Codex está bajo 59 / 9. Denis aceptó que esperen. Si tu
implementación rechaza algún otro caso, contalo y avisame antes de seguir.

## Terminado cuando
- Pasan los tests del plan para REQ-8: dos `reservar` simultáneos **en procesos distintos** con lugar para uno (sale uno, y al
  anularlo entra otro); cada fila de la tabla de arriba; bordes 59 y 58 de 5 horas, 9 y 8 de semana; cada causa de
  `cuota_desconocida`; las salidas de `cerrar`; las claves exactas de cada JSON; y que un worker vea la reserva abierta en `elegir`.
- `scripts/despachos.py` y `skills/supervisar/scripts/metricas` leen un registro con reservas, cierres y anulaciones de
  integridad sin contarlos como despachos ni fallar, con un test.
- `bash intent/reparto-por-margen/correr_suite.sh <tu carpeta>` y `bash tests/readme.sh` en verde (en el primero, «NO TESTS RAN» de una clase base
  no es una falla). `repartir tabla` da lo mismo que antes de tu cambio.
