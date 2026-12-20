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

Veredictos:

- **entra**: vale la pena y no depende de nada.
- **después**: vale la pena, pero depende de otra fila o de una pregunta abierta.
- **ya está**: lo cubre algo vigente.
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

## 1. House rules (`Ranteck/house-rules`)

| # | Idea | Hoy | Veredicto | Motivo |
| --- | --- | --- | --- | --- |
| H1 | Tres niveles de riesgo, según lo que toca el cambio y no quién lo hizo. El archivo de instrucciones de cada proyecto lista sus rutas de riesgo alto | Solo «cambio crítico (dinero, seguridad o pérdida de datos)» en el `CLAUDE.md` global y «lógica crítica» en 6.4 | entra | Es la definición que usan las demás filas. En la fuente, el camino liviano vale solo para autores de una lista de confianza y hay rutas que siempre piden una persona. Doc. 2: esas rutas son, en la fuente, lo que los dueños marcan sensible y todo workflow de CI; el documento suma los archivos de control del agente |
| H2 | Tope de tres rondas de revisión, o de un check que sigue fallando: se frena y se replantea o se escala. Se re-revisa solo el diff nuevo y no se repite un hallazgo ya contestado | Nada escrito: `/code-review`, `pr-review-toolkit` y concilio se suman sin tope | entra | Confirmado en la fuente. `segundo-plano` REQ-5 ya usa «dos rondas» para firmar spec y plan: hay que dejar un solo número. Doc. 2 trae el efecto medido en la fuente: los PRs que pasan en una ronda subieron de 65 % a 78 % y los de cinco o más bajaron de 8,9 % a 1,5 % |
| H3 | Avisar «terminado» con el comando corrido y su salida | 8.2 se lo pide al orquestador; al worker, nada. Las skills de Claude lo piden, pero Codex y Antigravity solo reciben las reglas | entra | Una línea: la otra mitad de 8.2. Doc. 2 (§7.3) manda el «listo» falso a un check (P2) antes que a una regla; la línea sigue haciendo falta para los workers que no corren hooks |
| H4 | Una prohibición que tiene que cumplirse siempre va en un control (permiso, hook o check de CI); la prosa solo la explica | 2 reglas de deny por perfil, más las de auto mode | entra | Confirmado en la fuente. Trae trabajo por máquina (P4). Doc. 2 (§7.3) lo extiende de las prohibiciones a toda falla que se repite (H8) |
| H5 | Ante una duda reversible y de riesgo bajo: decidir, anotar el supuesto y seguir | 9.4 cubre lo que ya está resuelto. `segundo-plano` REQ-7 lo aplica solo en segundo plano | después | Depende de H1 y de la pregunta abierta 1. Extiende 9.4 |
| H6 | Primero los cambios chicos y reversibles | El plan ya pide «Entrega y vuelta atrás» | no entra | No cambia lo que hace un agente: la parte accionable está en el plan |
| H7 | Sacar reglas de estilo, descripciones de carpetas y «pensá bien» | `HOUSE-RULES.md` no tiene nada de eso | no entra | El informe no pudo leer el archivo. Doc. 2 trae el criterio en positivo (H9). Comprobado el 2026-12-20: las reglas tampoco usan mayúsculas de énfasis |
| H8 | Una falla que se repite se arregla en la capa más fuerte que pueda atraparla: un check si la detecta un lint o los tipos, un test si es una regresión, un check de cierre si es un «listo» falso. A una regla, con su porqué, va solo lo que no se ve en el código (doc. 2, §7.3) | H4 lo dice para prohibiciones y 6.3 para regresiones. El resto se decide caso por caso y termina en prosa | entra, junto con H4 | Una regla en lugar de dos. Confirmado en la fuente: lo que el revisor marca una y otra vez se arregla «at the source: in the skill, with a lint rule, or with updates to instructional files». Las once categorías con destino fijo son propuesta del documento: a house rules va el principio |
| H9 | Cada regla dice por qué, y el archivo lleva solo lo que el agente no ve en el código (doc. 2, mecanismo 5) | 19 de las 34 reglas de `HOUSE-RULES.md` llevan `Why:` | ya está | Las 15 que no lo llevan son de porqué evidente (3.3, 5.2, 6.2): agregarlo sería relleno (7.2). Confirmado en la fuente: «every rule says why» |
| H10 | Registro de reglas con id, estado, falla de origen, caso que la valida y modelo al que aplica, del que se generan `CLAUDE.md` y `AGENTS.md`; el agente propone y Denis aprueba (doc. 2, §7.4) | `agent-sync` ya genera `AGENTS.md` y `GEMINI.md` desde `~/.claude/CLAUDE.md`. El origen de cada regla está en el historial de git y en su `Why:`. 9.1 y el concilio piden el OK antes de tocar una regla | no entra | Lo que resuelve ya está; para 34 reglas, un YAML con paso de build es maquinaria (2.2). Propuesta del documento |
| H11 | Tope de líneas con un check que falla: 60 globales y 80 por lenguaje o proyecto (doc. 2, §7.4) | `HOUSE-RULES.md` tiene 216 líneas, el `CLAUDE.md` global 153 y `AI-NATIVE-SDLC.md` 26 | no entra | El documento aclara que Anthropic no publica un número, y en 60 líneas no entra ni un tercio de lo que hay. El tamaño lo ataca M8 |

