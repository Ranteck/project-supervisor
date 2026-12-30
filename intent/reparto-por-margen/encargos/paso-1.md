# Paso 1: mínimos y elección (REQ-1 a REQ-7, 9, 10 y 12)

Leé antes `intent/reparto-por-margen/encargos/comun.md` y cumplilo.

Cambiá `supervisar/skills/repartir/assets/reparto.json`, `scripts/repartir` y `SKILL.md` (sin tocar su sección «Sin cuota»: es del
paso 3), y `supervisar/tests/test_repartir.py`. No agregues `reservar` ni `cerrar`: son el paso 2, que va después sobre tu código;
dejá la clase de gasto de cada reserva como un dato, para que sumar `integridad` no obligue a rehacerlo. Los tests van primero:
escribilos, miralos fallar por el motivo esperado y recién ahí implementá.

## Datos
- Los costos por cuenta de la tabla del spec van en `reparto.json`; el código **suma** los mínimos, no los guarda sumados.
  Claude personal rutina = cruzada entera + worker; Codex rutina = cruzada entera + integridad + worker del nivel.
- `minimo_propio` de Claude personal queda solo con `semana: 10` y rige siempre para la rutina, corra quien corra: hoy depende de
  `CLAUDE_CONFIG_DIR`, y REQ-2 lo quiere desde cualquier perfil. El mínimo de la semana es el mayor entre ese 10 y la suma.
- `gemini` y `agy-claude-gpt` siguen con los mínimos y gastos de hoy, para todos los niveles, tope incluido.
- Casos que la tabla no nombra. Codex nivel `tope` en rutina: como `alto`. Claude personal con un modelo tope en rutina (Fable
  fijado fuera de `arquitectura`): gasta como una consulta (6 / 0,5). `arquitectura` en Codex con esfuerzo distinto de `max`: gasta
  28 / 5 y pide solo eso; marcalo provisorio.

## Clases de gasto
- **Cruzada:** `arquitectura` con esfuerzo `max`. **Consulta:** `arquitectura` con otro. **Rutina:** lo demás.
- La primera parte de una cruzada pide libre el costo entero (21 / 1,4 o 45 / 7) y descuenta el entero menos la segunda parte
  (15 / 0,9 o 34 / 6). La segunda pide y descuenta el suyo (6 / 0,5 u 11 / 1). Ninguna suma el 10 % de la semana ni otra reserva.
- Es segunda parte si el mismo run tiene, en esa cuenta, una primera sin pareja. Las anuladas no cuentan. Relanzar una primera que
  falló (`--retry-of`) vuelve a ser primera y la reemplaza; relanzar una segunda vuelve a ser segunda. Sin run conocido, es
  primera. La reserva anota el run, y `run_actual()` se llama antes de tomar el candado, para no retenerlo mientras corre Orca.
- Las líneas viejas del registro, sin clase ni paso, descuentan como rutina de su nivel con el costo nuevo de su cuenta; una
  línea ajena o incompleta no descuenta, como hoy.

## Elección (rutina sin modelo fijado)
- Si Sonnet alcanza y Claude personal llega a su mínimo, va primero. Si no, entre las que alcanzan gana la de mayor
  `semana libre (ya descontada) − % de la semana que falta hasta renovarse`; es la fórmula que se midió (`margen` en
  `intent/reparto-por-margen/simular.py`). Sin fecha de renovación, falta el 100 %. Empate: el orden de `reparto.json`. Las
  desconocidas, después de todas las que alcanzan, en ese mismo orden.
- Sigue igual que hoy: primero se agota el nivel del tipo y después se baja a `bajo` si el tipo lo admite; segundo plano solo con
  certificado; `claude-principal` nunca; una lectura vieja o ausente es «desconocida». El orden de los concilios no cambia, y la
  reserva vale para ellos: si Codex no llega, entra Claude personal con el reemplazo que ya existe.
- Un modelo fijado o una terminal reusada no se sustituyen: si la cuenta no llega, no sale y dice cuándo se renueva. Para un modelo
  tope sigue la `pregunta` de hoy, con lo que queda y el gasto de su clase y cuenta (REQ-7). No registra despacho ni reserva.
- **Motivo (REQ-9):** además de la elegida, nombra cada cuenta descartada, la ventana y su mínimo: `claude-personal 5h 20 % < 24 %`.
  El mensaje de `sin_cuota` también. El motivo no lleva « · », que separa campos de otro protocolo.
- **Aviso (REQ-10):** `concilio` y `revision` que salen en `bajo` agregan un aviso.

## Adversario (REQ-12)
- Familias: Claude (`claude-personal` y `agy-claude-gpt`), GPT (`codex`), Gemini (`gemini`). Van en `reparto.json`.
- El **paso** es el `--parent`. Anotalo en la reserva y en el despacho. Relanzar con `--task` no trae `--parent`: sale de la
  última línea de esa tarea. Autores del paso: los despachos registrados con ese paso cuyo tipo `implementa`. Sale del registro,
  sin preguntarle a Orca.
- Se excluyen las familias de **todos** los autores. Si una cuenta de otra familia llega a su mínimo (no alcanza con
  «desconocida»), se elige entre esas con la regla de arriba. Si ninguna llega, sale con la elección normal y lo avisa. Sin autor
  registrado se supone Claude, y el motivo lo dice. Con modelo fijado no se sustituye: si es de la familia del autor, avisa.
- `elegir` acepta `--parent`, opcional, para que muestre lo mismo que haría `despachar`.
- `SKILL.md` tiene que decir que el adversario va con el `--parent` del paso que ataca.

## Casos reales que caen con esto (medidos sobre 527 despachos)
4 de los 12 modelos fijados en Codex estaban bajo el mínimo nuevo, y las esperas pasan de 2 a 5 o 6. Está aceptado. 36 de 65
adversarios no tienen autor conocido: ahí se supone Claude. Si tu implementación rechaza algún otro caso, contalo y avisame
antes de seguir.

## Salida
`tabla` muestra los mínimos sumados por cuenta y nivel, y los de cruzada, segunda parte y consulta. `cuotas` conserva su
formato JSON. Revisá que `scripts/despachos.py` y `skills/supervisar/scripts/metricas` sigan leyendo el registro con los campos
nuevos, y que `SKILL.md` no describa la regla vieja.

## Terminado cuando
- Pasan los tests del plan para REQ-1 a 7, 9, 10 y 12, incluidos los bordes (en el mínimo sale y un punto abajo no, en cada nivel
  de las dos cuentas y desde los dos perfiles) y los escenarios del spec Reserva, Semana, Concilio común, Fijado, Cruzada, Bajar y
  Otra familia.
- `python3 -m unittest discover -s supervisar/tests` y `bash tests/readme.sh` en verde; si algo ya fallaba en la base, demostralo.
- `repartir tabla` da la tabla del spec: 24 / 10; 70 / 11, 76 / 12 y 87 / 14.
