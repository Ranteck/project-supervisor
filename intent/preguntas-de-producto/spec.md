# Spec: preguntas de producto sin opción recomendada (desde intent.md 2026-12-30)
Estado: borrador

Es una prueba. Vale en foco y en segundo plano, para orquestadores y supervisor.

## Qué es una pregunta de producto
Las que cumplen las dos:
1. Sus opciones son formas distintas de que el producto se comporte o se vea, o de a quién sirve: algo que quien lo
   usa notaría.
2. Ningún dato, medición o costo que el agente pueda conseguir la decide: depende de lo que Denis prefiere.

No lo son: aprobar o enmendar un artefacto, un freno, hacer algo ahora, después o nunca, cómo se construye o se
prueba, dejar o sacar una herramienta, cuota, limpieza, confirmar una prueba. Ante la duda, no lo es y sigue como hoy.

## Requisitos
- REQ-1 MUST: una pregunta de producto llega sin ninguna marca ni frase que diga cuál prefiere el agente, tampoco en
  el resumen o el contexto. Origen: Resultado, «llegan sin marca».
- REQ-2 MUST: cada opción trae su mejor argumento, y opción y argumento se leen enteros en el botón de cada canal.
  Origen: Resultado, «el mejor argumento de cada opción».
- REQ-3 MUST: el orden lo sortea un programa, no el agente. Origen: Resultado, «un orden que no delata la preferida».
- REQ-4 MUST: el agente declara su preferida antes de que la pregunta salga. Queda en un registro local que ningún
  canal muestra y que no se puede cambiar después. Sin preferida, la pregunta no sale. Origen: Resultado, «anotada
  antes de preguntar».
- REQ-5 MUST: si Denis pregunta qué haría el agente, se lo dice con el motivo. Origen: Resultado, «se lo dice».
- REQ-6 MUST: las demás preguntas siguen con su recomendada, y no se pregunta nada que hoy decida el agente; en
  segundo plano, las dudas tardías tampoco. Origen: Resultado, «siguen con su recomendada»; Restricciones, «No suma
  preguntas».
- REQ-7 MUST: en una tanda, «todas las recomendadas» no contesta las de producto, que siguen abiertas. Cambia el REQ-4
  de `intent/archivo/segundo-plano/spec.md`. Origen: Restricciones, «Cambia el REQ-4 aprobado».
- REQ-8 MUST: a las 20 preguntas de producto contestadas en project-supervisor, un programa da el resultado y avisa
  solo; Denis lo recibe con la decisión de abajo. Origen: Resultado, «a las 20 preguntas».

## Cómo se decide
Cuenta la primera respuesta de Denis a cada pregunta; un texto libre no cuenta como elegir la preferida, igual que en
la base.

| Medida | Hoy | A las 20 |
| --- | --- | --- |
| Eligió la preferida | 12 de 16 (75 %) | 11 o menos: bajó. 15 o más: no bajó, se saca. De 12 a 14: no se distingue del azar, decide Denis |
| Contestó con texto libre o hubo que repreguntar | 2 de 16 (12 %) | 6 o más: le lleva más vueltas, se saca aunque lo otro haya bajado |

El 81 % del intent mezcla todo tipo de preguntas. La base de acá son las 16 que dos lectores, sin ver marca ni
respuesta, coincidieron en que eran de producto, sobre 357 del 16 al 30 de diciembre. También se informa cuántas veces
eligió la primera opción, para separar el lugar de la preferencia.

**Cómo se saca:** se revierten la regla y el programa, y las de producto vuelven a llevar recomendada. El resultado
queda en `avance.md`. No hay nada que deshacer en el panel, el bot ni Telegram.

## Escenarios
- (REQ-1 a REQ-4) GIVEN dos formas de mostrar una lista y un agente que prefiere una · WHEN pregunta · THEN Denis ve las
  dos con su argumento, sin marca y en orden sorteado, y el registro ya tenía la preferida.
- (REQ-4) GIVEN una pregunta de producto sin preferida declarada · WHEN el agente la manda · THEN no sale y dice qué falta.
- (REQ-2) GIVEN una opción que no entra en el botón · WHEN el agente la manda · THEN no sale y dice cuál acortar.
- (REQ-5) GIVEN esa pregunta abierta · WHEN Denis contesta «¿vos qué harías?» · THEN recibe la preferida y el motivo, y la
  pregunta sigue abierta.
- (REQ-6) GIVEN una duda sobre cómo guardar un dato · WHEN aparece · THEN la decide el agente o sale con recomendada, como hoy.
- (REQ-7) GIVEN una tanda con tres técnicas y una de producto · WHEN Denis dice «todas las recomendadas» · THEN se
  contestan tres y se le dice que falta una.
- (REQ-8) GIVEN 19 contestadas · WHEN contesta otra · THEN sale el resultado con las medidas y qué corresponde.

## Enfoques
- **Un programa arma la pregunta (elegido):** sortea, anota la preferida y manda. No depende de que el agente se acuerde.
- **Solo la regla escrita, con orden alfabético:** menos código, pero el agente redacta y ordena, y nada asegura que anote
  antes.
- **La preferida dentro del mensaje:** sin archivo nuevo, pero puede verse en un canal antes de contestar.

## Concerns
- **Puede no servir:** nadie probó este remedio. Que baje tampoco prueba que Denis decida mejor, solo que sigue menos al
  agente.
- **Son pocas:** con 20, solo se ve una baja grande. Si de verdad pasara de 75 % a 60 %, esta prueba lo vería 4 de cada 10
  veces.
- **Puede tardar:** hubo unas 18 en dos semanas y casi ninguna en los últimos cuatro días. Propuesta: si al 2027-02-15 no
  llegó a 20, se decide con lo que haya.
- **El criterio no es exacto:** con él, dos lectores coincidieron en 16 de 35 posibles. Una de producto puede salir con
  marca, como hoy; al cerrar se cuentan esas.
