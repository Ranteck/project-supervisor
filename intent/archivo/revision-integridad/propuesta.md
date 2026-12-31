# Diseño aprobado: revisión de integridad con Codex

2026-12-30 · Sesión de consulta (Claude Opus 5.6). Denis lo aprobó con «Dale me gusta» (`msg_bbb11a1bcf0f`, a).
Es insumo para el spec y el plan; no los reemplaza. Lo marcado «sumado» lo pidió después, el mismo día.

## Por qué otro proveedor (sumado)

Medido en `.git/supervisar/hallazgos.jsonl`: 12 cambios (mismo `base..commit`) que revisaron Codex y Claude, con
`/code-review` y `pr-review-toolkit` contados como Claude. Hallazgos importantes o críticos que se aplicaron:

| Solo Codex | Solo Claude | Los dos |
| --- | --- | --- |
| 33 | 32 | 3 |

Descartados: 4 de 57 de Codex y 4 de 71 de Claude. Límites de la medición:

- Todo Codex era GPT-6.2 Sol en medium, no Astra High.
- Un mismo defecto anotado en dos revisiones cuenta dos veces, así que «los dos» puede quedar corto.
- No separa el efecto de otro proveedor del de una pasada más: no se comparó con dos revisiones de Claude.

Referencias que pasó Denis, leídas enteras:

