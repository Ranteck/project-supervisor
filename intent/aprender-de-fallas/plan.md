# Plan: aprender de las fallas (desde spec.md e intent.md, 2026-12-24)
Estado: borrador

## Archivos que cambian
Existentes:
- `supervisar/skills/supervisar/scripts/{hallazgo,medidas.py,metricas}` y `supervisar/tests/{test_hallazgo.py,test_medidas.py,
  test_metricas.py,test_skill.py,escenarios.md}`.
- `supervisar/skills/supervisar/SKILL.md` (pasos 8 y 10) y `supervisar/README.md`.
- `ai-native-sdlc/skills/ai-native-sdlc/SKILL.md` («Causa» y «Revisión de cierre») y `ai-native-sdlc/tests/test_skill.py`.
- `jam-noctura/skills/turno-noche/{SKILL.md,assets/informe.md}`.

Nuevos: `jam-noctura/tests/test_informe.py`; en `intent/aprender-de-fallas/`, `textos.md` y `fallas-repetidas.md`.
Fuera del repo: `HOUSE-RULES.md`, regla 9.1.
Compartidos: `medidas.py` y `metricas` con `revision-por-riesgo`; `SKILL.md` y `escenarios.md` de supervisar, también con
`dormidas-motivo`. Se trae `main` antes de tocarlos y antes de integrar.

## Tests a escribir
| Test (comportamiento observable) | REQ que cubre |
| --- | --- |
| escenario: falla con test posible, sin reproducir y sin capa posible; la revisión de cierre nombra la que no dice capa | 1, 4 |
| escenario: un agente con un caso importante no propone regla; con dos casos sin control posible, sí; corrige un texto ambiguo sin filtro | 2 |
| las dos skills piden la misma línea; la 9.1 trae el principio en las tres copias | 1, 3 |
| `escape` sin capa, sin gravedad o con «ninguna» y sin motivo se rechaza y no escribe; con motivo entra | 5 |
| completar un escape agrega un evento y deja el original; un id inexistente se rechaza; vale el último dato | 6 |
| cuenta por capa y gravedad, incluye los de revisión desconocida, separa los incompletos y no mueve las medidas del piloto | 7 |
| el informe trae el apartado y `SKILL.md` lo nombra; escenario: una credencial que falla queda ahí | 8 |
| la corrida separa el par de una misma tarea y dice cuántos revisó | 9 |

## Orden de trabajo
1, 3 y 4 en paralelo; 2 después de 1.

### Tarea 1: escapes con capa y gravedad (REQ-5, 6)
- `hallazgo escape` suma `--capa control|test|regla|ninguna`, `--severidad` con los valores que ya usa y `--motivo`,
  obligatorio si falta una o la capa es «ninguna».
- `hallazgo cambio` acepta también el id de un escape, con esas opciones, y agrega un evento. No reescribe nada.

### Tarea 2: cuenta (REQ-6, 7)
- Espera el conteo de `revision-por-riesgo` en `main` (`intent/orden-2026-12-22.md`).
- `medidas.py` aplica los cambios sobre cada escape; `metricas` los muestra en una sección propia, en los tres modos.

### Tarea 3: textos (REQ-1 a 4, 8)
- `textos.md` junta el texto exacto de cada cambio: 9.1 en inglés, las dos skills y el informe. En las skills, la línea pasa a
  `causa: … · capa: … · cambio: …` y ahí va cómo se elige.
- Concilio en `aislado`, con dos revisores de Claude de modelos distintos: Codex no está certificado y Antigravity no va en
  segundo plano. Criterios: solo lo pedido, sin nombres propios en la 9.1, sin repetir otras reglas.
- Una sola `pregunta:` a Denis por todos los textos. Con su OK se aplican acá y la 9.1 se manda a la sesión de house-rules.

### Tarea 4: corrida (REQ-9)
- Insumos: los `fix` de 180 días, los escapes y `intent/review-md/fallas-repetidas.md` (`8951fa0`).
- Se agrupa por título y archivos y se abren los pares. Una causa cuenta como confirmada si el test del arreglo falla sobre el
  código anterior; si no se corrió, «sin confirmar».
- Incluye la capa y la gravedad propuestas para los 11 escapes viejos.

### Tarea 5: verificación
- Adversario, `/code-review medium`, `pr-review-toolkit` y prueba final.

## Riesgos
- Entre el merge y la recarga, una copia vieja de `medidas.py` cuenta como inválido un cambio sobre un escape.
- Un orquestador con la skill vieja ve rechazado su `escape`; el mensaje dice qué agregar.
- Los tests de texto no prueban conducta: para eso están los escenarios.

## Entrega y vuelta atrás
Antes de la prueba final: textos con el OK de Denis y aplicados; 9.1 en house-rules y en sus copias; `fallas-repetidas.md`.
Después del merge: completar los 11 escapes con lo propuesto en la corrida; avisar a los runs vivos.
Comprobación: `metricas --piloto` muestra los 11 en su capa o con motivo, y ninguna línea inválida nueva.
Señal para volver atrás: `metricas` falla o cambia una medida del piloto, o `hallazgo` rechaza algo que antes entraba y no es
un escape.
Cómo deshacer: `git diff --binary <previo> <nuevo> | git apply -R --index`, `git commit -m "revert: aprender-de-fallas"` y push.
La 9.1 la revierte su sesión. Los eventos agregados quedan.

## Prueba
`python3 -m unittest` sobre las tres carpetas de tests, los escenarios con agentes nuevos y `metricas` por slug, por fecha y
`--piloto` contra el registro real, comparando las medidas del piloto antes y después.
