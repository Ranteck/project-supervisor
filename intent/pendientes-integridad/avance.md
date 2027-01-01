# Avance: seis pendientes menores de la revisión de integridad

## 2027-01-01 · traspaso · sesión e55d053d-7fa5-45b5-a233-05cbe9e701fd
Plan aceptado por Denis (`msg_a82a39af8579`, a, a `msg_c632ae429d3c`). Run `run_b924deb7e583`, con los tres pasos creados.
Sin código tocado ni workers lanzados.

**Comprobado en 7604357a**
- Se reprodujeron c5-8, c4-7, c4-8, c4-11 y c5-16. c6-3 se leyó.
- c4-7 con `\?(?![\w/=&])`: 5.396 textos finales reales, cero cambian.
- c5-8 comparando sin espacios las últimas 15 filas: con el cartel de `intent/preguntas-al-panel/pantalla-auto-mode.txt`
  cortado a cada ancho de 20 a 140, anda desde 36 y no pierde ninguno de los que andan hoy. Hoy falla en 20-40, 43 y 46-50.

**Forma de cada arreglo, para el brief**
- c4-7: esa expresión reemplaza la lista de signos permitidos; `_EMOJIS` queda sin uso si nadie más la usa.
- c4-8: en `_info_repo`, `FileNotFoundError` sigue dando `None`; cualquier otro `OSError` devuelve un código propio. Los dos
  que la llaman (`traspaso` y `sin-mandar`) ya tratan ese cuarto valor como error.
- c4-11: filtrar en `agent_activity` antes de dividir, con un rango (`0 <= valor < 253402300800000`), que también descarta
  NaN, infinitos y enteros enormes.
- c5-16: solo `leer`; un `content` de texto vale como un bloque de texto.
- c6-3: borrar `graph.json` si era recién copiado y `ejecutar` devolvió error o lanzó una excepción. Un índice previo no se toca.

**Descartes**
- c5-8 uniendo filas por la marca `wrapped`: más código, y no sirve si la marca falta.
- c5-8 con más de 15 filas: un test existente («título lejos del pie») fija ese tope contra avisos falsos.
- Integrar sin c5-16 antes de la medición: `medir.py` usa `reconocer.py`, que cambia con c4-7.
- Prueba final y `pr-review-toolkit`: no hay intent que cerrar.

**Hallazgos abiertos:** ninguno nuevo.

**Lo próximo:** despachar el paso 1. La integración espera el aviso del supervisor sobre la medición de las 19:43 del 2027-01-01.

## 2027-01-01 · paso 1 y revisiones
Ocho commits de código y pruebas (`b352ed84`..`a9005c06`), uno por hallazgo más dos de la revisión, y el release del panel
fijado en `70bba589`. Cada test se vio fallar antes de su arreglo.

**Cambio respecto de la forma anotada**
- c4-7 va con `\?(?!_*[^\W_]|[/=&])`. La anotada dejaba de contar las preguntas en cursiva o negrita con guion bajo
  (`_¿Sigo?_`), que hoy cuentan. Medida con `reconocer.frases` sobre 5.417 textos finales: cambia 0.

**Revisiones sobre 66628bd8..02122cc6**
- `/code-review medium` (`r_c71cf4061632`): dos aplicados. El filtro de c4-11 faltaba en `unsent_question`, y un test leía el
  cartel de una carpeta que se archiva.
- Adversario, Codex (`r_070f180cfbb4`): aprobado. Cartel a 121 anchos: 105 detecciones contra 94, sin perder ninguna.

**Riesgos aceptados**
- Si matan a `grafos` durante la actualización y además falla la siguiente, queda el índice copiado: cubrirlo pide una
  marca persistente.
- Bordes sin casos reales: una frase pegada con guion bajo a la pregunta, `foo?[0]` sin comillas de código, un enlace roto
  en `run`, una hora booleana, un mensaje de solo espacios y el pie del cartel con un espacio dentro de una palabra.

**Descartado:** un `run` que no es UTF-8 no da `run_ilegible`, pero los manejadores generales ya lo atrapan y lo registran.

## 2027-01-01 · audits e integridad, pasada 1
- Audits de Unslop e Impeccable: nada que traiga este cambio. Sobre el código, sin abrir el panel: en `supervisar-orca/` solo
  cambia `scripts/estado`.
