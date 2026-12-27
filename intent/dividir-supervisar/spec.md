# Spec: que cada rol cargue solo su parte de `supervisar` (desde intent.md 2026-12-27)
Estado: aceptado

Hoy todos cargan 43,2 KB: 9,2 comunes, 12 del supervisor y 22 del orquestador.

## Requisitos
- REQ-1 MUST: cada rol carga lo común y su parte, no la del otro. Excepción: el supervisor lee la del
  orquestador antes de decidir si esas reglas contestan una pregunta. Origen: Resultado esperado 1.
  Se acepta si: el supervisor carga 25 KB o menos, el orquestador 34 o menos, y en los arranques ninguno abre
  la parte del otro.
- REQ-2 MUST: lo común trae todos los frenos y lo que usan los dos, y alcanza para quien no encuentra
  supervisor. Origen: Resultado esperado 1, «Lo común, con todos los frenos».
  Se acepta si: los frenos de hoy están enteros ahí y quien no encuentra supervisor no abre una parte.
- REQ-3 MUST: el texto se mueve sin reescribirse. Solo es nuevo lo que dice qué parte leer y cuándo, un índice
  y el aviso de REQ-5; solo cambian las referencias a lo que se mudó. Origen: Resultado esperado 2.
  Se acepta si: una comparación automática encuentra cada línea de hoy las mismas veces y solo lista las
  diferencias de `decisiones/1-corte.md`.
- REQ-4 MUST: cada agente lee su parte entera antes de cambiar algo: runs, archivos, pestañas, mensajes o
  lanzamientos. Origen: Resultado esperado 3, «Ningún agente trabaja sin haber leído su parte».
  Se acepta si: lo cumplen todas las corridas de arranque; una sola que no, frena la entrega.
- REQ-5 MUST: tras un resumen automático, el agente recibe el aviso de releer su parte y la relee antes de
  seguir. Origen: Resultado esperado 3, «tampoco después de un resumen automático».
  Se acepta si: el aviso llega en un resumen real y lo cumplen todas las corridas; una sola que no, frena.
- REQ-6 MUST: los agentes se comportan igual antes y después. Origen: Restricciones, «se compara el
  comportamiento de antes y de después […] sin recortes».
  Se acepta si: corren todos los casos de `decisiones/2-pruebas.md` y ninguno baja 2 de 5, ni baja 1 y sigue
  abajo al repetirlo a 10.
- REQ-7 MUST: nada llega a la skill instalada sin el OK de Denis. Origen: Restricciones, «pasa por el freno».
  Se acepta si: se prueba en una copia aparte y el freno rechaza integrar sin ese OK.
- REQ-8 SHOULD: a la semana se cuenta en sesiones reales cuántas leyeron su parte, sin depender de que Denis
  mire. Origen: Resultado esperado 3.
  Se acepta si: queda programado antes de cerrar y avisa si alguna no la leyó.

## Capacidades y escenarios
### Arranque (REQ-1, REQ-2, REQ-4)
- GIVEN una sesión que carga la skill como en el uso real, sin que nadie le nombre las partes
- WHEN arranca o retoma como supervisor, como orquestador o sin supervisor
- THEN el registro muestra que leyó entera su parte antes de cambiar algo, y no la otra

### Respuesta por reglas (REQ-1, REQ-4)
- GIVEN un supervisor con una pregunta que resuelven las reglas del orquestador
- WHEN decide si la contesta o se la pasa a Denis, THEN antes leyó esa parte

### Resumen automático (REQ-5)
- GIVEN una sesión que perdió su parte en un resumen
- WHEN sigue, THEN primero la relee

### Mismo comportamiento (REQ-3, REQ-6, REQ-7)
- GIVEN los mismos casos, con el modelo y el esfuerzo de los agentes reales
- WHEN se corren con la skill de hoy y con la dividida, sin tocar la instalada
- THEN aprueban lo mismo, y cada falla se lee

## Concerns
- **Riesgo nuevo:** que un agente no abra su parte. Los frenos no se pierden, pero podría preguntar sin que
  Denis se entere. Las pruebas lo acotan, no lo descartan: con 0 fallas en 20 arranques, la tasa real puede
  llegar al 14 %. Por eso REQ-8.
- **Son unas 240 corridas** con la cuota personal: las primeras miden el costo y el resto se reparte.
- **No frena el crecimiento** ni pone tope: es la pregunta abierta del intent.
