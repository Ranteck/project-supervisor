# Spec: hook de handoff (desde intent.md 2026-12-23)
Estado: borrador

Datos: `relevamiento.md`. «Turno» es una respuesta del modelo, como en la medición del intent.

## Requisitos
- REQ-1 MUST: en cada turno de un supervisor o un orquestador se mide el contexto sin que el agente haga
  nada. Origen: Restricciones, "ni de que el agente decida medir".
- REQ-2 MUST: desde el 30 %, el agente recibe en cada turno la orden de traspasar y cuántos turnos de
  margen le quedan, también a mitad de una tarea, hasta que abre la sesión nueva. Origen: Resultado.
- REQ-3 MUST: pasados 5 turnos desde el 30 %, se rechaza todo lanzamiento (workers, subagentes, workflows,
  pestañas y worktrees) con el motivo, salvo lo que abre su propio traspaso.
  Origen: Restricciones, `msg_d55e6b35116a` y `msg_b1f90869360a`.
- REQ-4 MUST: ese bloqueo no impide revisar lo recibido, correr checks, commitear, mandar mensajes ni
  crear los pasos de un plan aceptado. Origen: Restricciones, "sí puede cerrar y guardar".
- REQ-5 MUST: desde el 30 %, si el agente quiere terminar su turno sin haber traspasado, se lo hace seguir
  con la orden; si aun así no traspasa, vale REQ-8. Origen: Resultado, "sin que Denis mire".
- REQ-6 MUST: el supervisor traspasa sin pedir OK y se lo dice a Denis en una línea.
  Origen: Restricciones, `msg_5eefc9f8f480`.
- REQ-7 MUST: workers, subagentes y sesiones sueltas no reciben orden ni bloqueo. Rige igual en los dos
  perfiles, en foco y en segundo plano. Origen: Restricciones, `msg_9d5021dced4c`; Usuarios.
- REQ-8 MUST: si el traspaso falla, no se puede medir o la sesión nueva arranca sobre el 30 %, no se abren
  más pestañas y Denis recibe un solo aviso por el panel. Si el resumen automático la baja del 30 %,
  terminan la orden y el bloqueo. Origen: Restricciones, "solo para cuando el traspaso falle".
- REQ-9 MUST: `supervisar` y `handoff-clear` dicen lo mismo que hace el hook. Origen: Restricciones, "Cambia la regla".
- REQ-10 MUST: 10 días después de instalarlo se repite la medición del intent con el mismo cálculo.
  Origen: Resultado, Medida.

## Escenarios
### Orden y margen (REQ-1, 2, 4)
- GIVEN un orquestador al 31 % que revisa una entrega
- THEN recibe la orden con el margen, termina la revisión, la registra y traspasa

### Bloqueo (REQ-3, 4)
- GIVEN un orquestador con 6 turnos pasados del 30 %
- WHEN lanza un worker, commitea y abre su traspaso
- THEN solo se rechaza el worker, con el motivo

### Fin de turno (REQ-5, 6)
- GIVEN un supervisor al 30 % que ya le contestó a Denis
- WHEN va a terminar el turno
- THEN sigue, avisa en una línea y la sesión nueva retoma su run

### Afuera (REQ-7)
- GIVEN un worker, un subagente y una sesión suelta al 40 %
- WHEN lanzan algo o terminan
- THEN no ven orden ni rechazo

### Fallas (REQ-8)
- GIVEN un traspaso que no abre, una medición imposible o una sesión que nace al 35 %
- THEN hay un solo aviso en el panel, ninguna pestaña de más y ningún ciclo

### Reglas y medida (REQ-9, 10)
- WHEN se leen las dos skills · THEN ninguna pide proponerle el traspaso a Denis.
- WHEN pasan 10 días · THEN un informe compara gasto y turnos por rol con los de hoy.

## Concerns
- **La meta de turnos del intent no se puede cumplir.** Pide 5, pero el traspaso solo ya lleva 6 (mediana)
  y 13 en los largos. Propongo que 9 de cada 10 sesiones cierren en 18 o menos (5 + 13; hoy, 87).
  Requiere enmendar el intent.
- **Subagentes:** pasado el margen, revisa sin ellos.
- **La charla con el supervisor** puede cambiar de pestaña.
- **Lo que vive en la sesión** (despertadores, tareas en segundo plano) se pierde al cerrarla: el plan
  tiene que pasarlo a la nueva.
- **Es una guarda contra olvidos:** un comando disfrazado puede eludirla.
- **Sesiones sin rol reconocible:** quedan afuera; son el 13 % del gasto pasado del umbral.
