# Spec: tests-tocados (desde intent.md 2026-12-28, enmendado el 2026-12-29)
Estado: aceptado

«Prueba»: archivo con ese nombre o en una carpeta de pruebas. Los documentos no, salvo los escenarios.

## Requisitos
- REQ-1 MUST: al integrar en la principal, detecta cada prueba existente que perdió o cambió líneas, se borró,
  se renombró o ganó una marca para saltearla. Agregar pruebas no cuenta.
  Origen: Resultado 1 y 2.
- REQ-2 MUST: no frena lo que declara, con ruta y motivo, el plan como se aprobó (en foco, al quedar
  `Estado: aceptado`). Lo agregado sin otra aprobación no cuenta.
  Origen: Restricciones, permiso.
- REQ-3 MUST: con una prueba sin declarar ni destrabar, no se integra, en foco y en segundo plano, aunque
  nadie haya corrido el chequeo antes. Nombra cada archivo y cómo destrabarlo. Origen: Resultado 1, Restricciones.
- REQ-4 MUST: la destraba otro agente, tras leer cada diferencia y citar el pedido que la justifica: el de la
  prueba final o, en un arreglo sin plan, un revisor. Vale solo si Orca lo registra como worker lanzado para eso,
  en una terminal que no tocó esas pruebas. Origen: Pregunta abierta 1.
- REQ-5 MUST: el destrabe vale para ese contenido exacto. Origen: Resultado 1.
- REQ-6 MUST: sin un pedido que la justifique, la prueba se restaura. Solo si lo aprobado no se puede cumplir
  sin cambiarla se le pregunta a Denis. Un OK suyo siempre destraba.
  Origen: Restricciones, preguntas.
- REQ-7 MUST: deshacer un cambio ya integrado y archivar un intent no frenan. Origen: Resultado 2.
- REQ-8 MUST: si no puede comparar, frena y dice por qué. Sin plan, nada está declarado y rige REQ-4. Origen: Resultado 1.
- REQ-9 MUST: `orquestar` pide leer siempre la diferencia de las pruebas tocadas, declaradas o no.
  Origen: Resultado 3.
- REQ-10 MUST: cuenta cada archivo frenado una vez por integración, con su desenlace (legítimo, restaurado o
  pregunta), y el total se puede consultar. Origen: Resultado 4.
- REQ-11 MUST: el encargo de todo worker le pide que, si una prueba existente contradice lo pedido, frene y avise a
  su orquestador citando ambos, sin cambiarla. Origen: Resultado 5.

## Capacidades y escenarios
### Detectar y frenar (REQ-1, REQ-2, REQ-3, REQ-7, REQ-8)
- GIVEN un plan que declara `test_a`, y un cambio que la edita, borra `test_b` y crea `test_c`
- WHEN se integra
- THEN frena y nombra solo `test_b`
- GIVEN un cambio que solo suma casos, o un revert
- THEN se integra sin aviso
- GIVEN que un worker agrega `test_b` al plan aprobado
- THEN frena igual

### Destrabar (REQ-4, REQ-5, REQ-6)
- GIVEN el freno por `test_b`
- WHEN otro agente lee la diferencia y cita el pedido
- THEN se integra sin preguntarle a Denis
- WHEN `test_b` cambia después, o destraba quien lo cambió
- THEN sigue frenado
- WHEN ningún pedido la justifica
- THEN se restaura `test_b`

### Avisar en vez de cambiarla (REQ-11)
- GIVEN un encargo que contradice `test_b`
- THEN el worker frena y cita los dos, y `test_b` queda igual

### Revisar y contar (REQ-9, REQ-10)
- GIVEN un cambio chico que toca una prueba
- THEN el orquestador lee esa diferencia
- GIVEN tres archivos frenados, dos legítimos y uno restaurado
- THEN la cuenta dice 3, 2 y 1

## Enfoques
Del 2026-12-09 al 2026-12-29, 62 avances de `main` cambiaron o borraron algo de una prueba; en 34, ningún
plan la nombraba.
- Preguntarle a Denis siempre: más de una por día.
- Solo avisar (Astra): depende de que alguien mire.
- **Elegido:** frenar, y que destrabe otro agente.

## Cuándo sacarlo
A los 30 archivos frenados o el 2027-02-28 (con menos de 10, un mes más), otro agente relee 10 destrabes:
- sin restauradas ni destrabes mal dados, se propone a Denis sacarlo;
- con más de 1 pregunta cada 10, se ajusta.

## Concerns
- No ve una prueba aflojada solo con líneas nuevas ni si una declarada quedó floja: queda en quien lee.
- Rige donde estén los frenos: este repo y otro repo.
- En foco evita solo descuidos.
- Sin plan suma un revisor corto.
