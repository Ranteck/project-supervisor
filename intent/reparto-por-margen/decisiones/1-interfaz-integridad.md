# 1. Reserva de cuota para la revisión de integridad
Estado: aceptada · 2026-12-30 · `msg_4281d3563284` · Fecha: 2026-12-30 · Firmó: orquestador

## Contexto
La revisión de integridad corre `codex exec` sin pasar por `despachar`, y no puede usar la reserva del Concilio. Los
umbrales son de `repartir`; su script no guarda porcentajes (acordado con `run_4177a13af271`, `msg_3f1ab4974321` y
`msg_cb19c9d81aa4`).

## Opciones
- **`elegir --tipo integridad`.** Pros: ya existe el comando. Contras: solo mira; dos corridas a la vez cuentan la misma
  cuota, y suma un tipo de tarea, que el intent deja afuera.
- **`reservar` y `cerrar`.** Pros: comprueba y anota en un paso, con el candado y el registro que ya usa `despachar`. Contras:
  dos comandos nuevos, y quien reserva tiene que cerrar.

## Elegida y por qué
`reservar` y `cerrar`.

`repartir reservar --para integridad --proyecto <carpeta> --json`
- Sale 0: `{"ok": true, "id", "bolsa": "codex", "modelo": "gpt-6.3-astra", "esfuerzo": "high", "libre", "leida"}`. `libre` es
  `{"5h": {"libre", "renueva"}, "semana": {…}}`, con las reservas ya descontadas, sin contar la nueva.
- Sale 3, no arrancar: `{"ok": false, "codigo", "mensaje", "renueva": {"bolsa", "hora"}}`. `codigo` es `sin_cuota` o
  `cuota_desconocida`; en el segundo, `renueva` es null.
- Sale 1: error propio, con `codigo` y `mensaje`. Tampoco se arranca.

`repartir cerrar --id <id> --resultado terminada|anulada --json`
- Sale 0: `{"ok": true, "id"}`; repetirlo con el mismo id y resultado también. Con un id desconocido o cerrado con otro
  resultado, sale 1.

**Cuánto descuenta.** Abierta, su costo entero, aunque haya lecturas nuevas. `terminada`, hasta la primera lectura posterior
al cierre, que ya trae el gasto real. `anulada` es solo para una corrida que no empezó: deja de descontar enseguida. Sin
cerrar, vence al renovarse la ventana de 5 horas.

Sin verificar: el costo (14 / 2) sale de tres corridas; se corrige con las del ensayo.

## Consecuencias
Los workers y el Concilio ven esa reserva como un gasto más. Una corrida que muere sin cerrar retiene 14 puntos hasta 5 horas.

## Cómo revertirla
Quitar los dos comandos y sus líneas del registro; `despachar` ignora los eventos que no conoce.

## Quién decidió
El orquestador, con el orquestador de la revisión de integridad; Denis aceptó el spec que la cita (`msg_4281d3563284`, a). No fue a los arquitectos (House Rules 8.3 y 8.4): los dos
lados están en este repo, todavía no hay código que lo use y cambiarlo cuesta poco.
