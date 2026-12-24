# Spec: qué espera cada trabajo (desde intent.md 2026-12-23)
Estado: borrador

«Trabajo» es un intent abierto con su orquestador. «Quieto»: la pestaña del orquestador existe, dormida o no, y él no
está trabajando, aunque otro agente trabaje en su carpeta.

## Requisitos
- REQ-1 MUST: el panel muestra cada trabajo quieto con lo que espera: «espera hasta que termine X».
  Origen: Resultado, "El panel dice qué espera cada trabajo que está esperando algo, «dormido o no»".
- REQ-2 MUST: con una pregunta o un conflicto abierto, la fila dice qué espera de Denis y cuál es, y eso gana sobre
  otro motivo; con varias, la más vieja y cuántas hay. Si ya contestó con otro texto, dice que espera que el
  orquestador lea su respuesta.
  Origen: Resultado, "se sabe, sin abrir la pestaña, si hace falta despertarla o hacer algo".
- REQ-3 MUST: cuando el trabajo retoma, su motivo deja de verse en la siguiente lectura del panel. Si después vuelve a
  quedar quieto sin avisar otro, el viejo no reaparece, salvo dentro de los 5 minutos de avisado.
  Origen: Resultado, "Cuando el trabajo retoma, el motivo viejo deja de verse".
- REQ-4 MUST: si un trabajo quieto no tiene motivo vigente, su fila dice «No avisó qué espera».
  Origen: Resultado, "Si un trabajo quieto, dormido o no, no informó su motivo, la fila lo dice; no se inventa uno".
- REQ-5 MUST: el orquestador avisa qué espera cada vez que termina un turno esperando algo, también a sus workers. Lo
  que depende de Denis va como pregunta. Vale con cualquier nivel.
  Origen: Usuarios y sistemas, "el orquestador avisa al quedarse esperando".
- REQ-6 MUST: `estado` informa lo mismo que el panel, en su texto y en su JSON.
  Origen: Usuarios y sistemas, "el script `estado`".
- REQ-7 MUST: un trabajo dormido sigue en «Dormida» y se despierta como hoy; solo suma motivo. Los
  despiertos van en una lista propia, aparte de las preguntas, y su fila lleva a la pestaña.
  Origen: Fuera de alcance, "Cambiar cuándo se duerme o se despierta una pestaña".
- REQ-8 MUST: un trabajo sin pestaña (cerrado, pausado o en el backlog) se ve igual que hoy. Uno pausado con pestaña
  se trata como cualquier quieto.
  Origen: Fuera de alcance, "Los trabajos sin pestaña […] siguen como hoy".
- REQ-9 MUST: los trabajos quietos no suman al contador de lo que necesita a Denis.
  Decisión del spec: lo que depende de Denis ya cuenta como pregunta (REQ-5).

## Escenarios
### Espera otro trabajo (REQ-1, REQ-5, REQ-6, REQ-9)
- GIVEN un orquestador aislado que lanzó workers, o que espera a que cierre otro trabajo, y terminó su turno
- WHEN Denis abre el panel o corre `estado`
- THEN lee ese motivo junto al trabajo, y el contador no sube

### Espera a Denis (REQ-2)
- GIVEN un trabajo quieto con una pregunta abierta y un motivo avisado
- WHEN Denis mira su fila
- THEN lee solo que espera su respuesta, y a cuál

### Retoma o no avisa (REQ-3, REQ-4)
- GIVEN un trabajo quieto con motivo
- WHEN retoma, y más de 5 minutos después de avisar vuelve a quedar quieto sin avisar otro
- THEN mientras trabaja no se ve ningún motivo, y después lee «No avisó qué espera», igual que si nunca avisó

### Dormido (REQ-7)
- GIVEN un trabajo dormido con motivo
- WHEN Denis lo toca
- THEN lee el motivo en «Dormida», y al tocarlo se despierta como hoy

### Fuera (REQ-8)
- GIVEN tres trabajos sin pestaña: pausado, cerrado y en el backlog
- WHEN Denis abre el panel
- THEN los ve igual que antes de este cambio

## Concerns
- Una pestaña frenada en un permiso o un diálogo no terminó su turno: no se muestra. Queda como límite.
- Margen y pendientes: `decisiones/1-canal-del-motivo.md`.
- Avisar depende de cumplir una regla (cambiarla pide el OK de Denis), y en segundo plano no hay hooks que obliguen. REQ-4 deja
  el olvido a la vista.
- El motivo es texto libre: no lleva secretos ni datos personales.
- Los orquestadores abiertos antes del cambio dirán «No avisó qué espera» hasta recargar la regla.