## 2. Metodología (`CLAUDE.md` global, `AI-NATIVE-SDLC.md`, skill `ai-native-sdlc`)

| # | Idea | Hoy | Veredicto | Motivo |
| --- | --- | --- | --- | --- |
| M1 | Medir antes de bajar una revisión: trailer `Fixes-regression: <sha>` en el commit que arregla algo que llegó a `main`, y tiempo bloqueado esperando a Denis, por proyecto y por nivel | En 60 días, project-supervisor tuvo 1131 commits y 1 revert; house-rules, 21 y 0. Los reverts no muestran las regresiones, porque se arregla hacia adelante | entra, primero | Sin línea de base no se sabe si bajar una revisión empeoró algo. El piloto de `segundo-plano` ya mide preguntas, decisiones revertidas y espera. Doc. 2 (§7.2, fase 0) pide la misma línea de base con 14 días de eventos; su `culprit_sha` es el trailer. La fuente mide el tiempo humano con aprobaciones por PR, comentarios y espera por una persona. Comprobado el 2026-12-20: ningún commit lleva el trailer |
| M2 | Aprobación según el nivel. Bajo: nadie, con lo automático en verde. Medio: Denis. Alto: Denis y un segundo revisor | Plan aprobado siempre, «también para bug fixes chicos», y tres firmas por feature. `segundo-plano` quita las de spec y plan, pero por proyecto | después | Depende de H1 y M1. Es el cambio más grande y toca reglas aprobadas. En Anthropic lo sostienen controles que acá no hay: uso interno previo, flags, canary y guardia. Doc. 2 (§7.7) dice cómo llegar: M11 y M12 |
| M3 | Concilio solo en riesgo alto | Concilio para todo lo que arma el orquestador | después | Lo recomienda el informe, no es práctica de Anthropic. A favor, la cuota: el 2026-12-19 Antigravity no pudo revisar una regla de siete líneas. Depende de H1. Doc. 2 no lo trata; `hallazgos.jsonl` ya guarda qué se hizo con cada hallazgo del concilio (S9), y sirve para decidirlo con datos |
| M4 | Revisor con contexto fresco antes del merge | `/code-review medium` antes de mergear y `pr-review-toolkit` al cierre | ya está | Le falta solo el tope (H2). Doc. 2 (mecanismo 7): en el caso generador-evaluador de la fuente, con un modelo más capaz bastó una pasada del evaluador al final |
| M5 | `REVIEW.md` por repo, con lo que el revisor tiene que mirar | No existe en ningún repo | después | Falta comprobar que el `/code-review` local lo lea. Doc. 2: en la fuente es corto, dice qué mirar cuando cambia cada parte, saltea lockfiles, código generado y lo que ya mira CI, y admite cinco nits como máximo. Las 30 líneas son propuesta del documento |
| M6 | Tag por versión para volver atrás fácil | 0 tags en project-supervisor y house-rules | no entra | Revertir un merge ya es un comando y el plan trae «Cómo deshacer». Vuelve a evaluarse cuando algo se despliegue por versión |
| M7 | Cada regresión se vuelve un caso de eval | 6.3 pide el test de regresión y el cierre anota `causa:` y `cambio:`. No hay evals del harness | después | Sirve para los errores del harness (una decisión mal tomada por un agente), no para los del código. Depende de que M1 junte casos. Doc. 2 (§7.5) da el método: de cada revert, el commit padre, el pedido original y un test que falla con el culpable y pasa con el arreglo; el caso entra solo si discrimina. Usa regresiones de código para evaluar el harness, así que no contradice este motivo. Corrección de «Hoy»: `ai-native-sdlc/evals/run.sh` ya evalúa el comportamiento de esa skill, con ocho sesiones por corrida. Otra fuente de casos, además de M1: los defectos que anota `hallazgo escape` |
| M8 | Podar el harness en cada cambio de modelo (`/doctor prompt-audit`) | La copia de reglas que reciben Codex y Antigravity tiene 408 líneas | entra | Una pasada ahora y una línea en el `CLAUDE.md` global. Falta comprobar que el comando exista en la versión instalada. Doc. 2 (mecanismo 9) suma qué buscar, con el costo que midió la fuente en un benchmark de juguete: rituales de verificación (+23 %), refuerzos del tipo «be extra careful» (+11 %) y delegación obligada de búsquedas (+55 %); se conservan los límites duros y las aprobaciones. La última toca el reparto obligado a subagentes del `CLAUDE.md` global: a revisar en esa pasada. La versión instalada es la 2.1.352; sigue sin comprobarse que traiga el comando |
| M9 | Agregar `claude.dev` a las fuentes de la regla «cómo lo hace Anthropic» | La regla lista tres fuentes y los cinco posts están en una cuarta | entra | `claude.com/blog` enlaza a `claude.dev` (comprobado el 2026-12-19). Doc. 2 saca de `claude.dev` casi todo lo que atribuye al equipo de Claude Code |
| M10 | Lo que sigue siendo de Denis con cualquier nivel: qué se construye, dinero real, secretos, datos irrecuperables, el harness y sus plantillas | `segundo-plano` REQ-6 ya lo fija | ya está | Es la lista del nivel alto de H1: se escribe una vez y REQ-6 la cita. Doc. 2 (§7.7) suma auth, migraciones de datos, workflows de CI y los archivos de control del agente; la fuente, «auth, billing, CI and release workflows, and installers» |
| M11 | Antes de bajar una revisión para un tipo de cambio: asignar el nivel a los commits de los últimos 6 a 12 meses y ver qué habría dejado pasar, y después un período en sombra (cuatro semanas o cien cambios) en el que el nivel se asigna pero Denis sigue leyendo todo (doc. 2, §7.7) | El §5 de este mapa propone lo mismo con las 40 preguntas ya contestadas. Para commits falta la etiqueta: no hay trailers de regresión | después | Depende de H1 y M1. Es el cómo de M2. Confirmado en la fuente: clasificadores probados con datos históricos y un conjunto reservado, corridos sobre los PRs del último año antes de activarlos, y «start strict and loosen with evidence». Los umbrales son propuesta del documento |
| M12 | Corte automático: si en 14 días las regresiones del nivel bajo duplican la línea de base, o una grave nació ahí, ese tipo de cambio vuelve a pedir aprobación por 14 días (doc. 2, §7.7) | No existe | después | Depende de M1 y M2. Con M11 contesta la pregunta abierta 2: qué umbral dice que no sirvió. La fuente dice que todavía no lo tienen y que sus ingenieros lo piden antes de pasar más código a cero humanos; los números son propuesta del documento |
| M13 | Cada falla anotada contesta qué capa debió atraparla y qué no tenía el modelo delante; el arreglo va a esa capa (doc. 2, mecanismo 8) | `ai-native-sdlc` pide `causa:` y `cambio:` debajo de cada falla de `avance.md`, y `hallazgo escape` anota en qué paso pasó de largo un defecto | entra, con H8 | Una línea en la skill: afina `causa:` y le da destino a `cambio:`. Confirmado en la fuente: «we ask what the model didn't have in front of it and put the fix into a CLAUDE.md, a skill or a new check» |
| M14 | Comparar dos versiones del harness o dos modelos con los mismos casos: al menos 30 que discriminen, cinco corridas por lado y un conjunto reservado; con menos, no decidir (doc. 2, §7.6) | La tabla de modelos del `CLAUDE.md` global se armó por criterio y cuota. Lo más parecido es `ai-native-sdlc/evals/run.sh` | después | Depende de que M7 junte 30 casos. Los reverts no alcanzan (uno cada dos meses); los defectos que anota `hallazgo escape` pueden juntarlos antes: 2 en los primeros cuatro días del registro. Una comparación son 300 corridas: no entra en la cuota de Codex ni de Antigravity. El protocolo es propuesta del documento; la fuente da el motivo: semanas de uso interno no vieron una caída que sí mostró una evaluación más amplia |
| M15 | Una skill nueva o cambiada se prueba contra una línea de base, con y sin ella; ninguna skill autogenerada sin esa prueba (doc. 2, mecanismo 13) | `superpowers:writing-skills` exige ver fallar al agente sin la skill antes de escribirla, `skill-creator` está instalada y el `CLAUDE.md` global suma el concilio | ya está | Confirmado en el `SKILL.md` de `skill-creator`: dos subagentes en el mismo turno, uno con la skill y otro sin |
| M16 | Retirar la regla que ninguna falla tocó en 90 días o que, al sacarla, no cambia ningún caso (doc. 2, §7.4) | Nada une reglas con fallas | después | Depende de S8 y M7; hasta entonces la poda es a criterio (M8). Las ablaciones están en el postmortem de abril de 2026; los 90 días son propuesta del documento |
| M17 | La aprobación vale para lo aprobado: se pide de nuevo si cambia la intención o la forma del cambio, y la de un agente nunca cuenta como la de una persona (doc. 2, mecanismo 2) | `AI-NATIVE-SDLC.md` frena lo que se sale del alcance; en el `CLAUDE.md` global, la respuesta de Fable «no reemplaza mi aprobación ni al concilio» | ya está | Confirmado en la fuente. Queda como restricción de M2 y S2 |
| M18 | Cada PR o cierre declara qué se probó, qué riesgo tiene y cómo revertirlo (doc. 2, mecanismo 1) | El plan pide «Entrega y vuelta atrás» y `segundo-plano` REQ-9 un resumen de cierre con cómo revertir (S7). Ningún repo tiene plantilla de PR | después | Depende de H1: «riesgo» es donde se declara el nivel de cada cambio. Confirmado en la fuente: plantilla con «Testing», «Risk» y «How to revert» |
| M19 | Las reglas activas viven en un solo lugar; Notion recibe solo un resumen (doc. 2, §7.1) | Las reglas se escriben en `house-rules` y en los dotfiles, y `agent-sync` las reparte. Notion guarda una página de memorias con decisiones y preferencias para retomar entre asistentes | ya está | Las reglas tienen un solo origen. Sin revisar: si alguna preferencia de esa página repite una regla |
| M20 | Rutina de calendario: registrar cada evento a mano, triage diario de 10 minutos, 45 semanales y 30 mensuales (doc. 2, §7.8) | El cierre de cada intent anota `causa:` y `cambio:`; `metricas` se corre a pedido | no entra | Le suma cerca de dos horas por semana a quien es el cuello de botella. El registro tiene que salir solo de lo que ya se escribe (trailer, `hallazgo`, `responder`) y la revisión dispararse por un umbral (M12), no por fecha. Propuesta del documento |
| M21 | Optimización automática de prompts, GEPA y similares (doc. 2, §7.9) | No se usa | no entra | El propio documento la descarta hasta tener 100 casos y un conjunto reservado: unas 3.000 corridas por optimización |
| M22 | Decenas de prototipos por feature, elegidos por uso interno (doc. 2, mecanismo 6) | No aplica | no entra | Pide usuarios internos que elijan y cuota para tirar la mayoría. Sale de entrevistas que no se abrieron |

