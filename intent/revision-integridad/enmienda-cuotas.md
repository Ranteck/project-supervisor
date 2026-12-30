# Enmienda propuesta: prioridad y reserva de cuotas
Estado: espera el OK de Denis · 2026-12-30. Con el OK, pasa a `intent.md` y este archivo se borra.

## Texto para `## Cambios`
- 2026-12-30: enmienda de Denis, «PRIORIDAD Y RESERVA DE CUOTAS»: «Quiero evitar que las revisiones rutinarias del CI
  agoten las cuotas de los modelos necesarios para el Concilio de arquitectura». Orden: «1. Concilio de arquitectura y
  decisiones críticas […] 2. Revisión de integridad del código: Astra High como configuración habitual para cambios
  relevantes. 3. Validaciones rutinarias: priorizar pruebas y controles deterministas».

## Texto para `## Restricciones`
- Es prioridad 2: no arranca si para correr usaría la cuota reservada al Concilio de arquitectura.
- La reserva sale de «medir el consumo real», sin «porcentajes arbitrarios». El «35 % de la ventana o 10 % de la semana»
  de `propuesta.md` se reemplaza por lo que mida el ensayo.
- Sin cuota, «informar el bloqueo y esperar una decisión humana». Si la cuota vuelve antes de que Denis conteste, corre
  con la misma calidad. Nunca baja de modelo ni de esfuerzo, se saltea ni factura aparte sin su autorización.
- Sigue con un solo revisor.

## Consumo corregido
`propuesta.md` decía 22 a 28 % de la semana de Codex, contando solo los cierres. Faltaban los arreglos sueltos en rutas
protegidas.

| | Por semana | Cuota semanal de Codex |
| --- | --- | --- |
| Cierres de intent | 11 a 14 | 11 a 28 % |
| Sueltos protegidos | unos 12 | 12 a 24 % |
| Total, sin segundas pasadas ni diffs partidos | 23 a 26 | 23 a 52 % |

El costo por revisión, 1 a 2 puntos, sale de tres sesiones de Astra High que no eran esta revisión. Del 26 al 29 de
diciembre, Astra gastó además unos 16 puntos en tres revisiones cruzadas del Concilio.
