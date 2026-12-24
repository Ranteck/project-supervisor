# Plan: que una pestaña despertada no quede en blanco (desde spec.md 2026-12-24 e intent.md 2026-12-23)
Estado: borrador

## Archivos que cambian
- `intent/pestana-en-blanco/reporte-orca.md` (existe, desactualizado): se reescribe entero.
- `intent/deuda.md` (existe): cambia solo la fila que empieza con «una pestaña despertada desde el panel quedó en blanco».
- `intent/pestana-en-blanco/avance.md` (nuevo): prueba final, publicación y cierre.

Nada en `supervisar-orca/`: no hay código, release ni plugin que actualizar.

## Tests a escribir
Son documentos: en lugar de tests automáticos, cada fila es una comprobación de la prueba final.

| Comprobación | REQ que cubre |
| --- | --- |
| El relevamiento dice que es de Orca, 1 de 5 en los intentos 2 y 3, causa sin determinar e hipótesis descartadas | REQ-1 |
| Un lector sin contexto encuentra en el reporte, en inglés, todo lo que pide el escenario «Reportarla» | REQ-2 |
| Cada dato del reporte sale de `relevamiento.md` o `prueba.md`, y toda explicación dice que no está confirmada | REQ-3 |
| Búsqueda en todo el diff de la rama: sin correos, `/home/`, ids de sesión en el reporte, otros proyectos ni imágenes | REQ-4 |
| La respuesta de Denis consta, y la huella del texto es la que aprobó | REQ-5 |
| La fila de deuda dice que es de Orca, que se repitió, que la causa no se determinó, y nombra el relevamiento y el reporte | REQ-6 |
| `git diff --stat main...HEAD -- supervisar-orca` sale vacío | REQ-7 |

## Orden de trabajo
1. **Reescribir el reporte y corregir la deuda** (REQ-2, REQ-3, REQ-4, REQ-6). Un worker, en un commit.
   - `reporte-orca.md`: la primera línea es el título, sin `#`; la segunda va vacía; desde la tercera, el cuerpo tal como se publica, sin
     notas internas. Secciones: What happens, Steps to reproduce, Expected, Actual, Frequency, Log evidence, What does and does not
     recover it, Environment, Possibly related.
   - Los pasos son los del intento 2 de `prueba.md`, dichos sin nombres propios: dos workspaces con una pestaña de Claude cada uno,
     ocultos hasta que hibernan, despertados con `orca terminal send` y Ctrl+U sin Enter, y mostrados después.
   - La frecuencia es 1 de 5 en pruebas, más dos casos en uso normal: uno despertado por CLI y otro por un mensaje de orchestration.
     Aclara que en el intento 3 los mismos pasos con tres pestañas no fallaron.
   - La evidencia compara `session-created`, foco correcto y `session-attached`, ausente en la que falla. No cita nombres internos del
     código de Orca ni las hipótesis: una no se confirmó y la otra es falsa.
   - #73557 va como parecido, no como la misma falla.
   - `deuda.md`: se reescribe el texto de la fila a mano y se vincula al intent con `deuda vincular`. No se tocan otras filas.
2. **Pedir el OK de Denis sobre el texto** (REQ-5): `pregunta:` aparte con la ruta y la huella del archivo, después de `/code-review` y antes
   de la prueba final. Si el texto cambia, se pregunta de nuevo.

## Riesgos
- Que el reporte afirme de más: el worker recibe la lista de datos permitidos y la prueba final contrasta cada uno.
- Publicar datos privados: se busca en todo el diff y Denis lee el texto antes.
- Que el texto cambie entre el OK y la publicación: la pregunta lleva la huella y se compara al publicar.

## Entrega y vuelta atrás
Antes de la prueba final: `/code-review medium main...pestana-en-blanco/orq`. `pr-review-toolkit` no aplica: el diff no tiene código,
tests, tipos ni manejo de errores.
Después del merge: con el OK de Denis, publicar un issue nuevo en stablyai/orca. `gh` no funciona dentro de `aislado`: se corre afuera, por
`freno`, según `segundo-plano.md`. Después, archivar y anotar el enlace en `avance.md` y en la fila de deuda. Sin el OK, anotar que no se reportó.
Comprobación: el issue abierto tiene el título y el cuerpo del archivo aprobado.
Señal para volver atrás: el issue publicado trae un dato privado o no coincide con el texto aprobado.
Cómo deshacer: corregir o cerrar el issue con el OK de Denis; puede quedar visible en su historial. Los documentos se revierten con el
cambio neto del merge.

## Prueba
Un agente nuevo recorre la tabla de comprobaciones sobre el commit integrado y lee el reporte primero, antes que los demás documentos,
para saber si se entiende solo. Corre `git diff --check main...HEAD`. No hay suites que ejerciten estos archivos.
