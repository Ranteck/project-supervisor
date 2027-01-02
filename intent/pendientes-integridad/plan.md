# Plan: seis pendientes menores de la revisión de integridad
Estado: aceptado · 2027-01-01 (Denis, `msg_a82a39af8579`, a)

Pedido: arreglar los seis en un solo trabajo, con plan antes (Denis, `msg_b7e41c1d066b`, a) y ahora, sin esperar a
la renovación de cuota (`msg_0baf61a68171`, b). Arreglo chico, sin intent propio; encaja con el intent raíz
(que las preguntas lleguen a Denis). Ninguno apareció en los datos reales.

Comprobado en `main` 7604357a: los seis siguen. Cinco se reprodujeron ahí; c6-3 se leyó en el código.

## Qué cambia
| Id | Hoy | Después | Dónde |
| --- | --- | --- | --- |
| c5-8 | En una pestaña angosta, si una palabra del cartel de auto mode queda partida entre dos filas, no sale el «?» | Sale | `estado`, `auto_mode_blocked` |
| c4-7 | Una pregunta seguida de «—», «[», «<» o «→» no se reconoce | Se reconoce; `a?b`, `x?/y`, `?q=1` y `x?&y` siguen sin contar | `reconocer.py`, `_RE_PREGUNTA` |
| c4-8 | Si el archivo `run` del supervisor existe y no se puede leer, el control se comporta como si no hubiera supervisor | Avisa que no pudo comprobar y lo registra | `traspaso`, `_info_repo` |
| c4-11 | Una hora imposible de Orca hace fallar `estado` entero y el panel se queda sin preguntas | Se ignora esa hora | `estado`, `agent_activity` |
| c5-16 | `medir.py` se cae si un mensaje final viene como texto plano | Lo lee | `intent/preguntas-al-panel/medir.py`, `leer` |
| c6-3 | Si falla la actualización del índice recién copiado, queda el de `main` como si fuera el de la rama | Se borra esa copia y la próxima corrida la rehace | `grafos`, `graphify` |

Tres arreglos difieren de la idea inicial o tienen un efecto de más:
- **c5-8:** se compara sin espacios, en vez de unir las filas que Orca marca como continuación. Son menos líneas,
  sirve aunque la marca falte y no puede dejar de detectar algo que hoy detecta. Con el cartel real cortado a cualquier
  ancho, anda desde 36 columnas (hoy falla hasta 40 y en varios anchos hasta 50); más angosto sigue sin verse, porque el título queda fuera de las 15
  filas que se miran. Ese tope evita avisos falsos y no se toca.
- **c4-8:** `_info_repo` también lo usa el aviso de traspaso. Con el archivo ilegible, ese aviso deja de ordenar el
  traspaso en ese turno y registra el error, igual que hoy si falla git.
- **c6-3:** también cubre el caso en que el sistema no puede lanzar `graphify`, no solo que termine con error.

c4-7 puede frenar más turnos. Medido con los transcripts de este repo: de 5.396 textos finales, no cambia ninguno.

## Pruebas existentes que cambian
Ninguna.

## Tests a escribir
Cada uno se corre antes del arreglo y tiene que fallar por la falla que describe.
1. `test_estado.py`: el cartel real cortado a 50 columnas en medio de una palabra da el aviso `auto_mode`.
2. `test_reconocer.py`: «¿Sigo?—», «¿Sigo?[1]», «¿Sigo?<br>» y «¿Sigo?→» cuentan; `x?/y` y `x?&y` no (estos dos ya pasan hoy).
3. `test_sin_mandar.py`: con `run` ilegible y una pregunta sin mandar, sale el aviso de «sin comprobar» y queda en el
   registro. Sin el archivo, sigue sin decir nada (existe). La falla se simula con una carpeta en lugar del archivo:
   sin permisos no falla si la prueba corre como root.
4. `test_estado.py`: con hora `1e30`, `-1e30`, `NaN` o un entero de 400 dígitos, `estado` termina bien y conserva la
   pestaña y las preguntas.
5. `test_medir.py`: un turno con `content` de texto plano se cuenta.
6. `test_grafos.py`: si `graphify` falla tras copiar, por salida con error o porque no se puede ejecutar, no queda
   `graph.json`; si el índice ya existía, se conserva.

## Orden de trabajo
### Tarea 1: tests y arreglos
Un worker, elegido por `repartir` según la cuota. Un commit por hallazgo, con su test; c5-16 en el suyo. Copia
`estado` a `supervisar-orca/scripts/`. Todo lo demás queda fuera: si ve otra falla, la reporta.

### Tarea 2: revisión
1. Leo el diff y corro `python3 tests/ci.py` y las pruebas del panel.
2. Un agente nuevo, que no sea de Claude si hay cuota, intenta romper los seis arreglos.
3. `/code-review medium`, `pruebas.py mirar` y los audits de Unslop e Impeccable sobre el panel, donde solo cambia un
   script.
4. `integridad.py correr`, porque hay rutas protegidas.

### Tarea 3: entrega
Un solo merge, **después del aviso de que terminó la medición de las 19:43**. `medir.py` también usa `reconocer.py`, así que
no alcanza con retener c5-16: integrar antes cambiaría el control en medio de la medición.

## Entrega y vuelta atrás
- **Antes del merge:** traer `main`, fijar el release en `supervisar/orca-catalog.json`, OK de Denis por el freno (rutas
  protegidas) y turno de `main` por el supervisor. Anotar el SHA previo.
- **Después del merge:** en la carpeta principal, `orca plugin update local.supervisar-orca` y
  `orca plugin restart local.supervisar-orca`. Los scripts de la skill rigen desde el merge.
- **Comprobación:** el `contentHash` de `orca plugin list --json` es el del catálogo, `estado` corre bien en `main` y los
  chequeos de GitHub quedan en verde.
- **Señal para volver atrás:** `estado` falla, el panel no muestra preguntas o el control frena un turno sin pregunta.
- **Cómo deshacer:** `git diff --binary <previo> <nuevo> | git apply -R --index`, `git commit -m "revert: pendientes-integridad"`,
  push, update, restart y comprobar que el hash sea el previo.

## Fuera de alcance
Los otros hallazgos abiertos de esa revisión.
