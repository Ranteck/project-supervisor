# Mapa: qué va en cada lugar (anexo de `intent.md`)
Estado: borrador · 2026-12-20

Cada idea de dos informes, con su destino, lo que hay hoy y si vale la pena. Los veredictos son la
recomendación de quien armó el mapa; decide Denis.

- **Doc. 1:** «Cómo Anthropic larga más código sin que la revisión humana sea el cuello de botella,
  y qué cambiar en tu harness» (2026-12-19). Filas H1 a H7, M1 a M10, S1 a S7 y P1 a P6.
- **Doc. 2:** «Cómo aprendió Anthropic a desarrollar con agentes y poca revisión humana (y cómo
  replicar el bucle a escala de una persona)» (2026-12-20). Sus filas llevan «(doc. 2, …)» en la
  idea, y lo que suma a una fila del primero va en su motivo como «Doc. 2». «Mecanismo N» remite al
  catálogo de su sección 3, que numera por su cuenta.
- **Corrección del 2026-12-20:** una segunda lectura a ciegas del doc. 1 lo contrastó con el spec y
  el plan aceptados de `segundo-plano`, que están en la rama `feat/segundo-plano` y no en `main`. El
  primer mapa no los había leído, y varias de sus filas «entra» ya estaban resueltas ahí. Se
  corrigieron H1 a H5, M1 a M3, M5, M8, S1, S2, S4, S6, P1 a P4 y P6, y se sumaron M23 a M26, S13,
  S14 y P9 a P11. «Tarea N» y «REQ-N» remiten al plan y al spec de `segundo-plano`; «REQ raíz», a
  `intent/spec.md`.
- **Segunda lectura del doc. 2 (2026-12-20):** otra lectura a ciegas, comparada con este mapa.
  Coincide en 13 de las 23 filas del doc. 2. Cambian M11, M12, M14, M16 y S10: el primer mapa las
  dejó en «después» como si bajar la revisión fuera algo futuro, y `segundo-plano` ya lo hace. Se
  ajustan M18, S8 y P7, y se suman H12, M27 y P12.
- **Decisiones de Denis del 2026-12-22** («si, tal cual», en la pestaña del supervisor, tras la
  explicación de qué implica cada una; origen: `msg_0607da370d36`):
  - Acepta `revision-por-riesgo`, `aprender-de-fallas` y `review-md`.
  - M12: ante una regresión crítica de una feature delegada, no se firma nada delegado en ese
    proyecto hasta su respuesta. Enmienda de `segundo-plano`.
  - REQ-11 de `segundo-plano`: sus OK de freno no cuentan para la meta de 3 preguntas por feature y
    siguen aparte (`frenos: N`), como hoy; sin enmienda. A las 11:01 corrigió el «cuentan» que había
    confirmado («tenes razon, recorda que soy humano, eso se me pasas», origen: `msg_97985f4b7cc3`):
    en este repo casi todo merge toca una ruta protegida y la meta sería casi imposible de cumplir.
  - M12, plazo (`msg_3e117a02f75d`, a): las firmas quedan congeladas hasta su respuesta, sin
    vencimiento; al contestar elige volver a foco o reanudarlas.
  - M8 con M24: va la poda del arnés por modelo, una pasada. Cómo se elige (`msg_eca26426aac3`, a): un
    agente mide con `/skill-doctor` cuánto carga cada plugin y propone qué sacar; Denis aprueba la lista.
    `/skill-doctor` no se había corrido nunca en los dos perfiles (búsqueda en sus sesiones).
    Resultado (`recorte-arnes.md`, `navegacion-codigo.md`): quedan ponytail, superpowers (`msg_49e7eb179cd8`, a)
    y claude-mem (`msg_7c4ff49bec23`, c). Serena sale entera (`msg_4c9d5fa0fb76`, a), aplicado el mismo día:
    sus 4 hooks y su MCP en los dos perfiles de Claude, Codex y Antigravity; el programa queda instalado.
    anti-ai-writing-tics: Denis la pasa a invocación manual en claude.ai. remember desinstalado en Claude (dos
    perfiles), Codex y Antigravity; sus carpetas `.remember/` quedan.
  - P12 (`msg_27488f552f6c`, a): aplicado el mismo día. `permissions.ask` con `Edit(...)` en los dos
    perfiles sobre `settings.json` y `settings.local.json` de ambos, sus carpetas `hooks/` y
    `~/.codex/config.toml`. Límite: frena las herramientas de edición, no una escritura por Bash.
    Sumados (`msg_7cc0f07c582f`, a): `claude plugin`, `claude mcp`, `codex plugin` y `agy plugin` por Bash.

Veredictos:

- **entra**: vale la pena y no depende de nada.
- **después**: vale la pena, pero depende de otra fila o de una pregunta abierta.
- **ya está**: lo cubre algo vigente; «en la rama» si es `segundo-plano`, implementado y todavía sin
  integrar a `main`.
- **no entra**: no aplica o no cambia nada.

## Fuentes
Los cinco posts que cita el doc. 1, abiertos y contrastados el 2026-12-19:

- https://claude.dev/blog/solving-code-review-at-anthropic/
- https://claude.dev/blog/our-prs-doubled-every-45-days/
- https://claude.dev/blog/rethinking-claude-code-best-practices/
- https://claude.dev/blog/unhobbling-agent-harnesses/
- https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/

Sin confirmar en ellos: el año en que auto mode pasó a ser el default. El 2026-12-20 se confirmaron
en el texto los autores, el PR de «más de cincuenta rondas» y que los clasificadores se ajustaron
con doce meses de incidentes y reverts.

El doc. 2 cita los cuatro primeros y además estas fuentes, contrastadas el 2026-12-20:

- https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/
- https://www.anthropic.com/engineering/april-23-postmortem
- https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
- https://www.anthropic.com/engineering/harness-design-long-running-apps
- https://github.com/anthropics/claude-plugins-official/blob/main/plugins/skill-creator/skills/skill-creator/SKILL.md
- arXiv 2507.19457 (GEPA), 2603.28052 (Meta-Harness), 2607.12227, 2610.22466, 2602.12670
  (SkillsBench) y 2608.11095 (por qué crece `CLAUDE.md`). Los seis existen; GEPA, SkillsBench y el
  último se leyeron en el texto del resumen, los otros tres por el resumen de un explorador.

Cómo se contrastó: cada frase se buscó en el texto descargado de la página. Los exploradores
devuelven un resumen de la página y dieron por ausentes frases que el texto trae.

Lo que el doc. 2 marca `[P]` es propuesta suya, sin fuente: el esquema de eventos, las once
categorías de falla, los umbrales, los topes de líneas, los plazos y la rutina.

Cifras del doc. 2 que no coinciden con la fuente: GEPA mejora «hasta 20 %», no 19; SkillsBench da
+16,6 puntos sobre 87 tareas, no +16,2 sobre 84; el paper de `CLAUDE.md` da +4,7 instrucciones netas
por commit, no +4,9, y mide el efecto del porqué en mundos sintéticos.

