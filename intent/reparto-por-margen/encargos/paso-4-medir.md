# Paso 4: `medir_resultado.py`

Leé antes `intent/reparto-por-margen/encargos/comun.md`, el «Resultado esperado» de `intent.md`, y «Tarea 4» y «Entrega y vuelta atrás» de `plan.md`.

Escribí `intent/reparto-por-margen/medir_resultado.py`: mide si el cambio cumplió, hoy como base y otra vez a las dos semanas del merge. Solo
lee, solo usa la biblioteca estándar y reusa lo que hay: `simular.py` (de dónde sale el historial de cuotas y cómo lo lee) y
`supervisar/skills/repartir/scripts/despachos.py` (registro, esperas y entregas que necesitaron arreglo).

`python3 intent/reparto-por-margen/medir_resultado.py --desde <UTC> --hasta <UTC> [--json]`, desde la raíz del repo. Muestra cada valor con su
numerador y denominador, su umbral y si lo cumple:

| Medida | Base que tiene que dar | Umbral |
| --- | --- | --- |
| Despachos a Codex / todos | 91 de 527 (17 %) | 14 % o menos |
| Tiempo con la ventana de 5 horas de Codex bajo 35 % | 46 % | 32 % o menos |
| Esperas por cuota sin `arquitectura` / despachos | 8 de 527 (1,5 %) | 3 % o menos |
| Entregas de `implementar` y `arreglo` que necesitaron arreglo | 79 de 236 (33 %) | 43 % o menos |
| Commits con `Fixes:` en la rama principal | contalos | sin umbral |

Además, las esperas sin `arquitectura` en los primeros 100 despachos desde `--desde` (señal para volver atrás: más de 3).

La base es de `2026-12-24T21:31:00Z` a `2026-12-30T16:43:53Z`; `medicion.md` explica cada definición. **Si un valor no te da igual, no ajustes la
definición hasta que coincida:** reportá la diferencia y su causa. Desde el merge el registro trae líneas de la revisión de integridad
(`clase: integridad`, `terminada`): no son despachos ni esperas. Un hueco en el historial (la PC apagada) no cuenta como tiempo. Si falta un
archivo o el período no tiene datos, salí con error y decilo, sin dar 0 %.

Que tarde menos de un minuto. Dejá un control corto con datos inventados (`--probar` o `assert`) para los bordes: período vacío, hueco y espera de
arquitectura. En la salida no van títulos de tareas, rutas ni nombres de proyectos: el repo es público.

Agregá a `medicion.md` una sección corta «Base para comparar» con el comando y su salida. No toques `supervisar/`. Commit
`docs(reparto-por-margen): …`. En `worker_done`: la salida del comando, las diferencias con la base y qué decidiste por tu cuenta.
