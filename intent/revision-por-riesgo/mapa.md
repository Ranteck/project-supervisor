# Mapa: qué va en cada lugar (anexo de `intent.md`)
Estado: borrador · 2026-12-20

Cada idea del informe «Cómo Anthropic larga más código sin que la revisión humana sea el cuello de
botella, y qué cambiar en tu harness» (2026-12-19), con su destino, lo que hay hoy y si vale la pena.
Los veredictos son la recomendación de quien armó el mapa; decide Denis.

- **entra**: vale la pena y no depende de nada.
- **después**: vale la pena, pero depende de otra fila o de una pregunta abierta.
- **ya está**: lo cubre algo vigente.
- **no entra**: no aplica o no cambia nada.

## Fuentes
Los cinco posts que cita el informe, abiertos y contrastados el 2026-12-19:

- https://claude.dev/blog/solving-code-review-at-anthropic/
- https://claude.dev/blog/our-prs-doubled-every-45-days/
- https://claude.dev/blog/rethinking-claude-code-best-practices/
- https://claude.dev/blog/unhobbling-agent-harnesses/
- https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/

Sin confirmar en ellos: los autores, el PR de «más de 50 rondas», el año en que auto mode pasó a
ser el default y que los niveles estén calibrados contra incidentes.

## 1. House rules (`Ranteck/house-rules`)

| # | Idea | Hoy | Veredicto | Motivo |
| --- | --- | --- | --- | --- |
| H1 | Tres niveles de riesgo, según lo que toca el cambio y no quién lo hizo. El archivo de instrucciones de cada proyecto lista sus rutas de riesgo alto | Solo «cambio crítico (dinero, seguridad o pérdida de datos)» en el `CLAUDE.md` global y «lógica crítica» en 6.4 | entra | Es la definición que usan las demás filas. En la fuente, el camino liviano vale solo para autores de una lista de confianza y hay rutas que siempre piden una persona |
| H2 | Tope de tres rondas de revisión, o de un check que sigue fallando: se frena y se replantea o se escala. Se re-revisa solo el diff nuevo y no se repite un hallazgo ya contestado | Nada escrito: `/code-review`, `pr-review-toolkit` y concilio se suman sin tope | entra | Confirmado en la fuente. `segundo-plano` REQ-5 ya usa «dos rondas» para firmar spec y plan: hay que dejar un solo número |
| H3 | Avisar «terminado» con el comando corrido y su salida | 8.2 se lo pide al orquestador; al worker, nada. Las skills de Claude lo piden, pero Codex y Antigravity solo reciben las reglas | entra | Una línea: la otra mitad de 8.2 |
| H4 | Una prohibición que tiene que cumplirse siempre va en un control (permiso, hook o check de CI); la prosa solo la explica | 2 reglas de deny por perfil, más las de auto mode | entra | Confirmado en la fuente. Trae trabajo por máquina (P4) |
| H5 | Ante una duda reversible y de riesgo bajo: decidir, anotar el supuesto y seguir | 9.4 cubre lo que ya está resuelto. `segundo-plano` REQ-7 lo aplica solo en segundo plano | después | Depende de H1 y de la pregunta abierta 1. Extiende 9.4 |
| H6 | Primero los cambios chicos y reversibles | El plan ya pide «Entrega y vuelta atrás» | no entra | No cambia lo que hace un agente: la parte accionable está en el plan |
| H7 | Sacar reglas de estilo, descripciones de carpetas y «pensá bien» | `HOUSE-RULES.md` no tiene nada de eso | no entra | El informe no pudo leer el archivo |

## 2. Metodología (`CLAUDE.md` global, `AI-NATIVE-SDLC.md`, skill `ai-native-sdlc`)

| # | Idea | Hoy | Veredicto | Motivo |
| --- | --- | --- | --- | --- |
| M1 | Medir antes de bajar una revisión: trailer `Fixes-regression: <sha>` en el commit que arregla algo que llegó a `main`, y tiempo bloqueado esperando a Denis, por proyecto y por nivel | En 60 días, project-supervisor tuvo 1131 commits y 1 revert; house-rules, 21 y 0. Los reverts no muestran las regresiones, porque se arregla hacia adelante | entra, primero | Sin línea de base no se sabe si bajar una revisión empeoró algo. El piloto de `segundo-plano` ya mide preguntas, decisiones revertidas y espera |
| M2 | Aprobación según el nivel. Bajo: nadie, con lo automático en verde. Medio: Denis. Alto: Denis y un segundo revisor | Plan aprobado siempre, «también para bug fixes chicos», y tres firmas por feature. `segundo-plano` quita las de spec y plan, pero por proyecto | después | Depende de H1 y M1. Es el cambio más grande y toca reglas aprobadas. En Anthropic lo sostienen controles que acá no hay: uso interno previo, flags, canary y guardia |
| M3 | Concilio solo en riesgo alto | Concilio para todo lo que arma el orquestador | después | Lo recomienda el informe, no es práctica de Anthropic. A favor, la cuota: el 2026-12-19 Antigravity no pudo revisar una regla de siete líneas. Depende de H1 |
| M4 | Revisor con contexto fresco antes del merge | `/code-review medium` antes de mergear y `pr-review-toolkit` al cierre | ya está | Le falta solo el tope (H2) |
| M5 | `REVIEW.md` por repo, con lo que el revisor tiene que mirar | No existe en ningún repo | después | Falta comprobar que el `/code-review` local lo lea |
| M6 | Tag por versión para volver atrás fácil | 0 tags en project-supervisor y house-rules | no entra | Revertir un merge ya es un comando y el plan trae «Cómo deshacer». Vuelve a evaluarse cuando algo se despliegue por versión |
| M7 | Cada regresión se vuelve un caso de eval | 6.3 pide el test de regresión y el cierre anota `causa:` y `cambio:`. No hay evals del harness | después | Sirve para los errores del harness (una decisión mal tomada por un agente), no para los del código. Depende de que M1 junte casos |
| M8 | Podar el harness en cada cambio de modelo (`/doctor prompt-audit`) | La copia de reglas que reciben Codex y Antigravity tiene 408 líneas | entra | Una pasada ahora y una línea en el `CLAUDE.md` global. Falta comprobar que el comando exista en la versión instalada |
| M9 | Agregar `claude.dev` a las fuentes de la regla «cómo lo hace Anthropic» | La regla lista tres fuentes y los cinco posts están en una cuarta | entra | `claude.com/blog` enlaza a `claude.dev` (comprobado el 2026-12-19) |
| M10 | Lo que sigue siendo de Denis con cualquier nivel: qué se construye, dinero real, secretos, datos irrecuperables, el harness y sus plantillas | `segundo-plano` REQ-6 ya lo fija | ya está | Es la lista del nivel alto de H1: se escribe una vez y REQ-6 la cita |