## 3. Project supervisor (skills `supervisar` y `orquestar`, panel `supervisar-orca`)

| # | Idea | Hoy | Veredicto | Motivo |
| --- | --- | --- | --- | --- |
| S1 | Cada `pregunta:` lleva su nivel, si es reversible, la opción por defecto, qué trabajo frena y hasta cuándo espera | Lleva opciones, contexto y resumen (`supervisar/skills/supervisar/SKILL.md:166`). `respuestas.jsonl` guarda canal e id | entra | Es el dato del que salen S2, S4 y M1. Doc. 2 (§7.2, fase 5) pide lo mismo: cada escalación con su nivel y sus minutos bloqueados |
| S2 | Quién contesta según el nivel. Bajo: el supervisor, con la opción por defecto, y queda anotado. Medio: en tanda. Alto: aviso al celular, y frena solo ese hilo | El supervisor contesta solo lo que resuelven sus reglas (canal `reglas`); el resto va a Denis, una por una. Telegram ya entrega botones | después | Depende de S1 y M1. `supervisar/intent/intent.md` deja fuera de alcance «Que el supervisor actúe por su cuenta fuera de lo que ya resuelven las reglas»: pide una enmienda, o escribirlo como regla. Doc. 2 (§7.3, fase 5) va por el segundo camino: lo de nivel bajo se resuelve con una regla escrita del supervisor. Hoy esas reglas son una lista en prosa (`SKILL.md:46`) |
| S3 | Una pregunta sin respuesta toma su opción por defecto al vencer | No existe. `AI-NATIVE-SDLC.md`: «Nunca tomes el silencio como aprobación» | no entra, salvo decisión | Cabría solo en el nivel bajo y nunca para intent, spec o plan (pregunta abierta 4) |
| S4 | Tiempo bloqueado por nivel en el panel | `intent/observabilidad-panel` (borrador) lo pide sin nivel | entra | Se agrega «por nivel» a ese intent; no es una feature nueva |
| S5 | No sumar un supervisor que revise cada paso | El supervisor ve resultados y preguntas, y el vigía no usa IA | ya está | Queda como restricción. En la fuente, un revisor por llamada sumó cerca de 89 % de costo sin mejorar la precisión. Doc. 2 lo repite como anti-patrón, con la misma cifra |
| S6 | Contar regresiones y espera por proyecto y por nivel | `traza` y `metricas` existen y no cuentan por nivel | entra | La parte de M1 que vive acá. Doc. 2 (§7.8) pide las mismas dos cuentas, por nivel |
| S7 | Resumen de cierre con lo que decidió el agente y cómo revertirlo | `segundo-plano` REQ-9 | ya está | Doc. 2 (mecanismo 10) suma una práctica confirmada en la fuente: para entender una parte del código, pedir un explainer de esa porción en vez de leer el diff línea por línea |
| S8 | Un registro único de fallas (revert, arreglo posterior, hallazgo de revisión, escalación, bloqueo, check fallido) con categoría, nivel, modelo, versión de las reglas y commit culpable (doc. 2, §7.2) | Tres registros: `hallazgos.jsonl` (34 revisiones, 177 hallazgos y 2 defectos que pasaron de largo, desde el 2026-12-17), `respuestas.jsonl` (43) y la telemetría que lee `traza` (modelo, esfuerzo, tokens, costo y esperas). Los dos primeros son por repo y solo project-supervisor tiene datos. Faltan categoría, nivel, versión de las reglas y commit culpable | entra, solo los campos | Nivel y commit culpable ya son S1, S6 y M1; se suman la categoría de la falla (las capas de H8) y la versión de las reglas. Un repo nuevo con SQLite duplicaría lo que hay (1.1). Lo único que daría y hoy falta es una vista que junte todos los repos; sin comprobar si `metricas` puede darla. Propuesta del documento |
| S9 | Medir el ruido de cada revisor: anotar qué se hizo con cada hallazgo y contar los útiles sobre el total (doc. 2, mecanismo 3) | `hallazgo` ya guarda, por paso (`concilio`, `adversario`, `revision`, `fable`, `prueba-final`) y por revisor, severidad y desenlace (`aplicado`, `riesgo`, `descartado`), y `metricas` lo lee | ya está | Falta mirarlo: es el dato para contestar la pregunta abierta 3 (M3). Primer corte, con cuatro días de registro: 139 de 179 desenlaces fueron `aplicado`, 27 `riesgo` y 13 `descartado`; todavía es poco para decidir. Confirmado en la fuente, que usa cuatro desenlaces y además corre el revisor sobre PRs limpios |
| S10 | Clasificador propio de nivel: rutas que siempre piden una persona y, para el resto, un modelo que contesta si el cambio necesita un humano (doc. 2, §7.7) | No existe. Este mapa deja el nivel en H1 y P1, confirmado por el revisor (P5) | después | Depende de M11: el período en sombra dice si alcanza con que el agente declare el nivel. Es un programa nuevo, con costo por cambio. De la fuente queda el hallazgo: describir el sistema y preguntarle al modelo le ganó a un árbol de decisión que marcaba de más (P7) |
| S11 | Telemetría con OpenTelemetry hacia un Langfuse propio (doc. 2, §7.1) | `traza` ya lee telemetría OTel de `~/.local/state/supervisar/otel` y `supervisar/langfuse/` trae un Langfuse local a demanda | ya está | Sin comprobar: si está levantado |
| S12 | En corridas desatendidas, un canal para que el agente reporte problemas de la tarea o del entorno: un archivo que falta, una credencial que no anda, una herramienta que falla sin error (doc. 2, mecanismo 9) | La plantilla del informe de `turno-noche` tiene «Para el usuario» (decisiones, borradores, desvíos, revisiones pendientes) y ningún apartado para eso. Sin revisar: el resto de la skill | entra | Una línea en la plantilla. Confirmado en la fuente: esos reportes muestran problemas del harness que de otro modo no se ven |

