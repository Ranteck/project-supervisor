# Plan: que las pruebas no fallen al cruzar la medianoche UTC
Estado: aceptado · 2027-01-01 (Denis, `msg_00fca25d93e7`, a, a `msg_218117950d5f`)

Pedido: el supervisor, por su regla de `chequeos en rojo:` (`supervisor.md`, paso 8). Arreglo suelto, sin intent propio:
no cambia el producto. Falló en https://github.com/Ranteck/project-supervisor/actions/runs/53218300559.

## Causa
El `orca` falso de las pruebas (`supervisar/tests/orca/orca`) fecha los mensajes en «ayer» y lee el reloj cada vez que lo
llaman. `fixture_stamp` y `DAY`, en `test_estado.py`, lo leen por su cuenta. Si la medianoche UTC cae entre dos de esas
lecturas, las fechas comparadas difieren en un día.

Reproducido en 11c52725 con un reloj simulado (libfaketime, en `/tmp`, sin instalar) que pone la medianoche al 30 % o al
70 % de la duración de cada prueba. De 2.564 pruebas de Python, en 81 archivos, 25 fallan por esto:

| Archivo | Por qué |
| --- | --- |
| `test_estado.py`, `test_adversario_ya_respondida.py`, `test_adversario_reabrir.py` | El `orca` falso y `fixture_stamp` |
| `test_colector.py` (2 pruebas) | Calculan el día después de que el colector ya escribió su archivo |

## Qué cambia
1. `test_estado.py` fija la fecha una vez por corrida (`TODAY`) y la pasa en `FIXTURE_TODAY`. De ahí la toman `fixture_stamp`,
   `DAY` y el `orca` falso; sin esa variable, el `orca` falso sigue leyendo el reloj.
2. `test_colector.py` acepta como nombre de archivo el día en que arrancó la prueba o el día en que lee, y junta los dos si
   hay dos. Fuera de la medianoche son el mismo día y exige lo mismo que hoy, más que no haya otros archivos.

Ninguna comparación de fechas de `test_estado.py` cambia. No se toca código fuera de `supervisar/tests/`.

## Prueba nueva
En `test_estado.py`: el `orca` falso, corrido con el reloj un día adelante, devuelve la misma fecha que `fixture_stamp`.

Las dos de `test_colector.py` no llevan prueba propia: el caso se comprueba con el reloj simulado.

Ya probado en una copia descartable: la prueba nueva falla sin el arreglo y pasa con él, y los cuatro archivos pasan con la
medianoche al 30, 50 y 70 %.

## Orden de trabajo
1. Lo aplico yo, que ya lo tengo escrito, en un commit con su prueba.
2. Un `verificador` corre `python3 tests/ci.py supervisar/tests` y los cuatro archivos con la medianoche simulada.
3. `/code-review medium`, `pruebas.py mirar` (cambian asserts de `test_colector.py`), y `freno` e `integridad.py` si las rutas
   son protegidas.
4. Con el turno de `main` que dé el supervisor: merge, push y esperar los chequeos de GitHub en verde.

Para deshacer, se revierte el merge: no hay nada instalado.

## No cubierto
- 28 pruebas de `test_aislado.py` no corren con el reloj simulado, porque su sandbox no lo ve: fallan igual sin cruzar la
  medianoche. Leído el archivo, no compara fechas del día.
- Las pruebas de TypeScript y de shell se revisaron leyendo: no comparan el día actual.

## Aparte, sin tocar
`test_sin_eco.py` falla a veces sin relación con la hora: una de sus pruebas falló también sin el reloj simulado, con otras
corridas en paralelo. Queda para otro arreglo.
