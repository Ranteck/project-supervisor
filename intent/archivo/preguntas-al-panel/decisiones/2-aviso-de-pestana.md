# 2. Cómo llega un aviso de pestaña al panel
Estado: aceptada · Fecha: 2026-12-24 · Firmó: Denis (con el plan, `msg_c81b3ba28a4d`)

## Contexto
El control corre en la pestaña del agente y el panel solo lee lo que da `estado`. Hace falta un contrato entre los tres
para trabajarlos en paralelo y que el texto de la pregunta no salga de la pestaña.

## Opciones
- **A. Un archivo local por pestaña**, que `estado` cruza con lo que Orca informa del agente. Pros: funciona con
  Orca caído, no llena la bandeja y se va solo. Contras: es un estado más en disco.
- **B. Un mensaje al run del supervisor.** Pros: usa lo que hay. Contras: `metricas` y `traza` leen esa bandeja, cada
  aviso despierta al supervisor y hace falta otro mensaje para retirarlo.

## Elegida y por qué
A. REQ-8 pide no tocar `metricas`, y un mensaje no se va cuando la pestaña sigue.

**Archivo**, uno por pestaña: `~/.local/state/supervisar/avisos-pestana/<ORCA_TERMINAL_HANDLE>.json`, modo 0600:
`{"version": 1, "sesion": str, "prompt_id": str | null, "at": <epoch en segundos>, "aviso": bool}`.
`aviso: false` recuerda que ese `prompt_id` ya tuvo su freno; `true` es el aviso. Todo turno que termina bien, con o sin
preguntas, apaga el aviso: con el mismo `prompt_id` deja `aviso: false`, para no frenarlo de nuevo si `traspaso` lo hace
seguir; con otro, borra el archivo.

**Cambio del 2026-12-25** (Denis, `msg_e1331d777e11`, respuesta `msg_875ce92b277c`, a): si tras el freno el agente termina sin
repetir la pregunta ni mandarla, también queda `aviso: true`. El archivo suma `"pendiente": bool`: `true` al frenar, salvo que todo
lo frenado ya estuviera contestado en el panel; `false` cuando esa pestaña manda una pregunta después del freno o termina con todas
las suyas en el panel. También suma `"freno_at"`, el momento del freno, porque `at` es el del último fin de turno. Con el mismo `prompt_id` y `pendiente: true`, un turno sin preguntas consulta `estado`; en los demás sigue sin
llamar a Orca. Costo aceptado: un texto bien corregido porque no era para Denis también deja un aviso.

**Precisión del 2026-12-25** (concilio, REQ-2): citar otra pregunta que ya estaba abierta no resuelve la frenada. «Termina con todas las
suyas en el panel» quiere decir que cada frase frenada aparece en el texto final y está en el panel. Para saberlo sin guardar texto, el
archivo suma `"frenadas": [str]`, el SHA-256 de cada frase frenada, normalizada y sin sus `msg_…`. Mandar una pregunta después del freno
sigue resolviendo todas. Costo aceptado: repetirla con otras palabras y su `msg_…` deja un aviso de más.

**Precisión del 2026-12-25** (revisión final): si esa pestaña mandó una pregunta después del freno, repetir en el texto final las frases ya frenadas, solas o detrás de
un anuncio («Te mandé al panel: ¿…?»), también las da por resueltas; una frase nueva sin mandar deja aviso. Cuenta como mandada aunque ya la hayan contestado. Costo aceptado: frenado por dos
preguntas, si manda una sola no hay aviso por la otra. No se exige una por frase porque «¿Borro X? Decime a o b» ya son dos. `medir.py` lista esos turnos (`varias`).

**Precisión del 2026-12-25** (segundo `/code-review`, REQ-2): si después de un freno no se puede comprobar el panel, lo frenado en ese turno queda como aviso, además del mensaje en la pestaña (REQ-7).
Costo aceptado: si el agente sí la había mandado, el aviso está de más hasta que la pestaña vuelve a trabajar.

**Precisión del 2026-12-25** (revisión de Codex, REQ-2): si lo frenado antes ya se mandó y en el mismo turno queda una frase nueva sin mandar,
`freno_at` pasa a ser el de ese `Stop` y `frenadas` conserva las anteriores y suma la nueva: un envío previo no cubre la nueva, y repetir la ya
mandada no deja aviso. El archivo suma `"antes": [msg_…]`, lo mandado antes del freno en su mismo segundo, que tampoco cuenta.

**Precisión del 2026-12-25** (adversario, REQ-2): se pide un envío por tanda. El archivo suma `"tandas": int`, cuántos `Stop` sumaron
preguntas nuevas desde `freno_at`: vale 1 al frenar, suma 1 en cada `Stop` posterior que trae alguna frase que no repite lo guardado, y
vuelve a 1 cuando `freno_at` se mueve. Lo frenado se da por mandado con esa cantidad de mensajes distintos desde `freno_at`; sin el
campo, o si no es un entero positivo, cuenta 1. Las frases frenadas juntas siguen pidiendo uno solo. Costo aceptado: juntar dos tandas en
una `pregunta:`, o reescribir la misma con otras palabras en otro `Stop` y mandar una, deja un aviso de más.

**`estado --json`**, clave `avisos_pestana`, que falta si no hay ninguno, con una fila por pestaña como mucho:
`{"terminal": "term_…", "name": "sup-<repo>" | "orq-<slug>", "kind": "permiso" | "auto_mode" | "sin_mandar", "since": <ISO UTC>}`.
Si una pestaña tiene más de uno, gana el cartel (`permiso`, `auto_mode`, `sin_mandar`, en ese orden).

- `permiso`: el agente está en `waiting` o `blocked` y su `programStatus` dice `blocked` con `kind: permission`.
- `auto_mode`: las últimas 15 líneas con texto de la pantalla, unidas con espacios, terminan en `esc to cancel` y contienen
  `Teach auto mode about your environment?`. No mira el estado del agente, porque no se sabe qué informa Orca con ese
  cartel. Que esté abajo de todo lo distingue de una charla que lo cita. Captura real: `../pantalla-auto-mode.txt`.
- `sin_mandar`: el archivo dice `aviso: true`, el agente no trabaja y su última quietud (`mainAgent.stateStartedAt` si existe)
  empezó como mucho 300 s después de `at`. Sin esa hora, como en una pestaña dormida, el aviso se muestra.

**Qué pestañas:** la actual de cada orquestador abierto, la que `estado` ya ubica por su pane, y la del supervisor. Si el handle
de `supervisar/terminal` ya no vive, se busca por el `sender_pane_key` de los mensajes que mandó, como a un orquestador.

El panel valida cada fila y descarta la que no cumple, sin perder el resto.

## Consecuencias
Un `estado` viejo no manda la clave y el panel se ve como hoy. Un panel viejo la ignora.

## Cómo revertirla
Sacar el control y la clave. Los archivos sueltos no los lee nadie más.

## Quién decidió
El orquestador, `run_8c36e1fb7718`. Sin revisar por Fable (límite de Denis).
