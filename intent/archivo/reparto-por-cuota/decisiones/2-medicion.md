# 2. Cómo se mide el resultado, el corte y la cobertura
Estado: aceptada · 2026-12-24 · msg_56069272deb9 · Fecha: 2026-12-24 · Firmó: orquestador

## Contexto
REQ-9 pide cuatro resultados y REQ-10, cobertura, cortes, esperas y duración. La respuesta de arquitectura definía el corte
con «la lectura más cercana a su última actividad», pero Orca no guarda esa hora: `worker-list` trae solo la del cierre
de la terminal, y `task-list`, la de creación y fin de la tarea. Además, `metricas` solo mira runs con `alta:`.

## Opciones
- **Derivar todo al medir, con reglas fijas.** Pros: no depende del agente y se corrige sin perder datos. Contras: un
  corte es una inferencia.
- **Que lo declare quien cierra el despacho.** Pros: exacto si se hace. Contras: depende del agente (REQ-9).

## Elegida y por qué
La primera. Por despacho, la primera regla que valga:
1. **En curso:** sin `worker_done` y con la terminal viva.
2. **Cortado por cuota:** sin `worker_done`, y su bolsa tuvo una ventana con 1 % libre o menos en alguna lectura entre el
   despacho y su fin.
3. **Fallido:** sin `worker_done` por otra causa, o uno que implementa con un `outcome` distinto de `succeeded`.
4. **Con arreglo:** uno que implementa, entregado, con un despacho posterior de tipo arreglo y la misma tarea padre. Un
   arreglo sin padre no se atribuye.
5. **Aceptado:** el resto. En los tipos que verifican o consultan, toda entrega cuenta: una prueba final que encuentra
   fallas hizo su trabajo.

**Fin:** el `worker_done`; si no hay, el más temprano entre el fin de la tarea (solo si es su último despacho), el cierre de
la terminal y el despacho siguiente en ella. Sin ninguno, no se infiere un corte: es fallido. **Duración:** del despacho al fin, solo entregados.

**Cobertura:** despachos con línea sobre despachos que muestra Orca. Por slug, los de sus runs. Por rango, los de todos
los runs de Orca (`run-list`), con o sin `alta:` y de cualquier proyecto, porque las bolsas son de todos; cuenta desde la
primera línea del registro. La base del primer mes se ve con `--desde` y `--hasta`.

**Espera:** las `espera` seguidas de un run son una, desde la primera hasta su próximo despacho.
Sin verificar: que ningún corte ocurra con la bolsa por encima de 1 %. Se revisan a mano los primeros diez.

## Consecuencias
Un worker que falla por otra causa mientras su bolsa está en cero cuenta como cortado.

## Cómo revertirla
Cambiar las reglas en `despachos.py`: los datos crudos siguen en Orca, el registro y el historial.

## Quién decidió
El orquestador, con los datos de Orca que encontraron las dos revisiones del plan.
