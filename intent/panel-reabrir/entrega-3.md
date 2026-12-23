# Entrega 3: pestañas dormidas, preguntas reemplazadas y avisos del vigía (spec y plan)
Estado: borrador · Fecha: 2026-12-23

Al aceptarse, los requisitos pasan a `spec.md` y las tareas a `plan.md`.

## Decisiones de Denis (2026-12-23, por el panel)
| Tema | Respuesta |
| --- | --- |
| Dónde se ven los trabajos dormidos (`msg_d9d3dd19a4fe`) | a) Grupo aparte, «Dormida», plegado y fuera del contador |
| Pregunta reemplazada mientras se escribe (`msg_f5867c5fad96`) | a) Enmendar el intent y sumarla |
| El vigía no puede leer sus datos (`msg_25909677eb2c`) | b) El vigía le avisa al supervisor |
| Texto libre sin atender (`msg_27a9c5919938`) | a) Despierta directo al orquestador y, si no reacciona, le avisa al supervisor |

# Spec

## Qué pasa hoy
- Orca duerme a un agente que terminó su turno tras unos 30 minutos fuera de foco: el proceso termina y
  la pestaña queda. `estado` la cuenta como viva, así que el panel no muestra ese trabajo.
- Si otra pregunta reemplaza a la que Denis contesta, el panel le dice que ya no está y le muestra su
  borrador, pero no lo lleva a la nueva ni le pasa el texto.
- Si el vigía no puede leer, solo queda en el log: el 2026-12-22 pasó horas así.
- Una respuesta en texto libre que el orquestador leyó y no atendió queda oculta en el panel.

## Requisitos
Dormidas:
- REQ-12 MUST: un trabajo cuya pestaña durmió Orca sale en «Dormida», plegado y sin sumar al contador, y
  no sale también en «Pestaña cerrada» ni en «Suspendido». Origen: Resultado 1.
- REQ-13 MUST: al tocarlo, el panel va a su pestaña y la despierta con el pedido de retomar, una sola
  vez, sin crear otra pestaña ni otra sesión. Origen: Resultado 1 y Restricciones.
- REQ-14 MUST: si a los 30 segundos la sesión no volvió, la fila lo dice y no se reenvía nada.
  Origen: Restricciones, "Si no se puede reabrir, la fila lo dice".
- REQ-15 MUST: con el proyecto en segundo plano o el nivel ilegible, no se despierta: rigen los bloqueos
  de «Pestaña cerrada». Origen: Restricciones, "nunca se abre una sesión distinta".
- REQ-16 MUST: un orquestador dormido no pasa a caído para la guardia, el vigía ni `estado`.
  Origen: Fuera de alcance, "Reabrir trabajos […] sin un clic".

Pregunta reemplazada (Origen: Cambios, 2026-12-23):
- REQ-17 MUST: si la pregunta abierta en el panel fue reemplazada, el aviso lo dice y ofrece ir a la
  nueva. También si el panel se entera porque el envío fue rechazado.
- REQ-18 MUST: al ir, el texto escrito queda en el campo de la nueva, sin enviarse y sin elegir opción. Si
  la nueva ya tenía un borrador, no se pisa y el texto viejo sigue a la vista.

Vigía (Origen: Cambios, 2026-12-23):
- REQ-19 MUST: tras tres lecturas seguidas con error, el vigía le avisa al supervisor de cada proyecto
  afectado, una vez por falla: qué lectura falla y con qué código. Si vuelve a leer y falla otra vez, es
  otra falla.
- REQ-20 MUST: si una respuesta en texto libre ya leída sigue sin atender al pasar el umbral de espera (15
  minutos por defecto), el vigía despierta al orquestador, una vez por respuesta. Atendida es que la
  pregunta se cerró o se reemplazó.
- REQ-21 MUST: si pasa otro umbral y sigue sin atender, o no se lo pudo despertar, el vigía le avisa al
  supervisor, una vez. Si el orquestador la atendió, no hay aviso.
- REQ-22 MUST: con «Solo registrar despertares» activado, nada de esto se envía: queda en el log.

