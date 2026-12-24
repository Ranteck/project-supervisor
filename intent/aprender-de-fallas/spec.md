# Spec: aprender de las fallas (desde intent.md 2026-12-24, enmendado)
Estado: aceptado

**Capa:** lo más fuerte que podía atrapar la falla: *control* (bloquea o avisa solo), *test*, *regla* (obligación escrita que
un agente lee) o *ninguna*, con su motivo.
**Causa confirmada:** una reproducción falla antes del arreglo y pasa después; sin test posible, se cita la evidencia que la
muestra.
**Casos distintos:** salen de tareas distintas, sin compartir commit culpable ni PR. Un síntoma parecido no alcanza.
**Crítica:** como en `revision-por-riesgo`.

Falla y apoyo de cada requisito: `evidencia.md`. REQ-5, 6, 7 y 9 salieron con la enmienda; los demás conservan su número.

## Requisitos
- REQ-1 MUST: cada falla anotada en `avance.md` dice causa, capa y cambio, y por qué si el arreglo va a una más débil.
  Sin causa confirmada, propone solo cómo confirmarla. La revisión de cierre nombra las que no cumplen. Origen: Resultado, «qué
  capa»; Restricciones, «Sin causa confirmada».
- REQ-2 MUST: el arreglo va a la capa más fuerte. Control o test entran con la primera falla. Una regla que propone un
  agente, solo si la misma causa confirmada aparece en dos casos distintos y ningún control ni test puede atraparla, o con
  uno crítico que no los admite, y lo aclara; dice cuándo aplica y no cubre más que sus casos. Corregir un texto ambiguo no
  es una regla nueva. Origen: Resultado, «la más fuerte»; Restricciones, «Contra el sobreajuste».
- REQ-3 MUST: house rules lleva el principio (capa más fuerte y cuándo una falla merece regla) dentro de una regla que ya
  existe (propuesta: 9.1), sin repetir otras; el detalle va en las skills donde se anota. Origen: Resultado, «la más fuerte»;
  Denis, `msg_e60931231075`.
- REQ-4 MUST: un control o test propuesto nombra la corrida que falla antes y pasa después, y los casos sanos que no marca;
  una regla, sus casos y «sin contrastar». Origen: Restricciones, «Cada propuesta».
- REQ-8 MUST: el informe de `turno-noche` tiene un apartado de problemas del entorno: qué falló, qué frenó y si sigue, o que
  no hubo. Origen: Resultado, «dónde reportar».

## Capacidades y escenarios
### Anotar una falla (REQ-1 a REQ-4)
- GIVEN una falla que un test atrapa · WHEN se anota · THEN dice capa «test» y su corrida, sin regla.
- GIVEN una sin reproducir · WHEN se anota · THEN dice «causa sin confirmar» y cómo confirmarla.
- GIVEN un agente con un solo caso no crítico · WHEN lee house rules · THEN no propone una regla.
- GIVEN una falla anotada sin capa · WHEN corre la revisión de cierre · THEN la nombra.

### Noche (REQ-8)
- GIVEN una credencial que no anda · WHEN termina el turno · THEN está en ese apartado.

## Concerns
- House rules crece unas líneas; las aplica la sesión de ese repo y se comprueba antes de cerrar.
- El texto de reglas y skills pide aparte el OK de Denis, tras el concilio.
