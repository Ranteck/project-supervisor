# Entrega 3: pestañas dormidas, preguntas reemplazadas y avisos del vigía (plan)
Estado: borrador · Fecha: 2026-12-23

El spec está aceptado y en `spec.md`, «Entrega 3». Al aceptarse el plan, las tareas pasan a `plan.md`.

## Decisiones de Denis (2026-12-23, por el panel)
| Tema | Respuesta |
| --- | --- |
| Dónde se ven los trabajos dormidos (`msg_d9d3dd19a4fe`) | a) Grupo aparte, «Dormida», plegado y fuera del contador |
| Pregunta reemplazada mientras se escribe (`msg_f5867c5fad96`) | a) Enmendar el intent y sumarla |
| El vigía no puede leer sus datos (`msg_25909677eb2c`) | b) El vigía le avisa al supervisor |
| Texto libre sin atender (`msg_27a9c5919938`) | a) Despierta directo al orquestador y, si no reacciona, le avisa al supervisor |

# Plan

**Restricciones:** las globales de `plan.md`. Tests primero en cada tarea. Sin permisos ni dependencias
nuevas. `estado` cambia igual en sus dos copias.

## Orden de trabajo
La 10 y la 11 van en paralelo. Después, de a una, porque comparten archivos: 13, 12, 14 y 15. Si la 10 frena
la 12, siguen la 14 y la 15.

### Tarea 10: comprobar en vivo (sin código de producto)
Con un plugin y un workspace descartables, sobre una pestaña de Claude dormida de verdad:
- [ ] cómo despertarla sin entregarle texto ni un Enter, que podría aceptar un diálogo. En este orden:
  `orca terminal send` sin texto desde un proceso del worker; `terminal.sendText` sin texto; `terminal.focus`;
- [ ] que después `agents.list` muestre su sesión, con un solo proceso, y qué muestra mientras duerme;
- [ ] que el mensaje, enviado recién entonces, llegue una vez;
- [ ] si un correo de `orchestration` la despierta: define si los avisos llegan a un supervisor dormido;
- [ ] con qué modelo y modo de permisos vuelve;
- [ ] qué da `terminal list` para una pestaña de Claude cuyo proceso se mató: no puede parecer dormida.

Frenar y volver a Denis si vuelve con menos restricciones, si no hay forma de comprobar la conversación antes
de escribirle, o si solo despierta al ir a ella: el intent dice que el panel no va a una sesión distinta.

### Tarea 11: `estado` informa las dormidas y los reemplazos (REQ-12, REQ-16, REQ-17)
**Archivos:** las dos copias de `estado`, `supervisar/tests/test_estado.py`.
- [ ] Una pestaña con `ptyId` presente y nulo, `connected: true` y `verdict: exited`, que sea la del último
  alta de un intent abierto y siga en su carpeta, sale en una lista nueva, `dormidas`, con los campos de
  `caidos` y el handle de esa pestaña. También si está pausado: en ese caso no sale en `suspendidos`.
- [ ] Una viva, una caída, una sin el campo `ptyId`, un `cierre:` y un intent archivado siguen como hoy. Sus
  preguntas siguen en la lista común.
- [ ] Cada pregunta abierta trae `replaces`: los ids que reemplaza, también a través de otras (A → B → C: C
  trae A y B). Sale de la misma regla que hoy cierra las reemplazadas.
- [ ] No cambia `is_live_terminal`; `test_guardia.py` pasa sin tocarlo.

### Tarea 12: el panel las muestra y las despierta (REQ-12 a REQ-15)
**Archivos:** `src/protocol.ts`, `src/fuentes.ts`, `src/worker.ts`, `src/reabrir.ts`, `src/panel.tsx`,
`src/panel.check.ts`, `README.md`, `test/reabrir.test.ts`, `test/worker.test.ts`, `test/panel.test.tsx`.
- [ ] Grupo «Dormida · N», plegado, fuera del contador. Un `estado` anterior, sin `dormidas`, da lista vacía.
- [ ] `reabrir` acepta una dormida: despierta la pestaña de ese handle, sin buscarla por título, como diga la
  tarea 10; espera hasta 30 s a que `agents.list` muestre esa sesión en esa pestaña, y recién ahí usa
  `resume`, que ya enfoca, vuelve a comprobar y manda el mensaje una vez. No crea pestañas.
- [ ] Tests: dos toques, un mensaje; dos pestañas con el mismo título, solo la de la fila; no vuelve, cero
  mensajes, y otro toque después tampoco duplica; vuelve otra sesión, cero mensajes y sin ir a ella; ya había
  vuelto sola, solo enfoca; segundo plano y control ilegible; envío no aceptado o incierto, no se repite.

### Tarea 13: ir a la pregunta que reemplaza (REQ-17, REQ-18)
**Archivos:** `src/protocol.ts`, `src/fuentes.ts`, `src/panel.tsx`, `src/panel.check.ts`, `README.md`,
`test/worker.test.ts`, `test/panel.test.tsx`.
- [ ] La nueva es la pregunta abierta del mismo proyecto cuyo `replaces` incluye a la vieja. Un `estado`
  anterior, sin ese campo, deja el aviso sin botón. `ClosedNotice` suma a qué pregunta ir.
