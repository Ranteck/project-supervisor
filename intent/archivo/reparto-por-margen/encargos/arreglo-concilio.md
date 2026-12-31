# Arreglo del paso 4: hallazgos del concilio sobre el código

Leé antes `encargos/comun.md` y `spec.md` (en `intent/reparto-por-margen/`). Cambiá `supervisar/skills/repartir/scripts/repartir`, `SKILL.md` (sin tocar «Sin
cuota») y `supervisar/tests/test_repartir.py`. En 1 y 2, el test primero y verlo fallar.

1. **Un modelo fijado o una terminal reusada se cobran por el nivel del tipo, no por el del modelo** (`comprobar_cuota`). `implementar` fijado
   en `gpt-6.2-sol high` pide 76 / 12 y descuenta 17 / 3, cuando ese modelo cuesta 28 / 5 y pide 87 / 14: con 76 / 12 quedan 48 / 7 y se rompe la
   reserva de 59 / 9. El nivel tiene que ser aquel donde `reparto.json` pone ese modelo con ese esfuerzo en su bolsa, contando `siguiente`
   (`gpt-6.2-sol xhigh` es alto). Si el mismo par está en varios niveles, el del tipo si es uno de ellos; si no, el más bajo. Un par que no está
   en la bolsa sigue con el nivel del tipo, y los tope siguen igual. Vale también hacia abajo: `implementar` fijado en `low` es bajo.
   Tests: hacia arriba y hacia abajo, `xhigh`, un par que no está, terminal reusada, y que la reserva anote ese nivel.
   Casos reales: en el registro hay 4 fijados en Codex con `high` cobrados de menos. Si algún test existente espera el nivel del tipo para
   un modelo de otro nivel, es REQ-1 y REQ-2: listalo.
2. **El motivo dice «evita familia claude» aunque haya salido Claude** (`elegir`, adversario sin otra familia con cuota). El aviso lo aclara, pero no
   queda en el registro. Que el motivo guardado diga que salió por la familia del autor porque ninguna otra tenía cuota confirmada, y
   que «evita familia …» quede solo cuando la evitó. Ojo: el segundo camino también puede elegir otra familia con lectura desconocida.
3. **Código que sobra:** `Cuotas.sumar_reserva` (sin usos), `clase != "rutina" and` en `minimo_de` y el `if not w` de `margen_semana`
   (`estado` ya exige las dos ventanas; comprobá que nadie más la llame).
4. **`SKILL.md`:** cualquier tarea relanzada con `--task` hereda el paso, no solo `adversario`; y el 10 % semanal de Claude personal no se
   suma en ninguna parte de una cruzada ni en una consulta, no solo en la segunda. Si alguna de las dos frases ya no está así, decilo.
5. **Test que falta:** consulta en Claude personal con semana 0,4 (pregunta) y 0,5 (sale), y que descuente 6 / 0,5.

Nada más: lo demás del concilio ya está decidido. Un commit `fix(repartir): …`; no lleva `Fixes:`, porque nada de esto está en `main`.

**Terminado cuando:** `bash intent/reparto-por-margen/correr_suite.sh <tu carpeta>` (solo «NO TESTS RAN» de clases base) y `bash tests/readme.sh` en verde, y
`repartir tabla` igual que antes.
