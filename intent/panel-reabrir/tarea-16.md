# Tarea 16: tras reiniciar Orca, el panel no da por cerrado lo que sigue vivo
Estado: borrador · propuesta para sumar a la entrega 3

**Pedido:** «si es un bug hay que fixear» (Denis, 2026-12-23, vía supervisor, `msg_76714ba2b82b`).

## Causa
- El plugin arranca con Orca y lee una vez. El 2026-12-23 esa lectura terminó a las 11:07:37,7 y Orca volvió a
  enganchar las pestañas entre las 11:07:41 y las 11:07:42 (`daemon.log`, `session-attached`). `estado` no
  encontró vivos a los orquestadores: dio 6 caídos y sacó sus preguntas de la lista.
- La lectura salió como `success`: nada la marcó incompleta, y no quedó otra programada.
- Se corrigió sola a las 11:09:47 (0 caídos), 2 min 10 s después: hay un mínimo de un minuto entre lecturas y,
  pasado ese minuto, hace falta un cambio de estado de un agente. Cada cambio reinicia la espera de 5 s, así que
  muchos agentes activos pueden demorarla más (inferido del código, sin medir).
- **Al tocar una fila:** `reabrir` vuelve a leer `estado` y busca la sesión antes de crear una pestaña. A las
  11:08 `estado` ya daba vivos a tres, así que a esa hora solo habría ido a la pestaña. En los primeros segundos
  sí podía duplicar la sesión.

## Cambio
**Archivos:** `src/worker.ts`, `src/panel.tsx`, `README.md`, `test/worker.test.ts`, `test/panel.test.tsx`.
- [ ] Una lectura empezada en los primeros 30 s del plugin que da trabajos caídos es provisoria: sale como
  incompleta (`incomplete`), sin esas filas. Con eso ya no se puede reabrir ni aparece «Nadie te necesita», y el
  vigía y el bot no avisan ni cierran nada por ella. El panel dice que está comprobando las pestañas.
- [ ] Relee a los 15 s, sin esperar el minuto y sin que un cambio de estado la postergue, hasta una lectura sin
  caídos o empezada después de los 30 s: esa vale.
- [ ] Un trabajo cerrado de verdad aparece igual, a lo sumo unos 45 s después de arrancar.
- [ ] Tests, primero en rojo: la secuencia real (6 caídos y después 0); una caída real tras el arranque; pasados
  los 30 s, una caída sale enseguida, como hoy; tocar una fila durante la espera no crea nada; el vigía no avisa
  `orquestador caído`; cambios de estado seguidos no postergan la relectura.

**Límite:** 30 s es un margen elegido sobre una sola medición (unos 5 s). Si Orca tarda más, vuelve a pasar.
**Descartado:** reconocerlas por los campos de la pestaña. No sé qué daba Orca en ese momento, y habría que
reiniciarlo para medirlo.
