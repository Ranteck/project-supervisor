# Avance: project-supervisor (intent raíz)

## 2026-12-15 · revisión de producto (fuente del intent nuevo)

Revisión solo lectura del intent de la migración, hecha con `product-management:product-brainstorming` y enviada al supervisor (`msg_f269dd51719d`). Copiada de un scratchpad que se borra. Denis aprobó resolver 1, 2, 3 y 5; 4 y 6 quedan para que decida si entran. Nota del orquestador: la cita del README de `supervisar-orca` sobre `skillPath` (hallazgo 4) no se verificó; `skillPath` aparece solo en `supervisar-orca/test/worker.test.ts`.


1. **Es el intent de una migración ya terminada, pero sigue actuando como intent raíz del producto.** La prueba final aprobó (intent/avance.md:147, :158). Aun así, el hook lo inyecta en cada sesión, y su "Fuera de alcance" dice "Cambiar qué hace cada skill". Bot-supervisor, observabilidad, descartar-conflictos y telegram cambian justamente eso. Cada orquestador debería frenar, o aprende a ignorar el intent raíz. Propuesta: archivar la migración (intent, spec, plan y avance) en `intent/archivo/migracion/` y escribir un intent raíz corto sobre el producto.

2. **Falta el problema del producto.** Ya no es "demasiadas skills". Por las features de hoy, parece este: coordinar varios orquestadores en paralelo sin vigilarlos y contestar incluso desde el celular. El intent nuevo debería decir eso, a quién sirve y cómo se mide el éxito. Ejemplos: preguntas que esperan más de X min, intervenciones de Denis por intent, tokens del orquestador. Hoy no hay ninguna métrica.

3. **Hay una contradicción de alcance.** El 2026-12-07 el nombre se eligió porque el repo junta "solo las del flujo de supervisión". El 2026-12-10 pasa a ser "un conglomerado de sus skills y plugins; ante la duda, lo nuevo entra". Las dos frases deciden al revés sobre `daily-flock` y `graph-engineer`. Hay que elegir una.

4. **El supuesto de los usuarios externos es débil.** Se protegen estrellas y forks, pero el monorepo tiene 0 estrellas y los espejos no funcionan solos. `supervisar` depende de Orca y de `handoff-clear`. En `supervisar-orca`, el default de `skillPath` no existe (README). El idioma tampoco está decidido: las skills están en español y los README en inglés. Propuesta: declarar si el usuario externo es objetivo. Si lo es, agregar un requisito: "cada espejo se instala y funciona solo".

5. **Sobra texto que ya no aplica.** Las restricciones sobre `feat/supervisar-orca` y `.git/supervisar/` ya se cumplieron. La CLI "después de migrar" nunca tuvo su `intent/cli/`. Cambios ocupa más de la mitad de los 6,2 KB que se inyectan en cada sesión.

6. **Falta un riesgo: un espejo puede desincronizarse.** El intent no dice quién detecta un push fallido o un commit directo en un espejo (`scripts/espejos.sh`). Si los usuarios externos importan, falta definir cómo se detecta.

Recomendación: empezar por 1 y 2 juntos. Un solo intent raíz nuevo resuelve 1, 3 y 5, y deja claro de qué cuelgan `telegram` y `observabilidad-panel`.
