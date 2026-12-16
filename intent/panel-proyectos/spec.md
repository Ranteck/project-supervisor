# Spec: plegar preguntas por proyecto (desde intent.md 2026-12-16)
Estado: borrador

## Requisitos
- REQ-1 MUST: en la lista del panel, cada proyecto con preguntas o conflictos abiertos forma un
  grupo que se puede plegar y desplegar con un toque en su encabezado. Origen: Resultado esperado,
  "se pliegan los grupos que no interesan".
- REQ-2 MUST: un grupo plegado sigue a la vista con el nombre del proyecto y la cantidad de
  preguntas y conflictos abiertos que tiene, y esconde sus filas. Origen: Resultado esperado,
  "siguen visibles, con su cantidad"; Fuera de alcance, "un grupo plegado sigue a la vista".
- REQ-3 MUST: un grupo arranca desplegado mientras Denis no lo haya plegado, como hoy. Origen:
  Problema, "no hay forma de achicar un grupo" (lo demás no cambia).
- REQ-4 MUST: el plegado de cada proyecto se recuerda al cerrar y reabrir el panel y al
  reiniciar Orca, hasta que Denis lo despliegue. Origen: Preguntas abiertas, primera; Problema,
  "proyectos que no esté usando" (es un estado que dura).
- REQ-5 MUST: una pregunta o conflicto nuevo en un grupo plegado no lo despliega; solo sube su
  cantidad. Origen: Preguntas abiertas, tercera; Resultado esperado, minimizar los que no usa.
- REQ-6 MUST: el título «Te necesita 1» / «Te necesitan N» sigue contando todas las preguntas
  abiertas, también las de grupos plegados. Origen: Preguntas abiertas, segunda; Fuera de
  alcance, plegar no es "dejar de recibir sus preguntas".
- REQ-7 MUST: después de responder o marcar como resuelta, el panel pasa a la siguiente pregunta
  de un grupo desplegado y «N de M» cuenta solo las de grupos desplegados; si no queda ninguna,
  vuelve a la lista. Origen: Preguntas abiertas, cuarta; Resultado esperado.
- REQ-8 MUST: plegar no cambia qué preguntas reciben el bot de Orca, Telegram y `estado`, ni
  cuándo. Origen: Restricciones, "el bot de Orca y Telegram no cambian";
  Fuera de alcance.
- REQ-9 MUST: el grupo usa un componente del kit de Orca y cumple las 8 reglas de diseño de
  `panel-claridad`. Origen: Restricciones.

## Capacidades y escenarios
### Plegar y desplegar (REQ-1, REQ-2, REQ-3)
- GIVEN el panel con 3 preguntas de «alfa» y 1 de «beta», nada plegado
- WHEN Denis toca el encabezado de «alfa»
- THEN «alfa» muestra su nombre y «3» sin sus filas, y la pregunta de «beta» sigue a la vista
- WHEN Denis vuelve a tocar el encabezado de «alfa»
- THEN reaparecen sus 3 filas

### Recordar el plegado (REQ-4)
- GIVEN «alfa» plegado
- WHEN Denis cierra y reabre el panel, o reinicia Orca
- THEN «alfa» sigue plegado y «beta» sigue desplegado

### Llega una pregunta nueva (REQ-5, REQ-6)
- GIVEN «alfa» plegado con 3 preguntas y el título «Te necesitan 4»
- WHEN llega una cuarta pregunta de «alfa»
- THEN «alfa» sigue plegado con «4», y el título dice «Te necesitan 5»

### Siguiente pregunta tras responder (REQ-7)
- GIVEN «alfa» plegado y 2 preguntas de «beta» desplegado
- WHEN Denis responde la primera de «beta»
- THEN el panel abre la segunda de «beta», y el aviso dice «1 de 1»
- WHEN Denis responde esa también
- THEN el panel vuelve a la lista, sin abrir preguntas de «alfa»

### Sin efecto fuera del panel (REQ-8)
- GIVEN «alfa» plegado y el modo «Fuera de la PC» encendido
- WHEN llega una pregunta de «alfa»
- THEN el bot la reenvía al celular como antes

## Concerns
- REQ-6: con un proyecto plegado y lleno de preguntas, el número del título puede seguir
  pareciendo alto. Elegí contar todo porque esas preguntas siguen esperando y van igual al
  celular; la alternativa es que el título cuente solo las desplegadas.
- REQ-4: el plegado se guarda con el id que Orca le da al proyecto. Si un proyecto se vuelve a
  registrar con otro id, arranca desplegado.
- Rechazado: mandar los grupos plegados al final; cambia un orden que no se pidió cambiar.
