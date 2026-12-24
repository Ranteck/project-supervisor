# 2. Cómo llega un aviso de pestaña al panel
Estado: propuesta · Fecha: 2026-12-24 · Se aprueba con el plan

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
`aviso: false` recuerda que ese turno ya tuvo su freno; `true` es el aviso. Un turno que termina bien borra el archivo.

**`estado --json`**, clave `avisos_pestana`, que falta si no hay ninguno, con una fila por pestaña como mucho:
`{"terminal": "term_…", "name": "sup-<repo>" | "orq-<slug>", "kind": "permiso" | "auto_mode" | "sin_mandar", "since": <ISO UTC>}`.
Si una pestaña tiene más de uno, gana el cartel (`permiso`, `auto_mode`, `sin_mandar`, en ese orden).

- `permiso`: el agente está en `waiting` o `blocked` y su `programStatus` dice `blocked` con `kind: permission`.
- `auto_mode`: el agente no trabaja, la última línea con texto de la pantalla contiene `esc to cancel` y entre las 12
  anteriores está `customizes auto mode`. Pedir las dos cosas abajo de todo evita confundirlo con una charla que lo cita.
- `sin_mandar`: el archivo dice `aviso: true`, el agente no trabaja y no quedó quieto más de 300 s después de `at`.

El panel valida cada fila y descarta la que no cumple, sin perder el resto.

## Consecuencias
Un `estado` viejo no manda la clave y el panel se ve como hoy. Un panel viejo la ignora.

## Cómo revertirla
Sacar el control y la clave. Los archivos sueltos no los lee nadie más.

## Quién decidió
El orquestador, `run_8c36e1fb7718`. Sin revisar por Fable (límite de Denis).
