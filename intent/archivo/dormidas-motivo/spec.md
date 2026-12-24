# Spec: qué espera cada trabajo (desde intent.md 2026-12-23)
Estado: aceptado · Firmó: orquestador · Revisión: ctx_0d87a4d930ee

«Trabajo» es un intent abierto con su orquestador. «Quieto»: la pestaña del orquestador existe, dormida o no, y él no
está trabajando, aunque otro agente de su carpeta sí.

## Requisitos
- REQ-1 MUST: el panel suma una lista que solo se lee, con un renglón por trabajo quieto, dormido o no: su nombre y qué
  espera, «Espera <motivo>» (p. ej. «Espera hasta que finalice la revisión»).
  Origen: Resultado, "qué espera cada trabajo", "dormido o no".
- REQ-2 MUST: lo que espera de Denis gana sobre el motivo. Con preguntas sin contestar o en conflicto, el renglón
  nombra la más vieja y cuántas más hay. Si solo quedan contestadas con otro texto, dice que espera que el orquestador
  lea la respuesta.
  Origen: Resultado, "si hace falta despertarla o hacer algo".
- REQ-3 MUST: al retomar, el motivo deja de verse en la siguiente lectura del panel. Si vuelve a quedar quieto sin
  avisar otro, el viejo no reaparece, salvo dentro de los 5 minutos de avisado.
  Origen: Resultado, "Cuando el trabajo retoma, el motivo viejo deja de verse".
- REQ-4 MUST: sin motivo vigente, el renglón dice «No avisó qué espera».
  Origen: Resultado, "no se inventa uno".
- REQ-5 MUST: el orquestador avisa qué espera cada vez que termina un turno esperando algo, incluidos sus
  workers. Lo que depende de Denis va como pregunta. Con cualquier nivel.
  Origen: Usuarios, "el orquestador avisa al quedarse esperando".
- REQ-6 MUST: `estado` informa lo mismo que el panel, en su texto y en su JSON.
  Origen: Usuarios, "el script `estado`".
- REQ-7 MUST: los grupos y botones de hoy, incluido «Dormida», no cambian; tampoco qué se puede despertar.
  Origen: Fuera de alcance, "Cambiar cuándo se duerme o se despierta una pestaña".
- REQ-8 MUST: un trabajo sin pestaña, o cerrado aunque la conserve, no entra en la lista. Uno pausado con pestaña, sí.
  Origen: Fuera de alcance, "Los trabajos sin pestaña […] siguen como hoy".
- REQ-9 MUST: la lista no suma al contador de lo que necesita a Denis.
  Decisión del spec: eso ya cuenta como pregunta (REQ-5).

## Escenarios
### Espera otro trabajo (REQ-1, REQ-5, REQ-6, REQ-9)
- GIVEN un orquestador que lanzó workers y terminó su turno
- WHEN Denis abre el panel o corre `estado`
- THEN lee el mismo motivo en los dos, y el contador no sube

### Espera a Denis (REQ-2)
- GIVEN un trabajo quieto con un motivo avisado, una pregunta contestada con otro texto y dos sin contestar
- WHEN Denis mira su renglón
- THEN lee que espera su respuesta, la más vieja, y que hay una más

### Retoma o no avisa (REQ-3, REQ-4)
- GIVEN un trabajo quieto con motivo
- WHEN retoma, y más de 5 minutos después de avisar queda quieto sin avisar otro
- THEN mientras trabaja no está en la lista, y después lee «No avisó qué espera»

### Dormido (REQ-1, REQ-7)
- GIVEN un trabajo dormido con motivo, en segundo plano o no
- WHEN Denis abre el panel
- THEN lee su motivo en la lista, y «Dormida» lo muestra y lo despierta, o no, igual que hoy

### Fuera (REQ-8)
- GIVEN un trabajo cerrado con la pestaña abierta, y otros sin ella: pausado, cerrado y en el backlog
- WHEN Denis abre el panel
- THEN ninguno está en la lista; se ven como hoy

## Concerns
Ver `decisiones/`.
- La lista no lleva a la pestaña: lo eligió Denis (`msg_f508216065cf`).
- No se ve una aislada que espera con algo de fondo, hasta que termina, ni una pestaña abierta sin agente.
- Frenada en un diálogo, puede decir «No avisó qué espera»; los abiertos también, hasta recargar la regla.
- Avisar depende de una regla; cambiarla pide el OK de Denis.
- El motivo va sin secretos ni datos personales.
