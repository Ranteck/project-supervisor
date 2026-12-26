# Revisión de la entrega de `repartir` (solo lectura)

Es también la prueba real de lanzar Antigravity con `repartir despachar`. Hacé vos la tarea, no la delegues. No edites, commitees ni
borres nada, y no abras `settings.json`, credenciales ni lo que lista `~/.config/supervisar/secretos`.

Desde esta carpeta, compará las instrucciones con el código y con lo instalado:

1. `supervisar/README.md`, sección «Quota reader (`repartir`)»: ¿las rutas, los nombres y los comandos coinciden con
   `supervisar/skills/repartir/assets/` y con lo que escribe `supervisar/skills/repartir/scripts/leer-cuotas`?
2. `supervisar/skills/repartir/SKILL.md`: ¿las opciones, los tipos y los códigos de salida que nombra existen en
   `supervisar/skills/repartir/scripts/repartir`?
3. `~/.config/systemd/user/supervisar-cuotas.service` y `.timer`: ¿la ruta de `ExecStart` existe y no quedó ningún marcador `<…>` ahí?
   `systemctl --user list-timers supervisar-cuotas.timer --no-pager` muestra la próxima corrida.
4. `python3 supervisar/skills/repartir/scripts/repartir cuotas`: ¿las cinco bolsas tienen una lectura de menos de 15 minutos?

Reportá solo lo que falle en el uso normal, con `archivo:línea` y el comando y la salida que lo muestran. Si no encontrás nada en un punto,
decilo. Cerrá con un veredicto: aprobado, aprobado con cambios o rechazado. Máximo 40 líneas.