- [ ] Tests: con borrador y sin él; rechazo del envío; la nueva con borrador propio; A → B → C sin haber leído
  B, el botón va a C; la nueva ya cerrada, aviso sin botón; otro proyecto, sin botón; en ningún caso sale un
  `responder`.

### Tarea 14: avisar que el vigía no lee (REQ-19, REQ-22, REQ-23)
**Archivos:** `src/fuentes.ts`, `src/worker.ts`, `src/vigia-worker.ts`, `README.md`, `test/worker.test.ts`,
`test/vigia-worker.test.ts`.
- [ ] `snapshot` devuelve por proyecto y por lectura (`estado`, bandeja) si salió bien, falló y con qué código, o
  no se intentó. Solo un éxito de esa lectura reinicia su cuenta; «no se intentó» no la mueve.
- [ ] A la tercera falla envía `vigía: no puedo leer` con la operación y el código, aunque no se haya podido leer
  ningún proyecto: usa el run, la pestaña y el workspace del supervisor de la última lectura buena.
- [ ] El aviso entregado o incierto se guarda en `storage` y se borra con el éxito de esa lectura. Un rechazo
  confirmado se reintenta.
- [ ] Mientras haya una falla sin avisar, relee cada 60 s, también si la lectura entera terminó en excepción.
- [ ] Tests: dos fallas y una buena, nada; tres, un aviso; cuatro, el mismo; se recupera y vuelve a fallar, otro;
  reinicio, ninguno más; falla la bandeja, después `estado` y después otra vez la bandeja, la cuenta sigue;
  fallan todos los `estado`; dos proyectos con códigos distintos; supervisor ocupado o ausente, le llega
  después; solo registrar, no envía.

### Tarea 15: texto libre sin atender (REQ-20 a REQ-23)
**Archivos:** `src/fuentes.ts`, `src/vigia.ts`, `src/vigia-worker.ts`, `README.md`, `test/vigia.test.ts`,
`test/vigia-worker.test.ts`.
- [ ] Condición nueva, `h`: pregunta abierta con `free_text`, todas sus respuestas en la bandeja (mismo hilo) ya
  leídas y el orquestador quieto. Vence al umbral desde lo último entre la respuesta más nueva y el comienzo de
  su quietud; esa respuesta identifica el episodio. Con una sin leer siguen `a` y `g`.
- [ ] La bandeja trae también las respuestas a los runs con `free_text` abierto cuya pestaña no figura. Sin
  ninguna respuesta a la vista, `h` no da por leída la pregunta.
- [ ] Si `g` o `a` ya despertaron ese run en la misma lectura, `h` espera a la siguiente. Ese despertar no
  reemplaza al de `h`: uno avisa que hay algo sin leer y el otro, que lo leyó y no lo atendió.
- [ ] Orquestador dormido, con la lectura completa: se lo despierta por correo si la tarea 10 mostró que
  funciona y vuelve con los mismos permisos; si no, directo al supervisor. Sin pestaña, directo al supervisor.
- [ ] El episodio va en `storage`, pero no copia el cierre de `g`: el segundo plazo es el umbral configurado, no
  dos minutos; antes de avisar comprueba que siga sin atender; y sin supervisor queda pendiente, no cerrado.
- [ ] Tests: atendida antes, nada; despierta una vez; sigue igual, un aviso; atendida entre medio, ninguno;
  dormido; sin pestaña en la lista; dos respuestas, la última sin leer, nada; pasa de no leída a leída tras un
  aviso de `a` o `g`; `g` y `h` a la vez, un solo despertar; otro texto libre, otro episodio; proyecto ilegible,
  no se cierra; supervisor ausente u ocupado, le llega después; reinicio.

## Tests por requisito
| Requisito | Tarea |
| --- | --- |
| REQ-12 | 11 y 12 |
| REQ-13, REQ-14, REQ-15 | 12 |
| REQ-16 | 11, con `test_guardia.py` sin cambios |
| REQ-17 | 11 y 13 |
| REQ-18 | 13 |
| REQ-19 | 14 |
| REQ-20, REQ-21 | 15 |
| REQ-22, REQ-23 | 14 y 15 |

## Riesgos
- Confundir dormida con muerta: por eso se exigen los tres campos juntos. El 2026-12-23, de 44 pestañas, los
  cumplían siete, todas de agentes; las 28 cerradas tenían `connected: false`.
- Que el vigía despierte de más: una vez por respuesta y solo si el orquestador está quieto.
- Las tareas 14 y 15 cambian `vigia-worker.ts`, que ya avisa hoy: sus tests actuales pasan sin editarse.

## Entrega y vuelta atrás
La de `plan.md`: revisiones, tres audits, release, prueba final, `freno`, `update` y `restart`.
Comprobación: dormir un trabajo de prueba y tocarlo con el panel instalado: una pestaña, un proceso y un
mensaje. Reemplazar una pregunta de prueba con texto escrito. Tres `panel.refresh` seguidos sin fallas.
Señal para volver atrás: la de `plan.md`, más un aviso del vigía repetido o un borrador perdido.
