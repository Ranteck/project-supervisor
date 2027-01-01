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
