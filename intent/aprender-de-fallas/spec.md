# Spec: aprender de las fallas (desde intent.md 2026-12-24)
Estado: borrador

**Capa:** lo más fuerte que podía atrapar la falla: *control* (bloquea o avisa solo), *test* o *regla* (texto que un agente
lee). **Causa confirmada:** una reproducción falla antes del arreglo y pasa después; sin test posible, lo que pide 6.3.
**Casos distintos:** no comparten commit culpable, PR, sesión ni tarea; un síntoma parecido no alcanza. **Gravedad:**
crítica, importante o menor, como en `revision-por-riesgo`. La falla y el apoyo de cada requisito: `evidencia.md`.

## Requisitos
- REQ-1 MUST: cada falla anotada en `avance.md` dice causa, capa y cambio, en la línea que ya existe. Si el arreglo va a una
  capa más débil, dice por qué. Sin causa confirmada, lo dice y no propone control ni regla. Origen: Resultado, «dice qué
  capa»; Restricciones, «Sin causa confirmada».
- REQ-2 MUST: el arreglo va a la capa más fuerte. Control o test entran con la primera falla. Una regla, solo si la misma
  causa confirmada aparece en dos casos distintos y ningún control ni test puede atraparla, o con uno grave que no admite
  control, y lo aclara; dice cuándo aplica y no cubre más que sus casos. Lo que pide Denis no se filtra. Origen: Resultado,
  «la más fuerte»; Restricciones, «Contra el sobreajuste».
- REQ-3 MUST: house rules lleva solo cuándo una falla merece regla, extendiendo una que ya existe (propuesta: 9.1) y sin
  repetir otras; cómo se elige la capa va en las skills donde se anota la falla. Origen: Problema, «termina en otra regla»;
  pregunta 2.
- REQ-4 MUST: cada propuesta dice contra qué casos se contrastó (atrapa los registrados y no marca los sanos) o «sin
  contrastar». Origen: Restricciones, «Cada propuesta».
- REQ-5 MUST: `hallazgo escape` pide capa y gravedad, que pone quien lo anota; si falta una, exige el motivo. Origen:
  Resultado, «guarda esa capa»; pregunta 3.
- REQ-6 MUST: lo que falta en un escape ya anotado se completa después sin borrar lo anterior; los viejos quedan completos o
  con motivo. Origen: Resultado, «Medida».
- REQ-7 MUST: `metricas`, también en la revisión del piloto, cuenta los escapes por capa y gravedad y muestra aparte los
  incompletos con su motivo, sin mover las medidas del piloto. Origen: ídem.
- REQ-8 MUST: el informe de `turno-noche` tiene un apartado de problemas del entorno: qué falló, qué frenó y si sigue, o que
  no hubo. Origen: Resultado, «dónde reportar».
- REQ-9 MUST: una corrida sobre los `fix` de 180 días y los escapes de project-supervisor deja en un archivo lo repetido, con
  sus casos, si la causa está confirmada, la capa y la propuesta. Dice qué no pudo revisar y no aplica nada. Origen:
  Resultado, «Una corrida de prueba».

## Capacidades y escenarios
### Anotar una falla (REQ-1 a REQ-4)
- GIVEN una falla que un test puede atrapar · WHEN se anota · THEN dice capa «test», contra qué se contrastó, sin regla.
- GIVEN una falla sin reproducir · WHEN se anota · THEN dice «causa sin confirmar» y no propone nada.
- GIVEN un agente con un solo caso no grave · WHEN lee house rules · THEN no propone una regla.

### Escapes (REQ-5 a REQ-7)
- GIVEN un escape sin gravedad ni motivo · WHEN se anota · THEN se rechaza y dice qué falta.
- GIVEN uno viejo que se completa y otro incompleto · WHEN corre `metricas` · THEN el primero cuenta en su capa y el segundo
  sale aparte con su motivo.

### Noche y corrida (REQ-8, REQ-9)
- GIVEN una credencial que no anda · WHEN termina el turno · THEN está en ese apartado.
- GIVEN dos `fix` parecidos de una misma tarea · WHEN corre · THEN no cuentan como repetidos.

## Quién aplica
House rules, la sesión de ese repo; el resto, este orquestador. El texto de reglas y skills pasa por el concilio y después
pide el OK de Denis, aparte. El intent no cierra sin comprobar lo de house rules.

## Concerns
- House rules crece unas líneas.
- Quien anota puede bajar la gravedad de su propio defecto.
- La capa es un juicio y la corrida depende de los mensajes de commit: con pocos casos orientan, no deciden.
