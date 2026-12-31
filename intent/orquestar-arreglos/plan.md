# Plan: arreglos de la skill `orquestar` (2026-12-31)
Estado: aceptado · 2026-12-31 · Denis, `msg_8471526b975f` (a)

Pedido de Denis: `msg_972dc8815dca` (a) y `msg_1dcdf9ae3f05` (b), con sus comentarios `msg_92b536bac794` (nunca verifica
el que implementó) y `msg_13f75f446243` (revisar el uso de Haiku). El antes y el después de cada línea está en `textos.md`.

## Qué cambia
| Cambio | Hoy | Después |
| --- | --- | --- |
| 1. Explorador | Busca con Glob/Grep; usó los índices 9 de 62 veces | Consulta primero graphify o CodeGraph, si existen |
| 3. Cifra de Anthropic | Cita números que la página ya no trae | La regla de la fuente, sin números, con la fecha de lectura |
| 4. Tabla | Toda implementación va al `ejecutor` | Con `repartir`, sale por `repartir` |
| 5. Citas | Se comprueban con un resumen | Se busca la frase en el texto |
| b. Checks | Tras 66 cambios de un agente, el `verificador` no se usó nunca | Van siempre al `verificador`, también si el cambio lo hizo la sesión principal |
| Control nuevo | Hay que creerle el «OK» al modelo | El shell guarda comando, salida y código, y quien lanzó lee ese archivo |

Choques de «los checks siempre al verificador»: la regla 8.2 de house rules dice «run the checks yourself» (otro repo:
texto propuesto en `textos.md`, B1) y `orquestador.md:153` remite a ella (se aclara acá). El `CLAUDE.md` global ya
coincide. La prueba final la corre un worker que no implementó, así que no choca.

## Revisión de Haiku
**Mediciones de Anthropic (Haiku 5.5 contra Sonnet 5.5; no encontré la comparación con Sonnet 5.6):**
- Auditoría de conducta ([system card de Haiku 5.5](https://www.anthropic.com/claude-haiku-5-5-system-card), 6.2.3):
  Sonnet fue estrictamente mejor en inventar contenido de archivos o salidas, omitir datos importantes y decir que algo
  está hecho o verificado sin estarlo.
- Preguntas de memoria, sin fuentes (misma card, 6.3.3.1, y [la de Sonnet 5.5](https://www.anthropic.com/claude-sonnet-5-5-system-card), 6.3.2.1):
  puntaje neto 0,12 contra 0,35. No es nuestro uso: el explorador lee.
- Búsqueda de defectos ([costo e inteligencia](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence), referencia 8):
  Opus con subagentes Haiku, F1 0,68; con Sonnet, 0,83.

El [ranking de Vectara](https://github.com/vectara/hallucination-leaderboard) sobre resúmenes (2026-11-30) no trae Haiku 5.5.

**Prueba propia, 96 informes de explorador (65 en Haiku, 31 en Sonnet):**
| Qué se comprobó | Haiku | Sonnet |
| --- | --- | --- |
| Citas `archivo:línea` que no corresponden (muestra leída sin ver el modelo) | 0 de 22 | 0 de 24 |
| Frases entre comillas retocadas | 29 de 461 (6 %) | 31 de 631 (5 %) |
| Frases entre comillas que no están en lo leído | 15 de 461 (3 %) | 37 de 631 (6 %) |
| «No está» falsos | 1 de 20 | sin muestra |

Las frases que no están son, en su mayoría, palabras del propio agente entre comillas. La prueba no mide omisiones, que es
donde Anthropic vio peor a Haiku, y no alcanza para `verificador` (2 usos) ni `mecanico` (9).

**Recomendación:** Haiku en los tres, con controles.
| Agente | Qué lo cubre | Pasarlo a Sonnet costaría |
| --- | --- | --- |
| `explorador` | Cambios 1 y 5; Sonnet cuando el dato decide algo | unos USD 25 cada 26 días |
| `verificador` | El archivo que escribe el shell, no el resumen | unos USD 0,25 por corrida, contra 0,01 |
| `mecanico` | Quien lo lanza lee el diff completo | unos USD 3 cada 26 días |

Son precios de lista de la API; Denis paga un plan fijo. El de `verificador` y `mecanico` es una estimación.

## Archivos que cambian
`orquestar/agents/explorador.md`, `orquestar/agents/verificador.md`, `orquestar/skills/orquestar/SKILL.md`,
`orquestar/README.md`, `orquestar/intent/intent.md`, `orquestar/intent/spec.md`,
`supervisar/skills/supervisar/orquestador.md` e `intent/deuda.md`. No cambian `model`, `tools`, `effort` ni `omitClaudeMd`.

## Pruebas existentes que cambian
Ninguna.

## Orden de trabajo
1. Un worker en xhigh, con `repartir despachar`, corre las pruebas de abajo sobre el texto actual, aplica `textos.md` y las repite.
2. Reviso el diff; los checks, al `verificador`. Concilio de Codex y Antigravity en solo lectura, `/code-review medium` y revisión de integridad.
3. `intent/deuda.md`: sale la fila de `explorador.md` y entra la medición posterior.
4. Pido turno al supervisor e integro con `freno`.

## Prueba
| Caso, con sesiones reales, 3 veces antes y 3 después | Pasa si |
| --- | --- |
| Pregunta sobre el repo, sin nombrar los índices en el brief | Usa un índice en 2 de 3 o más |
| Página con una frase que está y otra que no | Baja el texto, la busca y acierta las dos, 3 de 3 |
| Suite que falla y suite que pasa | El registro existe y el informe copia su `exit=` y sus cantidades, 3 de 3 |

Además, `orquestar/tests/check.sh`, `tests/plugin.sh` y `tests/readme.sh`, de a una y con carga menor que 16.

**Después, en uso real:** `fable-orquestar-medir-2-subagentes.py` sobre los 20 lanzamientos siguientes del explorador que
trabajen sobre archivos. Meta: más de la mitad usa un índice (hoy, 15 %). En la misma pasada, cambios de un agente seguidos
por un `verificador`: hoy 0 de 66; meta, 90 %. Queda en `intent/deuda.md`, porque nada lo dispara solo.

## Riesgos
- Haiku puede no cumplir la regla del índice: con el brief nombrándolo cumplió 9 de 22.
- Cada verificación suma un minuto o más y un turno de la sesión principal.
- `orquestador.md` también cambia en `fix/estado-permiso-archivado`: integro después y resuelvo ahí.

## Entrega y vuelta atrás
Antes de la prueba final: `check.sh` y las pruebas de arriba, en verde.
Después del merge: nada que instalar; el plugin se lee de la carpeta principal y vale para sesiones nuevas.
Comprobación: en una sesión nueva, `explorador` y `verificador` siguen las reglas nuevas.
Señal para volver atrás: un explorador que se queda sin turnos en el índice, o un `verificador` que informa OK sin `exit=0`.
Cómo deshacer: `git diff --binary <previo> <nuevo> | git apply -R --index`, `git commit -m "revert: orquestar-arreglos"` y push.
