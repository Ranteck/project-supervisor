# Plan: lista de preguntas con rótulos callados (F1+)
Estado: aceptado (Denis, `msg_7a281fe9e326`, a) · 2026-12-26 · tercera entrega de `intent/observabilidad-panel/`, aparte de la línea de tiempo · imagen: `comparacion-preguntas.png`, columna del medio

Pide Denis: «siento que necesita más espacio, o tal vez está todo muy junto, o le falta alguna referencia». Eligió F1+ (`msg_9ca1fd0a3ab4`) y que pase por todo el proceso.

## Contraste con el intent
No contradice nada, pero el intent no lo nombra: el pedido de aspecto del 2026-12-25 separa las preguntas de los trabajos quietos, no cambia cómo se ve la lista. Hace falta esta enmienda en
`## Cambios`:

> 2026-12-26: se suma una entrega de aspecto, después de la línea de tiempo: la lista de preguntas con más aire, un ícono por fila y el nombre del proyecto como rótulo chico
> (`msg_9ca1fd0a3ab4`). Deshace «preguntas en letra más chica» (`msg_6dbad793c77e`).

## Qué cambia, en `supervisar-orca/src/panel.tsx`
1. Nombre del proyecto: rótulo chico en mayúsculas, con la cantidad, y a la derecha un botón para plegar («Plegar alpha» o «Desplegar alpha»). Recuerda lo plegado, como hoy. **Ya no se pliega tocando el
   nombre, solo con el botón.**
2. Preguntas y avisos de pestaña: texto a 14 px y un ícono a la izquierda. El pie sigue a 12 px. En los avisos, el «?» pasa a la derecha.
3. «Trabajos quietos»: el mismo rótulo chico. El recuadro queda.
4. Una línea debajo de la cabecera.
5. Más aire en cada fila (`paddingY="xs"`): preguntas, avisos y los cuatro grupos de «Trabajos quietos», no solo «En espera», para que no queden con dos separaciones distintas.

No cambia: qué entra en cada grupo, el contador, cómo se contesta, ni la sección «Línea de tiempo».

## Tests
Primero, y que fallen: rótulo, botón y su texto en los dos estados; lo plegado se recuerda; tamaños e íconos por tipo de fila; lugar del «?»; línea de la cabecera; aire en los cinco tipos de fila.
Tests viejos que cambian, sin aflojar lo que comprueban:
- Los que buscan el proyecto como `Collapsible` (`panel.test.tsx`, `adversario-plegado.test.tsx`) pasan a buscar el rótulo y el botón.
- «every text in a project list…» exige 12 px en todo: pasa a exigir 14 en la pregunta o el aviso y 12 en el pie.
- «header details and every text in a quiet group are as small as the question rows»: la pregunta deja de ser lo más chico, así que pasa a exigir 12 px directamente.
- El título de «Trabajos quietos» pasa de nivel 1 a 3.

## Orden
1. La línea de tiempo entra en `main`. Recién ahí, rama nueva desde `main` con la enmienda, este plan y la imagen en `intent/observabilidad-panel/notas/`.
2. Un worker: tests, cambio y README.
3. Impeccable, Unslop, Unslop Anything, adversario y `/code-review medium`; arreglos; release en el catálogo; prueba final; merge, `orca plugin update` y `restart`.
4. Con el plugin instalado y el `contentHash` comprobado, avisar a la pestaña de Fable (`term_345c3a7b-78ec-4454-b748-3073de69f5ed`) con el commit y el `contentHash`: saca la captura real a 371 px y la
   compara con `comparacion-preguntas.png`. Lo pidió Denis: «sí, mirá vos la captura real cuando esté instalado». No frena la integración. Si la pestaña ya no existe, avisar a Denis por el panel.

## Riesgos y salvedades
- El ícono puede quedar unos 4 px arriba del texto por el aire de la fila. Se decide con la captura real: si se nota, se saca `paddingY` de esas filas y el aire va entre filas.
- El rótulo arranca 8 px a la izquierda de las filas: los componentes de Orca no dejan alinearlos.
- Un lector de pantalla pierde «plegado/desplegado» como estado; queda en el nombre del botón.
- A 320 px, una pregunta larga pasa de dos a tres líneas.
- Las imágenes son réplicas: nada se vio en Orca real ni en tema claro.

Cómo deshacer: `git diff --binary <previo> <nuevo> | git apply -R --index`, commit de revert, push, `orca plugin update` y `restart`.
