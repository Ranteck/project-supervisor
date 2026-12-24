# Plan: aprender de las fallas (desde spec.md e intent.md, 2026-12-24, enmendado)
Estado: aceptado

## Archivos que cambian
Existentes:
- `ai-native-sdlc/`: `skills/ai-native-sdlc/SKILL.md` («Causa» y «Revisión de cierre») y `tests/test_skill.py`.
- `supervisar/`: `skills/supervisar/SKILL.md` (paso 8), `tests/test_skill.py` y `tests/escenarios.md` (E84, E85 y los nuevos).
- `jam-noctura/skills/turno-noche/{SKILL.md,assets/informe.md}`.

Nuevos: `jam-noctura/tests/test_informe.py` e `intent/aprender-de-fallas/textos.md`.
Fuera del repo: `HOUSE-RULES.md`, regla 9.1.

## Tests a escribir
| Test (comportamiento observable) | REQ que cubre |
| --- | --- |
| escenario: falla con test posible, sin reproducir, sin capa posible y con arreglo más débil (dice por qué); el cierre nombra la que no dice capa | 1 |
| escenario: un caso importante no da regla; dos sin control posible, sí; uno crítico, sí y lo aclara; un texto ambiguo se corrige sin filtro | 2 |
| las dos skills piden la misma línea | 1, 3 |
| a mano: la 9.1 trae el principio en las tres copias | 3 |
| escenario: un control nombra su corrida y los casos sanos que no marca; una regla, «sin contrastar» | 4 |
| el informe trae el apartado y la skill lo nombra; escenarios: credencial que falla, y noche sin problemas («no hubo») | 8 |

## Orden de trabajo
### Tarea 1: redactar los textos (REQ-1 a 4, 8)
- `textos.md` junta el texto exacto: la 9.1 en inglés; las dos skills con `causa: … · capa: … · cambio: …` y cómo se elige; y el
  apartado del informe.
- Concilio en `aislado` con dos modelos de Claude: Codex no está certificado. Criterios: solo lo pedido, sin nombres propios en
  la 9.1, sin repetir otras reglas.
- Una sola `pregunta:` a Denis con todos los textos. El de la 9.1 se le pasa a `review-md`.

### Tarea 2: aplicar los textos (REQ-1 a 4, 8)
- Con el OK de Denis, se aplican en el repo tal cual, con sus tests y escenarios. El texto de la 9.1 va a la sesión de
  house-rules, que lo aplica después del merge.

### Tarea 3: verificación
- Escenarios con agentes nuevos, `/code-review medium`, `pr-review-toolkit` y prueba final.

## Riesgos
- Otro intent toca `SKILL.md` de supervisar: se trae `main` antes de editarlo y antes de integrar.
- Un registro viejo con la línea sin capa sigue siendo válido: la medida mira solo lo anotado después del merge.

## Entrega y vuelta atrás
Antes de la prueba final: textos con el OK de Denis, aplicados en el repo.
Después del merge: 9.1 en house-rules y sus copias; avisar a los runs vivos que recarguen las skills.
Comprobación: las skills instaladas traen la línea con capa, y las tres copias de house rules, la 9.1 nueva.
Señal para volver atrás: un orquestador no puede anotar una falla real con la línea nueva.
Cómo deshacer: `git diff --binary <previo> <nuevo> | git apply -R --index`, `git commit -m "revert: aprender-de-fallas"` y push. La
9.1 la revierte su sesión.

## Prueba
`python3 -m unittest` en las tres carpetas y los escenarios con agentes nuevos.
