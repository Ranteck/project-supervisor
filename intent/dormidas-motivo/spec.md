# Spec: qué espera cada trabajo (desde intent.md 2026-12-23)
Estado: borrador

«Trabajo» es un intent abierto con su orquestador. «Quieto» es que su pestaña existe, dormida o no, y su agente no
está trabajando.

## Requisitos
- REQ-1 MUST: el panel muestra cada trabajo quieto con lo que espera, en una frase del tipo «espera hasta que termine X».
  Origen: Resultado, "El panel dice qué espera cada trabajo que está esperando algo, «dormido o no»".
- REQ-2 MUST: la frase dice qué tiene que pasar y, si depende de Denis, qué tiene que hacer él. Si es una pregunta
  abierta, nombra esa pregunta.
  Origen: Resultado, "se sabe, sin abrir la pestaña, si hace falta despertarla o hacer algo".
- REQ-3 MUST: cuando el trabajo retoma, su motivo deja de verse en la siguiente lectura del panel. Si después vuelve a
  quedar quieto sin avisar otro, el viejo no reaparece.
  Origen: Resultado, "Cuando el trabajo retoma, el motivo viejo deja de verse".
- REQ-4 MUST: si un trabajo quieto no tiene motivo vigente, su fila dice «No avisó qué espera».
  Origen: Resultado, "Si un trabajo quieto, dormido o no, no informó su motivo, la fila lo dice; no se inventa uno".
- REQ-5 MUST: el orquestador avisa qué espera cada vez que termina un turno esperando algo que no sea una pregunta a
  Denis ya abierta. Vale con cualquier nivel, también adentro de `aislado`.
  Origen: Usuarios y sistemas, "el orquestador avisa al quedarse esperando"; Problema, "En segundo plano el hueco es mayor".
- REQ-6 MUST: `estado` informa lo mismo que el panel, en su texto y en su JSON.
  Origen: Usuarios y sistemas, "el script `estado`".
- REQ-7 MUST: un trabajo dormido sigue en «Dormida» y se despierta como hoy; solo suma su motivo. Uno quieto y despierto
  no sale en «Dormida» y su fila lleva a la pestaña.
  Origen: Fuera de alcance, "Cambiar cuándo se duerme o se despierta una pestaña".
- REQ-8 MUST: un trabajo sin pestaña, pausado o cerrado se ve igual que hoy, sin motivo.
  Origen: Fuera de alcance, "Los trabajos sin pestaña […] siguen como hoy".
- REQ-9 MUST: los trabajos quietos no suman al contador de lo que necesita a Denis.
  Origen: Resultado, "se sabe […] si hace falta […] hacer algo": lo que lo necesita ya cuenta como pregunta.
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
- THEN lee que espera su respuesta y a cuál pregunta

### Retoma (REQ-3)
- GIVEN un trabajo quieto con motivo
- WHEN retoma, y después vuelve a quedar quieto sin avisar
- THEN mientras trabaja no se ve ningún motivo, y al quedar quieto se lee «No avisó qué espera»

### Sin motivo (REQ-4)
- GIVEN un trabajo quieto, dormido o despierto, que nunca avisó
- WHEN Denis mira su fila
- THEN lee «No avisó qué espera»

### Dormido (REQ-7)
- GIVEN un trabajo dormido con motivo
- WHEN Denis lo mira y lo toca
- THEN lee el motivo en «Dormida», y al tocarlo se despierta como hoy

### Fuera (REQ-8)
- GIVEN un trabajo pausado, uno cerrado y uno sin pestaña
- WHEN Denis abre el panel
- THEN los ve igual que antes de este cambio

## Concerns
- Que el orquestador avise depende de que cumpla una regla, y en segundo plano no hay hooks que lo obliguen. REQ-4 deja
  el olvido a la vista en vez de ocultarlo.
- Cambiar esa regla pide el OK de Denis antes de integrarla.
- El motivo es texto libre que pasa por Orca y se ve en el panel: no lleva secretos ni datos personales.
- Los orquestadores abiertos antes del cambio no conocen la regla: van a decir «No avisó qué espera» hasta recargarla.
