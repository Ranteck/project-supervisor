# Entrega 3: trabajos con la pestaña hibernada (spec y plan)
Estado: borrador · Fecha: 2026-12-23 · Escrito en turno noche, sin revisar por Denis ni por otro agente

Al aceptarse, los requisitos pasan a `spec.md` y las tareas a `plan.md`. Origen: Resultado 1 del
intent y `msg_4c6993b8929c` ("arreglar las dormidas en la entrega siguiente").

## Qué pasa hoy
Orca duerme a un agente que terminó su turno tras unos 30 minutos fuera de foco. Su proceso termina,
pero la pestaña queda. `estado` la cuenta como viva, así que el trabajo no sale en «Pestaña cerrada»
ni en «Suspendido», y desde el panel no se lo puede retomar.

Comprobado en vivo el 2026-12-22 (`avance.md`, «prueba en vivo de pestañas hibernadas»):
- leer la pestaña no la despierta; mandarle un texto sí, con la misma sesión y un solo proceso;
- Orca la retoma sin el `--model` ni el `--permission-mode` con que se abrió.

La función `wake` de `src/reabrir.ts` despierta leyendo: sirve tras reiniciar la PC, no acá.

## Decisiones para Denis
Respondidas el 2026-12-23 por el panel: 1a (`msg_d9d3dd19a4fe`), 2a (`msg_f5867c5fad96`) y 3b
(`msg_25909677eb2c`). La 4 (`msg_6b8b285f317a`) la contestó con una pregunta, "no le puede avisar al
supervisor para que lo despierte el?", y sigue abierta en `msg_27a9c5919938`.

1. **Dónde se ven.** Dormir es lo normal en un orquestador que espera, así que no es un trabajo caído.
   - a) **Un grupo aparte, «Dormida», plegado y sin sumar al contador (recomendada).** Se ve qué se
     puede retomar sin confundirlo con algo roto.
   - b) Dentro de «Pestaña cerrada». Menos código, pero mezcla lo normal con lo caído.
2. **La pregunta reemplazada mientras escribís** (`msg_b619b2b63b20`). No está en el intent: pide
   una enmienda. Propuesta: el panel avisa apenas se reemplaza y ofrece ir a la nueva con tu texto
   puesto, sin enviarlo ni elegir opción.
   - a) **Enmendar el intent y sumarla a esta entrega (recomendada).**
   - b) Dejarla en `intent/deuda.md`.
3. **Mostrar en el panel que falló la lectura del vigía.** El defecto de la tarea 8 pasó horas sin que
   nadie lo viera. Tampoco está en el intent.
   - a) Una línea de aviso en el panel tras tres lecturas seguidas con error.
   - b) **Que el vigía le avise al supervisor (recomendada):** no depende de que mires el panel.
   - c) Nada.
4. **Texto libre sin atender.** Si el orquestador no repregunta, la pregunta queda oculta en el panel.
   - a) **Que el vigía despierte al orquestador si pasa el umbral (recomendada).** Fuera del intent:
     también pide enmienda.
   - b) Nada: `estado` la lista en su sección.

## Requisitos (con 1a)
- REQ-12 MUST: un trabajo cuya pestaña hibernó sale en «Dormida» y no suma al contador. No sale
  también en «Pestaña cerrada».
- REQ-13 MUST: al tocarlo, el panel va a su pestaña y la despierta con el pedido de retomar, una sola
  vez. No crea otra pestaña ni otra sesión.
- REQ-14 MUST: si después de 30 segundos la sesión no volvió, la fila lo dice y no se reenvía nada.
- REQ-15 MUST: con el proyecto en segundo plano o el nivel ilegible, no se despierta: rigen los
  bloqueos de «Pestaña cerrada».
- REQ-16 MUST: la guardia y el resto de lo que usa `is_live_terminal` siguen igual: un orquestador en
  reposo no pasa a caído.

### Escenario
- GIVEN un orquestador que hibernó esperando
- WHEN Denis lo toca dos veces seguidas en «Dormida»
- THEN el panel va a su pestaña, la misma sesión recibe un solo mensaje y la fila sale de la lista

## Tareas
### Tarea 10: comprobar en vivo lo que falta (sin código de producto)
Con un plugin y un workspace de prueba, sobre una pestaña hibernada de verdad:
- [ ] qué devuelven `agents.list` y `terminal.list` del plugin: hoy `resume` exige ver la sesión en
  `agents.list` antes de escribir, y puede que una hibernada no aparezca;
- [ ] si `terminal.focus` la despierta por sí solo; si es así, mandar además el texto podría sobrar;
- [ ] si `terminal.sendText`, con su workspace activo, la despierta con un solo proceso;
- [ ] con qué permisos y modelo vuelve. Si vuelve con menos restricciones que al abrirse, frenar y
  consultarlo antes de seguir.

Si `sendText` no la despierta, cambia la tarea 12 y se vuelve a presentar.

### Tarea 11: `estado` informa las dormidas
**Archivos:** las dos copias de `estado`, `supervisar/tests/test_estado.py`.
- [ ] Tests primero: `ptyId` nulo, `connected: true` y `verdict: exited` van a una lista nueva,
  `dormidas`, con los campos de `caidos`; una viva y una caída siguen como hoy; `test_guardia` sin cambios.
- [ ] No tocar `is_live_terminal`.

### Tarea 12: el panel las muestra y las despierta
**Archivos:** `src/protocol.ts`, `src/fuentes.ts`, `src/reabrir.ts`, `src/panel.tsx`, sus tests y el README.
- [ ] Tests primero: grupo «Dormida» fuera del contador; dos clics, un solo mensaje; sesión que no
  vuelve; otra sesión en esa pestaña; segundo plano; un `estado` anterior sin `dormidas`.
- [ ] En `wake`, para una dormida, enviar en vez de leer, según lo que dé la tarea 10.

Las decisiones 2, 3 y 4 suman tareas propias si Denis las aprueba.

## Entrega y vuelta atrás
La misma de `plan.md`: revisiones, audits, release, prueba final, `freno`, `update` y `restart`.
Comprobación propia: hibernar un trabajo de prueba y tocarlo con el panel instalado; una pestaña, un
proceso y un mensaje. Quedan de la entrega 2: «Suspendido» dibujado y un solo proceso al tocar un
trabajo dormido tras reiniciar la PC.

## Riesgos
- Que una pestaña hibernada no se distinga de una muerta: la señal es la combinación de tres campos,
  sin documentar por Orca, y puede cambiar con una actualización.
- Una sesión despertada sin su modo de permisos original puede frenarse pidiendo permiso.
