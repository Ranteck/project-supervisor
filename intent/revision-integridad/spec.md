# Spec: revision-integridad (desde intent.md 2026-12-30)
Estado: borrador

«Revisión»: Codex con Astra High sobre un cambio exacto. «Protegido»: ruta que `freno` ya protege.

## Requisitos
- REQ-1 MUST: en `main` no entra código de un intent activo ni protegido sin una revisión completa de ese contenido
  exacto, salvo documentos o un revert. Origen: Resultado 1.
- REQ-2 MUST: una entrega parcial puede aplazarla al cierre, hasta lo que entra en una revisión. Hasta revisarla,
  el intent no se archiva. Origen: Resultado 1.
- REQ-3 MUST: compara el cambio con lo pedido, lo aprobado y el CI, sin creerle al implementador. Contesta por separado
  si es correcto y si sirve al objetivo, con un veredicto por requisito. Origen: Resultado 1 y 2.
- REQ-4 MUST: cada hallazgo trae los campos del intent; sin hallazgos, lo dice. Origen: Resultado 3.
- REQ-5 MUST: sin modelo, se comprueban las citas y que no falten archivos ni requisitos; si no, queda incompleta. Origen: Resultado 5.
- REQ-6 MUST: lo que no entra se parte sin repetir archivos; lo generado no se lee, y se informa. Origen: Pregunta 1.
- REQ-7 MUST: la segunda pasada mira solo lo nuevo y los críticos abiertos. Origen: Restricciones.
- REQ-8 MUST: un crítico confirmado frena hasta que la segunda pasada confirme el arreglo, Denis lo acepte o se demuestre
  falso. Origen: Resultado 4.
- REQ-9 MUST: es falso solo si otro agente, que no implementó ni es de Codex, da una prueba repetible y Astra lo retira.
  Si no, decide Denis. Origen: Pregunta 3; **se pregunta aparte**.
- REQ-10 MUST: un importante confirmado se arregla antes, como hoy. Sospechas, dudas de enfoque y estilo no frenan.
  Origen: Restricciones.
- REQ-11 MUST: fallida, sin cuota o incompleta frena: se reintenta o la autoriza Denis para ese contenido. No baja de
  modelo ni factura aparte. Origen: Resultado 5.
- REQ-12 MUST: no arranca si usaría la cuota del Concilio. Origen: enmienda de cuotas, **sin OK todavía**.
- REQ-13 MUST: solo lee la copia revisada; no escribe ni usa la red. Origen: Restricciones.
- REQ-14 MUST: el resultado queda fuera del repo, donde el implementador no lo escribe. En foco, evita descuidos.
  Origen: Pregunta 2.
- REQ-15 MUST: registra confirmados, falsos, consumo y quién cerró cada crítico. Origen: Resultado 6.
- REQ-16 MUST: cada repo está apagado (al inicio), en ensayo, que anota sin frenar, o con freno. Cambiarlo pide el OK de
  Denis. Origen: Resultado 7, Fuera de alcance.
- REQ-17 MUST: cada 20 cierres o cuatro semanas compara con los umbrales y le propone ajustes a Denis. Origen: Resultado 8.

## Capacidades y escenarios
### Exigir (REQ-1, REQ-2, REQ-11, REQ-12, REQ-16)
- GIVEN un cierre sin revisión
- WHEN se integra
- THEN con freno no entra y dice qué correr; en ensayo entra y se anota
- GIVEN una entrega aplazada
- THEN entra, y archivar frena
- GIVEN que tocaría la reserva
- THEN no arranca y avisa cuándo se renueva

### Revisar (REQ-3 a REQ-7, REQ-13)
- GIVEN una función quitada sin avisar
- THEN hay un hallazgo
- GIVEN una cita inexistente o un requisito sin veredicto
- THEN queda incompleta
- GIVEN un cambio que excede el tope
- THEN cada archivo está en una sola parte
- GIVEN un arreglo
- THEN la segunda pasada no relee lo ya visto
- WHEN intenta escribir, salir a la red o leer afuera
- THEN falla

### Resolver (REQ-8, REQ-9, REQ-10, REQ-14)
- GIVEN un crítico confirmado que el implementador niega
- THEN sigue frenado
- WHEN otro agente lo demuestra y Astra lo retira
- THEN entra y Denis lo ve en el cierre

### Medir (REQ-15, REQ-17)
- GIVEN 20 cierres
- THEN la cuenta compara únicos, falsos, preguntas y consumo con los umbrales

## Concerns
- Un crítico de una entrega aplazada puede aparecer cuando ya está en `main`.
- Gasta de 23 a 52 % de la semana de Codex; sin cuota, los cierres esperan.
- Un defecto repartido entre dos partes puede pasar.
- Que Astra encuentre más que lo de hoy está sin comprobar: por eso el ensayo.
