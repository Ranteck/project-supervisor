# Plan: preguntas de los supervisores por Telegram (desde spec.md 2026-12-15 e intent.md 2026-12-15)
Estado: borrador

> **For agentic workers:** cada `### Tarea` es un paso de Orca; su worker hace TDD, commitea y
> reporta con `worker_done`. Pasos con `- [ ]`.

**Goal:** un bot de Telegram en la PC que proyecta las preguntas abiertas de `estado` y responde
por `orca orchestration reply`.

**Architecture:** script `telegram` (Python 3, solo biblioteca estándar) junto a `estado`, en un
solo proceso: long polling de `getUpdates`, lectura periódica de `estado --json` por proyecto y un
mapa local `(chat, mensaje) → pregunta`. Diseño: `arquitectura/revision-cruzada.md`.

**Tech Stack:** Python ≥3.11 (`tomllib`, `urllib`, `unittest`), Orca CLI, `systemd --user`.

**Spec:** `intent/telegram/spec.md`.

## Global Constraints
- Sin dependencias fuera de la biblioteca estándar (house rules 1.3).
- Token y chat solo en `~/.config/supervisar/telegram.toml` (0600, directorio 0700); nunca en
  variables de entorno, argumentos, unidad, repo ni logs. La URL de la API (lleva el token) nunca
  se registra.
- Estado en `~/.local/state/supervisar/telegram/mensajes.json` (0600), escrito de forma atómica
  (archivo temporal + `os.replace`).
- `callback_data`: `r:<índice>` o `m` (Más); la pregunta sale del mapa, nunca del botón.
- Body del `reply`: con opciones, la cadena exacta `options[i]` (como `panel.tsx:303`); sin
  opciones, el texto de Denis tal cual. Siempre `--body-file -` (stdin), sin shell.
- No se toca `supervisar-orca/src` (lo cambia `feat/panel-claridad`).
- Tests con nombres inventados (repo público); logs como `estado` (`event` con `operation` y
  `code`, sin texto de preguntas ni token).

## Review Focus
1. Pregunta con opciones cambiadas entre publicar y tocar: no responde y avisa (Tarea 4).
2. Dos proyectos con preguntas abiertas: un toque solo responde la de su mensaje (Tarea 4).
3. `estado` falla en un proyecto: no se cierra ni edita nada de ese proyecto (Tarea 3).
4. Texto de pregunta o resumen con Markdown/HTML de Telegram: se envía como texto plano, sin
   `parse_mode` (Tarea 3).
5. Mismo `update_id` entregado dos veces tras reiniciar: no hay segundo `reply` (Tarea 4).

---

### Tarea 1: prueba previa del `reply` sin terminal de Orca
**Files:** ninguno del repo; evidencia en `intent/telegram/avance.md`.
- [ ] En un repo git temporal con `supervisar/run`, crear dos runs de prueba (supervisor y
  orquestador), mandar un `alta:` y una `pregunta:` con `opciones: a) x · b) y`.
- [ ] Con `env -i HOME=$HOME PATH=/usr/bin:<shim de orca>`, correr
  `orca orchestration reply --id <msg> --body-file -` con `a) x`.
- [ ] Verificar: el run orquestador recibe el `Re:` y `estado --json` del repo temporal pasa la
  pregunta a `closed_questions` con `answered`.
- [ ] Archivar los runs de prueba y anotar comandos y salidas en `avance.md`; commit.
Si falla, el paso se frena con una `pregunta:` (no se construye sin esto).

### Tarea 2: campo `resumen:` en el protocolo (REQ-5)
**Files:** Modify `supervisar/skills/supervisar/scripts/estado` (`question_fields`, ~205-238, y el
armado de `question`, ~354-360); copiar idéntico a `supervisar-orca/scripts/estado`; Modify
`supervisar/skills/supervisar/SKILL.md:138` (fila de `pregunta:`); Test
`supervisar/tests/test_estado.py`, `supervisar/tests/test_estado_propiedades.py`.

**Interfaces — Produces:** `question_fields(body) -> (options, options_text, recommended, context,
summary)`; cada pregunta de `estado --json` trae `summary: str` (`""` si falta).
- [ ] Test `test_resumen_no_cambia_la_decision`: el cuerpo de Astra
  (`opciones: a) Esperar (recomendada) · b) Publicar · contexto: intent/prueba/plan.md · resumen:
  Alternativas · opciones: a) Publicar · b) Esperar`) da las opciones, `recommended == 0` y el
  contexto del cuerpo sin resumen, y `summary` con todo el texto tras `resumen:`.
- [ ] Propiedad: para cuerpos válidos y cualquier texto, agregar ` · resumen: <texto>` deja iguales
  `options`, `recommended` y `context`.
- [ ] Ver fallar; implementar: cortar el cuerpo en el primer ` · resumen:` (o `resumen:` al
  inicio) y parsear solo lo anterior.
- [ ] `python3 -m unittest discover -s supervisar/tests` y `bash tests/supervisar-orca-copia.sh`
  en verde.