## 4. Por proyecto (no son reglas)

| # | Idea | Hoy | Veredicto | Motivo |
| --- | --- | --- | --- | --- |
| P1 | Rutas de riesgo alto de cada repo, en su archivo de instrucciones | No existen | entra | Es el dato de H1. Empezar por trading-engine y project-supervisor. Doc. 2: junto con las rutas va una descripción corta del sistema (P7) |
| P2 | Hook de Stop que corre `scripts/check.sh`, con deny de edición sobre hooks, settings y el script | Los hooks de Stop corren `impeccable` y el de Orca | después | En la fuente corre solo en sesiones remotas; acá el equivalente son las desatendidas. Probar en un repo. Doc. 2 (§7.4) suma un hook `PreToolUse` que bloquea la edición de esos archivos. Comprobado el 2026-12-20: ningún deny ni hook los protege hoy |
| P3 | Skill `verify` por proyecto, que corre el sistema de verdad | No existe en ningún proyecto | después | Solo donde hay algo que correr (trading-engine, flock-validate, el panel), proyecto por proyecto |
| P4 | Pasar a deny los «nunca» que tienen que cumplirse | 2 reglas de deny por perfil | entra | Sale de H4: relevar los «nunca» de las reglas y elegir cuáles. Doc. 2 (§7.3): lo irreversible (secretos, borrados, force-push) va a deny y hook, nunca solo a regla |
| P5 | Claude Approvals, el clasificador de Anthropic como producto | No instalado | no entra | Corre solo en planes Team o Enterprise. El nivel lo fija H1 y lo confirma el revisor. Doc. 2 propone un clasificador propio (S10) |
| P6 | Plantillas de Python y TypeScript con todo lo anterior | No están en esta máquina | sin decidir | Pregunta abierta 5. Doc. 2 vuelve a nombrar la plantilla sin decir dónde está |
| P7 | Descripción del sistema en el archivo de instrucciones de cada repo: qué producto es, dónde está el riesgo y dónde arreglar sale caro (doc. 2, mecanismo 2) | Por búsqueda de palabras, solo el de trading-engine habla de riesgo; el de project-supervisor, no | entra, con P1 | Es lo que lee quien asigna el nivel, agente o revisor. Confirmado en la fuente: «what kind of product it is, where the risks are, and where we feel the cost of fixing is high» |
| P8 | Hook `post-commit` que detecta los reverts y los registra solo (doc. 2, §7.1 y §7.8) | Ningún repo lo tiene | no entra | Acá casi todo se arregla hacia adelante (M1): un hook que solo ve «This reverts commit» no vería casi nada. El trailer de M1 captura los dos casos |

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

