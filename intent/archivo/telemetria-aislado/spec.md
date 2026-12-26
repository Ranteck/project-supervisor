# Spec: consumo de los trabajos en segundo plano (desde intent.md 2026-12-24)
Estado: aceptado · Firmó: Denis (2026-12-24)

«Ejecutor certificado»: el que pasó `probar-frenos` y tiene la prueba vigente. Hoy, `claude-personal`; `codex` la pasó, pero venció y hay que
repetirla.

## Requisitos
- REQ-1 MUST: cada turno de un agente lanzado en segundo plano, con cualquier ejecutor certificado, aparece en `traza` con sus tokens y su
  costo, a nombre de ese agente y de su trabajo. Origen: Resultado esperado.
- REQ-2 MUST: esos datos van solo al colector local, aunque el entorno, la configuración o los argumentos de quien lanza pidan otro destino.
  Origen: Restricciones, "solo al colector local".
- REQ-3 MUST: del agente no salen prompts, respuestas, contenido de herramientas, credenciales ni cabeceras del entorno, aunque el entorno, la
  configuración o los argumentos de quien lanza pidan incluirlos. Que el colector los descarte al recibirlos no alcanza. Origen:
  Restricciones, "sin prompts, respuestas ni secretos".
- REQ-4 MUST: con el colector apagado, el agente trabaja igual y `traza` dice «sin datos», nunca 0. Origen: Resultado esperado.
- REQ-5 MUST: el resto del aislamiento no cambia: lo que hoy está oculto o prohibido sigue así. Origen: Restricciones, "ruta protegida".
- REQ-6 MUST: el cambio se integra con un permiso propio de Denis y, una vez instalado, ningún ejecutor lanza en segundo plano hasta que
  `probar-frenos` pase afuera con él. Origen: Restricciones, "permiso de Denis" y "se repite `probar-frenos`".

## Escenarios
### Consumo de un trabajo aislado (REQ-1)
- GIVEN dos agentes aislados a la vez por cada ejecutor certificado, en terminales distintas, con el colector prendido
- WHEN cada uno termina un turno; con Codex, también uno con revisión automática de permisos
- THEN cada fila de `traza` muestra solo su consumo, con tokens y costo, y nada queda en «sin atribuir»

### Quien lanza pide otra cosa (REQ-2, REQ-3)
- GIVEN un receptor de prueba en lugar del colector, que guarda los pedidos crudos con sus cabeceras, y otro destino, un secreto en las
  cabeceras y todo registro de contenido activado: una vez por entorno, otra por configuración y otra por argumentos
- WHEN cada ejecutor certificado termina un turno con un señuelo en el prompt, otro en la respuesta y otro en la salida de una herramienta
- THEN nada llega al otro destino, y ni los señuelos ni el secreto aparecen en los pedidos crudos; si no puede garantizarlo, no lanza

### Colector apagado (REQ-4)
- GIVEN el colector apagado
- WHEN el agente aislado termina un turno
- THEN el turno sale bien y `traza` dice «sin datos» para ese agente

### Aislamiento igual y prueba repetida (REQ-5, REQ-6)
- GIVEN el cambio instalado y un ejecutor sin repetir la prueba
- WHEN se lo lanza en segundo plano, y después se corren `test_aislado.py` y `probar-frenos`
- THEN el lanzamiento se rechaza, y las dos pruebas pasan con todo lo que pasaba antes

## Concerns
- Instalarlo frena los lanzamientos en segundo plano hasta repetir la prueba afuera.
- Lo que ya corrió queda «sin datos». Si el colector estuvo apagado una parte del trabajo, el total es parcial y hoy `traza` no lo avisa.
- El costo es a precio de API, no lo que se paga por la cuenta.
- Lo que un agente lance desde su propia terminal cuenta como suyo.
- Codex sin aislar ya se atribuye a su terminal; aislado falta probarlo, y hasta el 2026-12-26 no hay cuota.