- [ ] Recién entonces la fila de `SKILL.md`: `… · contexto: <archivo> · resumen: <opcional, una
  línea de hasta 500 caracteres, sin " · ", sin secretos: qué está pasando>`. Commit.

### Tarea 3: bot — configuración, API y proyección (REQ-1, 3, 4, 8, 9, 10)
**Files:** Create `supervisar/skills/supervisar/scripts/telegram`,
`supervisar/tests/test_telegram.py`.

**Interfaces — Produces:**
- `cargar_config(path) -> Config(token: str, chat_id: int)`; `SystemExit` si falta, permisos
  distintos de 0600, TOML inválido o `chat_id` no entero.
- `Telegram(token, base_url="https://api.telegram.org")` con `llamar(metodo, **params) -> dict`;
  registra método y código, nunca la URL.
- `leer_proyectos(orca="orca") -> dict[str, Lectura]`: `orca repo list --json` → git-common-dir
  con `supervisar/run` → `estado --json` (cwd = raíz, `estado` vecino); `Lectura` es la lista
  validada de `questions`, `conflicts`, `caidos`, `closed_questions` o un error.
- `proyectar(lecturas, mapa, telegram) -> mapa`: publica las nuevas, edita las cerradas (motivo,
  sin botones), marca conflictos y caídos, reactiva las que vuelven; republica si el mapa no tiene
  la pregunta; no toca proyectos con error.
- Comando `telegram --chat-id`: hace un `getUpdates` y muestra el `from.id` del último mensaje.
- [ ] Tests con Telegram falso (servidor HTTP local, como `test_colector.py`) y `orca` falso
  (`supervisar/tests/orca/orca`): mensaje con proyecto, `orq-<slug>`, pregunta, botones y ★ solo
  en `recommended`; botón "Más" solo con `summary`; edición al pasar a `closed_questions`; un
  proyecto con error no edita nada; los envíos no llevan `parse_mode`; config con 0644 no arranca; el token no aparece en stderr.
- [ ] Ver fallar, implementar, verde, commit.

### Tarea 4: bot — respuestas (REQ-2, 5, 6, 7, 8, 10)
**Files:** Modify `supervisar/skills/supervisar/scripts/telegram`, `supervisar/tests/test_telegram.py`.

**Interfaces — Consumes:** Tarea 3. **Produces:** `atender(update, mapa, lecturas_frescas,
telegram, orca) -> mapa`; bucle principal `main()` con offset persistido en el mapa.
- [ ] Tests: toque `r:1` manda `options[1]` exacto y solo para la pregunta del mensaje (dos
  proyectos abiertos); toque sobre cerrada, cambiada o copia sin entrada: sin `reply` y aviso;
  update repetido: un solo `reply`; otro chat u otro `from.id`: ignorado; "Más" edita con el
  resumen y conserva botones; texto como respuesta a pregunta sin opciones: `reply` tal cual;
  texto suelto o a pregunta con opciones: sin `reply`, pide responder al mensaje; Orca inaccesible:
  un aviso y toques rechazados con motivo.
- [ ] Ver fallar, implementar (relee `estado` del proyecto antes de cada `reply`; atiende en
  serie), verde, commit.

### Tarea 5: instalación y documentación (REQ-8, 11)
**Files:** Create `~/Proyectos/Linux/umbriel-dotfiles-desktop/scripts/.config/systemd/user/supervisar-telegram.service`
(como `supervisar-colector.service`, `Restart=on-failure`, sin `Environment` del token); Modify
`supervisar/README.md` (crear el bot con BotFather, `--chat-id`, archivo de config, activar la
unidad); regla `deny` de lectura de `~/.config/supervisar/telegram.toml` en `settings.json` de
los dos perfiles.
- [ ] `systemd-analyze --user verify` de la unidad; commit en cada repo.

## Tests a escribir
| Test | REQ |
| --- | --- |
| publica pregunta con botones, ★ y orquestador | REQ-1, REQ-3 |
| toque responde solo la pregunta de su mensaje | REQ-2 |
| cerrada por otro canal se edita sin botones | REQ-4 |
| resumen no cambia la decisión (y propiedad) | REQ-5 |
| texto libre como respuesta / texto suelto | REQ-6 |
| cerrada, cambiada, copia vieja, update repetido | REQ-7 |
| otro chat, config 0644, token ausente de logs | REQ-8 |
| reply sin terminal (Tarea 1) | REQ-9 |
| Orca inaccesible: aviso y rechazo | REQ-10 |
| unidad verificada y arranque real | REQ-11 |

## Riesgos
- El `reply` sin terminal no se aplica (Tarea 1 lo descarta primero).
- Una pregunta abierta queda sin aviso si el bot muere: la unidad lo reinicia.
- Telegram con varias copias de una pregunta tras perder el mapa: las viejas quedan inertes.

## Prueba
- `python3 -m unittest discover -s supervisar/tests` y `bash tests/supervisar-orca-copia.sh`.
- 6.4: un agente en contexto nuevo intenta romper las Tareas 2 y 4.
- Manual de Denis desde el celular, fuera de casa: pregunta de prueba con opciones y sin ellas,
  toque, "Más", respuesta simultánea en el panel y corte de red del bot.
