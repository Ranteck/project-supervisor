# Plan: reparto de workers según la cuota (desde spec.md 2026-12-24 e intent.md 2026-12-22)
Estado: borrador

Motivos: `consultas/1-plan-respuesta.md` (Fable 5.2). Formatos: `decisiones/1-formatos.md`.

## Archivos que cambian
Nuevos:
- `supervisar/skills/repartir/`: `SKILL.md`; `assets/{reparto.json,supervisar-cuotas.service,supervisar-cuotas.timer}`;
  `scripts/{leer-cuotas,repartir,despachos.py}`.
- `supervisar/tests/{test_leer_cuotas.py,test_repartir.py,test_despachos.py}`.
- `intent/reparto-por-cuota/entrega/`: `claude-md.patch` y `lectura-real.json`.

Existentes: `README.md`, `tests/readme.sh`; en `supervisar/`, `README.md`, `tests/{test_metricas.py,test_skill.py,
escenarios.md}` y `skills/supervisar/{SKILL.md,assets/segundo-plano.md,scripts/metricas}`.

**Compartidos:** `dormidas-motivo` cambia `SKILL.md` y `escenarios.md`; `revision-por-riesgo`, además, `metricas`,
`test_metricas.py`, `segundo-plano.md` y `README.md`. Se trae `main` antes de las tareas 3 y 4 y antes de integrar.
No se tocan `medidas.py`, `aislado` ni `freno`.

## Tests a escribir
| Test (comportamiento observable) | REQ |
| --- | --- |
| Sonnet alcanza y Claude personal con 60 %: Sonnet; con 10 %: Codex; la principal, nunca | 1, 5 |
| `cuotas` da libre, renovación y hora de las cinco bolsas | 2 |
| Cada perfil, con su `CLAUDE_CONFIG_DIR`; un correo o token del proveedor no llega a archivos ni logs | 3 |
| Un proveedor colgado no demora a otros ni pierde su última lectura buena | 3, 4 |
| Vieja o fallida: última, pero se lanza; agotada y vieja: no, hasta renovarse | 4 |
| En segundo plano, sin certificado vigente no se ofrece; en foco, sí | 5 |
| Con 17 %: implementar baja a bajo; prueba final no baja y dice qué se renueva primero | 6 |
| Tres despachos seguidos descuentan su gasto de la misma lectura | 6 |
| Astra con 20 %: no lanza y devuelve la pregunta para Denis; con cuota desconocida, lanza | 7 |
| Concilio: Codex y Antigravity; falta uno, entra Claude; queda uno, avisa | 8 |
| `despachar` registra en los dos niveles; si no puede, falla y nombra el despacho | 9 |
| Reusar una terminal conserva modelo y esfuerzo | 1, 9 |
| `metricas`: cobertura, «sin registro», cortes, esperas repetidas como una, duración por tipo y modelo; ignora lo inventado | 9, 10 |
| Con el parche, cada regla aparece una vez y nada nombra la tabla vieja | 11 |
| E47 y un escenario nuevo: el agente usa `repartir despachar` | 1, 11 |

## Orden de trabajo
1, 2 y 3 en paralelo; 4 después de 2; 5 al final. Workers Sonnet medium, test primero.

### Tarea 1: lector (REQ-2, 3, 4)
- `leer-cuotas` consulta en paralelo, con corte propio, `codex app-server`, `agy usage` y `uso-claude.sh` por perfil. No
  renueva tokens.
- Timer cada 5 minutos, documentado como la guardia.
- Denis lo corre una vez afuera; su salida, `lectura-real.json`, confirma los formatos.

### Tarea 2: elegir y lanzar (REQ-1, 2, 4 a 9)
- `repartir tabla|cuotas|elegir|despachar` lee tipos, umbrales, gastos y modelos de `reparto.json`.
- `despachar` elige, abre la terminal (`aislado` en segundo plano; Claude en foco, `--permission-mode auto`), espera,
  corre `worker-start` y registra.
- Sin certificado y sin cuota son respuestas distintas; solo la segunda registra una espera.

### Tarea 3: medir (REQ-9, 10)
- `despachos.py` une registro, Orca e historial; `metricas` solo lo llama.
- Corte: despacho sin entrega aceptada cuya bolsa estaba en cero en la lectura más cercana a su última actividad.

### Tarea 4: mudanza (REQ-11)
- `repartir/SKILL.md` recibe lo que juzga el agente: si Sonnet alcanza, qué hacer sin cuota y la prueba de subagentes.
- `SKILL.md` y `segundo-plano.md` de `supervisar` remiten ahí; `despachar` queda como único modo de lanzar workers.
- `claude-md.patch` recorta el `CLAUDE.md` global.

### Tarea 5: verificación
- Adversario, `/code-review medium`, `pr-review-toolkit` y prueba final.

## Riesgos
- Nada impide lanzar a mano; sale como «sin registro». Impedirlo pide cambiar `aislado` y certificar de nuevo.
- El gasto está medido solo en Codex.
- `app-server` y el uso de Claude pueden cambiar: esa bolsa queda desconocida.

## Entrega y vuelta atrás
Antes de la prueba final: `lectura-real.json` con las cinco bolsas; `claude-md.patch` aplica limpio.
Después del merge (OK del freno, y Denis afuera): instalar el timer, aplicar el parche, correr `sync-agents`.
Comprobación: `repartir cuotas`, adentro de `aislado`, muestra lecturas de menos de 15 minutos.
Señal para volver atrás: aparece una cuenta o credencial, sale un modelo tope sin cuota, o no lanza habiendo cuota.
Cómo deshacer: `systemctl --user disable --now supervisar-cuotas.timer`; parche con `git apply -R` y `sync-agents`;
`git diff --binary <previo> <nuevo> | git apply -R --index`, commit y push.

## Prueba
`python3 -m unittest discover supervisar/tests`, `tests/*.sh` y `correr-escenario` (E47 y el nuevo): exit 0, salvo las
fallas previas de `aislado`. Un despacho real, con su línea y su fila en `metricas`.