Sin confirmar del doc. 2: «double-check your work» como anti-patrón (la fuente mide un refuerzo «be
extra careful», +11 % de costo); que la gente bloqueara sus propios PRs; las cifras de SkillsBench
sobre skills autogeneradas y el 76,4 % de Meta-Harness, que no están en los resúmenes. Sin abrir:
las entrevistas (Pragmatic Engineer, Every), los dos textos del Anthropic Institute y el post de
noviembre de 2025 sobre tareas largas; ninguna fila que entre depende de ellos.

La segunda lectura a ciegas del doc. 2 dice haber leído parte de eso (las entrevistas, los textos
del Institute, el 76,4 % de Meta-Harness) y encontró que las skills autogeneradas de SkillsBench
dan entre −8,1 y −11,5 puntos, no −1,3. No se volvió a comprobar acá.

Para comparar esa lectura con el mapa se contrastaron el 2026-12-20, con el mismo método:

- https://code.claude.com/docs/en/code-review-local (el `/code-review` local sigue el `REVIEW.md`
  de la raíz), https://code.claude.com/docs/en/eval-builder y
  https://code.claude.com/docs/en/commands (`/doctor [prompt-audit [path]]`, `/skill-doctor` y
  `/eval-builder`).
- https://claude.com/resources/articles/the-ai-native-sdlc-playbook («When Claude makes a mistake
  twice, the correction goes into CLAUDE.md»).
- El post de verificación de arriba: un patrón pasa a regla si aparece «in at least two PRs», y
  cada commit lleva cómo se verificó, incluido «none».

## 1. House rules (`Ranteck/house-rules`)

| # | Idea | Hoy | Veredicto | Motivo |
| --- | --- | --- | --- | --- |
| H1 | Tres niveles de riesgo, según lo que toca el cambio y no quién lo hizo. El archivo de instrucciones de cada proyecto lista sus rutas de riesgo alto | «Cambio crítico (dinero, seguridad o pérdida de datos)» en el `CLAUDE.md` global y «lógica crítica» en 6.4. `segundo-plano` usa dos niveles: en foco o en segundo plano por proyecto (REQ-1), y cambio protegido o no, por rutas (tarea 5) | no entra | Con dos niveles alcanza, y los decide un script y no una regla. Un tercero pide un clasificador calibrado con incidentes, que acá no hay. La parte por proyecto es P1. En la fuente, el camino liviano vale solo para autores de una lista de confianza y hay rutas que siempre piden una persona. Doc. 2: esas rutas son, en la fuente, lo que los dueños marcan sensible y todo workflow de CI; el documento suma los archivos de control del agente |
| H2 | Tope de tres rondas de revisión, o de un check que sigue fallando: se frena y se replantea o se escala. Se re-revisa solo el diff nuevo y no se repite un hallazgo ya contestado | Nada escrito: `/code-review`, `pr-review-toolkit` y concilio se suman sin tope | ya está | Confirmado en la fuente. `segundo-plano` REQ-5 ya usa «dos rondas» para firmar spec y plan: son topes de cosas distintas (la firma de spec y plan, y un cambio de código) y conviven. No repetir hallazgos ya lo pide el `CLAUDE.md` global, que manda pasar los descartes en cada ronda: a la regla va solo el tope. Es la regla 8.6 de house rules, aplicada el 2026-12-20. Doc. 2 trae el efecto medido en la fuente: los PRs que pasan en una ronda subieron de 65 % a 78 % y los de cinco o más bajaron de 8,9 % a 1,5 % |
| H3 | Avisar «terminado» con el comando corrido y su salida | 8.2 se lo pide al orquestador; al worker, nada. Las skills de Claude lo piden, pero Codex y Antigravity solo reciben las reglas | ya está | Una línea: la otra mitad de 8.2. Es la regla 6.6 de house rules, aplicada el 2026-12-20. Doc. 2 (§7.3) manda el «listo» falso a un check (P2) antes que a una regla; la línea sigue haciendo falta para los workers que no corren hooks |
| H4 | Una prohibición que tiene que cumplirse siempre va en un control (permiso, hook o check de CI); la prosa solo la explica | 2 reglas de deny por perfil, más las de auto mode, solo para Claude. `segundo-plano` lo construye con hooks de git y aislamiento (tareas 5 y 6), pensados para cualquier agente; al 2026-12-20 ningún ejecutor pasó todavía la prueba del aislamiento | entra, dentro de H8 | Confirmado en la fuente («it should be a deny rule, a hook or a CI check»). El control ya está en la rama (P4); como línea de reglas queda el orden de preferencia, que es H8. Doc. 2 (§7.3) lo extiende de las prohibiciones a toda falla que se repite (H8) |
| H5 | Ante una duda reversible y de riesgo bajo: decidir, anotar el supuesto y seguir | 9.4 cubre lo que ya está resuelto. `segundo-plano` REQ-7 lo aplica en segundo plano y REQ-2 deja el foco como hoy | ya está | Es una decisión tomada en `segundo-plano`: llevarla a los proyectos en foco la contradice |
| H6 | Primero los cambios chicos y reversibles | El plan ya pide «Entrega y vuelta atrás» | no entra | No cambia lo que hace un agente: la parte accionable está en el plan |
| H7 | Sacar reglas de estilo, descripciones de carpetas y «pensá bien» | `HOUSE-RULES.md` no tiene nada de eso | no entra | El informe no pudo leer el archivo. Doc. 2 trae el criterio en positivo (H9). Comprobado el 2026-12-20: las reglas tampoco usan mayúsculas de énfasis |
| H8 | Una falla que se repite se arregla en la capa más fuerte que pueda atraparla: un check si la detecta un lint o los tipos, un test si es una regresión, un check de cierre si es un «listo» falso. A una regla, con su porqué, va solo lo que no se ve en el código (doc. 2, §7.3) | H4 lo dice para prohibiciones y 6.3 para regresiones. El resto se decide caso por caso y termina en prosa | entra, junto con H4 | Una regla en lugar de dos. Confirmado en la fuente: lo que el revisor marca una y otra vez se arregla «at the source: in the skill, with a lint rule, or with updates to instructional files». Las once categorías con destino fijo son propuesta del documento: a house rules va el principio. Cuándo una falla merece regla es H12 |
| H9 | Cada regla dice por qué, y el archivo lleva solo lo que el agente no ve en el código (doc. 2, mecanismo 5) | 19 de las 34 reglas de `HOUSE-RULES.md` llevan `Why:` | ya está | Las 15 que no lo llevan son de porqué evidente (3.3, 5.2, 6.2): agregarlo sería relleno (7.2). Confirmado en la fuente: «every rule says why» |
| H10 | Registro de reglas con id, estado, falla de origen, caso que la valida y modelo al que aplica, del que se generan `CLAUDE.md` y `AGENTS.md`; el agente propone y Denis aprueba (doc. 2, §7.4) | `agent-sync` ya genera `AGENTS.md` y `GEMINI.md` desde `~/.claude/CLAUDE.md`. El origen de cada regla está en el historial de git y en su `Why:`. 9.1 y el concilio piden el OK antes de tocar una regla | no entra | Lo que resuelve ya está; para 34 reglas, un YAML con paso de build es maquinaria (2.2). Propuesta del documento |
| H11 | Tope de líneas con un check que falla: 60 globales y 80 por lenguaje o proyecto (doc. 2, §7.4) | `HOUSE-RULES.md` tiene 216 líneas, el `CLAUDE.md` global 153 y `AI-NATIVE-SDLC.md` 26 | no entra | El documento aclara que Anthropic no publica un número, y en 60 líneas no entra ni un tercio de lo que hay. El tamaño lo ataca M8 |
| H12 | Una regla que nace de una falla entra recién a la segunda aparición del problema, y solo si ningún control puede atraparlo (segunda lectura del doc. 2) | 9.1 pide el OK de Denis y el concilio revisa la redacción; nada dice cuándo una falla merece regla. `HOUSE-RULES.md` pasó de 156 líneas a 216 entre el 2026-11-12 y el 2026-12-20 | entra, con H8 | Es la mitad que le falta a H8 y reemplaza a M16: filtra lo que entra en vez de retirar después. Confirmado en las fuentes: en el playbook, «When Claude makes a mistake twice, the correction goes into CLAUDE.md»; en el post de verificación, un patrón pasa a regla si aparece «in at least two PRs» y se ve en un diff |

