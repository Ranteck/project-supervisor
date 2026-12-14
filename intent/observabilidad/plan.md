# Plan: observabilidad (desde spec.md 2026-12-14 e intent.md 2026-12-13)
Estado: borrador

Diseño: `diseno.md`. Workers: Codex `gpt-6.2-sol` effort medium; tareas 1 a 3 en paralelo.

## Archivos que cambian
Existentes (verificados):
- `supervisar-orca/src/vigia.ts`, `supervisar-orca/src/vigia-worker.ts` y sus tests
  `supervisar-orca/test/vigia.test.ts`, `supervisar-orca/test/vigia-worker.test.ts`.
- `supervisar/skills/supervisar/SKILL.md` (una línea para `traza` a pedido).
- `~/Proyectos/Linux/umbriel-dotfiles-desktop/` (paquetes `zsh` y `scripts`) y `~/.codex/config.toml`
  (fuera del repo, tarea 5).

Nuevos:
- `supervisar/skills/supervisar/scripts/genai.py`, `colector` y `traza` (Python stdlib).
- `supervisar/tests/test_genai.py`, `test_colector.py`, `test_traza.py` y fixtures en
  `supervisar/tests/fixtures/`.
- `supervisar/langfuse/compose.yaml`, `supervisar/langfuse/.env.example` y `supervisar/langfuse/README.md`.

Sin tocar: `estado` (`traza` importa sus lectores), `worker.ts`, `fuentes.ts` y el panel, que
cambian en `feat/bot-supervisor`.

## Tests a escribir
| Test (comportamiento observable) | REQ que cubre |
| --- | --- |
| La línea de tiempo de un fixture con traspaso, worker y pregunta muestra las dos sesiones, el worker y la pregunta con duración | REQ-1 |
| El mismo run da el mismo `trace_id` y `span_id`; exportar dos veces manda los mismos ids | REQ-2 |
| El reparto suma el total; pregunta respondida por el supervisor queda "sin atribuir"; mensaje retenido separa los dos tramos | REQ-3 |
| Orquestador `done` con correo sin leer y sin eventos: al vencer el latido, un despertar y un aviso al supervisor con el resultado; borrador → "retenido: borrador"; un solo aviso por episodio | REQ-4 |
| Con `dryRun` en true no se envía nada; la prueba con sesión descartable deja leído el correo en 60 s | REQ-5 |
| Tokens y costo por agente; Codex con tarifa versionada; participante sin telemetría figura "sin datos" en la cobertura, nunca 0 | REQ-6 |
| Un evento con email, id de cuenta, prompt, argumentos o salida de herramienta se guarda sin esos campos; cuerpo inválido → 400, grande → 413 | REQ-7 |
| Todos los nombres `gen_ai.*` y de proveedor salen de `genai.py` (grep en el resto da vacío) | REQ-8 |
| `colector` y `traza` loguean JSON a stderr con `trace_id`, `outcome` y `code` | REQ-9 |
| `traza --exportar` manda OTLP/HTTP JSON al colector y queda en el archivo | REQ-10 |
| Humo: Langfuse con el compose recibe el trace una sola vez | REQ-11 |

## Orden de trabajo
### Tarea 1: genai y colector
`genai.py` con los nombres y la lista permitida; `colector` en `127.0.0.1:4318` que acepta
`/v1/logs`, `/v1/metrics` y `/v1/traces`, filtra y agrega una línea por evento en
`~/.local/state/supervisar/otel/`. REQ-7, REQ-8, REQ-9, REQ-10.

### Tarea 2: traza
Arma el trace de un intent desde Orca (con los lectores de `estado`) y los archivos del colector;
imprime la línea de tiempo en Markdown con reparto y cobertura; `--exportar` al colector o a
Langfuse si `supervisar/langfuse/.env` lo indica. REQ-1, REQ-2, REQ-3, REQ-6, REQ-9, REQ-10.

### Tarea 3: vigía
Quieto = `done` o `waiting` con `read=0` a su run, sin contar `vigía:` ni status de sus workers;
latido devolviendo un vencimiento de a lo sumo un umbral; despertar con `sendWake` y aviso
aparte al supervisor con el resultado a los 2 min; `dryRun` sigue en true. REQ-4, REQ-5.

### Tarea 4: compose de Langfuse
Versión fija, solo loopback, credenciales fuera del repo, README con levantar, exportar y bajar.
REQ-11.

### Tarea 5: activación
Bloque en `zsh/.zshenv` que, solo con `ORCA_TERMINAL_HANDLE`, activa logs OTLP de Claude Code
hacia el colector, sin `OTEL_LOG_*`, con los atributos de recurso; `[otel]` de Codex en
`~/.codex/config.toml`; unidad `systemd --user` del colector en el paquete `scripts`. Primero
verifica que Codex respete el atributo. Va después del merge a `main`. REQ-6, REQ-10.

### Tarea 6: prueba del despertar y 6.4
Sesión Haiku descartable con un correo retenido: el mensaje del vigía lo deja leído en 60 s
(REQ-5). Un agente nuevo intenta romper el filtro y el reparto, con tests de propiedades.

## Riesgos
- `feat/bot-supervisor` cambia `estado`: si renombra lectores que importa `traza`, falla al integrar.
- La telemetría activa vale para toda sesión nueva dentro de Orca; un colector caído solo pierde
  eventos.
- `docker compose` no está instalado y requiere sudo: el humo de REQ-11 puede quedar para Denis.
- Habilitar `dryRun: false` cambia el comportamiento en vivo: solo tras la tarea 6 y con OK.

## Prueba
- `python3 -m unittest discover -s supervisar/tests` (REQ-1 a REQ-3, REQ-6 a REQ-10).
- `orca plugin test supervisar-orca --json` y `orca plugin check supervisar-orca --json` (REQ-4).
- `traza observabilidad` sobre este mismo intent: un trace, reparto que suma y cobertura.
- Tarea 6 en vivo (REQ-5) y humo de Langfuse (REQ-11).
