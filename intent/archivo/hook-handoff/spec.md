# Spec: hook de handoff (desde intent.md 2026-12-23, enmendado)
Estado: aceptado
Aprobación: Denis, `msg_f90a3c5da5ec` a la pregunta `msg_daf49d0d16c5` (a, margen de 5 turnos), commit 8d545f0.
Enmienda de REQ-9 (2026-12-23): Denis, `msg_d0040f084f3c` a la pregunta `msg_d8639383a92a` (a, avisar en cada falla nueva).
Enmienda de REQ-5 (2026-12-24): Denis, `msg_6198f91645ff` (a, dejar terminar el turno si hay un subagente propio en ejecución durante el margen; motivo: evitar ordenar el traspaso o caer en «terminó dos veces» mientras se espera un subagente en curso).

Datos: `relevamiento.md`. «Turno»: una respuesta del modelo. «Traspasó»: la sesión nueva tomó el run.

## Requisitos
- REQ-1 MUST: en cada turno de un supervisor u orquestador (con supervisor o sin él) se mide el contexto
  solo, con un turno de atraso como máximo. Origen: Restricciones, "ni de que el
  agente decida medir".
- REQ-2 MUST: desde el 30 % inclusive y hasta que traspasó, recibe en cada turno la orden de traspasar y el
  margen que queda. El margen es para cerrar lo empezado. Origen: Resultado; "solo entre pasos".
- REQ-3 MUST: desde el sexto turno se rechaza, con el motivo, lanzar workers, subagentes, workflows,
  pestañas y worktrees, salvo para su propio traspaso. Origen: `msg_d55e6b35116a`, `msg_b1f90869360a`.
- REQ-4 MUST: el bloqueo no impide revisar, correr checks, commitear, pushear, mandar mensajes ni crear los
  pasos de un plan aceptado. Origen: "sí puede cerrar".
- REQ-5 MUST: si va a terminar un turno sobre el 30 % sin traspasar, se lo hace seguir una vez con la orden,
  aunque espere una respuesta de Denis: la pregunta pasa a la nueva. Si durante los primeros 5 turnos sobre
  el umbral `background_tasks` trae un subagente propio en ejecución (`type: "subagent"`, `status: "running"`),
  el Stop de la orden deja terminar el turno sin emitir nada ni cambiar el estado (ni `stop_prompt_ids`), y
  registra el evento; no cuentan comandos de fondo ni aplica a «esperando» ni a «falla». Desde el turno 6, o
  sin subagente en ejecución, sigue como arriba. Origen: "sin que Denis mire"; `msg_6198f91645ff`.
- REQ-6 MUST: el supervisor traspasa sin pedir OK y se lo dice a Denis en una línea.
  Origen: `msg_5eefc9f8f480`.
- REQ-7 MUST: workers, subagentes y sesiones sueltas no reciben orden ni bloqueo. Rige en los dos perfiles,
  en foco y en segundo plano. Origen: `msg_9d5021dced4c`; Usuarios.
- REQ-8 MUST: la vieja no se cierra hasta que la nueva tomó el run y recibió preguntas, avisos, workers
  activos y despertadores. Origen: `menos-tokens`, "que no se pierda info necesaria".
- REQ-9 MUST: si el traspaso falla, no se puede medir o la sesión nace sobre el 30 %, cesan la orden y
  REQ-5, no se abren más pestañas y sale un aviso: al panel o, en turno noche, al informe. Es uno por
  sesión, salvo el del traspaso fallido, que sale de nuevo si falla otra vez después de desbloquearse. El
  bloqueo sigue solo si falló el traspaso, hasta que se logre o el resumen automático baje del 30 %.
  Quedarse sin cuota no es una falla: espera sin avisar y traspasa cuando vuelve.
  Origen: "solo para cuando el traspaso falle"; `msg_d55e6b35116a`; `msg_5ed1501c1285`; `msg_d0040f084f3c`.
- REQ-10 MUST: las reglas de `supervisar` (también en segundo plano) y `handoff-clear` coinciden con el
  hook. Siguen vigentes no empezar pasos desde el 30 % y traspasar al aceptarse el plan. Origen: "Cambia
  la regla".
- REQ-11 MUST: a los 10 días se repite la medición con `medir.py`, por rol y perfil. Origen: Medida.

## Escenarios
### Margen y bloqueo (REQ-1 a 4)
- GIVEN un orquestador que llega al 30 % revisando una entrega
- WHEN en el quinto turno la registra y en el sexto lanza un worker, commitea y abre su traspaso
- THEN vio la orden en cada turno y solo se rechaza el worker

### Fin de turno (REQ-5, 6)
- GIVEN un supervisor al 30 % con una pregunta abierta a Denis
- WHEN va a terminar el turno
- THEN avisa en una línea y la nueva sigue con su run y esa pregunta

### Afuera (REQ-7)
- GIVEN un worker, un subagente y una sesión suelta al 40 %
- THEN lanzan y terminan sin orden ni rechazo

### Toma (REQ-8, 9)
- GIVEN una sesión nueva que no toma el run (`aislado` caído)
- THEN la vieja queda abierta con sus despertadores, avisa una vez, puede terminar turnos y no lanza
- GIVEN que el traspaso falló, el resumen automático bajó del 30 % y falla otro traspaso · THEN avisa otra vez
- GIVEN que falta cuota · THEN espera sin avisar y, al volver, traspasa

### Sin medida o nacida al 35 % (REQ-9)
- THEN avisa una vez y trabaja sin orden ni bloqueo

### Reglas y medida (REQ-10, 11)
- WHEN se comparan las reglas con el hook · THEN ninguna lo contradice.
- WHEN pasan 10 días · THEN un informe compara con la línea de base.

## Concerns
- **Meta de 15 turnos:** es una estimación (5 de margen, 8 de traspaso, 2 de resguardo).
- **Subagentes:** pasado el margen, revisa sin ellos.
- **La charla con el supervisor** puede cambiar de pestaña.
- **Es una guarda contra olvidos:** un comando disfrazado puede eludirla.
- **Orquestadores sin run ni nombre `orq-…`:** el hook no los reconoce y quedan afuera.
