# Spec: tests-tocados (desde intent.md 2026-12-28)
Estado: borrador

## Requisitos
- REQ-1 MUST: antes de integrar, compara el cambio con la rama principal y lista cada archivo de prueba
  existente que perdió o cambió líneas, se borró, se renombró o ganó una marca para saltearla. Agregar pruebas,
  también en un archivo existente, no cuenta. Origen: Resultado 1 y 2.
- REQ-2 MUST: no frena lo que el plan aprobado declara con su ruta y motivo. Lo declarado después de la
  aprobación no cuenta. Origen: Restricciones, «El permiso sale del plan aprobado».
- REQ-3 MUST: con una prueba tocada sin declarar ni destrabar, no se integra, en foco y en segundo plano,
  aunque nadie haya corrido el chequeo antes. El mensaje nombra cada archivo y cómo destrabarlo.
  Origen: Resultado 1 y Restricciones.
- REQ-4 MUST: la destraba un agente que no hizo el cambio, tras leer la diferencia de cada prueba y citar
  el pedido que la justifica: el de la prueba final o, en un arreglo sin plan, el de la revisión previa a integrar.
  No se le pregunta a Denis. Origen: Pregunta abierta 1.
- REQ-5 MUST: el destrabe vale para ese contenido exacto; si la prueba vuelve a cambiar, frena otra vez.
  Origen: Resultado 1.
- REQ-6 MUST: sin un pedido que la justifique, la prueba se restaura. Solo si no se puede cumplir lo aprobado
  sin cambiarla, va una `pregunta:` a Denis. Origen: Restricciones, «las menos preguntas posibles».
- REQ-7 MUST: si no puede comparar o leer el plan, frena y dice por qué. Origen: Resultado 1.
- REQ-8 MUST: `orquestar` pide leer siempre la diferencia de las pruebas tocadas, declaradas o no.
  Origen: Resultado 3.
- REQ-9 MUST: cuenta cada freno y su desenlace (legítimo, restaurado o pregunta a Denis), y el total se
  puede consultar. Origen: Resultado 4.

## Capacidades y escenarios
### Detectar y frenar (REQ-1, REQ-2, REQ-3, REQ-7)
- GIVEN un plan aprobado que declara `test_a`, y un cambio que edita `test_a`, borra `test_b` y crea `test_c`
- WHEN se intenta integrar
- THEN no se integra y el mensaje nombra solo `test_b`
- GIVEN un cambio que solo suma casos a `test_a`
- THEN se integra sin aviso
- GIVEN un worker que agrega `test_b` al plan ya aprobado, o un plan ilegible
- THEN frena y dice el motivo

### Destrabar (REQ-4, REQ-5, REQ-6)
- GIVEN el freno por `test_b`
- WHEN la prueba final lee la diferencia y cita el requisito que la pide
- THEN se integra sin preguntarle a Denis
- WHEN `test_b` cambia después, o destraba quien hizo el cambio
- THEN sigue frenado
- WHEN ningún pedido la justifica
- THEN se restaura `test_b`

### Revisar y contar (REQ-8, REQ-9)
- GIVEN un cambio de dos líneas que toca una prueba
- WHEN el orquestador revisa la entrega
- THEN lee esa diferencia
- GIVEN tres frenos, dos legítimos y uno restaurado
- WHEN se consulta la cuenta
- THEN dice 3, 2 y 1

## Enfoques
Avances de `main` del 2026-12-09 al 2026-12-29: en 62 se quitó, cambió, borró o renombró algo de una
prueba, y en 34 ningún plan nombraba el archivo.
- Preguntarle a Denis en cada freno: descartado, más de una pregunta por día.
- Avisar sin frenar (Astra): descartado, depende de que alguien mire el aviso; el ruido lo resuelve REQ-4.
- **Elegido:** frenar, y que destrabe un agente independiente que el flujo ya usa.

## Cuándo sacarlo
A los 30 frenos o el 2027-02-28, lo que pase primero:
- si ninguna prueba se restauró, se propone a Denis sacarlo;
- si más de 1 de cada 10 frenos terminó en pregunta, se ajusta.

## Concerns
- No ve una prueba aflojada solo con líneas nuevas (p. ej. un `return` al principio), ni si una declarada
  quedó floja: queda en quien lee (REQ-8).
- Rige en todo repo con los frenos instalados: hoy, este y otro repo.
- En foco evita descuidos, no a un agente que quiera esquivarlo.
- El destrabe suma lectura a la prueba final, no otro agente.
