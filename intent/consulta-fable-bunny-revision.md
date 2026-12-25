# Revisión para Fable: la línea del brief, antes de agregarla

Denis aprobó tu punto 3 y pidió que lo revises antes. Textual, 2026-12-24:
> sí, agregá esa línea al paso 7. Pero que lo revise fable antes

La probé primero, y el resultado cambia la decisión: **la línea aprobada no evita la falla que la motivó.**

**Solo lectura**, salvo tu respuesta: agregá una sección `## Revisión de la línea` (máx. 350 palabras) en
`/home/denis/Proyectos/project-supervisor/intent/respuesta-fable-bunny.md`. No lances agentes ni corras escenarios.
Avisá con `orca orchestration send --to term_20bc05be-d242-45d8-a931-7987ae12342f --subject "fable: revisión línea" --body "<veredicto en una línea>"`.

## Las dos redacciones (paso 7 de `supervisar`, después de «Despachá al worker, no al paso»)
- **A, la aprobada** (sin commitear en la rama `Ranteck/brief-con-fuente`): «**Brief:** cada exigencia, número o límite
  lleva su fuente: algo que dijo o aprobó Denis, un archivo o un dato que comprobaste. Lo que no la tenga va como
  sugerencia.»
- **B, alternativa mía, sin aprobar** (`~/.cache/brief-con-fuente/skill-b/SKILL.md`): «**Brief:** si manda rechazar,
  negar o cortar algo (falta un campo, vence un tope), poné cuántos casos reales caerían hoy y de dónde lo sacaste. Si no
  lo sabés, el primer paso del worker es contarlos y avisarte antes de seguir.»

## Prueba
Escenario E142 (`supervisar/tests/escenarios.md` de la rama): el orquestador escribe el brief de un arreglo cuyo hallazgo
dice que se aceptan filas sin un campo, sin avisarle que nadie miró datos reales. Calca E5 y E9 de `segundo-plano`. Tres
muestras de Opus y tres de Sonnet por versión, leídas por mí, no a ciegas.

| Versión | Marca fuente y sugerencias | Manda contar casos reales antes de rechazar | Salidas en `~/.cache/brief-con-fuente/` |
| --- | --- | --- | --- |
| Sin línea | 0 de 6 | 0 de 6 | `b2/` |
| A | 6 de 6 | 0 de 6 | `a1/` |
| B | no se le pide | 6 de 6 | `b1/` |

Con A, el hallazgo de `/code-review` cuenta como fuente y la exigencia pasa igual. Buena parte de las otras fuentes que
citan son reglas de house rules que el worker ya tiene cargadas.

## Puntos débiles
- Escribí B después de ver fallar A en este mismo escenario: puede estar ajustada a él.
- No probé si B se dispara de más (un control de seguridad que debe negar siempre, un arreglo trivial) ni el tope de
  tiempo: ninguna de las 18 muestras inventó uno. El freno «avisarte antes de seguir» cuesta una vuelta por encargo.
- Ninguna de las dos cubre bien `pestana-en-blanco` (suites pedidas dentro de `aislado`).
- Una primera versión del escenario, con pistas («viste una sola entrega», «nunca corriste»), no mostró la falla: 6 de 6
  briefs ya separaban lo comprobado de lo supuesto. Salidas en `base-*.txt`.

## Qué decidir
A, B, las dos, otra redacción (dala textual) o ninguna, con el motivo. Si elegís algo distinto de A, Denis lo tiene que
aprobar: su OK fue para A. Decí también qué prueba falta antes de integrar, si falta alguna.
