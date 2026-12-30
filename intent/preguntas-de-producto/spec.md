# Spec: preguntas de producto sin opción recomendada (desde intent.md 2026-12-30)
Estado: borrador

Es una prueba de 20 preguntas. Vale para orquestadores y supervisor, en foco y en segundo plano. `tests-tocados`, que
el intent pedía esperar, ya está en `main`.

## Qué es una pregunta de producto
La que cumple las dos:
1. Sus opciones son formas distintas de que el producto se comporte o se vea, o de a quién sirve: algo que quien lo usa
   notaría.
2. Ningún dato, medición o costo que el agente pueda conseguir la decide: depende de lo que Denis prefiere.

- **Lo son:** qué trabajos muestra el panel; si ante la duda conviene avisar de más o que algo se escape.
- **No lo son:** aprobar o enmendar un artefacto; un freno; si los agentes hacen algo ahora, después o nunca; cómo se
  construye o se prueba; dejar o sacar una herramienta; cuota, limpieza o confirmar una prueba.
- **Ante la duda,** no lo es y sigue como hoy.

Una pregunta que cumple las dos va sin marca aunque sea fácil de deshacer (ver Concerns).

## Requisitos
- REQ-1 MUST: llega sin marca ni frase que diga cuál prefiere el agente, tampoco en el resumen o el contexto. Origen:
  Resultado, «llegan sin marca».
- REQ-2 MUST: cada opción trae su mejor argumento, y las dos cosas entran sin cortarse en el texto que se le manda a
  cada canal. Origen: Resultado, «el mejor argumento de cada opción».
- REQ-3 MUST: el orden lo sortea un programa. Origen: Resultado, «un orden que no delata la preferida».
- REQ-4 MUST: antes de que salga, el agente declara su preferida y el motivo. Quedan en un registro local que ningún
  canal muestra y que el programa no pisa. Sin eso, no sale. Origen: Resultado, «anotada antes de preguntar».
- REQ-5 MUST: si Denis pregunta qué haría el agente, se lo dice con el motivo, en una repregunta con las mismas
  opciones. Origen: Resultado, «se lo dice».
- REQ-6 MUST: una repregunta o un reenvío de la misma decisión conserva orden y preferida, y cuenta una sola vez,
  también tras un traspaso. Origen: Resultado, «Medida».
- REQ-7 MUST: las demás siguen con su recomendada, y no se pregunta nada que hoy decida el agente. Origen: Resultado,
  «siguen con su recomendada»; Restricciones, «No suma preguntas».
- REQ-8 MUST: «todas las recomendadas» no contesta las de producto, y se le dice cuántas faltan. Cambia el REQ-4 de
  `intent/archivo/segundo-plano/spec.md`. Origen: Restricciones, «Cambia el REQ-4 aprobado».
- REQ-9 MUST: el control que frena una pregunta escrita en la pestaña y sin mandar indica también este camino para las de
  producto. Origen: Resultado, «llegan sin marca».
- REQ-10 MUST: a las 20 contestadas en project-supervisor, Denis recibe el resultado sin pedirlo. Origen: Resultado, «a
  las 20 preguntas de producto».

## Cómo se decide
Se queda solo si se cumplen las tres; si no, se saca. Cuenta la primera respuesta a cada pregunta, y un texto libre no
es elegir la preferida, igual que en la base.

| Medida | Hoy | Para quedarse, sobre 20 | Si no |
| --- | --- | --- | --- |
| Eligió la preferida | 12 de 15 (80 %) | 12 o menos | no bajó lo suficiente |
| Eligió la primera | 11 de 15 | 14 o menos | elige por el lugar: la preferida bajó solo por el sorteo |
| Contestó con texto, repreguntó o cambió la respuesta | 2 de 15 | 5 o menos | le lleva más vueltas |

La base son las 15 que dos lectores, sin ver marca ni respuesta, dieron por producto, sobre 357 del 16 al 30 de diciembre.
Si al 2027-02-15 no llegó a 20, Denis decide con lo que haya, sin aplicar la tabla.

**Cómo se saca:** se revierten la regla y el programa, y las de producto vuelven a llevar recomendada. El resultado queda
en `avance.md`. El panel, el bot y Telegram no cambian en ningún caso.

## Escenarios
- (REQ-1 a REQ-4) GIVEN dos formas de mostrar una lista y un agente que prefiere una · WHEN pregunta · THEN Denis ve las
  dos con su argumento, sin marca y en orden sorteado, y la preferida ya estaba registrada.
- (REQ-2, REQ-4) GIVEN una pregunta sin preferida, o con una opción que no entra · WHEN el agente la manda · THEN no sale
  y dice qué corregir.
- (REQ-5, REQ-6) GIVEN una pregunta abierta · WHEN Denis contesta «¿vos qué harías?» · THEN recibe las mismas opciones en
  el mismo orden, con la preferida y el motivo, y las dos cuentan como una.
- (REQ-7) GIVEN una duda sobre cómo guardar un dato · WHEN aparece · THEN la decide el agente o sale con recomendada.
- (REQ-8) GIVEN una tanda con tres técnicas y una de producto · WHEN Denis dice «todas las recomendadas» · THEN se
  contestan tres y se le dice que falta una.
- (REQ-9) GIVEN una de producto escrita en la pestaña y sin mandar · WHEN el control la frena · THEN el agente la manda
  sorteada y registrada.
- (REQ-10) GIVEN 19 contestadas · WHEN contesta otra · THEN le llega el resultado con las tres medidas y si se queda.

## Enfoques
- **Un programa arma y manda la pregunta (elegido):** sortea y registra sin depender de que el agente se acuerde.
- **Solo la regla escrita, con orden alfabético:** menos código, pero el agente redacta y ordena, y nada asegura que
  anote antes.
- **La preferida dentro del mensaje:** sin archivo nuevo, pero puede verse antes de contestar.

## Concerns
- **Fáciles de deshacer:** el intent dice que esas siguen con recomendada. Casi todas las de cómo se ve el panel lo son, y
  dejarlas afuera vaciaría la prueba. Este spec las incluye y espera la respuesta de Denis.
- **Puede no servir:** nadie probó este remedio. Que baje dice que Denis sigue menos al agente, no que decida mejor.
- **Son pocas:** si de verdad pasara de 80 % a 60 %, esta prueba lo vería unas 6 de cada 10 veces.
- **El criterio no es exacto:** los dos lectores coincidieron en 15 de 34 posibles. Alguna de producto saldrá con marca,
  como hoy; al cerrar se cuentan.
- **Botones de Telegram:** en el celular pueden mostrar menos texto que el mandado. Hoy no se usa.
