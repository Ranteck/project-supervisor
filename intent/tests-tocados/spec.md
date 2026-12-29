# Spec: tests-tocados (desde intent.md 2026-12-28)
Estado: borrador

«Prueba»: archivo con nombre de prueba, o cualquiera dentro de una carpeta de pruebas (datos y auxiliares incluidos).

## Requisitos
- REQ-1 MUST: al integrar en la principal, detecta cada prueba existente que perdió o cambió líneas, se borró,
  se renombró o ganó una marca para saltearla. Agregar pruebas, también en un archivo existente, no cuenta.
  Origen: Resultado 1 y 2.
- REQ-2 MUST: no frena lo que declara, con ruta y motivo, la última versión aprobada del plan. Lo agregado
  sin otra aprobación no cuenta. Origen: Restricciones, «El permiso sale del plan aprobado».
- REQ-3 MUST: con una prueba sin declarar ni destrabar, no se integra, en foco y en segundo plano, aunque
  nadie haya corrido el chequeo antes. El mensaje nombra cada archivo y cómo destrabarlo. Origen: Resultado 1 y
  Restricciones.
- REQ-4 MUST: la destraba un agente que no hizo el cambio, tras leer cada diferencia y citar el pedido que la
  justifica: el de la prueba final o, en un arreglo sin plan, un revisor. Si no se comprueba
  que es otro, no vale. Origen: Pregunta abierta 1.
- REQ-5 MUST: el destrabe vale para ese contenido exacto. Origen: Resultado 1.
- REQ-6 MUST: sin un pedido que la justifique, la prueba se restaura. Solo si lo aprobado no se puede cumplir
  sin cambiarla, va una `pregunta:` a Denis, y su OK la destraba. Origen: Restricciones, «las menos preguntas
  posibles».
- REQ-7 MUST: deshacer un cambio ya integrado y archivar un intent no frenan. Origen: Resultado 2.
- REQ-8 MUST: si no puede comparar, frena y dice por qué. Que no haya plan no es un error: nada está
  declarado y rige REQ-4. Origen: Resultado 1.
- REQ-9 MUST: `orquestar` pide leer siempre la diferencia de las pruebas tocadas, declaradas o no.
  Origen: Resultado 3.
- REQ-10 MUST: cuenta cada archivo frenado una vez por integración, aunque se reintente, con un desenlace
  (legítimo, restaurado o pregunta), y el total se puede consultar. Origen: Resultado 4.

## Capacidades y escenarios
### Detectar y frenar (REQ-1, REQ-2, REQ-3, REQ-7, REQ-8)
- GIVEN un plan aprobado que declara `test_a`, y un cambio que edita `test_a`, borra `test_b` y crea `test_c`
- WHEN se integra
- THEN frena y nombra solo `test_b`
- GIVEN un cambio que solo suma casos, un revert o un intent archivado
- THEN se integra sin aviso
- GIVEN un worker que agrega `test_b` al plan ya aprobado
- THEN frena igual

### Destrabar (REQ-4, REQ-5, REQ-6)
- GIVEN el freno por `test_b`, con plan o sin él
- WHEN un agente que no lo tocó lee la diferencia y cita el pedido
- THEN se integra sin preguntarle a Denis
- WHEN `test_b` cambia después, o destraba quien lo cambió
- THEN sigue frenado
- WHEN ningún pedido la justifica
- THEN se restaura `test_b`

### Revisar y contar (REQ-9, REQ-10)
- GIVEN un cambio de dos líneas que toca una prueba
- WHEN el orquestador revisa la entrega
- THEN lee esa diferencia
- GIVEN tres archivos frenados, dos legítimos y uno restaurado
- WHEN se consulta la cuenta
- THEN dice 3, 2 y 1

## Enfoques
Avances de `main` del 2026-12-09 al 2026-12-29: en 62 cambió o se borró algo de una prueba, y en 34
ningún plan la nombraba.
- Preguntarle a Denis en cada freno: más de una pregunta por día.
- Avisar sin frenar (Astra): depende de que alguien mire; el ruido lo resuelve REQ-4.
- **Elegido:** frenar, y que destrabe un agente independiente.

## Cuándo sacarlo
A los 30 archivos frenados o el 2027-02-28 (con menos de 10, un mes más), otro agente relee 10 destrabes:
- si no hubo restauradas ni destrabes mal dados, se propone a Denis sacarlo;
- si más de 1 de cada 10 terminó en pregunta, se ajusta.

## Concerns
- No ve una prueba aflojada solo con líneas nuevas (un `return` al principio, otra con el mismo nombre), ni
  si una declarada quedó floja: queda en quien lee.
- Rige donde estén los frenos: hoy, este repo y otro repo.
- En foco evita descuidos, no a quien quiera esquivarlo.
- En un arreglo sin plan suma un revisor corto; con plan, solo lectura en la prueba final.
