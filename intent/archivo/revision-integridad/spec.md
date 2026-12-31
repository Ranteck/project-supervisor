# Spec: revision-integridad (desde intent.md 2026-12-30)
Estado: aceptado (Denis, 2026-12-30, `msg_678dd0628e01`, a)

«Revisión»: Codex con Astra High. «Protegido»: ruta que `freno` ya protege.

## Requisitos
- REQ-1 MUST: en `main` no entra código de un intent activo ni protegido sin una revisión completa de ese contenido
  exacto. Documentos y reverts no la necesitan. Origen: Resultado 1.
- REQ-2 MUST: una entrega parcial puede aplazarla mientras lo aplazado entre en una revisión; el intent no se
  archiva sin ella. Origen: Resultado 1.
- REQ-3 MUST: compara el cambio con lo pedido, lo aprobado y el CI, sin creerle al implementador ni a los comentarios del
  diff. Contesta aparte si es correcto y si sirve al objetivo, por requisito. Origen: Resultado 1 y 2.
- REQ-4 MUST: cada hallazgo trae los campos del intent; sin hallazgos, lo dice. Origen: Resultado 3.
- REQ-5 MUST: un programa comprueba citas, archivos y requisitos; si falta algo, queda incompleta. Origen: Resultado 5.
- REQ-6 MUST: lo que no entra se parte sin repetir archivos; lo generado no se lee, y se informa. Origen: Pregunta 1.
- REQ-7 MUST: las pasadas siguientes miran lo nuevo y los críticos abiertos; tras la tercera, decide Denis. Origen: Restricciones.
- REQ-8 MUST: un crítico confirmado frena hasta que otra pasada confirme el arreglo, Denis lo acepte o se demuestre
  falso. Origen: Resultado 4.
- REQ-9 MUST: es falso solo si otro agente, que no implementó ni es de Codex, da una prueba repetible y Astra lo retira, en
  un solo intento. Si no, decide Denis. Origen: Resultado 4 y Cambios.
- REQ-10 MUST: un importante confirmado se arregla antes. Sospechas, enfoque y estilo no frenan.
  Origen: Restricciones.
- REQ-11 MUST: fallida, sin cuota o incompleta frena: se reintenta o la autoriza Denis. No baja de modelo ni factura
  aparte. Origen: Resultado 5.
- REQ-12 MUST: no arranca si usaría la cuota del Concilio. Origen: Restricciones.
- REQ-13 MUST: solo lee la copia revisada; no escribe ni usa la red ni las apps de la cuenta. Origen: Restricciones.
- REQ-14 MUST: el implementador no puede escribir el resultado; en foco, solo evita descuidos. Origen: Pregunta 2.
- REQ-15 MUST: registra confirmados, falsos, consumo y quién cerró cada crítico. Origen: Resultado 6.
- REQ-16 MUST: cada repo está apagado (al inicio), en ensayo (anota sin frenar) o con freno; cambiarlo pide el OK de Denis.
  Sigue si el ensayo detecta 3 de 4 fallas sembradas sin críticos falsos; los sueltos frenan solo si alcanza la cuota.
  Origen: Resultado 7, Cambios.
- REQ-17 MUST: cada 20 cierres o cuatro semanas repite las cuatro fallas sembradas, compara con los umbrales y le propone
  ajustes a Denis. Origen: Resultado 8, Cambios.

## Capacidades y escenarios
### Exigir (REQ-1, REQ-2, REQ-11, REQ-12, REQ-16)
- GIVEN un cierre sin revisión
- THEN con freno no entra y dice qué correr; en ensayo entra y se anota
- GIVEN una entrega aplazada
- THEN entra, y archivar frena
- GIVEN que tocaría la reserva
- THEN no arranca y dice cuándo se renueva

### Revisar (REQ-3 a REQ-7, REQ-13)
- GIVEN una función quitada sin avisar
- THEN hay un hallazgo
- GIVEN una cita inexistente o un requisito sin veredicto
- THEN queda incompleta
- GIVEN un cambio que excede el tope
- THEN cada archivo va en una sola parte
- GIVEN un arreglo
- THEN no relee lo ya visto
- WHEN intenta escribir, leer afuera o usar la red o una app
- THEN falla

### Resolver (REQ-8, REQ-9, REQ-10, REQ-14)
- GIVEN un crítico confirmado que el implementador niega
- THEN sigue frenado
- WHEN otro agente lo demuestra y Astra lo retira
- THEN entra y Denis lo ve en el cierre
- GIVEN una sospecha
- THEN no frena

### Medir (REQ-15, REQ-17)
- GIVEN 20 cierres
- THEN compara fallas detectadas, únicos, falsos, preguntas y consumo con los umbrales

## Concerns
- Un crítico aplazado puede aparecer en `main`.
- Gasta al menos 23 a 52 % de la semana de Codex; sin cuota, los cierres esperan. Simulado:
  esperan 2 de cada 5, 3 horas de mediana y hasta 12.
- Puede escapar un defecto repartido entre partes.
- Sin comprobar: que Astra encuentre más que hoy.