## Escenarios
### Despertar (REQ-12, REQ-13, REQ-16)
- GIVEN un orquestador que Orca durmió mientras esperaba
- WHEN Denis abre «Dormida» y lo toca dos veces seguidas
- THEN el panel va a su pestaña, la misma sesión recibe un solo mensaje y la fila sale de la lista

### No vuelve, o no se puede (REQ-14, REQ-15)
- GIVEN una pestaña dormida que no reacciona, y otra de un proyecto en segundo plano
- WHEN Denis toca las dos
- THEN la primera dice que no volvió y no recibe otro mensaje; la segunda dice el motivo y no se despierta

### Reemplazo (REQ-17, REQ-18)
- GIVEN Denis escribiendo en una pregunta
- WHEN llega otra que la reemplaza y toca «Ir a la nueva»
- THEN ve la nueva con su texto en el campo, y no se envió nada

### El vigía no lee (REQ-19, REQ-22)
- GIVEN tres lecturas seguidas de la bandeja con error
- WHEN sigue fallando
- THEN el supervisor recibió un solo aviso con el código

### Texto libre olvidado (REQ-20, REQ-21)
- GIVEN una respuesta en texto libre que el orquestador leyó y no atendió
- WHEN pasa el umbral, y después otro
- THEN primero se despierta al orquestador y después se avisa al supervisor

## Concerns
- **Permisos al despertar:** Orca retomó las sesiones de prueba sin el modelo ni el modo de permisos con
  que se abrieron. La tarea 10 mira con cuáles vuelven. Si vuelven con menos restricciones, se frena y
  decide Denis.
- **Cuota:** despertar una sesión gasta. Una falla de la bandeja afecta a todos los proyectos, así que
  avisa a todos los supervisores disponibles.
- **Límite de REQ-19:** si Orca no responde o el plugin no corre, no hay por dónde avisar. Si `estado`
  falla desde que arrancó el plugin, no se sabe quién es el supervisor: queda en el log.
- Cómo se reconoce una pestaña dormida no está documentado por Orca y puede cambiar al actualizarlo.

# Plan

**Restricciones:** las globales de `plan.md`. Tests primero en cada tarea. Sin permisos ni dependencias
nuevas. `estado` cambia igual en sus dos copias.

## Orden de trabajo
La 10 va primero y puede cambiar la 12. Después, la 11 y la 13 en paralelo; la 12 tras la 11 y la 13,
porque comparte `panel.tsx`; la 14 y la 15, en ese orden, tras la 11, porque comparten `fuentes.ts`.

### Tarea 10: comprobar en vivo (sin código de producto)
Con un plugin y un workspace descartables, sobre una pestaña dormida de verdad:
- [ ] qué muestran `agents.list` y `terminal.list` del plugin, antes y después de despertarla;
- [ ] si `terminal.focus` la despierta por sí solo;
- [ ] si `terminal.sendText`, con su workspace activo, la despierta con un solo proceso y el mensaje llega
  una vez;
- [ ] si un correo de `orchestration` la despierta: define si REQ-20 llega a un orquestador dormido o
  pasa directo a REQ-21;
- [ ] con qué modelo y modo de permisos vuelve.

Si `sendText` no la despierta, o vuelve con menos restricciones, frenar y volver a Denis.

### Tarea 11: `estado` informa las dormidas (REQ-12, REQ-16)
**Archivos:** las dos copias de `estado`, `supervisar/tests/test_estado.py`.
- [ ] Una pestaña con `ptyId` nulo, `connected: true` y `verdict: exited`, que sea la del último alta de un
  intent abierto, sale en una lista nueva, `dormidas`, con los campos de `caidos`. También si está
  pausado: en ese caso no sale en `suspendidos`.
- [ ] Una viva, una caída, un `cierre:` y un intent archivado siguen como hoy. Sus preguntas siguen en la
  lista común.
- [ ] No cambia `is_live_terminal`; `test_guardia.py` pasa sin tocarlo.

### Tarea 12: el panel las muestra y las despierta (REQ-12 a REQ-15)
**Archivos:** `src/protocol.ts`, `src/fuentes.ts`, `src/worker.ts`, `src/reabrir.ts`, `src/panel.tsx`,
`src/panel.check.ts`, `README.md`, `test/reabrir.test.ts`, `test/worker.test.ts`, `test/panel.test.tsx`.
- [ ] Grupo «Dormida · N», plegado, fuera del contador. Un `estado` anterior, sin `dormidas`, da lista vacía.
- [ ] `reabrir` acepta una dormida: enfoca, espera el workspace activo, manda el mensaje una vez y espera
  hasta 30 s a que `agents.list` muestre esa sesión. No usa `terminal.read` ni crea pestañas.
