# Spec: decirle al revisor dónde se rompe cada repo (desde intent.md 2026-12-22)
Estado: aceptado
Aprobación: Denis, `msg_ccad850a5fe5` a la pregunta `msg_73ee7c02eaab` (a), sobre la versión `ad32248779c2`.

**Clase:** la misma causa, vista en el código, en dos tareas distintas; lo que comparte commit culpable, PR,
sesión o tarea cuenta una vez. **Hoja:** el `REVIEW.md` de la raíz.

## Requisitos
- REQ-1 MUST: project-supervisor y trading-engine tienen una hoja: qué es grave ahí, qué preguntarse
  cuando cambia cada parte y qué saltear. Origen: Resultado, «`REVIEW.md` corto»; Denis, `msg_0a39e2c2c610`.
- REQ-2 MUST: ninguna pasa las 60 líneas (criterio propio). Origen: ídem.
- REQ-3 MUST: cada línea sale de una clase; qué saltear, de un descarte repetido o de archivos generados.
  Origen: Resultado, «al menos dos veces».
- REQ-4 MUST: un registro aparte guarda la evidencia de cada línea (casos, dónde se vio la causa, hasta qué
  fecha llega) y las clases descartadas con su motivo. Origen: ídem.
- REQ-5 MUST: lo que un control o un test puede atrapar entero no entra a la hoja: queda en el registro, como
  propuesta que se le entrega a `aprender-de-fallas`. Si lo atrapa en parte, la hoja pregunta por el resto.
  Origen: Restricciones, «Lo que pueda atrapar un control».
- REQ-6 MUST: no repite house rules ni las instrucciones del repo. Origen: Restricciones, «No repite».
- REQ-7 MUST: house rules pide, en una línea, que quien revisa siga la hoja del repo si existe, sin que el
  encargo la nombre. Origen: Resultado, «Lo siguen todos»; Denis, `msg_482b875dae37`.
- REQ-8 MUST: salvo lo que manda saltear, se informa también lo que no nombra. No pide pasos ni firmas.
  Origen: Restricciones, «No agrega preguntas».
- REQ-9 MUST: se prueba que la siguen, sin que nadie la nombre, `/code-review` y un revisor de Claude. La
  prueba de Codex la corre el supervisor cuando se pueda lanzar, y no frena el cierre. Origen: Resultado, «no
  solo `/code-review`».
- REQ-10 MUST: en la revisión del piloto, el supervisor cuenta cuántos hallazgos y escapes (en trading-engine,
  `fix`) posteriores a la hoja caen en cada clase y cuántos afuera, o dice que no hubo. Al cerrar queda escrito
  cómo, donde esa revisión lo lee; la cuenta no frena el cierre. Origen: Resultado, «Medida».

## Capacidades y escenarios
### Contenido (REQ-1 a REQ-6)
- GIVEN una línea de una hoja · WHEN se la busca en el registro · THEN están sus dos tareas distintas o su cita.
- GIVEN una clase que un test atrapa entera · WHEN se arma la hoja · THEN está solo en el registro.

### Lectura (REQ-7 a REQ-9)
- GIVEN un cambio con una falla de una clase de la hoja y otra ajena, y un encargo que no la nombra · WHEN lo
  revisan · THEN su registro muestra que la abrieron o recibieron, y aparte se anota cuál de las dos informaron.

### Medida (REQ-10)
- GIVEN la revisión del piloto · WHEN se cuenta · THEN sale un número por clase, el de afuera y lo dudoso.

## Quién aplica
- **project-supervisor:** este orquestador, que también redacta la hoja de trading-engine y la línea.
- **trading-engine:** un orquestador de su supervisor, que contrasta la hoja con el código antes de integrarla.
- **house rules:** una sesión de ese repo, con el OK de Denis al texto exacto.

El intent no cierra sin comprobar los tres.

## Concerns
- **Rige después del merge:** `/code-review` la lee de la principal de `origin`; se prueba después de publicar.
- **Anclaje:** el revisor puede mirar solo eso. REQ-8 y la falla ajena lo vigilan.
- **trading-engine no registra hallazgos:** sale todo de los `fix`; falta lo que un revisor frenó antes.
- **Codex sin probar al cerrar:** encontró 151 de los 863 hallazgos, pero hoy no se puede lanzar en segundo
  plano. Gemini tampoco. Los dos reciben la línea.
- **Criterio propio:** exigir dos tareas distintas es más estricto que «dos veces». Qué saltear no sale de
  fallas.
- **Envejece:** nadie la actualiza. House rules crece una línea.
