# 1. Quién detecta y quién manda los avisos
Estado: aceptada · 2026-12-29 · `msg_36b5c588b6dc` · Fecha: 2026-12-29 · Firmó: Denis, con el plan

## Contexto
REQ-3 y REQ-6 piden avisos que hoy no manda nadie. El plugin sabe qué ítem corresponde a cada pregunta, pero vive dentro de Orca; `guardia` corre
cada 3 minutos fuera de Orca y ya avisa en la PC, con push y con «a) Visto».

## Opciones
- **REQ-3.** A: todo en el plugin; con el plugin caído no avisa nadie. B: el plugin anota las preguntas sin ítem; caído, parece que está todo bien.
  C: el plugin anota las que sí reconoció y `guardia` avisa por las que faltan.
- **REQ-6.** A: mensaje con «a) Visto» al run del supervisor, que ya llega a los tres canales. B: una clase nueva de aviso de pestaña que el plugin
  publique; pide otro camino de publicación y de respuesta, y Telegram no se entera.

## Elegida y por qué
C y A, con `guardia` para las dos: lo que falla, falla hacia avisar, y se usa lo que hay. Fable eligió lo mismo.

### Contrato 1: `~/.local/state/supervisar/bot-reconocidas.json` (0600, atómico)
`{"version": 1, "activacion": "<id de canales.json>", "at": <epoch s>, "reconocidas": ["msg_…"]}`
- **Escribe** el plugin al final de cada `refresh` que cargó sus marcas: los `msg_…` de todas las marcas guardadas con ítem enlazado, **sea cual sea la
  activación de la marca** y aunque la pregunta ya no esté en la lectura. Una lectura fallida no saca ninguna.
- **Lee** `guardia`. Universo: `questions` y las de cada fila de `caidos` de `estado`, sin `free_text`, sin `["a) Visto"]`, y con `created_at >= desde_ms` o `anteriores == "si"`. Vencida:
  600 s desde la más tardía entre su creación y `desde_ms`. Solo con el bot prendido.
- Vencidas sin reconocer: un episodio por proyecto y pasada, `sin-item:<proyecto>:<msg más vieja>`, `kind: "sin_item"`, `msgs: [msg_…]`. Vive mientras
  alguna siga abierta y una pregunta no entra en dos. Si `estado` falla en una pasada, el episodio se conserva, como los de caídas.
- Archivo inválido, de otra activación o con `at` de más de 300 s, en dos pasadas seguidas y con alguna vencida sin avisar: un episodio
  `bot-relevo:<msg más vieja>` con todas ellas, sin los otros. Vive como los `sin-item`: una pregunta ya avisada no entra en otro, y una nueva sí avisa. Sin archivo: plugin viejo, no se evalúa y la pasada sale `degraded` (`sin_archivo_bot`).

### Contrato 2: el aviso de una sesión suelta
- **Mensaje:** de la pestaña del supervisor a su run, nunca de la suelta: la respuesta vuelve a quien manda.
  Asunto `pregunta: <proyecto>: la pestaña <título> espera tu respuesta`; cuerpo de `_CUERPO_AVISO_ORCA` más `pestaña: term_…` antes de `resumen:`.
- **`estado`:** con única opción `a) Visto` y `pestaña:` válida, la fila lleva `"suelta": true` y esa pestaña como `terminal`,
  también en `closed_questions`. El plugin guarda `suelta` en su marca. Los avisos de caída no cambian.
- **Respuesta:** con `suelta`, solo vale `a) Visto`. Otro texto no se manda a nadie: `responder` sale con `aviso_sin_respuesta`, que en el
  plugin es un rechazo y no un «sin confirmar», y el ítem o Telegram dicen que no llegó y que se contesta en la pestaña. Un comentario en el ítem cerrado, igual:
  no va a ninguna pestaña.
- **Retiro:** `decisión: <msg_id>` con `anulada: contestada en la pestaña` o `anulada: pestaña cerrada`.

### Contrato 3: `~/.local/state/supervisar/sueltas/<ORCA_TERMINAL_HANDLE>.json` (0600)
`{"version": 1, "sesion": str, "at": <epoch s>, "tipo": "pregunta" | "ventana", "common_dir": str}`
- **Escribe** `sin-mandar`, donde hoy sale porque la sesión no es supervisor ni orquestador, y antes de una ventana. Si ya existe, conserva `at`.
- **Borran** `UserPromptSubmit`, la ventana contestada y `SessionEnd`. No lo borra un `prompt` que empieza con `<task-notification`, `Another Claude session` o
  `You have <n> orchestration message`: así empiezan los turnos que no abrió Denis en las últimas 60 sesiones del repo. El hook no trae otro dato del origen.
- **Registro:** `sin-mandar.log` y el evento de `guardia` anotan, sin texto, cada suelta que preguntó, qué borró su archivo, y cada aviso y retiro.
- **Lee** `guardia`, en una etapa final con estado propio, `~/.local/state/supervisar-control/sueltas.json`:
  `{"version": 1, "avisos": {"<handle>": {"msg_id", "common_dir", "at"}}}`. Avisa a los 600 s si la pestaña vive y `worker-list`, leído entero, no la trae
  como worker. Si `at` cambió, retira el aviso anterior. Los chats del bot no corren en un repo y no llegan acá. Si no puede saberlo, no avisa y lo registra. Se saltea si la pasada lleva 60 s.

**Cambios sobre la respuesta de Fable**, comprobados en el código: la activación de la marca no filtra, porque el plugin nunca la actualiza
(`bot-worker.ts`, `dueForward` saltea lo ya marcado); `telegram` no pasa por `responder`; «dos pasadas» evita el aviso falso al despertar la PC; un `Stop`
sin pregunta no borra el archivo, porque ese turno puede no ser de Denis; `suelta` deja igual los avisos de caída, que el spec no toca.
Sin verificar: esos comienzos de `prompt` en la entrada del hook; se midieron en las transcripciones (primer paso de la tarea 5).

**Cambio del 2026-12-29, por la revisión de la entrega 1:** con un único `bot-relevo`, mientras siguiera abierta una de sus preguntas las nuevas quedaban sin
aviso, también en otra caída. REQ-3 pide uno por pregunta.

## Consecuencias
`guardia` conoce el canal bot. Cada aviso despierta al supervisor: unos 5 por día, más su retiro.

## Cómo revertirla
Parte 1: revertir y borrar `bot-reconocidas.json`; una `guardia` vieja retira sola los episodios que no conoce. Parte 2: revertir y borrar `sueltas/` y `sueltas.json`.

## Quién decidió
El orquestador, `run_ba0c469e776a`, con la consulta a Fable 5.2 (xhigh, `ctx_2494e9942284`).
