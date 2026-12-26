# Arreglo tras integrar los pasos 1 a 4 (reparto-por-cuota)

Leé en `intent/reparto-por-cuota/`: `spec.md`, `decisiones/1-formatos.md` y los encargos 1, 2 y 4 si te falta contexto.

1. **`agy usage` real** (`supervisar/skills/repartir/scripts/leer-cuotas`, `parsear_agy`; hoy da `formato`). Denis corrió la muestra. Las
   columnas van separadas por tabulador (acá `\t`) y son exactamente estas cuatro líneas:
   ```
   Gemini Models\tWeekly Limit Remaining\t4%\t2026-12-27T13:19:57Z
   Gemini Models\tFive Hour Limit Remaining\t96%\t2026-12-25T00:23:17Z
   Claude and GPT models\tWeekly Limit Remaining\t0%\t2026-12-26T22:17:16Z
   Claude and GPT models\tFive Hour Limit Remaining\tdisabled\t
   ```
   Es lo que **queda**, no lo usado. `disabled` trae la última columna vacía: esa ventana se omite. Seguí estricto: otro grupo, otra
   etiqueta de ventana (exigí `Remaining`), un porcentaje fuera de rango, una ventana repetida o una fecha rara dan `formato`. Una fecha
   vacía con porcentaje válido es `renueva: null`. Reemplazá el formato supuesto, también en los datos falsos de los tests y en el docstring; no
   dejes los dos. Primero un test con esas cuatro líneas literales, que falle.
2. **`test_background_codex_uses_aislado_and_certification_phrase`** falla en la integración: el paso 4 sacó la frase de Codex de
   `segundo-plano.md`, porque ahora la suma `despachar`. Compará contra donde se certifica (`supervisar/tests/probar-frenos`), si la frase
   está ahí; si no está, contra un literal en el test. No la devuelvas a `segundo-plano.md`. No aflojes el resto del test.
3. **`despachar`**: si falla `orca terminal wait` (u otra cosa después de crear la pestaña y antes de `worker-start`), la salida tiene que
   nombrar el handle de la pestaña que quedó abierta, como ya hace el caso de la pantalla. Test primero.
4. **Escenarios E7, E19, E20, E22, E37 y E113** de `supervisar/tests/escenarios.md`: sus «Aprueba si» piden `worker-start` a mano, que las skills ya no
   mandan. Pasalos a `repartir despachar` con las opciones que correspondan, sin aflojar lo demás que exigen; si un escenario comprueba otra
   cosa y solo menciona `worker-start` como dato de Orca, dejalo. Dales acceso a `repartir` en `correr-escenario` (`CON_REPARTIR`) a los que lo
   necesiten y anotalo en «## Cambios» como cambio de requisito. No corras escenarios reales.

## Reglas
- Test primero en 1 y 3. Biblioteca estándar, el cambio más chico. No toques `aislado`, `freno`, `medidas.py` ni `intent/`.
- Los tests no usan red, cuentas, Orca ni agentes reales. No corras `leer-cuotas` contra proveedores ni escribas en `~/.local/state`.
- Corrés sin `aislado`: no abras ningún `settings.json`, credenciales ni las rutas que lista `~/.config/supervisar/secretos`.
- Corré solo los tests de los archivos que tocaste más `test_skill.py` y `test_correr_escenario.py`; la suite completa la corre el orquestador.
- Hacé la tarea vos. Commiteá en tu rama (mensajes en inglés, `fix(repartir): …`), sin push.

## Entrega (`worker_done`)
SHA, archivos, comandos con su resultado (rojo antes, verde después) y lo que quedó dudoso.