## 3. Project supervisor (skills `supervisar` y `orquestar`, panel `supervisar-orca`)

| # | Idea | Hoy | Veredicto | Motivo |
| --- | --- | --- | --- | --- |
| S1 | Cada `pregunta:` lleva su nivel, si es reversible, la opción por defecto, qué trabajo frena y hasta cuándo espera | Lleva opciones, contexto y resumen (`supervisar/skills/supervisar/SKILL.md:166`). `respuestas.jsonl` guarda canal e id | entra | Es el dato del que salen S2, S4 y M1 |
| S2 | Quién contesta según el nivel. Bajo: el supervisor, con la opción por defecto, y queda anotado. Medio: en tanda. Alto: aviso al celular, y frena solo ese hilo | El supervisor contesta solo lo que resuelven sus reglas (canal `reglas`); el resto va a Denis, una por una. Telegram ya entrega botones | después | Depende de S1 y M1. `supervisar/intent/intent.md` deja fuera de alcance «Que el supervisor actúe por su cuenta fuera de lo que ya resuelven las reglas»: pide una enmienda, o escribirlo como regla |
| S3 | Una pregunta sin respuesta toma su opción por defecto al vencer | No existe. `AI-NATIVE-SDLC.md`: «Nunca tomes el silencio como aprobación» | no entra, salvo decisión | Cabría solo en el nivel bajo y nunca para intent, spec o plan (pregunta abierta 4) |
| S4 | Tiempo bloqueado por nivel en el panel | `intent/observabilidad-panel` (borrador) lo pide sin nivel | entra | Se agrega «por nivel» a ese intent; no es una feature nueva |
| S5 | No sumar un supervisor que revise cada paso | El supervisor ve resultados y preguntas, y el vigía no usa IA | ya está | Queda como restricción. En la fuente, un revisor por llamada sumó cerca de 89 % de costo sin mejorar la precisión |
| S6 | Contar regresiones y espera por proyecto y por nivel | `traza` y `metricas` existen y no cuentan por nivel | entra | La parte de M1 que vive acá |
| S7 | Resumen de cierre con lo que decidió el agente y cómo revertirlo | `segundo-plano` REQ-9 | ya está | — |

## 4. Por proyecto (no son reglas)

| # | Idea | Hoy | Veredicto | Motivo |
| --- | --- | --- | --- | --- |
| P1 | Rutas de riesgo alto de cada repo, en su archivo de instrucciones | No existen | entra | Es el dato de H1. Empezar por trading-engine y project-supervisor |
| P2 | Hook de Stop que corre `scripts/check.sh`, con deny de edición sobre hooks, settings y el script | Los hooks de Stop corren `impeccable` y el de Orca | después | En la fuente corre solo en sesiones remotas; acá el equivalente son las desatendidas. Probar en un repo |
| P3 | Skill `verify` por proyecto, que corre el sistema de verdad | No existe en ningún proyecto | después | Solo donde hay algo que correr (trading-engine, flock-validate, el panel), proyecto por proyecto |
| P4 | Pasar a deny los «nunca» que tienen que cumplirse | 2 reglas de deny por perfil | entra | Sale de H4: relevar los «nunca» de las reglas y elegir cuáles |
| P5 | Claude Approvals, el clasificador de Anthropic como producto | No instalado | no entra | Corre solo en planes Team o Enterprise. El nivel lo fija H1 y lo confirma el revisor |
| P6 | Plantillas de Python y TypeScript con todo lo anterior | No están en esta máquina | sin decidir | Pregunta abierta 5 |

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

## 6. Orden propuesto
1. Sin dependencias: H2, H3, H4, M8 y M9.
2. La definición: H1 y P1; después P4.
3. El dato y la medición: S1, S6, S4 y M1.
4. Con la medición en la mano: M2, M3, S2 y H5.
5. Por proyecto, cuando toque: P2, P3, M5 y M7.
