<!-- Preparado antes de la respuesta a msg_e168ea45d6a3. Con a), pasa a intent/telemetria-aislado/spec.md; con b), es la parte de REQ-1 y REQ-2. -->
# Spec: consumo de los trabajos en segundo plano (desde intent.md 2026-12-24)
Estado: borrador

«Ejecutor certificado»: un perfil que pasó `probar-frenos`; hoy, `claude-personal` y `codex`.

## Requisitos
- REQ-1 MUST: cada turno de un agente lanzado en segundo plano, con cualquier ejecutor certificado, aparece en `traza` con sus tokens y su
  costo, a nombre de ese agente y de su trabajo. Origen: Resultado esperado.
- REQ-2 MUST: esos datos van solo al colector local, aunque el entorno o la configuración de quien lanza pidan otro destino. Origen:
  Restricciones, "solo al colector local".
- REQ-3 MUST: no salen prompts, respuestas, contenido de herramientas, credenciales ni cabeceras del entorno, aunque el entorno pida
  incluirlos. Origen: Restricciones, "sin prompts, respuestas ni secretos".
- REQ-4 MUST: con el colector apagado, el agente trabaja igual y `traza` dice «sin datos», nunca 0. Origen: Resultado esperado.
- REQ-5 MUST: el resto del aislamiento no cambia: lo que hoy está oculto o prohibido sigue así. Origen: Restricciones, "ruta protegida".

## Escenarios
### Consumo de un trabajo aislado (REQ-1)
- GIVEN un agente aislado por cada ejecutor certificado, con el colector prendido
- WHEN termina un turno
- THEN `traza` muestra sus tokens y su costo en la fila de ese agente, no en «sin atribuir»

### Entorno que pide otra cosa (REQ-2, REQ-3)
- GIVEN un entorno con otro destino, cabeceras con un secreto de prueba y el registro de prompts activado
- WHEN el agente aislado termina un turno con un texto señuelo
- THEN nada llega al otro destino, y ni el señuelo ni el secreto aparecen en lo que guardó el colector

### Colector apagado (REQ-4)
- GIVEN el colector apagado
- WHEN el agente aislado termina un turno
- THEN el turno sale bien y `traza` dice «sin datos» para ese agente

### Aislamiento igual (REQ-5)
- GIVEN el cambio instalado
- WHEN se corre `probar-frenos` por ejecutor
- THEN pasan todas las pruebas que pasaban antes

## Concerns
- Instalarlo vence los certificados: no se lanza nada en segundo plano hasta repetir `probar-frenos` afuera.
- Lo que ya corrió queda «sin datos».
- El costo es a precio de API, no lo que se paga por la cuenta.
- Con Codex no está probado que su telemetría se pueda atribuir al agente; hasta el 2026-12-26 no hay cuota para medirlo.
