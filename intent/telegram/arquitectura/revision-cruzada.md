# Revisión cruzada (house rules 8.4) · 2026-12-15

Entrada común: `relevamiento.md` y `consulta.md`. Arquitecto principal: Fable
(`claude-fable-5-2`, effort max). Segundo: Astra (`gpt-6.3-astra`, effort max, Codex). Cada uno
diseñó sin ver al otro (`fable-diseno.md`, `astra-diseno.md`); Astra objetó
(`astra-objeciones.md`) y Fable respondió una vez (`fable-respuesta.md`).

## Decisión (diseño de Fable con sus cambios)
- Proceso propio: script `telegram` de Python 3 sin dependencias junto a `estado`, con unidad
  `systemd --user` en los dotfiles. No toca `supervisar-orca/src` (sin choque con
  `feat/panel-claridad`).
- Lee como el plugin: `orca repo list`, `supervisar/run` y `estado --json` por proyecto; responde
  con `orca orchestration reply` (opción como el panel, texto libre tal cual).
- "Más": campo opcional `resumen:` al final de la `pregunta:`, sin ` · ` adentro; `estado` corta
  el cuerpo en el primer `resumen:` y expone `summary`. Lectores antes que la regla de escritura.
- Consistencia: la verdad es `estado`; el bot es una proyección. Mapa local
  `(chat, mensaje) → (proyecto, msg_id, opciones publicadas)` escrito de forma atómica;
  `callback_data` lleva solo acción e índice; relee `estado` antes de cada `reply`.
- Config en `~/.config/supervisar/telegram.toml` (0600) con token y chat; el token nunca va a
  variables de entorno, argumentos ni logs.

## Alternativas descartadas
- Bot dentro del plugin `supervisar-orca`: vive con la ventana, sin red declarada, y choca con
  `feat/panel-claridad` (los dos).
- SQLite con reserva previa al `reply` (Astra): Astra la retiró; alcanza el mapa atómico más la
  relectura y la regla "vale la primera válida".
- Levantar `orca serve` desde el bot (Astra): compite con la app (sale con código 3) y no trae a
  los orquestadores.
- Leer el archivo de `contexto:` para "Más": mandaría a Telegram un archivo elegido por un mensaje.

## Objeciones
1. El resumen podía cambiar opciones y ★ en los lectores viejos (reproducido): aceptada, cambia.
2. Vínculo en `callback_data` (respuesta cruzada, ids de más de 64 bytes): aceptada, cambia.
3. Nadie mantiene Orca sin ventana: aceptada como prueba y como decisión de Denis (Concerns del
   spec). Sin desacuerdo abierto entre los arquitectos.

## Pendiente
- Prueba: `reply` sin terminal de Orca, antes de construir.
- Prueba o decisión de Denis: qué pasa al cerrar la ventana de Orca con una pregunta abierta.