## 2. Metodología (`CLAUDE.md` global, `AI-NATIVE-SDLC.md`, skill `ai-native-sdlc`)

| # | Idea | Hoy | Veredicto | Motivo |
| --- | --- | --- | --- | --- |
| M1 | Medir antes de bajar una revisión: un trailer `Fixes: <sha>` en el commit que arregla algo que llegó a `main`, y tiempo bloqueado esperando a Denis | En 60 días, project-supervisor tuvo 1131 commits y 1 revert; house-rules, 21 y 0. Los reverts no muestran las regresiones, porque se arregla hacia adelante | entra, solo las regresiones | La espera ya se mide (S4). El piloto de `segundo-plano` mide preguntas, decisiones revertidas y espera (REQ-11): ninguna mide defectos, y «menos de 1 de cada 5 decisiones revertidas» puede medir el cansancio de quien revisa. El trailer va como regla de house rules (regla 6.5, aplicada el 2026-12-20) y la cuenta es S6. Doc. 2 (§7.2, fase 0) pide la misma línea de base con 14 días de eventos; su `culprit_sha` es el trailer. La fuente mide el tiempo humano con aprobaciones por PR, comentarios y espera por una persona. Comprobado el 2026-12-20: ningún commit lleva el trailer |
| M2 | Aprobación según el nivel. Bajo: nadie, con lo automático en verde. Medio: Denis. Alto: Denis y un segundo revisor | Plan aprobado siempre, «también para bug fixes chicos», y tres firmas por feature. `segundo-plano` quita las de spec y plan, pero por proyecto | ya está | `segundo-plano` lo resolvió por proyecto y no por nivel de cada cambio: en segundo plano Denis aprueba el intent y el orquestador firma spec y plan con un revisor de contexto fresco (REQ-3 a REQ-5); en foco queda como hoy (REQ-2). «Planificar menos» no se generaliza: sale de un tercero que resume una entrevista. En Anthropic lo sostienen controles que acá no hay: uso interno previo, flags, canary y guardia. Doc. 2 (§7.7) suma el corte que le falta: M12 |
| M3 | Concilio solo en riesgo alto | Concilio para todo lo que arma el orquestador | después | Decisión de Denis, con datos. Lo recomienda el informe; en la fuente, el equipo no apila revisores («We don't try to improve reviews by stacking on more reviewers»). A favor, la cuota: el 2026-12-19 Antigravity no pudo revisar una regla de siete líneas. Ya no depende de H1: lo que conservaría el concilio es lo protegido (tarea 5), reglas y skills. M23 lo extiende al resto de la pila. Doc. 2 no lo trata; `hallazgos.jsonl` ya guarda qué se hizo con cada hallazgo del concilio (S9), y sirve para decidirlo con datos |
| M4 | Revisor con contexto fresco antes del merge | `/code-review medium` antes de mergear y `pr-review-toolkit` al cierre | ya está | Le falta solo el tope (H2). Doc. 2 (mecanismo 7): en el caso generador-evaluador de la fuente, con un modelo más capaz bastó una pasada del evaluador al final |
| M5 | `REVIEW.md` por repo, con lo que el revisor tiene que mirar | No existe en ningún repo | entra, si Denis acepta `intent/review-md/` | Escrito en frío sería relleno, pero ya se repiten tres clases de hallazgos, de 10 a 13 casos cada una (borrador `intent/review-md/`, 2026-12-20). Vale menos de lo que parecía: `/code-review`, el único que lo lee solo, encontró 12 de 241 hallazgos, y Codex 112; el intent pregunta si el encargo del concilio lo nombra. El programa instalado (2.1.353) nombra `REVIEW.md`. Confirmado el 2026-12-20 en la documentación (`code-review-local`): el `/code-review` local sigue el de la raíz, leído de la rama por defecto de `origin` según el último fetch, desde la versión 2.1.333. La segunda lectura del doc. 2 lo pone segundo en valor; M27 da con qué escribirlo sin que sea en frío. Doc. 2: en la fuente es corto, dice qué mirar cuando cambia cada parte, saltea lockfiles, código generado y lo que ya mira CI, y admite cinco nits como máximo. Las 30 líneas son propuesta del documento |
| M6 | Tag por versión para volver atrás fácil | 0 tags en project-supervisor y house-rules | no entra | Revertir un merge ya es un comando y el plan trae «Cómo deshacer». Vuelve a evaluarse cuando algo se despliegue por versión |
| M7 | Cada regresión se vuelve un caso de eval | 6.3 pide el test de regresión y el cierre anota `causa:` y `cambio:`. No hay evals del harness | después | Sirve para los errores del harness (una decisión mal tomada por un agente), no para los del código. Depende de que M1 junte casos. Doc. 2 (§7.5) da el método: de cada revert, el commit padre, el pedido original y un test que falla con el culpable y pasa con el arreglo; el caso entra solo si discrimina. Usa regresiones de código para evaluar el harness, así que no contradice este motivo. Corrección de «Hoy»: `ai-native-sdlc/evals/run.sh` ya evalúa el comportamiento de esa skill, con ocho sesiones por corrida. Otra fuente de casos, además de M1: los defectos que anota `hallazgo escape` |
| M8 | Podar el harness en cada cambio de modelo (`/doctor prompt-audit`) | La copia de reglas que reciben Codex y Antigravity tiene 408 líneas | entra | Una pasada ahora y una línea en el `CLAUDE.md` global. El programa instalado (2.1.353) trae `prompt-audit`. Doc. 2 (mecanismo 9) suma qué buscar, con el costo que midió la fuente en un benchmark de juguete: rituales de verificación (+23 %), refuerzos del tipo «be extra careful» (+11 %) y delegación obligada de búsquedas (+55 %); se conservan los límites duros y las aprobaciones. La última toca el reparto obligado a subagentes del `CLAUDE.md` global: a revisar en esa pasada. Lo que más pesa al arrancar viene de los plugins (M24) |
| M9 | Agregar `claude.dev` a las fuentes de la regla «cómo lo hace Anthropic» | Aplicado el 2026-12-20: la regla ya lista `claude.dev/blog` | ya está | `claude.com/blog` enlaza a `claude.dev` (comprobado el 2026-12-19). Doc. 2 saca de `claude.dev` casi todo lo que atribuye al equipo de Claude Code |
| M10 | Lo que sigue siendo de Denis con cualquier nivel: qué se construye, dinero real, secretos, datos irrecuperables, el harness y sus plantillas | `segundo-plano` REQ-6 ya lo fija | ya está | Es la lista del nivel alto de H1: se escribe una vez y REQ-6 la cita. Doc. 2 (§7.7) suma auth, migraciones de datos, workflows de CI y los archivos de control del agente; la fuente, «auth, billing, CI and release workflows, and installers» |
| M11 | Antes de bajar una revisión para un tipo de cambio: asignar el nivel a los commits de los últimos 6 a 12 meses y ver qué habría dejado pasar, y después un período en sombra (cuatro semanas o cien cambios) en el que el nivel se asigna pero Denis sigue leyendo todo (doc. 2, §7.7) | El §5 de este mapa propone lo mismo con las 40 preguntas ya contestadas. Para commits falta la etiqueta: no hay trailers de regresión | no entra | El piloto de `segundo-plano` ya es la prueba, pero actuando en vez de observar (REQ-11), y no hay nivel por cambio que asignar (H1). Lo que le falta al piloto es contar lo que se rompe después (S6) y el corte (M12); para el revisor, el backtest ya viene hecho (M26). Confirmado en la fuente: clasificadores probados con datos históricos y un conjunto reservado, corridos sobre los PRs del último año antes de activarlos, y «start strict and loosen with evidence». Los umbrales son propuesta del documento |
| M12 | Corte automático: si en 14 días las regresiones del nivel bajo duplican la línea de base, o una grave nació ahí, ese tipo de cambio vuelve a pedir aprobación por 14 días (doc. 2, §7.7) | No existe. Volver a foco es manual: el nivel lo cambia solo Denis (REQ-1), y el piloto informa a las 2 semanas o 5 cierres (REQ-11) | entra: la pregunta, decidida; congelar las firmas, sin decidir | Ya no depende de M2: `segundo-plano` ya quitó las firmas de spec y plan, y el corte es la red del piloto, no algo para después. Por evento y no por tasa: con tan pocas regresiones, una tasa se mueve con un solo caso. Denis eligió el 2026-12-20 que una sola regresión importante o crítica de una feature delegada le traiga una pregunta con «volver el proyecto a foco» recomendada (`intent.md`); el nivel no cambia solo (REQ-1). Queda sin decidir, como recomendación: que ante una crítica no se firme nada delegado en ese proyecto hasta la respuesta. La vuelta sola a foco, que esta fila proponía, la retiró la segunda lectura al releer la rama: congelar las firmas da la misma red sin tocar quién cambia el nivel. Lo crítico es raro (16 de los 201 hallazgos de revisión al 2026-12-20, contra 128 importantes): si cada importante frenara las firmas, el segundo plano no duraría. Se dispara con una `pregunta: regresión crítica: …` al supervisor (rama `segundo-plano-p12`, sin integrar al 2026-12-22), no con `hallazgo escape`: no depende de S8. Congelar es comportamiento que el spec de `segundo-plano` no tiene: enmienda con el OK de Denis, y conviene decidirla antes de activar el piloto (tarea 10: «Sin su OK no se activa ningún proyecto»). La fuente dice que todavía no lo tienen y que sus ingenieros lo piden antes de pasar más código a cero humanos; los números son propuesta del documento |
| M13 | Cada falla anotada contesta qué capa debió atraparla y qué no tenía el modelo delante; el arreglo va a esa capa (doc. 2, mecanismo 8) | `ai-native-sdlc` pide `causa:` y `cambio:` debajo de cada falla de `avance.md`, y `hallazgo escape` anota en qué paso pasó de largo un defecto | entra, con H8 | Una línea en la skill: afina `causa:` y le da destino a `cambio:`. Confirmado en la fuente: «we ask what the model didn't have in front of it and put the fix into a CLAUDE.md, a skill or a new check» |
| M14 | Comparar dos versiones del harness o dos modelos con los mismos casos: al menos 30 que discriminen, cinco corridas por lado y un conjunto reservado; con menos, no decidir (doc. 2, §7.6) | La tabla de modelos del `CLAUDE.md` global se armó por criterio y cuota. Lo más parecido es `ai-native-sdlc/evals/run.sh` | no entra | Una comparación son 300 corridas: no entra en la cuota de Codex ni de Antigravity. Tampoco hay 30 casos: los reverts dan uno cada dos meses y `hallazgo escape` anotó 2 en sus primeros cuatro días. El principio ya está en el spec raíz («Con pocos runs, que un paso no encuentre nada puede ser azar») y, para el revisor, M26 mide aciertos y ruido sobre el historial. Vuelve a evaluarse si M7 junta los casos. El protocolo es propuesta del documento; la fuente da el motivo: semanas de uso interno no vieron una caída que sí mostró una evaluación más amplia |
| M15 | Una skill nueva o cambiada se prueba contra una línea de base, con y sin ella; ninguna skill autogenerada sin esa prueba (doc. 2, mecanismo 13) | `superpowers:writing-skills` exige ver fallar al agente sin la skill antes de escribirla, `skill-creator` está instalada y el `CLAUDE.md` global suma el concilio. `supervisar/tests/` guarda, por escenario, el resultado sin la skill (`linea-base.md`) y con ella (`verde.md`) | ya está | Confirmado en el `SKILL.md` de `skill-creator`: dos subagentes en el mismo turno, uno con la skill y otro sin |
| M16 | Retirar la regla que ninguna falla tocó en 90 días o que, al sacarla, no cambia ningún caso (doc. 2, §7.4) | Nada une reglas con fallas | no entra | Que ninguna falla haya tocado una regla en 90 días no dice que sobre: puede ser que esté funcionando. Además, nada une reglas con fallas. La reemplazan la condición de entrada (H12) y la poda a criterio en cada cambio de modelo (M8). Las ablaciones están en el postmortem de abril de 2026; los 90 días son propuesta del documento |
| M17 | La aprobación vale para lo aprobado: se pide de nuevo si cambia la intención o la forma del cambio, y la de un agente nunca cuenta como la de una persona (doc. 2, mecanismo 2) | `AI-NATIVE-SDLC.md` frena lo que se sale del alcance; en el `CLAUDE.md` global, la respuesta de Fable «no reemplaza mi aprobación ni al concilio» | ya está | Confirmado en la fuente. Queda como restricción de M2 y S2 |
| M18 | Cada PR o cierre declara qué se probó, qué riesgo tiene y cómo revertirlo (doc. 2, mecanismo 1) | El plan pide «Entrega y vuelta atrás» y `segundo-plano` REQ-9 un resumen de cierre con cómo revertir (S7). Ningún repo tiene plantilla de PR | después | Ya no depende de H1: sin nivel por cambio, «riesgo» no tiene qué declarar, y cómo revertir lo trae el resumen de cierre (REQ-9). Queda «qué se probó». Su versión barata es un sello en cada commit con cómo se verificó, incluido «none», que la fuente usa para listar los commits sin verificar (post de verificación). Es otra línea de reglas: entra si S6 muestra regresiones que llegaron sin verificar (H12). Confirmado en la fuente: plantilla con «Testing», «Risk» y «How to revert» |
| M19 | Las reglas activas viven en un solo lugar; Notion recibe solo un resumen (doc. 2, §7.1) | Las reglas se escriben en `house-rules` y en los dotfiles, y `agent-sync` las reparte. Notion guarda una página de memorias con decisiones y preferencias para retomar entre asistentes | ya está | Las reglas tienen un solo origen. Sin revisar: si alguna preferencia de esa página repite una regla. Lo que sí se repite es la memoria: al arrancar una sesión cargan contexto por separado remember, claude-mem y la memoria de Claude Code (M24) |
| M20 | Rutina de calendario: registrar cada evento a mano, triage diario de 10 minutos, 45 semanales y 30 mensuales (doc. 2, §7.8) | El cierre de cada intent anota `causa:` y `cambio:`; `metricas` se corre a pedido | no entra | Le suma cerca de dos horas por semana a quien es el cuello de botella. El registro tiene que salir solo de lo que ya se escribe (trailer, `hallazgo`, `responder`) y la revisión dispararse por un evento (M12), no por fecha. Propuesta del documento |
| M21 | Optimización automática de prompts, GEPA y similares (doc. 2, §7.9) | No se usa | no entra | El propio documento la descarta hasta tener 100 casos y un conjunto reservado: unas 3.000 corridas por optimización |
| M22 | Decenas de prototipos por feature, elegidos por uso interno (doc. 2, mecanismo 6) | No aplica | no entra | Pide usuarios internos que elijan y cuota para tirar la mayoría. Sale de entrevistas que no se abrieron |
| M23 | Graduar por riesgo también la revisión de las máquinas: concilio, `/code-review`, `pr-review-toolkit`, adversario, cierre y prueba final corren igual en cada cambio (segunda lectura del doc. 1) | Los REQ-10 y REQ-13 raíz ya miden qué paso encuentra algo que los demás no, cuánto cuesta y qué encontraría su variante más barata | después | Es donde se va la cuota. Con esos datos, lo que no es protegido puede correr con menos pasos, y `/security-review` exigirse solo en lo protegido. Incluye M3. Decisión de Denis |
| M24 | Podar lo que inyectan los plugins al arrancar, además de las reglas propias (segunda lectura del doc. 1) | Cada sesión arranca con un bloque de superpowers en mayúsculas, el modo ponytail, la memoria de remember, las observaciones de claude-mem y un recordatorio de Serena. Alguno choca con el `CLAUDE.md` global: superpowers pide brainstorming antes de todo plan y la regla lo limita a features nuevas | entra, con M8 | La fuente pide instrucciones cortas y sin énfasis; acá lo propio ya es corto y el volumen viene de afuera. `/skill-doctor`, que el programa instalado trae, informa el uso y el costo de contexto de cada skill. Qué plugin se saca o se configura lo decide Denis |
| M25 | Lanzar sin los hooks de arranque las lecturas a ciegas y la revisión cruzada de 8.4 (segunda lectura del doc. 1) | Los hooks de remember y claude-mem le mostraron a esa lectura títulos de la sesión que no debía ver | sin decidir | 8.4 pide que cada arquitecto diseñe sin ver al otro. Sin comprobar qué ofrece cada plugin para apagarse en una sesión, ni si Codex carga algo parecido |
| M26 | Calibrar con lo que ya trae Claude Code: `/eval-builder` prueba `/code-review` sobre el historial del repo y `claude plugin eval` corre casos contra un plugin propio (segunda lectura del doc. 1) | Sin usar. El programa instalado trae los dos | después | Es el camino barato a M7, antes de armar evals propios. Gasta cuota del plan; sin probar. Según su documentación, arma el set con PRs viejos que introdujeron un bug (hasta tres en la primera corrida) y revisa cada uno tres veces en `high`. Acá se mergea local: en 180 días, project-supervisor tiene 127 merges y ninguno de PR, así que falta ver cuántos casos encuentra |
| M27 | Cada tanto, minar los commits `fix` y los escapes: lo que apareció dos veces se propone como test, lint o línea de `REVIEW.md` (segunda lectura del doc. 2) | Nadie los mira en conjunto. En 180 días, los 17 repos de `~/Proyectos` suman 478 commits `fix` y 8 reverts (project-supervisor, 200 y 1), y `hallazgo escape` anota los defectos que pasaron de largo | entra, una corrida de prueba | Es el bucle del doc. 2 sin registro nuevo, base de datos ni rutina: sale de lo que git ya guarda y da el insumo de H12 y de M5. A pedido o en la revisión del piloto, no por fecha (M20). Gasta la cuota de una sesión; sin probar. En la fuente (post de verificación), las reglas nuevas salen de patrones de comentarios de revisión y reverts que aparecen «in at least two PRs» |

## 3. Project supervisor (skills `supervisar` y `orquestar`, panel `supervisar-orca`)

| # | Idea | Hoy | Veredicto | Motivo |
| --- | --- | --- | --- | --- |
| S1 | Cada `pregunta:` lleva su nivel, si es reversible, la opción por defecto, qué trabajo frena y hasta cuándo espera | Lleva opciones, contexto y resumen (`supervisar/skills/supervisar/SKILL.md:166`). `respuestas.jsonl` guarda canal e id | ya está | `segundo-plano` REQ-4 y REQ-7: cada pregunta de la tanda trae su recomendada, y una duda tardía aplica la recomendada y queda registrada con alternativas, motivo y cómo revertirla. Con dos niveles no hacen falta el nivel ni el plazo. Doc. 2 (§7.2, fase 5) pide lo mismo: cada escalación con su nivel y sus minutos bloqueados |
| S2 | Quién contesta según el nivel. Bajo: el supervisor, con la opción por defecto, y queda anotado. Medio: en tanda. Alto: aviso al celular, y frena solo ese hilo | El supervisor contesta solo lo que resuelven sus reglas (canal `reglas`); el resto va a Denis, una por una. Telegram ya entrega botones | no entra | Lo de riesgo bajo ya lo decide el orquestador (REQ-7), que tiene el intent delante; el supervisor sabe menos y cada turno suyo cuesta tokens. La tanda es REQ-4 y el freno de un solo hilo, `pregunta: freno:` (tarea 5). Además, `supervisar/intent/intent.md` deja fuera de alcance «Que el supervisor actúe por su cuenta fuera de lo que ya resuelven las reglas»: pide una enmienda, o escribirlo como regla. Doc. 2 (§7.3, fase 5) va por el segundo camino: lo de nivel bajo se resuelve con una regla escrita del supervisor. Hoy esas reglas son una lista en prosa (`SKILL.md:46`) |
| S3 | Una pregunta sin respuesta toma su opción por defecto al vencer | No existe. `AI-NATIVE-SDLC.md`: «Nunca tomes el silencio como aprobación» | no entra, salvo decisión | Cabría solo en el nivel bajo y nunca para intent, spec o plan (pregunta abierta 4) |
| S4 | Tiempo bloqueado por nivel en el panel | `intent/observabilidad-panel` (borrador) lo pide sin nivel | no entra | La espera ya se mide (REQ-1 y REQ-2 raíz, `traza`, y la espera mayor de un freno en REQ-11). Con el nivel por proyecto, «por nivel» es el filtro por proyecto que `metricas --piloto` ya tiene (tarea 8) |
| S5 | No sumar un supervisor que revise cada paso | El supervisor ve resultados y preguntas, y el vigía no usa IA | ya está | Queda como restricción. En la fuente, un revisor por llamada sumó cerca de 89 % de costo sin mejorar la precisión. Doc. 2 lo repite como anti-patrón, con la misma cifra |
| S6 | Contar regresiones y espera por proyecto y por nivel | `traza` y `metricas` existen y no cuentan por nivel | entra, solo las regresiones | La espera ya está (S4). Falta contar las regresiones tras el merge, por proyecto y por feature delegada, leyendo el trailer de M1: es lo que queda para este intent. Denis decidió el 2026-12-20 que quede como dato aparte de `metricas`, sin enmendar REQ-11. La segunda lectura del doc. 2 propone contarlas sin trailer, por los `fix` posteriores que tocan archivos de la feature: no les pide nada a los agentes, pero cuenta de más donde los mismos archivos cambian seguido (project-supervisor, 200 `fix` en 180 días); sirve de cota mientras no haya trailers. Doc. 2 (§7.8) pide las mismas dos cuentas, por nivel |
| S7 | Resumen de cierre con lo que decidió el agente y cómo revertirlo | `segundo-plano` REQ-9 | ya está | Doc. 2 (mecanismo 10) suma una práctica confirmada en la fuente: para entender una parte del código, pedir un explainer de esa porción en vez de leer el diff línea por línea |
| S8 | Un registro único de fallas (revert, arreglo posterior, hallazgo de revisión, escalación, bloqueo, check fallido) con categoría, nivel, modelo, versión de las reglas y commit culpable (doc. 2, §7.2) | Tres registros: `hallazgos.jsonl` (34 revisiones, 177 hallazgos y 2 defectos que pasaron de largo, desde el 2026-12-17), `respuestas.jsonl` (43) y la telemetría que lee `traza` (modelo, esfuerzo, tokens, costo y esperas). Los dos primeros son por repo y solo project-supervisor tiene datos. Faltan categoría, nivel, versión de las reglas y commit culpable | entra, solo la categoría | El commit culpable es el trailer de M1 (S6) y, con dos niveles por proyecto, el nivel no hace falta (S1). Queda la categoría del defecto que pasó de largo, que es la capa de M13; la versión de las reglas sale de la fecha y del historial de `house-rules`. Un repo nuevo con SQLite duplicaría lo que hay (1.1). Lo único que daría y hoy falta es una vista que junte todos los repos; sin comprobar si `metricas` puede darla. Propuesta del documento |
| S9 | Medir el ruido de cada revisor: anotar qué se hizo con cada hallazgo y contar los útiles sobre el total (doc. 2, mecanismo 3) | `hallazgo` ya guarda, por paso (`concilio`, `adversario`, `revision`, `fable`, `prueba-final`) y por revisor, severidad y desenlace (`aplicado`, `riesgo`, `descartado`), y `metricas` lo lee | ya está | Falta mirarlo: es el dato para contestar la pregunta abierta 3 (M3). Primer corte, con cuatro días de registro: 139 de 179 desenlaces fueron `aplicado`, 27 `riesgo` y 13 `descartado`; todavía es poco para decidir. Y `aplicado` no es «útil»: quien aplica es un agente, que arregla también lo que una persona descartaría; para decidir qué revisor sobra pesan los escapes y lo que solo ese paso encontró (REQ-10 raíz). Confirmado en la fuente, que usa cuatro desenlaces y además corre el revisor sobre PRs limpios |
| S10 | Clasificador propio de nivel: rutas que siempre piden una persona y, para el resto, un modelo que contesta si el cambio necesita un humano (doc. 2, §7.7) | No existe. `segundo-plano` separa lo protegido por rutas, con un script que mira qué toca el cambio y no qué agente lo hizo (tarea 5), y Denis declara las rutas sensibles de cada proyecto (P1) | no entra | Con eso alcanza (H1). Un modelo que clasifique cada cambio cuesta por cambio y, en la fuente, se calibró con un año de incidentes que acá no hay. De la fuente queda el hallazgo: describir el sistema y preguntarle al modelo le ganó a un árbol de decisión que marcaba de más (P7) |
| S11 | Telemetría con OpenTelemetry hacia un Langfuse propio (doc. 2, §7.1) | `traza` ya lee telemetría OTel de `~/.local/state/supervisar/otel` y `supervisar/langfuse/` trae un Langfuse local a demanda | ya está | Es a demanda. La segunda lectura del doc. 2 lo encontró sin responder el 2026-12-20; sin comprobar acá |
| S12 | En corridas desatendidas, un canal para que el agente reporte problemas de la tarea o del entorno: un archivo que falta, una credencial que no anda, una herramienta que falla sin error (doc. 2, mecanismo 9) | La plantilla del informe de `turno-noche` tiene «Para el usuario» (decisiones, borradores, desvíos, revisiones pendientes) y ningún apartado para eso; por búsqueda de palabras, el resto de la skill tampoco lo pide | entra | Una línea en la plantilla. Confirmado en la fuente: esos reportes muestran problemas del harness que de otro modo no se ven |
| S13 | Avisar cuando una medida del piloto cruza su umbral, antes del corte (segunda lectura del doc. 1) | `estado` avisa una vez a los 14 días o 5 cierres (tarea 8). El nivel lo cambia solo Denis (REQ-1) | después | Es la mitad barata de M12: avisa y no cambia el nivel. Se decide con el piloto andando |
| S14 | Projects de Anthropic como coordinador, en lugar del supervisor sobre Orca | No se usa | no entra | Según la segunda lectura está en beta, sus hilos en la nube no cargan los hooks ni los permisos del repo y no admite Codex ni Antigravity. Sin comprobar |

## 4. Por proyecto (no son reglas)

| # | Idea | Hoy | Veredicto | Motivo |
| --- | --- | --- | --- | --- |
| P1 | Rutas sensibles de cada repo, como el código que mueve dinero: un merge que las toca pide el OK de Denis | La lista protegida de la tarea 5 era la misma en todos los repos (harness, reglas e intents aceptados) y el dinero real se frenaba en la operación, no en el código. Denis aprobó sumarlas el 2026-12-20: las declara él en `~/.config/supervisar/rutas-sensibles`, fuera de todo repo, y el paso 5 de la rama ya las aplica | ya está, en la rama | Era lo único grande que traía el informe y faltaba. La fuente deja siempre a una persona en esas rutas («auth, billing, CI and release workflows, and installers always need a person») y dice que una política única queda «either too strict or too loose». Las de trading-engine se declararon el 2026-12-20 (ejecutor, sus scripts, gestor de confirmaciones y prompts de política); rigen cuando el freno se instale en ese repo. Ahí, un merge a la rama principal cambia en la corrida siguiente los prompts y las skills que deciden las órdenes; el ejecutor pide además un build a mano. Doc. 2: junto con las rutas va una descripción corta del sistema (P7) |
| P2 | Hook de Stop que corre `scripts/check.sh`, con deny de edición sobre hooks, settings y el script | Los hooks de Stop corren `impeccable` y el de Orca | no entra | Cubre solo sesiones de Claude, y acá implementan Codex y Antigravity; en un orquestador dispararía en cada fin de turno. En la fuente corre solo en sesiones remotas. La corrida que no depende del agente es CI (P10). Doc. 2 (§7.4) suma un hook `PreToolUse` que bloquea la edición de esos archivos. Comprobado el 2026-12-20: ningún deny ni hook los protege hoy |
| P3 | Skill `verify` por proyecto, que corre el sistema de verdad | No existe en ningún proyecto | después | Solo donde hay algo que correr (trading-engine, flock-validate, el panel), proyecto por proyecto. Sale de las pruebas finales ya corridas: hoy cada plan reescribe sus comandos y escenarios |
| P4 | Pasar a deny los «nunca» que tienen que cumplirse | 2 reglas de deny por perfil y las de auto mode, solo para Claude | ya está, en la rama | `segundo-plano` lo hace con hooks de git y aislamiento (tareas 5 y 6), pensados para cualquier agente: integrar lo protegido, publicar, borrar y leer secretos. No es una garantía: la revisión del paso 6 encontró tres escapes críticos del aislamiento, ya arreglados; quedó como riesgo aceptado que las carpetas de datos de los perfiles son escribibles, y al 2026-12-20 ningún ejecutor pasó todavía `probar-frenos`. Queda una regla de auto mode que contradice al `CLAUDE.md` global; Denis decidió dejarla (P11). Doc. 2 (§7.3): lo irreversible (secretos, borrados, force-push) va a deny y hook, nunca solo a regla |
| P5 | Claude Approvals, el clasificador de Anthropic como producto | No instalado | no entra | Corre solo en planes Team o Enterprise. El nivel lo fija H1 y lo confirma el revisor. Doc. 2 propone un clasificador propio (S10) |
| P6 | Plantillas de Python y TypeScript con todo lo anterior | No están en esta máquina. La de Python está solo en GitHub; la de TypeScript no apareció en la cuenta | después | Primero en los repos que se usan (P9 y P10); a las plantillas va lo que ahí funcione. Doc. 2 vuelve a nombrar la plantilla sin decir dónde está |
| P7 | Descripción del sistema en el archivo de instrucciones de cada repo: qué producto es, dónde está el riesgo y dónde arreglar sale caro (doc. 2, mecanismo 2) | Por búsqueda de palabras, solo el de trading-engine habla de riesgo; el de project-supervisor, no | después, con M5 | Sin nivel por cambio (H1) ya nadie lo lee para asignar un nivel: le sirve al revisor, y su lugar es el `REVIEW.md` del repo (M5). Confirmado en la fuente: «what kind of product it is, where the risks are, and where we feel the cost of fixing is high» |
| P8 | Hook `post-commit` que detecta los reverts y los registra solo (doc. 2, §7.1 y §7.8) | Ningún repo lo tiene | no entra | Acá casi todo se arregla hacia adelante (M1): un hook que solo ve «This reverts commit» no vería casi nada. El trailer de M1 captura los dos casos |
| P9 | Un solo comando de chequeo por repo: lint, tipos y tests | No hay. En trading-engine, `npm run check` va por paquete y no corre los tests; en project-supervisor son varias suites que se corren por separado | no entra | Denis lo descartó el 2026-12-20: CI puede llamar a los comandos que ya existen, sin sumar otro |
| P10 | CI que corre los chequeos y tests que ya existen en cada push y PR | trading-engine no tiene workflows; project-supervisor solo `espejos.yml`, que publica los espejos | entra, en trading-engine | Es parte de este intent, como pipeline de chequeo, y como regla de house rules para todo proyecto de código con tests. Denis dejó afuera a project-supervisor el 2026-12-20: es un conjunto de skills. En la fuente: «the most important thing to have in place is your CI». `cierre frena` (tarea 8) lee de `avance.md` que la prueba final aprobó, y esa prueba la corre y la anota un agente: CI da una corrida que no depende de él. Sin agentes ni credenciales |
| P11 | Sacar la regla de auto mode que autoriza relanzar Codex con `--dangerously-bypass-hook-trust` | Está en `autoMode.allow` del `settings.json` de los dos perfiles. El `CLAUDE.md` global lo prohíbe y la decisión 1 de `segundo-plano` lanza Codex sin esa bandera | no entra | Denis decidió dejarla como está el 2026-12-20. La línea del `CLAUDE.md` global que les prohíbe a los agentes usar esa bandera sigue vigente |
| P12 | Pedir confirmación antes de que una sesión en foco edite los archivos de control del usuario: `settings.json`, hooks y la configuración de Codex (segunda lectura del doc. 2) | En segundo plano cada agente corre dentro de `bwrap` y no escribe fuera de su trabajo (plan de `segundo-plano`); la revisión del paso 6 encontró escapes, y el arreglo dejó escribibles las carpetas de datos de los perfiles (`avance.md` de la rama). Las sesiones abiertas a mano no corren aisladas. En foco no hay regla: los `deny` cubren solo `telegram.toml` | después | Es lo que queda de «el agente no edita sus controles» (doc. 2, §7.4) al caer P2. Una regla `ask` ata solo a Claude. Sin comprobar si auto mode ya lo frena. Cambia permisos: lo decide Denis. No depende de P11, que quedó como estaba |

## 5. Lo que surgió al cuestionarlo
Pasada de producto (`product-management:product-brainstorming`). Nada de esto entra sin que Denis
lo diga.

- **Supuesto más riesgoso:** que buena parte de lo que espera a Denis sea de riesgo bajo y
  reversible. Si casi todo son decisiones de producto, los niveles ahorran poco. Prueba más barata,
  sin código: clasificar por nivel las preguntas ya contestadas (hay 40 respuestas registradas; el
  texto está en el inbox de Orca) y contar cuántas habría contestado el supervisor.
- **Dos experimentos sobre el mismo cuello de botella:** `segundo-plano` ataca lo mismo por nivel de
  proyecto, con piloto y medidas propias. Si los dos arrancan a la par, no se sabrá cuál produjo el
  efecto (pregunta abierta 1).
- **Versión mínima:** quitar el plan aprobado solo para el nivel bajo es una línea del `CLAUDE.md`
  global y no pide cola, panel ni campos nuevos.
- **Efecto de segundo orden:** con menos preguntas, Denis ve menos. La revisión de cierre contra el
  intent y el resumen de `segundo-plano` REQ-9 pasan a ser la guarda principal.
- **Qué saca trabajo y qué agrega:** M3 y M8 sacan; el resto agrega.

De la segunda lectura a ciegas del doc. 1 (2026-12-20):

- **El cuello de botella no es leer diffs.** Las reglas ya integran sin el OK de Denis; lo que lo
  frena son las preguntas y las firmas, y eso lo ataca `segundo-plano`. El informe traduce un
  problema de equipo, sacar al segundo revisor, a alguien que no tiene segundo revisor.
- **Quedan sin efecto** dos puntos de arriba: no hay dos experimentos sobre el mismo cuello de
  botella, porque este intent ya no cambia quién aprueba; y la «versión mínima» contradice REQ-2
  (el foco queda como hoy).
- **Lo que el informe afirma del setup de Denis** falla en 5 de 11 puntos, según esa lectura: no
  pudo leer los repos y recomienda construir cosas ya aceptadas.
- **Límite:** no fue del todo ciega. Los hooks de arranque le mostraron títulos de la primera
  lectura (M25).

Del doc. 2, sin esa pasada (lectura de quien lo sumó al mapa):

- **Otro problema:** el doc. 2 no trata la revisión por riesgo sino cómo aprende el harness de sus
  fallas. El intent, reescrito el 2026-12-20, lo deja fuera de alcance. Lo
  que entra de ahí (H8, H12, M13, M27, S8 y S12) está en un borrador aparte,
  `intent/aprender-de-fallas/intent.md`. Lo único que toca este intent es el corte (M12).
- **Buena parte ya existe:** de sus 23 ideas nuevas, 6 ya están. El supervisor ya registra
  hallazgos, desenlaces y defectos que pasaron de largo; falta mirarlos (S9) y sumar campos (S8).
- **Costo en atención y en cuota:** la rutina del documento le suma tiempo a Denis (M20), y lo que
  pide muchas corridas (M14, M21) no entra en los planes de Codex y Antigravity.

De la segunda lectura a ciegas del doc. 2 (2026-12-20):

- **Un solo error, cinco filas.** M11, M12, M14, M16 y S10 estaban en «después» porque dependían de
  bajar la revisión (M2), como si fuera futuro. `segundo-plano` ya quitó las firmas de spec y plan:
  el corte hace falta ahora (M12) y lo demás no entra.
- **Lo que esa lectura pone primero** ya está en el mapa: contar lo que se rompe después del merge
  (M1 y S6), `REVIEW.md` (M5) y el tope de rondas (H2).
- **Dónde el mapa la corrigió.** Daba por pegadas a mano las copias de reglas de Codex y Gemini
  (las genera `agent-sync`), no traía S12 y su forma de contar regresiones cuenta de más (S6). A las
  23:20, ya con este mapa abierto, aceptó las tres.
- **`REVIEW.md` (M5).** Esa lectura lo escribiría ya en los dos repos del piloto; el mapa esperaba
  a que un hallazgo se repitiera, y ya se repite: quedó en el borrador `intent/review-md/`. Que la
  skill `ai-native-sdlc` lo cree en cada proyecto queda fuera de ese intent.
- **Lo que faltaba en el mapa.** Que el revisor marque la clase de bug y no solo la instancia:
  la regla 8.6 trae el tope de rondas y no eso. Va con la redacción de H8.
- **Dato para el piloto.** El plan ya lo trae como riesgo, y es lo buscado: «casi toda feature de
  project-supervisor toca `skills/`», así que pide un OK antes del merge. Por commit es menos: 203
  de los 943 de los últimos 30 días tocan una ruta protegida de la tarea 5. La meta de 3
  preguntas por feature no cuenta esos OK: `metricas --piloto` los muestra aparte (`frenos: N`), así
  que puede cumplirse con un OK de Denis por merge (comprobado en la rama). Si tienen que contar,
  lo decide Denis.
- **Techo del paralelismo.** El playbook: «The practical ceiling is how many streams one person can
  review properly, so add sessions only while review is keeping up».
- **Se corrigió a las 19:00.** Releyó la rama y retiró tres cosas: que el aislamiento frena a
  cualquier herramienta (la revisión del paso 6 encontró tres escapes críticos, y el arreglo dejó
  escribibles las carpetas de datos de los perfiles), que el corte podía cambiar el nivel solo
  (M12) y que lo de las rutas protegidas estaba sin confirmar.
- **Límite:** tampoco fue del todo ciega. Vio los títulos de los commits de este mapa al arrancar y
  usó el mismo `hallazgos.jsonl` (M25).

## 6. Orden propuesto
1. Reglas: H2, H3, el trailer de M1 y M9 se aplicaron el 2026-12-20 (reglas 8.6, 6.6 y 6.5 de house
   rules), y el pipeline de P10 como regla 6.7 el 2026-12-22. Quedan H4 con H8 y H12, M13, S12, S8 y la corrida de M27, juntos en el borrador
   `intent/aprender-de-fallas/`: falta que Denis lo acepte, la redacción y el concilio.
2. Antes de activar el piloto: decidir si una crítica congela las firmas (M12) y si los OK de freno
   cuentan para la meta de 3 preguntas (sección 5). Las rutas sensibles
   de trading-engine (P1) se declararon el 2026-12-20.
3. Una vez: M8 con M24, y P12.
4. Este intent: P10, sin esperar, y S6 cuando `segundo-plano` esté en `main`.
5. Con datos del piloto: M3 con M23, y S13; mirar S9; M18.
6. Por proyecto, cuando toque: P3, P6, y M7 con M26. M5 con P7, en el borrador `intent/review-md/`.

Sin decidir: M25.
