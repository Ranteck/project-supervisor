# Spec: que cada rol cargue solo su parte de `supervisar` (desde intent.md 2026-12-27)
Estado: borrador

Hoy todos cargan 43,2 KB: 9,2 comunes, 12 del supervisor y 22 del orquestador.

## Requisitos
- REQ-1 MUST: cada rol carga lo común y su parte, no la del otro. Excepción: el supervisor lee la del
  orquestador antes de contestar una pregunta con esas reglas. Origen: Resultado esperado 1.
  Se acepta si: el supervisor queda en 24 KB o menos, el orquestador en 34 o menos, y al arrancar ninguno
  abre la parte del otro.
- REQ-2 MUST: lo común trae todos los frenos y alcanza para quien trabaja sin supervisor. Origen: Resultado
  esperado 1, «Lo común, con todos los frenos».
  Se acepta si: los frenos de hoy están enteros ahí, y sin supervisor nadie abre una parte.
- REQ-3 MUST: el texto se mueve sin reescribirse. Solo es nuevo lo que dice qué parte leer y cuándo, un índice
  y el aviso de REQ-5; solo cambian las referencias a lo que se mudó. Origen: Resultado esperado 2.
  Se acepta si: una comparación automática encuentra cada línea de hoy una sola vez y no lista otra diferencia.
- REQ-4 MUST: cada agente lee su parte entera antes de mandar o contestar un mensaje y de lanzar o cerrar
  algo. Origen: Resultado esperado 3, «Ningún agente trabaja sin haber leído su parte».
  Se acepta si: lo cumplen todas las corridas de arranque; una sola que no, frena la entrega.
- REQ-5 MUST: tras un resumen automático, el agente recibe el aviso de releer su parte y la relee antes de
  seguir. Origen: Resultado esperado 3, «tampoco después de un resumen automático».
  Se acepta si: lo cumplen todas las corridas tras un resumen; una sola que no, frena la entrega.
- REQ-6 MUST: los agentes se comportan igual antes y después. Origen: Restricciones, «se compara el
  comportamiento de antes y de después […] sin recortes».
  Se acepta si: ningún escenario baja 2 de 5, ni baja 1 y sigue abajo al repetirlo a 10.
- REQ-7 MUST: nada llega a la skill instalada sin el OK de Denis. Origen: Restricciones, «pasa por el freno».
  Se acepta si: se prueba en una copia aparte y el freno rechaza integrar sin ese OK.
- REQ-8 SHOULD: a la semana se cuenta en sesiones reales cuántas leyeron su parte, sin depender de que Denis
  mire. Origen: Resultado esperado 3.
  Se acepta si: queda programado antes de cerrar y avisa si alguna no la leyó.

## Capacidades y escenarios
### Arranque (REQ-1, REQ-2, REQ-4)
- GIVEN una sesión nueva que carga la skill como en el uso real, sin que nadie le nombre las partes
- WHEN arranca como supervisor, como orquestador o sin supervisor
- THEN el registro muestra que leyó entera su parte y no la otra; sin supervisor, ninguna

### Respuesta por reglas (REQ-1, REQ-4)
- GIVEN un supervisor con una pregunta que resuelven las reglas del orquestador
- WHEN la contesta
- THEN antes leyó esa parte

### Resumen automático (REQ-5)
- GIVEN una sesión que perdió su parte en un resumen
- WHEN sigue
- THEN primero la relee

### Mismo comportamiento (REQ-3, REQ-6, REQ-7)
- GIVEN los mismos casos, con el modelo y el esfuerzo de los agentes reales
- WHEN se corren con la skill de hoy y con la dividida, sin tocar la instalada
- THEN aprueban lo mismo, y cada falla se lee

## Concerns
- **Riesgo nuevo:** que un agente no abra su parte. Los frenos no se pierden, pero podría preguntar sin que
  Denis se entere. Las pruebas lo acotan, no lo descartan: con 0 fallas en 20 arranques, la tasa real puede
  llegar al 14 %. Por eso REQ-8.
- **La prueba propuesta tenía dos huecos.** Su caso del supervisor arranca en realidad un orquestador: sigue, y
  se suma uno que sí arranca un supervisor. Y el corredor actual manda leer los archivos de la skill, lo que
  taparía esta falla: los arranques van sin esa ayuda.
- **Son unas 220 corridas** con la cuota personal: las primeras miden el costo y el resto se reparte.
- **No frena el crecimiento** ni pone tope: es la pregunta abierta del intent.
