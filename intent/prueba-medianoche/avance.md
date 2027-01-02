# Avance: pruebas que fallaban al cruzar la medianoche UTC

## 2027-01-01 · traspaso · sesión 02dbb6e4-1c86-461f-b8ec-1d85effa74d7
Plan aceptado por Denis (`msg_00fca25d93e7`, a, a `msg_218117950d5f`). Run `run_ca48ae0419bd`, con los cuatro pasos creados. El alta va
con `intent/intent.md`, por indicación del supervisor (`msg_10c79801349b`).

**Hecho:** el arreglo y su prueba, en `e4973164`. Lo escribió el orquestador, así que los checks los corre otro. De este
commit solo se corrieron la prueba nueva, `test_colector`, `test_adversario_reabrir` y `test_adversario_ya_respondida`: pasan.
Falta todo lo de los pasos 2 a 4.

**Reloj simulado:** `/tmp/medianoche.5eNE/h/cruce.sh <archivo> <k>`, desde la raíz del worktree. `base` mide cuánto tarda cada
prueba y va primero (ya está para este worktree, salvo la prueba nueva, que usa 1 s); `0.3`, `0.5` o `0.7` ponen la
medianoche en ese punto de cada prueba; `control` corre el reloj sin cruzarla. Se puede correr en paralelo. `test_estado.py`
tarda unos 3 minutos. Si se borró con un reinicio, hay que rehacerlo con libfaketime.

**Descartes**
- El primer barrido: las corridas en paralelo compartían un archivo del simulador. Los números del plan salen del segundo.
- Fallas de `test_canal.py` (2) y `test_aislado.py` (28) con el simulador: también fallan en `control`, y pasan sin él.
- Fijar la fecha en cada `setUp`: `DAY` es de la clase y quedaría con otra fecha.

**Hallazgo abierto, fuera de este arreglo:** `test_sin_eco.py` falla a veces sin relación con la hora. Sin el simulador y con
otras corridas en paralelo falló `test_propios_repartidos_entre_receptores_sin_segunda_lectura`; con él, también
`test_receptor_reabierto_falla` y `test_reabre_tras_cada_ajeno`. Hay que avisarle al supervisor en el cierre.

**Lo próximo:** paso 2. El turno de `main` lo tenía orq-preguntas-al-panel: pedírselo al supervisor recién en el paso 4.
