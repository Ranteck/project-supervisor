Arreglo de la revisión de código de la línea de tiempo, parte `traza` (r_c4b7e41ddd18).
Archivos: `supervisar/skills/supervisar/scripts/traza`, su copia idéntica `supervisar-orca/scripts/traza` y `supervisar/tests/test_traza.py`; en `supervisar/tests/test_adversario_linea.py`, solo el punto 9.

Con test que falle antes, salvo donde dice cobertura:
1. `_fases_git`: solo la línea de cabecera cuenta como aceptación o retiro: `Estado: aceptado` al inicio de la línea, o después de «… · » en una línea que empieza con `Autor:`. Una línea que solo la menciona (viñeta, texto, comillas
   invertidas) no cuenta, ni al agregarse ni al borrarse. Las cabeceras reales del repo siguen valiendo: «Estado: aceptado · Firmó: …», «Estado: aceptado (…)», «Estado: aceptado por Denis …».
2. Un intento anterior con el mismo handle que el principal no suma un consumo vacío: sus eventos ya se contaron en el principal. Con telemetría y tarifa completas, `parcial` es falso. Sigue contando como intento.
3. Si `task-list` o `worker-list` dan `run_not_found`, el JSON lleva `"incompleto": true` y `consumo.parcial` es cierto; si no, `"incompleto": false`. El Markdown sigue avisando como hoy.
4. Si hay líneas de telemetría inválidas, `consumo.parcial` del trabajo es cierto. Hoy hay 0 en los trabajos reales medidos.
5. La señal siguiente a cada mensaje se busca con `bisect_right(senales, c_dt)` (la lista ya está ordenada). Mismo resultado; sin test propio.
6. La exportación a Langfuse no pierde una fase aceptada antes de la primera alta: sale como span de duración cero en su fecha, con su commit. El JSON y el Markdown no cambian.
7. Docstring de `_particionar_tiempo`: la precedencia es trabajo medido > pregunta > quieto > trabajo estimado sin telemetría > sin causa.
8. Cobertura (si uno falla, es un defecto: arreglalo si está en estos archivos y decilo):
   a. worker activo en un trabajo abierto, con `ahora` fijo: `trabajando`, sin marcas y duración hasta `ahora`;
   b. abandonado con plan aceptado: `implementación` «no aplica», `fecha` y `duracion_s` nulos, `fase_actual` nulo;
   c. un traspaso corta la espera de la sesión vieja: aviso entregado antes del alta siguiente, sin telemetría posterior, espera hasta esa alta; y entregado después del alta, `delivered_at` nulo y `avisado_s` 0;
   d. `worker-show` con `dispatch_not_found`: sale 0 y `duracion_s` nulo; con otro código: sale 1 y stdout vacío;
   e. en `render_json`, un agente sin telemetría tiene `aproximada` cierto y uno con telemetría, falso.
9. `test_adversario_linea.py`: el título de sección «DEFECT PROBES» pasa a «REGRESSIONS». Nada más en ese archivo.

Verificación: copiá `traza` a `supervisar-orca/scripts/traza`; `python3 tests/ci.py supervisar/tests/test_traza.py supervisar/tests/test_adversario_linea.py supervisar/tests/test_medidas.py supervisar/tests/test_genai.py` y `tests/supervisar-orca-copia.sh`, exit 0.
Con tres trabajos reales cerrados, `traza <intent> --json` antes y después: igual salvo `calculado`, el campo nuevo y lo que cambien estos puntos; decí qué cambió y por cuál. `pestana-en-blanco` tiene que dar `incompleto: true`.

Forma de trabajo: hacela vos, sin delegarla. Corré `python3 /home/denis/Proyectos/project-supervisor/supervisar/skills/supervisar/scripts/grafos` en este worktree y esperá a que termine; para ubicar código usá `codegraph explore
"<símbolos>"` antes que grep. Leé antes `intent/observabilidad-panel/decisiones/1-contrato-de-la-linea.md` y `intent/observabilidad-panel/spec.md`. Test primero, visto fallar por el motivo esperado; commits en inglés. No debilites ni borres un
test viejo. Registros sin títulos, nombres de trabajos ni de proyectos, rutas, textos de mensajes ni secretos.

Límites: solo los archivos nombrados; sin dependencias nuevas; sin tocar `intent/` ni `supervisar/orca-catalog.json`; no busques en `~/.config` ni en perfiles del navegador; suites solo con carga menor a 16 (`uptime`); sin push ni merge. Otro worker
hace la otra mitad en otro worktree: no toques sus archivos. Si algo se contradice o no alcanza, preguntá en vez de elegir. `ls` sin argumentos se cuelga en esta PC: usá `command ls`.

Entrega con `worker_done`: SHAs, comandos con su salida, qué test cubre cada punto y el motivo con que falló antes, y qué no comprobaste.