- [Najcheski](https://hristijannajcheski.com/blog/codex-cli-vs-claude-code-how-i-use-them-together/): la revisión
  cruzada encontró problemas que la propia no vio, sin cifras, y «did not establish an improvement rate». Revisó el
  código y no el enfoque; por eso acá son dos preguntas separadas.
- [Haider](https://kashanhaider.com/writing/claude-code-vs-codex/): usa los dos, también para revisar. No dice que
  uno encuentre lo que el otro no ve.
- [Agentic Coding Weekly](https://www.agenticcodingweekly.com/p/hacker-news-sentiment-towards-coding-harnesses):
  mide opiniones y uso en Hacker News. No trata la revisión cruzada.

## Integración elegida

Un script local corre `codex exec` con el login de ChatGPT, una vez por cierre, y `freno` exige su resultado antes
de integrar, al lado de `check_touched_tests`.

| Opción | ¿Sirve? | Motivo |
| --- | --- | --- |
| `codex exec` local | sí | [Plus lo incluye](https://developers.openai.com/codex/pricing); acepta modelo, esfuerzo, instrucciones y `--output-schema` |
| Revisión nativa en GitHub | no | No documenta cómo elegir modelo ni esfuerzo ([#62920](https://github.com/openai/codex/issues/62920) y [#37640](https://github.com/openai/codex/issues/37640), abiertos), [solo marca P0 y P1](https://developers.openai.com/codex/integrations/github) y necesita PRs; el repo no tiene ninguno |
| `codex review --base` | no | `--base` no admite instrucciones propias y `review` no admite `--output-schema` |
| Codex en GitHub Actions | con costo | [Pide clave de API](https://developers.openai.com/codex/github-action); estimado, USD 2,6 por revisión y hasta 9 en las grandes |
| Actions con el login de Plus | no | OpenAI: [«Do not use this workflow for public or open-source repositories»](https://developers.openai.com/codex/auth/ci-cd-auth) |

## Cómo funciona

1. **Cuándo:** al cerrar un intent, con las pruebas en verde y las otras revisiones resueltas, antes de la prueba
   final. También en arreglos sueltos que tocan rutas protegidas. Un cambio de solo documentos no llama al modelo.
2. **Qué recibe:** diff, intent, spec, plan, decisiones, House Rules y el resultado del CI de ese commit, que busca
   el script. Lo que afirma el implementador va aparte, para comprobar al final.
3. **Qué comprueba el script, sin modelo:** que cada cita exista en ese commit y que estén cubiertos todos los
   archivos y requisitos. Si falta algo, la revisión queda incompleta.
4. **Dos preguntas (sumado):** si el código cumple lo pedido y si la solución sirve al objetivo original. Una duda
   sobre el enfoque va aparte, con lo que haría falta para resolverla, y no frena. El estilo tampoco.
5. **Sin repetir:** el resultado vale para ese contenido exacto. La segunda pasada mira solo lo nuevo y los críticos
   abiertos.

| Resultado | Efecto |
| --- | --- |
| Crítico confirmado | No se integra sin el OK de Denis para ese contenido exacto |
| Importante confirmado | Se arregla antes del merge, como hoy |
| Sospecha | Se contesta con evidencia; no frena |
| Falla, sin cuota o incompleta | No se integra: se reintenta o lo autoriza Denis |

## Permisos

Probado con Codex 0.180.0 y `codex sandbox`, sin llamar al modelo: lee la copia, no ve la carpeta personal, no
escribe y no tiene red.

```sh
-c 'default_permissions="integridad"'
-c 'permissions.integridad.filesystem={":minimal"="read",":workspace_roots"="read","<home>/.codex/packages"="read"}'
```

Sin la línea de `.codex/packages`, el sandbox no arranca. Falta probarlo junto con `codex exec
--ignore-user-config`, que evita cargar la configuración personal y sus MCP. En foco, `freno` evita descuidos.

## Consumo

Medido en `~/.codex/sessions` de diciembre (`token_count` y `rate_limits`). Ninguna de esas sesiones era esta
revisión, y en las de Sol puede haber consumo de otra sesión simultánea.

| Sesiones | Ventana de 5 h | Semana |
| --- | --- | --- |
| Astra High (3) | 8, 12 y 14 puntos (la última llegó al tope) | 1 a 2 puntos |
| Sol Medium, revisiones (58) | mediana 16, percentil 90 de 42 | mediana 2, percentil 90 de 7 |

- Se cierran entre 11 y 14 intents por semana: 22 a 28 % de la cuota semanal, sin segundas pasadas.
- **Cuota de los workers (sumado):** Denis, por el supervisor (`msg_e5d8e42a9308`): «al sumar esto, habría que bajar
  la carga de codecs en el uso de los workers. Refuerza el uso de los workers en función del contexto o cuota que le
  queda». Es un trabajo aparte sobre `repartir`, que abre el supervisor, y va antes del piloto con freno.
- El script no arranca con menos de 35 % de la ventana o 10 % de la semana, el mínimo que `repartir` ya usa.
- **Avisado a Denis antes de que aprobara:** sin cuota de Codex, los cierres esperan. En el corte del 24 al 26 de
  diciembre habrían esperado 5.

## Registro (sumado)

`hallazgo` ya guarda severidad y desenlace (`aplicado`, `riesgo`, `descartado`) por revisor, modelo y esfuerzo. Le
falta el consumo: el script lo toma de `turn.completed` de `codex exec --json` y de la cuota antes y después.

## Cómo se demuestra que vale

- **Ensayo sin frenar** (cerca de 12 % de una semana): 3 rangos viejos con defectos que se escaparon
  (`hallazgo escape` con `de`), 2 con 4 fallas sembradas en total y 1 limpio.
- **Con freno:** se evalúa cada 20 cierres o cuatro semanas, con los umbrales de `intent.md`. Si no cumple, se le
  proponen a Denis ajustes con evidencia, incluso sacarla.
- **Contra qué se compara:** 47 pruebas finales registradas dieron 6 hallazgos importantes aplicados. A esa altura
  queda poco por encontrar.
- **Sin comprobar:** una corrida real de punta a punta, y si Astra High encuentra más que Sol Medium.
- **En contra:** la evidencia a favor de un revisor de otra familia es mixta
  (`docs/investigacion/articulos-agentes-y-supervision-2026-12-30.md`). Por eso hay ensayo y condición de salida.
