# Paso 4: adversario sobre el código (REQ-1 a REQ-10 y REQ-12)

Leé antes `encargos/comun.md`, `spec.md` y `decisiones/1-interfaz-integridad.md` (en `intent/reparto-por-margen/`).

**Tu trabajo es romper el cambio, no arreglarlo.** El rango es `git diff main...HEAD -- supervisar/`. Lo que manda es el spec; los
briefs `encargos/paso-1.md` y `paso-2.md` precisan casos. Quien lo escribió ya hizo pasar 2009 tests: buscá lo que esos tests no miran.

**Uso:** `repartir` lo corre cada orquestador de una sola persona, varios a la vez, para lanzar workers. Si se rompe, frena todos los
proyectos; si cuenta mal, vacía la cuota de una revisión crítica sin que nadie lo vea. El merge lo activa enseguida, sobre un registro
(`~/.local/state/supervisar/despachos.jsonl`) lleno de líneas de la versión vieja.

**Dónde mirar:**
1. La suma de descuentos y los mínimos, con dominios amplios (pruebas basadas en propiedades con la biblioteca estándar y semilla fija):
   nunca sale rutina si deja a la cuenta sin su reserva; más reservas nunca suben lo libre; una reserva se descuenta una sola vez.
2. Cruzadas: primera y segunda parte, reintentos, anuladas, otro run, runs desconocidos. Un riesgo ya aceptado: si la primera parte muere
   y la reemplaza otra cuenta, la próxima cruzada del mismo run en la cuenta original se toma como segunda y pide menos. Medí cuándo pasa
   y cuánto se pasa de la reserva.
3. `reservar` y `cerrar` compitiendo con `despachar`; cierres repetidos o cruzados; lecturas que llegan justo en el cierre; una ventana
   que se renueva con una reserva abierta.
4. Registro y `cuotas.json` con líneas viejas, truncadas, con tipos raros o campos nuevos; ventanas ausentes; horas sin zona.
5. Adversario: varios autores, `--task` sin `--parent`, terminal reusada, segundo plano sin Antigravity.
6. Mutaciones a mano en `minimo_de`, `gasto_de`, `Cuotas.libre`, `_reserva_descuenta`, `clase_cruzada` y `candidatas` (cambiar `<` por
   `<=`, quitar un sumando, invertir una condición): cada mutante que ningún test mata es un hallazgo.

No lances workers de verdad ni toques `~/.local/state`: HOME temporal y el Orca falso de `test_repartir.py`. Corré las partes lentas en
paralelo.

**Entrega.** En tu rama, sin tocar código de producción: un test que falla por cada defecto, en `supervisar/tests/test_repartir_adversario.py`,
commiteado. Sin defectos, dejá solo los tests que maten un mutante que hoy sobrevive. En `worker_done`: cada hallazgo con severidad
(critico, importante, menor), archivo y línea, el caso concreto y el nombre del test; los mutantes probados y los que sobrevivieron; qué no
probaste. Pide cambio lo que falla en el uso normal, pierde datos o expone secretos; lo raro que se repara repitiendo va en una línea como
riesgo aceptado.
