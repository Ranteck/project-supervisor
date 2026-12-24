# Spec: saber si lo delegado llega bien a `main` (desde intent.md 2026-12-20, enmendado 2026-12-24)
Estado: borrador

**Regresión:** arreglo integrado a la rama principal cuyo `Fixes:` nombra un commit que ya estaba ahí.
**Crítica:** pierde datos, toca dinero o seguridad, o deja la principal inutilizable. **Importante:** rompe el uso normal de algo que andaba o que la feature prometía. **Menor:** el resto.

## Requisitos
- REQ-1 MUST: `metricas` cuenta las regresiones por proyecto y por feature delegada, con su arreglo y su
  causa; cada arreglo, una vez. Origen: Resultado, «cuenta las regresiones».
- REQ-2 MUST: una causa inexistente o una feature indeterminable se muestra así, sin adivinar, y la cuenta
  aclara que solo ve arreglos con `Fixes:`. Origen: Problema, «Nada dice si…».
- REQ-3 MUST: en la revisión del piloto va aparte, sin cambiar sus tres medidas. Origen: Resultado, «un
  dato aparte».
- REQ-4 MUST: cada regresión importante o crítica de una feature delegada le trae a Denis una sola
  pregunta, con «volver el proyecto a foco» recomendada. La crítica congela las firmas, como hoy; la
  importante, no. Origen: Resultado, «Una sola regresión importante o crítica».
- REQ-5 MUST: en trading-engine, cada push y PR corre desde una copia limpia los chequeos y tests que ya
  existen. Origen: Resultado, «en cada push y PR».
- REQ-6 MUST: en project-supervisor, lo mismo con las pruebas que pasan ahí; una nueva entra sola. Origen:
  Resultado, «las pruebas que ya existen y pasan ahí».
- REQ-7 MUST: lo que no puede correr en GitHub queda nombrado con su motivo, nunca como aprobado.
  Origen: Resultado, «quedan nombradas en el pipeline».
- REQ-8 MUST: ningún pipeline usa agentes ni credenciales ni puede escribir en el repo. Lo que se
  instala o corre en trading-engine no puede leer sus claves versionadas, tampoco en el historial.
  `espejos.yml` y su secreto quedan intactos. Origen: Restricciones, «no usa agentes ni
  credenciales».
- REQ-9 MUST: un rojo le llega a Denis sin mirar GitHub ni depender de un agente, y dice qué falló.
  Origen: Resultado, «si algo falla le avisa a Denis».
- REQ-10 MUST: un rojo avisa y no bloquea el merge. Origen: Preguntas abiertas; Restricciones, «No cambia
  quién aprueba qué».
- REQ-11 MUST: la regla 6.7 de house rules ya lo pide: se comprueba, no se cambia. Origen: Resultado,
  «House rules pide ese pipeline».

## Capacidades y escenarios
### Cuenta (REQ-1 a REQ-3)
- GIVEN una feature delegada integrada y tres arreglos: de un commit suyo, de uno inexistente y de un
  defecto que no llegó a integrarse · WHEN corre `metricas` · THEN cuenta el primero en esa feature, muestra
  el segundo sin resolver, omite el tercero y no cambia las medidas del piloto.

### Pregunta (REQ-4)
- GIVEN una feature delegada · WHEN se detecta una regresión importante · THEN Denis recibe una pregunta y
  las firmas siguen; si es menor, ninguna.

### Pipelines (REQ-5 a REQ-11)
- GIVEN un push con un test roto · WHEN corre el pipeline · THEN queda en rojo, a Denis le llega el aviso
  con el test y se puede mergear.
- GIVEN trading-engine · WHEN un paso busca las claves en los archivos y el historial · THEN no las
  encuentra.
- GIVEN project-supervisor · WHEN termina en verde · THEN lista lo que no corrió y por qué.
- GIVEN un agente · WHEN lee sus reglas · THEN piden el pipeline.

## Quién aplica
- **project-supervisor:** este orquestador, cuando estén arreglados los 3 fallos de `test_cierre`.
- **trading-engine:** un orquestador que abre su supervisor. Este intent no cierra sin comprobarlo.
- **Denis:** su OK para publicar cada pipeline y activar los avisos de su cuenta de GitHub.

## Concerns
- **Bloqueo:** se pushea directo a la principal; bloquear rechazaría ese push y, en un repo privado, pide
  un plan pago de GitHub.
- **Cuenta incompleta:** quien arregla pone el `Fixes:` y la gravedad; cero no prueba nada.
- **trading-engine:** gasta minutos del plan, y su auditoría de dependencias puede dar rojo sola.
- **Sin medir en limpio:** trading-engine, el plugin de Orca y `plugin.sh`.
- **PR de terceros:** GitHub le avisa a quien lo abrió.
