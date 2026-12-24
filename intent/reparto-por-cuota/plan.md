# Plan: reparto de workers según la cuota (desde spec.md 2026-12-24 e intent.md 2026-12-22)
Estado: aceptado

Motivos: `consultas/1-plan-respuesta.md` (Fable 5.2). Formatos y medición: `decisiones/`.

## Archivos que cambian
Nuevos:
- `supervisar/skills/repartir/`: `SKILL.md`; `assets/{reparto.json,supervisar-cuotas.service,supervisar-cuotas.timer}`;
  `scripts/{leer-cuotas,repartir,despachos.py}`.
- `supervisar/tests/{test_leer_cuotas.py,test_repartir.py,test_despachos.py}`.
- `intent/reparto-por-cuota/entrega/`: `claude-md.patch`, `lectura-real.json`.

Existentes: `README.md`, `tests/readme.sh`; en `supervisar/`, `README.md`, `tests/{test_metricas.py,test_skill.py,
test_traspaso.py,test_correr_escenario.py,correr-escenario,escenarios.md}` y
`skills/supervisar/{SKILL.md,assets/segundo-plano.md,scripts/metricas,scripts/traspaso}`.

**Compartidos** con `revision-por-riesgo`: `SKILL.md`, `segundo-plano.md`, `metricas`, `test_metricas.py`, `escenarios.md` y `README.md`. Se trae `main` antes de las tareas 3 y 4
y de integrar. No cambian `medidas.py`, `aislado` ni `freno`.

## Tests a escribir
| Test (comportamiento observable) | REQ |
| --- | --- |
| Cada tipo da su nivel y baja o no; Sonnet no cubre alto | 1, 6 |
| Sonnet alcanza y Claude personal con 60 %: Sonnet; con 10 %: Codex, Gemini y Claude/GPT, en ese orden; la principal, nunca | 1, 5 |
| Con 30 % en Claude personal: si quien lanza corre ahí, Codex; si corre en la principal, Sonnet | 5 |
| `cuotas` da libre, renovación y hora por bolsa | 2 |
| Cada perfil, con su `CLAUDE_CONFIG_DIR`; un correo o token no llega a archivos, logs ni `--muestra` | 3 |
| Un proveedor colgado o cambiado no demora a otros ni pierde su lectura buena | 3, 4 |
| Desconocida: última, pero se lanza; agotada y vieja: no, hasta renovarse | 4 |
| Sin certificado vigente, en segundo plano no se ofrece; en foco, sí | 5 |
| Con 17 %: implementar baja; prueba final no, y dice qué se renueva primero | 6 |
| Dos `despachar` a la vez no cuentan la misma cuota; uno fallido la devuelve | 6 |
| Astra con 20 %: devuelve la pregunta para Denis; desconocida, lanza; otro modelo fijado no se sustituye | 7 |
| Concilio: Codex y Antigravity; falta uno, entra Claude; queda uno, avisa | 8 |
| `despachar` registra en ambos niveles, aun si `worker-start` falla y deja despacho | 9 |
| Reusar terminal conserva modelo, esfuerzo | 1, 9 |
| `metricas`: los cuatro resultados, cobertura con runs sin `alta:`, esperas y duración por tipo y modelo; ignora lo inventado | 9, 10 |
| Cada regla mudada aparece una vez en el repo y nada nombra la tabla vieja | 11 |
| E47 y un escenario nuevo: el agente usa `despachar`; desde el 30 % de contexto, `traspaso` lo bloquea | 1, 11 |

## Orden de trabajo
1, 2 y 3 en paralelo; después 4 y 5. Workers Sonnet medium, test primero.

### Tarea 1: lector (REQ-2, 3, 4)
- `leer-cuotas` consulta en paralelo `codex app-server`, `agy usage` y `uso-claude.sh` por perfil. No renueva tokens.
- Timer cada 5 minutos. Con el diff revisado, Denis corre afuera `--muestra`.

### Tarea 2: elegir y lanzar (REQ-1, 2, 4 a 9)
- `repartir tabla|cuotas|elegir|despachar` lee tipos, umbrales, gastos y modelos de `reparto.json`.
- `despachar` elige y reserva; abre la terminal (`aislado` en segundo plano; en foco, solo Claude, `--permission-mode
  auto`), espera, corre `worker-start` y registra. En foco, los demás van con `--agent`. A Codex le suma la frase de su
  certificado. `traspaso` lo reconoce.
- Solo la falta de cuota registra espera; la de certificado, no.
- Margen propio: el mínimo sale de `reparto.json` y la cuenta de `CLAUDE_CONFIG_DIR` (agregado el 2026-12-24,
  `msg_18d4d5d6b23a`, a).

### Tarea 3: medir (REQ-9, 10)
`despachos.py` une registro, Orca e historial; `metricas` lo llama.

### Tarea 4: mudanza (REQ-11)
- `repartir/SKILL.md`: si Sonnet alcanza, qué hacer sin cuota, prueba de subagentes.
- `SKILL.md` y `segundo-plano.md` de `supervisar` remiten ahí; workers y consultas se lanzan solo con `despachar`.
- Si `despachar` falla por un error propio (no por cuota, pantalla ni `outcome_unknown`): `worker-start` con el modelo de
  `elegir`, y aviso a Denis (agregado el 2026-12-24, `msg_12adc41e9ce2`, a).
- El orquestador escribe `claude-md.patch`, contra `claude/.claude/CLAUDE.md` de los dotfiles.

### Tarea 5: verificación
Adversario, `/code-review medium`, `pr-review-toolkit`, prueba final.

## Riesgos
- Lanzar a mano sigue siendo posible (`turno-noche` lo hace); sale como «sin registro». Impedirlo toca `aislado`.
- Gasto medido solo en Codex.

## Entrega y vuelta atrás
Antes de la prueba final: `lectura-real.json` con las cinco bolsas; el parche pasa `git apply --check`.
Después del merge (OK del freno, y Denis afuera): `claude plugin update` en los dos perfiles, timer, parche y
`sync-agents`, en orden.
Comprobación: `repartir cuotas`, adentro de `aislado`, muestra lecturas de menos de 15 minutos; ninguna copia
trae la tabla vieja.
Señal para volver atrás: aparece una credencial, sale un tope sin cuota, o no lanza habiéndola.
Cómo deshacer: parche con `git apply -R` y `sync-agents`; `systemctl --user disable --now supervisar-cuotas.timer`;
`git diff --binary <previo> <nuevo> | git apply -R --index`, commit, push y `claude plugin update`.

## Prueba
`python3 -m unittest discover supervisar/tests`, `tests/*.sh` y `correr-escenario` (E47 y el nuevo, con su «Aprueba
si»): exit 0, salvo fallas previas de `aislado`. Un despacho real en `metricas`.