Del doc. 2, sin esa pasada (lectura de quien lo sumó al mapa):

- **Otro problema:** el doc. 2 no trata la revisión por riesgo sino cómo aprende el harness de sus
  fallas. Lo que le sirve a este intent es la calibración (M11, M12) y el registro (S8, S9). Los
  casos de eval, la comparación de versiones y el retiro de reglas por datos (M7, M14, M16) exceden
  su alcance: si se hacen, es otro intent.
- **Buena parte ya existe:** de sus 23 ideas nuevas, 6 ya están. El supervisor ya registra
  hallazgos, desenlaces y defectos que pasaron de largo; falta mirarlos (S9) y sumar campos (S8).
- **Costo en atención y en cuota:** la rutina del documento le suma tiempo a Denis (M20), y lo que
  pide muchas corridas (M14, M21) no entra en los planes de Codex y Antigravity.

## 6. Orden propuesto
1. Sin dependencias: H2, H3, H4 con H8, M8, M9, M13 y S12.
2. La definición: H1, P1 y P7; después P4 y M18.
3. El dato y la medición: S1, S6, S4, S8 y M1; mirar S9.
4. Con la medición en la mano: M11 y M12, y recién después M2 y S10; M3, S2 y H5.
5. Por proyecto, cuando toque: P2, P3, M5 y M7.
6. Con los casos que junte M7: M14 y M16.
