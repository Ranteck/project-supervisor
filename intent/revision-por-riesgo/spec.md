# Spec: saber si lo delegado llega bien a `main` (desde intent.md 2026-12-20, enmendado 2026-12-24)
Estado: borrador

**Regresión:** defecto que ya estaba en la rama principal antes de la integración que lo arregla. Se cuenta
una por causa e integración, con todos sus arreglos. **Crítica:** pierde datos, toca dinero o seguridad, o
deja la principal inutilizable. **Importante:** rompe el uso normal. **Menor:** el resto.

## Requisitos
- REQ-1 MUST: `metricas` cuenta las regresiones por proyecto y por feature delegada, y nombra su causa.
  Origen: Resultado, «cuenta las regresiones».
- REQ-2 MUST: si no se sabe la causa, la feature o qué había antes, la muestra sin resolver, y aclara que
  solo ve arreglos con `Fixes:`. Origen: Problema, «Nada dice si…».
- REQ-3 MUST: en la revisión del piloto van aparte la cuenta y las preguntas de REQ-4, que dejan de sumar a
  las «fuera de la tanda». Origen: Resultado, «un dato aparte».
- REQ-4 MUST: al detectar en la principal un defecto importante o crítico de una feature delegada, esté o no
  arreglado, Denis recibe una sola pregunta, con «volver el proyecto a foco» recomendada. La crítica congela
  las firmas, como hoy; la importante, no. Origen: Resultado, «Una sola regresión».
- REQ-5 MUST: quien arregla declara la gravedad junto al `Fixes:`; si falta, queda «sin clasificar». Origen:
  ídem.
- REQ-6 MUST: en trading-engine, cada push y PR corre desde una copia limpia los chequeos y tests que ya
  existen, menos mutación. Origen: Resultado, «en cada push y PR».
- REQ-7 MUST: en project-supervisor, lo mismo con las pruebas que pasan ahí; una nueva entra sola. Origen:
  Resultado, «y pasan ahí».
- REQ-8 MUST: cada prueba que no corre, salteadas incluidas, queda nombrada con su motivo; se excluye por
  prueba, no por archivo. Origen: Resultado, «quedan nombradas».
- REQ-9 MUST: los pipelines no usan agentes ni más credencial que el permiso de lectura con que GitHub copia
  el repo. Lo que se instala o corre no alcanza ese permiso ni las claves de trading-engine, tampoco en el
  historial. `espejos.yml` y su secreto quedan intactos. Origen: Restricciones, «no usa agentes».
- REQ-10 MUST: un rojo le llega a Denis sin mirar GitHub ni depender de un agente, salvo en PR de terceros.
  El aviso identifica la corrida, y ella, qué falló. Origen: Resultado, «le avisa a Denis».
- REQ-11 MUST: un rojo avisa y no bloquea el merge. Origen: Preguntas abiertas.
- REQ-12 MUST: la regla 6.7 ya lo pide: se comprueba, no se cambia. Origen: Resultado, «House rules».

## Capacidades y escenarios
### Cuenta (REQ-1 a REQ-3, REQ-5)
- GIVEN una feature delegada con dos arreglos de una misma causa, uno de causa inexistente y uno integrado
  junto con su causa · WHEN corre `metricas` · THEN cuenta una regresión, muestra la segunda sin resolver,
  omite la tercera, marca lo que no tiene gravedad y las medidas del piloto no cambian.

### Pregunta (REQ-4)
- GIVEN una feature delegada · WHEN se detecta un defecto importante · THEN Denis recibe una pregunta, no
  otra al arreglarlo, y las firmas siguen.

### Pipelines (REQ-6 a REQ-12)
- GIVEN un push con un test roto · WHEN corre · THEN Denis recibe el aviso, la corrida nombra el test y se
  puede mergear.
- GIVEN trading-engine · WHEN un paso busca por ruta las claves y el permiso · THEN no los encuentra.
- GIVEN project-supervisor · WHEN termina en verde · THEN lista lo que no corrió y por qué.
- GIVEN un agente · WHEN lee sus reglas · THEN está la 6.7.

## Quién aplica
- **project-supervisor:** este orquestador, después del arreglo de `test_cierre`.
- **trading-engine:** un orquestador que abre su supervisor. Este intent no cierra sin comprobarlo.
- **Denis:** OK para publicar cada pipeline y activar los avisos de su cuenta de GitHub.

## Concerns
- **Bloqueo:** rechazaría los push directos a la principal y, en un repo privado, pide un plan pago.
- **Cuenta incompleta:** depende de que se ponga el `Fixes:`; cero no prueba nada.
- **trading-engine:** gasta minutos del plan; su auditoría de dependencias puede dar rojo sola.
- **Sin medir:** trading-engine, el plugin de Orca, `plugin.sh` y `espejos.sh`.
- **Rojos al azar:** una prueba de `test_grafos`.