- Integridad (`i_67b2b0f4ee2b`, `r_bbcf1d002aad`): un aplicado. c4-7 queda en `\?(?![^\W_]|[/=&$])` (`9e5b2421`), que cuenta todo lo
  que cuenta `main`: 0 cambios en 5.433 textos finales y 0 pérdidas en 200.000 entradas al azar. Reemplaza la de la sección anterior.
- Descartados:
  - Con `run` ilegible no se ordena el traspaso: lo dice el plan aceptado.
  - Con `run` ilegible también avisa en `turno-noche`: es un aviso que no frena, igual que cuando falla git.
  - Sin `prompt_id` se borra el pendiente: aceptado antes en `preguntas-al-panel`; este cambio no toca `sin-mandar`.
- Riesgos aceptados: un enlace seguido de «?» y otro signo no cuenta (ya pasaba; 0 casos en los textos), un `run` vacío vale
  como ausente y la recuperación no se distingue en el registro.
- Fuera de estos seis, para proponer aparte: si falla la segunda lectura de la bandeja, el freno sale sin la respuesta ya dada.

## 2027-01-01 · integridad, pasada 2, y pruebas
- Integridad (`i_c2bee2a11bb3`, `r_7d2c7bcd0f73`) sobre `cb5c9f34`: nada nuevo para cambiar y ningún crítico. Sacar `x?_y` del test
  nuevo no debilita nada: en `main` cuenta. Un importe pegado («?$50») tampoco cuenta en `main`.
- Pruebas sobre `cb5c9f34`: panel 1.169 de 1.169. En la primera corrida, con la PC cargada, una prueba del panel pasó su tope de
  5 s (`adversario-panel.test.tsx:671`); repetida con menos carga tardó 2,8 s.

**Lo próximo:** OK de Denis por el freno, aviso de la medición de las 19:43 y turno de `main`. Si `main` cambió, traerlo, comprobar el
release del panel y repetir las pruebas.

## 2027-01-01 · merge y entrega
- **Merge:** `98a3ed70` (previo) → `ab79c632` (nuevo), fast-forward y publicado, después de la medición de las 19:43. Permiso de
  `freno`: `msg_63c119f489f4`, a en `msg_2842be59b133`. `main` no traía archivos en común y el release fijado siguió valiendo.
- **Pruebas** (subagente verificador, sobre `ab79c632`, registros en `.git/verificaciones/`): 89 suites en verde (`20270101-194507-D5uW`),
  `tests/espejos.sh` en verde (`20270101-194507-bvlI`) y panel 1.169 de 1.169 (`20270101-200046-uMaS`). En la primera corrida del panel
  (`20270101-194507-d8uS`), la prueba de `adversario-panel.test.tsx:671` volvió a pasar su tope de 5 s con la PC cargada.
- **Integridad:** sin tercera pasada; el código es el mismo de la segunda.
- **Plugin:** actualizado y reiniciado; `contentHash` instalado igual al del catálogo (`e8ea8514…`), panel y bot leyendo de nuevo.
  `estado` da el mismo resultado con el código previo y el nuevo sobre los datos de hoy.
- **GitHub:** `53213675306` (chequeos) y `53213675378` (espejos) corren al escribir esto; su resultado va en el `cierre:`.
- **Deshacer:** revertir el cambio neto de `98a3ed70..ab79c632`, update y restart del plugin.
- **Limpieza:** sin workers ni ramas de prueba. El worktree y la rama de este trabajo los creó el supervisor; se conservan.
- **Para proponer aparte:** darle más tiempo a esa prueba del panel, y que el freno no pierda la respuesta ya dada si falla la segunda
  lectura de la bandeja.

## 2027-01-01 · traspaso · sesión fba0e039-25c1-482a-8901-79da98f3e564
Código integrado y entregado; los tres pasos están aceptados y el turno de `main` ya se soltó (`msg_c65c6460cec0`).
- **Lo próximo:** esperar los dos chequeos de GitHub de `ab79c632` y mandar el `cierre:` con su resultado.
- **Si falla uno:** leer la falla. Si es de este cambio, pedir el turno de `main` y deshacer según el plan; si no, repetirlo una vez.
- **Hallazgos abiertos:** ninguno; lo que se propone aparte está en la sección anterior.

## 2027-01-01 · chequeos de GitHub
Los dos de `ab79c632` terminaron en verde: `53213675378` (espejos) a las 20:07 y `53213675306` (chequeos) a las 20:44. No queda nada
pendiente del arreglo.
