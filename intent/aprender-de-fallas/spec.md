# Spec: aprender de las fallas (desde intent.md 2026-12-24)
Estado: borrador

**Capa:** lo más fuerte que podía atrapar la falla: *control* (bloquea o avisa solo), *test*, *regla* (obligación escrita que
un agente lee) o *ninguna*, con su motivo.
**Causa confirmada:** una reproducción falla antes del arreglo y pasa después; sin test posible, se cita la evidencia que la
muestra.
**Casos distintos:** salen de tareas distintas, sin compartir commit culpable ni PR. Un síntoma parecido no alcanza.
**Gravedad:** crítica, importante o menor, como en `revision-por-riesgo`.

Falla y apoyo de cada requisito: `evidencia.md`.

## Requisitos
- REQ-1 MUST: cada falla anotada en `avance.md` dice causa, capa y cambio, y por qué si el arreglo va a una más débil. Sin causa confirmada, lo dice y propone solo cómo confirmarla. La revisión de cierre nombra las que no cumplen.
  Origen: Resultado, «dice qué capa»; Restricciones, «Sin causa confirmada».
- REQ-2 MUST: el arreglo va a la capa más fuerte. Control o test entran con la primera falla. Una regla que propone un
  agente, solo si la misma causa confirmada aparece en dos casos distintos y ningún control ni test puede atraparla, o con
  uno crítico que no los admite, y lo aclara; dice cuándo aplica y no cubre más que sus casos. Corregir un texto ambiguo no
  es una regla nueva. Origen: Resultado, «la más fuerte»; Restricciones, «Contra el sobreajuste».
- REQ-3 MUST: house rules lleva el principio (capa más fuerte y cuándo una falla merece regla) dentro de una regla que ya
  existe (propuesta: 9.1), sin repetir otras; el detalle va en las skills donde se anota. Origen: pregunta 2.
- REQ-4 MUST: un control o test propuesto nombra la corrida que falla antes y pasa después, y los casos sanos que no marca;
  una regla, sus casos y «sin contrastar». Origen: Restricciones, «Cada propuesta».
- REQ-5 MUST: `hallazgo escape` pide capa y gravedad, que pone quien lo anota; si falta una, exige el motivo. Origen:
  Resultado, «guarda esa capa»; pregunta 3.
- REQ-6 MUST: lo que falta en un escape ya anotado se completa después sin borrar lo anterior; los viejos quedan completos o
  con motivo. Origen: Resultado, «Medida».
- REQ-7 MUST: `metricas`, también en la revisión del piloto, cuenta todos los escapes del proyecto por capa y gravedad, y
  aparte los incompletos con su motivo, sin mover las medidas del piloto. Origen: ídem.
- REQ-8 MUST: el informe de `turno-noche` tiene un apartado de problemas del entorno: qué falló, qué frenó y si sigue, o que
  no hubo. Origen: Resultado, «dónde reportar».
- REQ-9 MUST: una corrida sobre los `fix` de 180 días y los escapes de project-supervisor deja en un archivo lo repetido, con
  casos, causa, capa y propuesta. Dice cuántos revisó y cuáles no, y no aplica nada. Origen: Resultado, «Una corrida».

## Capacidades y escenarios
### Anotar una falla (REQ-1 a REQ-4)
- GIVEN una falla que un test atrapa · WHEN se anota · THEN dice capa «test» y su corrida, sin regla.
- GIVEN una sin reproducir · WHEN se anota · THEN dice «causa sin confirmar» y cómo confirmarla.
- GIVEN un agente con un solo caso no crítico · WHEN lee house rules · THEN no propone una regla.

### Escapes (REQ-5 a REQ-7)
- GIVEN un escape sin gravedad ni motivo · WHEN se anota · THEN se rechaza y dice qué falta.
- GIVEN uno viejo que se completa y otro incompleto · WHEN corre `metricas` · THEN el primero cuenta en su capa y conserva el
  registro original, y el segundo sale aparte con su motivo.

### Noche y corrida (REQ-8, REQ-9)
- GIVEN una credencial que no anda · WHEN termina el turno · THEN está en ese apartado.
- GIVEN dos `fix` de una misma causa en tareas distintas y dos parecidos de una sola · WHEN corre · THEN lista solo el primer
  par.

## Concerns
- House rules crece unas líneas; las aplica la sesión de ese repo y se comprueba antes de cerrar.
- El texto de reglas y skills pide aparte el OK de Denis, tras el concilio.
- Quien anota puede bajar la gravedad de su propio defecto.
