# Plan: aprender de las fallas (desde spec.md e intent.md, 2026-12-24)
Estado: borrador

## Archivos que cambian
Existentes:
- `supervisar/`: `skills/supervisar/scripts/{hallazgo,medidas.py,metricas}`, `skills/supervisar/SKILL.md` (pasos 8 y 10),
  `README.md`, `tests/{test_hallazgo.py,test_medidas.py,test_metricas.py,test_skill.py,escenarios.md}`.
- `ai-native-sdlc/`: `skills/ai-native-sdlc/SKILL.md` («Causa» y «Revisión de cierre») y `tests/test_skill.py`.
- `jam-noctura/skills/turno-noche/{SKILL.md,assets/informe.md}`.

Nuevos: `jam-noctura/tests/test_informe.py`; en `intent/aprender-de-fallas/`, `textos.md` y `fallas-repetidas.md`.
Fuera del repo: `HOUSE-RULES.md`, regla 9.1.
Compartidos con `revision-por-riesgo` o `dormidas-motivo`: `medidas.py`, `metricas`, `SKILL.md` de supervisar y sus tests. Se
trae `main` antes de tocarlos y antes de integrar.

## Tests a escribir
| Test (comportamiento observable) | REQ que cubre |
| --- | --- |
| escenario: falla con test posible, sin reproducir, sin capa posible y con arreglo más débil (dice por qué); el cierre nombra la que no dice capa | 1 |
| escenario: un caso importante no da regla; dos sin control posible, sí; uno crítico, sí y lo aclara; un texto ambiguo se corrige sin filtro | 2 |
| las dos skills piden la misma línea | 1, 3 |
| a mano: la 9.1 trae el principio en las tres copias | 3 |
| escenario: un control nombra su corrida y los casos sanos que no marca; una regla, «sin contrastar» | 4 |
| `escape` sin capa o gravedad, o con «ninguna», y sin motivo se rechaza sin escribir; con motivo entra | 5 |
| dos cambios parciales se suman; el original queda; id inexistente u opción cruzada se rechazan | 6 |
| cuenta todos los escapes, también los de revisión desconocida; separa incompletos; no mueve las medidas del piloto | 7 |
| el informe trae el apartado y la skill lo nombra; escenarios: credencial que falla, y noche sin problemas («no hubo») | 8 |
| escenario con cuatro `fix` armados, dos de una causa en tareas distintas y dos de una sola: lista el primer par y lo no revisado | 9 |

## Orden de trabajo
1, 3 y 4 en paralelo; 2 después de 1.

### Tarea 1: registrar (REQ-5, 6)
- `hallazgo escape` suma `--capa control|test|regla|ninguna`, `--severidad` y `--motivo`, obligatorio si falta una o la capa es
  «ninguna».
- Completar es un `cambio` con el `e_…` en `hallazgo` y solo los campos dados (`capa`, `severidad`, `motivo`). `--desenlace` y
  `--tambien` sobre un `e_…`, o `--capa` sobre un `h_…`, se rechazan.

### Tarea 2: contar (REQ-6, 7)
- Espera el conteo de `revision-por-riesgo` en `main` (`intent/orden-2026-12-22.md`).
- Los cambios se aplican por orden de línea y campo por campo; lo ausente no borra. El motivo se muestra mientras falte un dato
  o la capa sea «ninguna».
- `metricas` los muestra aparte en los tres modos, por proyecto, sin filtrar por run ni fecha. `--piloto` suma las líneas
  inválidas de hallazgos.

### Tarea 3: textos (REQ-1 a 4, 8)
- `textos.md` junta el texto exacto: 9.1 en inglés, las dos skills con `causa: … · capa: … · cambio: …` y cómo se elige, los
  pasos 8 y 10, y el informe. Se ajustan README, E84, E85 y los tests con la línea vieja.
- Concilio en `aislado` con dos modelos de Claude: Codex no está certificado. Criterios: solo lo pedido, sin nombres propios en
  la 9.1, sin repetir otras reglas.
- Una sola `pregunta:` a Denis. Con su OK se aplican, y la 9.1 va a la sesión de house-rules.

### Tarea 4: corrida (REQ-9)
- Insumos: los `fix` de 180 días hasta un SHA fijo, los escapes e `intent/review-md/fallas-repetidas.md` (`8951fa0`).
- Se confirman solo los pares candidatos, con el test puntual, en un clon en `/tmp` y con `HOME` temporal: falla antes por el
  defecto y pasa después; sin test posible, evidencia citada. Aparte se escribe por qué la causa es la misma, con archivo y
  línea de los dos.
- Propone capa y gravedad para los escapes viejos.

### Tarea 5: verificación
- Adversario, `/code-review medium`, `pr-review-toolkit` y prueba final.

## Riesgos
- Una copia vieja de `medidas.py` cuenta como inválidos los cambios sobre escapes.
- Con la skill vieja, `escape` se rechaza; el mensaje dice qué agregar.

## Entrega y vuelta atrás
Antes de la prueba final: textos con el OK de Denis, aplicados en el repo; `fallas-repetidas.md`.
Después del merge: 9.1 en house-rules y sus copias; completar todo escape sin capa o gravedad; avisar a los runs vivos.
Comprobación: `metricas --piloto` muestra cada escape en su capa o con motivo y las mismas líneas inválidas que antes.
Señal para volver atrás: `metricas` falla o cambia una medida del piloto, o `hallazgo` rechaza algo válido que no es un escape.
Cómo deshacer: `git diff --binary <previo> <nuevo> | git apply -R --index`, `git commit -m "revert: aprender-de-fallas"` y push;
si ya hay cambios sobre escapes, se conservan su lectura en `medidas.py` y sus tests. La 9.1 la revierte su sesión.

## Prueba
`python3 -m unittest` en las tres carpetas, los escenarios con agentes nuevos y `metricas` en sus tres modos contra una copia del
registro real.
