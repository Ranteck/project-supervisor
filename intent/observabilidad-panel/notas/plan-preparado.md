<!-- Preparado antes de firmar el spec; no es el plan. Pasarlo a ../plan.md recién con el spec firmado, recortado a 750 palabras. -->
# Plan: línea de tiempo en el panel (desde spec.md 2026-12-24 e intent.md 2026-12-14)
Estado: borrador

**Contrato** entre `traza` y el panel: `decisiones/1-contrato-de-la-linea.md`. Los pasos 2, 3 y 4 lo reciben entero.

## Archivos que cambian
Existen:
- `supervisar/skills/supervisar/scripts/`: `aislado`, `traza`, `medidas.py`.
- `supervisar-orca/`: `src/protocol.ts`, `src/fuentes.ts`, `src/worker.ts`, `src/panel.tsx`, `src/panel.check.ts`, `README.md`.
- `tests/supervisar-orca-copia.sh`, `supervisar/orca-catalog.json`.
- Tests: `test_aislado.py`, `test_traza.py`, `worker.test.ts`, `panel.test.tsx`.

Nuevos: `supervisar-orca/src/linea.ts` (lectura, validación y caché), `src/linea-panel.tsx` (la sección), `test/linea.test.ts`,
`test/linea-panel.test.tsx`, `test/fixtures/linea.json`; en `supervisar-orca/scripts/`, copias de `traza`, `genai.py`, `medidas.py` y
`agy_uso.py`.

## Tests a escribir
| Test | REQ que cubre |
| --- | --- |
| Un ejecutor falso por perfil, dentro de `aislado`, ve los valores fijos y su handle y worktree | REQ-1 |
| Con otro destino, cabeceras y textos activados en el entorno, adentro quedan los fijos y nada más | REQ-2 |
| `--recientes`: abierto; cerrado hace 6 días y archivado; ni el de 8 ni el reemplazado | REQ-3 |
| `--json` y Markdown del mismo caso dan los mismos números y `trace_id` | REQ-4, REQ-5, REQ-8 |
| Una sesión del supervisor que habló con dos trabajos no suma en ninguno; una consulta en el worktree, sí | REQ-8 |
| Abierto, sin actividad desde una pregunta de hace dos horas: dos horas esperando respuesta | REQ-5 |
| Sin telemetría: `null`, `parcial` y `aproximada`, nunca 0 | REQ-6 |
| Parado, arreglo con id de hallazgo, relanzado que entregó, prueba final fallida, trabajando | REQ-7 |
| Con textos señuelo en preguntas, respuestas, mensajes y cierre, no aparecen en el JSON ni en los registros | REQ-11 |
| Sección cerrada: no se corre `traza`; abierta: se ve el renglón y el detalle a 320 px | REQ-3, REQ-4, REQ-5 |
| Con reloj falso y un agente trabajando, recalcula antes de 5 min y cambia la hora; sin actividad o cerrada, no | REQ-9 |
| Un trabajo falla y otro tarda 20 s: `pendientes` y `responder` contestan igual; error en su renglón | REQ-10 |
| Sin claves de Langfuse anda; el pedido nuevo no acepta acciones | REQ-12 |

## Orden de trabajo
Arranca con `dormidas-motivo` en `main` y `main` traída. El orquestador commitea primero los tipos y `linea.json`; después, los
cuatro en paralelo, test primero.

1. **Telemetría en `aislado`** (REQ-1, REQ-2). Pone valores fijos, sin copiar ninguna variable `OTEL_*` del entorno: registros
   al colector local, métricas y trazas apagadas, sin textos, handle y worktree como recurso. A Codex le fija además destino y
   `log_user_prompt=false` por argumento. Va en su propia rama y se revisa sola.
2. **`traza`** (REQ-3 a REQ-8, REQ-11). `--json`, `--recientes`, la regla del supervisor, fases con duración y tiempos abiertos hasta
   la hora del cálculo. Resuelve cada ruta y cada handle una
   vez: hoy repite 300.000 resoluciones. Meta: `segundo-plano` en menos de 6 s, con el mismo Markdown salvo el supervisor.
3. **Worker del plugin** (REQ-9 a REQ-12). Pedido `linea`: devuelve lo guardado al instante y calcula aparte, dos trabajos a la
   vez, con tope de 60 s cada uno; al terminar cada uno avisa con `linea.changed`. Los cerrados se calculan una vez. Mientras el
   panel siga pidiendo y haya agentes activos, recalcula cada 4 minutos. Corre `traza` como proceso; sin el comando de
   Orca disponible, la sección lo dice.
4. **Panel** (REQ-3 a REQ-7, REQ-9 a REQ-11). Sección plegable «Línea de tiempo», al final. Renglón: nombre, fase, duración,
   bloqueado, tokens, costo y marcas; al tocarlo, fases y agentes. «Tokens» suma entrada y salida; la caché va al lado, con su nombre.

## Riesgos
- Al cambiar `aislado` vencen los certificados: nada se lanza en segundo plano hasta repetir `probar-frenos` afuera.
- La regla del supervisor cambia totales ya exportados a Langfuse.
- `metricas` puede seguir contando al supervisor como consulta: va a `intent/deuda.md`.

## Entrega y vuelta atrás
**Entrega 1**, el paso 1: al supervisor, con el SHA revisado; se integra junto con `cuenta-principal/orq` en un solo `freno`.
**Entrega 2**, lo demás.
Antes de la prueba final: `main` integrada; adversario; `/code-review high`; `/pr-review-toolkit:review-pr tests errors
comments types`; audits `impeccable`, `unslop` y `unslop-anything` sobre el último commit de `supervisar-orca/`, repetidos tras cada
retoque; release en el catálogo. Al integrar, `freno` con OK de Denis.
Después del merge: tras la 1, `probar-frenos` por ejecutor, afuera; tras la 2, `orca plugin update` y `restart` de
`local.supervisar-orca`; `claude plugin update` en los dos perfiles.
Comprobación: un turno aislado por ejecutor certificado deja tokens en `traza`; `contentHash` igual al catálogo; la sección muestra un
trabajo real con los números de `traza`.
Señal para volver atrás: `aislado` no lanza, un texto llega al colector, una pregunta deja de verse o tarda más.
Cómo deshacer: `git diff --binary <previo> <nuevo> | git apply -R --index`, `git commit -m "revert: observabilidad-panel"`, push,
los mismos pasos posteriores y hash previo.

## Prueba
`supervisar/tests`, `tests/*.sh`, `orca plugin test` y `check` en `supervisar-orca/`: exit 0. `time traza segundo-plano --json`. Capturas a
320 y 390 px con datos reales.
