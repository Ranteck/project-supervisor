# Spec: qué espera cada trabajo (desde intent.md 2026-12-23)
Estado: borrador

«Trabajo» es un intent abierto con su orquestador. «Quieto»: la pestaña del orquestador existe, dormida o no, y él no
está trabajando, aunque otro agente trabaje en su carpeta.

## Requisitos
- REQ-1 MUST: el panel muestra cada trabajo quieto con lo que espera: «espera hasta que termine X».
  Origen: Resultado, "El panel dice qué espera cada trabajo que está esperando algo, «dormido o no»".
- REQ-2 MUST: la frase dice qué tiene que pasar y, si depende de Denis, qué tiene que hacer él. Si es una pregunta
  abierta, nombra esa pregunta.
  Origen: Resultado, "se sabe, sin abrir la pestaña, si hace falta despertarla o hacer algo".
- REQ-3 MUST: cuando el trabajo retoma, su motivo deja de verse en la siguiente lectura del panel. Si después vuelve a
  quedar quieto sin avisar otro, el viejo no reaparece, salvo dentro de los 5 minutos de avisado.
  Origen: Resultado, "Cuando el trabajo retoma, el motivo viejo deja de verse".
- REQ-4 MUST: si un trabajo quieto no tiene motivo vigente, su fila dice «No avisó qué espera».
  Origen: Resultado, "Si un trabajo quieto, dormido o no, no informó su motivo, la fila lo dice; no se inventa uno".
- REQ-5 MUST: el orquestador avisa qué espera cada vez que termina un turno esperando algo que no sea una pregunta a
  Denis ya abierta. Vale con cualquier nivel.
  Origen: Usuarios y sistemas, "el orquestador avisa al quedarse esperando".
- REQ-6 MUST: `estado` informa lo mismo que el panel, en su texto y en su JSON.
  Origen: Usuarios y sistemas, "el script `estado`".
- REQ-7 MUST: un trabajo dormido sigue en «Dormida» y se despierta como hoy; solo suma motivo. Uno quieto y despierto
  no sale en «Dormida» y su fila lleva a la pestaña.
  Origen: Fuera de alcance, "Cambiar cuándo se duerme o se despierta una pestaña".
- REQ-8 MUST: un trabajo sin pestaña, pausado o cerrado se ve igual que hoy, sin motivo.
  Origen: Fuera de alcance, "Los trabajos sin pestaña […] siguen como hoy".
- REQ-9 MUST: los trabajos quietos no suman al contador de lo que necesita a Denis.
  Origen: Resultado, "si hace falta […] hacer algo": eso ya cuenta como pregunta.
- REQ-10 SHOULD: avisar qué se espera no despierta ni le gasta un turno al supervisor.
  Origen: Restricciones, "Intent nuevo y chico".

## Escenarios
### Espera otro trabajo (REQ-1, REQ-5, REQ-6, REQ-9)
- GIVEN un orquestador aislado que terminó su turno y avisó que espera a que cierre otro trabajo
- WHEN Denis abre el panel o corre `estado`
- THEN lee ese motivo junto al nombre del trabajo, y el contador no sube

### Espera a Denis (REQ-2)
- GIVEN un trabajo quieto con una pregunta abierta
- WHEN Denis mira su fila
- THEN lee que espera su respuesta y a cuál

### Retoma o no avisa (REQ-3, REQ-4)
- GIVEN un trabajo quieto con motivo
- WHEN retoma, y más de 5 minutos después de avisar vuelve a quedar quieto sin avisar otro
- THEN mientras trabaja no se ve ningún motivo, y después lee «No avisó qué espera», igual que si nunca avisó

### Dormido (REQ-7)
- GIVEN un trabajo dormido con motivo
- WHEN Denis lo toca
- THEN lee el motivo en «Dormida», y al tocarlo se despierta como hoy

### Fuera (REQ-8)
- GIVEN un trabajo pausado, uno cerrado y uno sin pestaña
- WHEN Denis abre el panel
- THEN los ve igual que antes de este cambio

## Concerns
- El margen de 5 minutos y lo que falta comprobar están en `decisiones/1-canal-del-motivo.md`.
- Avisar depende de cumplir una regla (cambiarla pide el OK de Denis), y en segundo plano no hay hooks que obliguen. REQ-4 deja
  el olvido a la vista.
- El motivo es texto libre: no lleva secretos ni datos personales.
- Los orquestadores abiertos antes del cambio dirán «No avisó qué espera» hasta recargar la regla.