- [ ] Tests: dos toques, un mensaje; no vuelve; vuelve otra sesión; ya había vuelto sola, solo enfoca;
  segundo plano y control ilegible; envío no aceptado.

### Tarea 13: ir a la pregunta que reemplaza (REQ-17, REQ-18)
**Archivos:** `src/panel.tsx`, `src/panel.check.ts`, `README.md`, `test/panel.test.tsx`.
- [ ] La nueva se reconoce por el «reemplaza a msg_…» de su texto, que el panel ya recibe, dentro del mismo
  proyecto. `ClosedNotice` suma a qué pregunta ir.
- [ ] Tests: con borrador y sin él; rechazo del envío; la nueva con borrador propio; cadena A → B → C, el
  botón va a C; la nueva ya cerrada, aviso sin botón; otro proyecto con el mismo id, sin botón; en ningún
  caso sale un `responder`.

### Tarea 14: avisar que el vigía no lee (REQ-19, REQ-22)
**Archivos:** `src/worker.ts`, `src/vigia-worker.ts`, `README.md`, `test/vigia-worker.test.ts`.
- [ ] Cuenta en memoria las fallas seguidas de la bandeja y de `estado`, por proyecto. A la tercera, envía
  `vigía: no puedo leer` con la operación y el código. Recuerda el supervisor de la última lectura buena.
- [ ] Mientras haya una falla sin avisar, relee cada 60 s: hoy, sin eventos de Orca, puede no releer.
- [ ] Tests: dos fallas y una buena, nada; tres, un aviso; cuatro, el mismo; se recupera y vuelve a fallar,
  otro; supervisor ocupado, reintenta; solo registrar, no envía; dos proyectos, un aviso a cada uno.

### Tarea 15: texto libre sin atender (REQ-20 a REQ-22)
**Archivos:** `src/fuentes.ts`, `src/vigia.ts`, `src/vigia-worker.ts`, `README.md`, `test/vigia.test.ts`,
`test/vigia-worker.test.ts`.
- [ ] Condición nueva, `h`: pregunta con `free_text`, su respuesta ya leída y el orquestador quieto. Vence al
  umbral desde lo último entre la respuesta y el comienzo de su quietud. La respuesta sin leer sigue
  siendo de las condiciones `a` y `g`.
- [ ] El episodio se guarda en `storage`, como en `g`, para no repetir el aviso tras un reinicio.
- [ ] Tests: atendida antes, nada; despierta una vez; sigue igual, un aviso al supervisor; atendida entre
  medio, ninguno; sin pestaña segura, directo al supervisor; otro texto libre, otro episodio; reinicio.

## Tests por requisito
| Requisito | Tarea |
| --- | --- |
| REQ-12 | 11 y 12 |
| REQ-13, REQ-14, REQ-15 | 12 |
| REQ-16 | 11, con `test_guardia.py` sin cambios |
| REQ-17, REQ-18 | 13 |
| REQ-19 | 14 |
| REQ-20, REQ-21 | 15 |
| REQ-22 | 14 y 15 |

## Riesgos
- Confundir dormida con muerta: por eso se exigen los tres campos juntos.
- Que el vigía despierte de más: una vez por respuesta y solo si el orquestador está quieto.
- Las tareas 14 y 15 cambian `vigia-worker.ts`, que ya avisa hoy: sus tests actuales pasan sin editarse.

## Entrega y vuelta atrás
La de `plan.md`: revisiones, tres audits, release, prueba final, `freno`, `update` y `restart`.
Comprobación: dormir un trabajo de prueba y tocarlo con el panel instalado: una pestaña, un proceso y un
mensaje. Reemplazar una pregunta de prueba con texto escrito. Tres `panel.refresh` seguidos sin fallas.
Señal para volver atrás: la de `plan.md`, más un aviso del vigía repetido o un borrador perdido.
