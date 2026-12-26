# Reparto de workers: datos del 2026-11-22 al 2026-12-22 y propuesta

Estado: borrador · Nada aplicado · 2026-12-22

## Resumen

- El reparto por nivel no muestra un problema de calidad que se pueda probar: la mayor parte de lo despachado sale a la primera y no hay comparación controlada entre modelos.
- El gasto caro que parece evitable no está en los workers de Orca sino en **subagentes de Claude que heredan Opus** (general-purpose y pr-review-toolkit: unos USD 320 de lista en el mes).
- No encontré datos de que un modelo barato se quedara corto. Tampoco de que no: la calidad de `ejecutor` no está medida.
- El dolor real son las esperas por cuota. Las tres cuotas se pueden leer sin atención; propongo una regla simple.
- Fable como arquitecto y la revisión cruzada 8.4: sin cambios.

## Cómo medí y qué no vale

- Fuentes: `run-list` / `task-list` / `worker-list` de Orca (185 runs, todos los proyectos), logs de sesión de Codex, Claude y Antigravity (modelo y tokens), `hallazgos.jsonl`, `avance.md`.
- 1152 tareas con worker (otras 371 no tuvieron worker), 1198 despachos: **con modelo 782 (65 %), con costo 666 (56 %)**. El resto, «sin medir».
- Costo = tokens a **precio de lista de API**, no lo que pagás (son suscripciones). Claude: [pricing](https://platform.claude.com/docs/en/about-claude/pricing); Codex y Gemini: tarifas de `genai.py`, no verificadas hoy. No incluye supervisores ni orquestadores. `gemini argon`, `carbon` y `flash` sin tarifa.
- Tipo de tarea: por palabras del título (aproximado). Esfuerzo de Antigravity: casi siempre sin medir.
- «1ra» = un solo despacho exitoso y, en implementar, ningún arreglo posterior del mismo paso o padre. En revisiones significa «entregó», no «revisó bien».
- Arreglos hechos por el orquestador o un subagente no cuentan: las vueltas están **subestimadas**.
- En prueba final y adversario, «fallida» suele ser que **encontró defectos**, no que el modelo falló.

## Datos por tipo

| Tipo | n | 1ra % | Con despacho fallido o cortado | Arreglos por tarea | USD medido (n) | Mediana USD |
|---|---|---|---|---|---|---|
| implementar | 311 | 58 | 64 | 0,42 | 173 (159) | 0,78 |
| arreglar | 181 | 90 | 18 | - | 86 (92) | 0,71 |
| concilio / revisión | 401 | 94 | 25 | - | 129 (214) | 0,40 |
| adversario | 43 | 81 | 8 | - | 55 (34) | 1,33 |
| prueba final | 169 | 64 | 61 | - | 76 (108) | 0,53 |
| análisis | 14 | 79 | 2 | - | 7 (8) | 0,68 |
| docs / mecánico | 33 | 88 | 4 | - | 20 (24) | 0,73 |

## Por tipo y modelo (celdas con dato útil)

| Tipo · modelo · esfuerzo | n | 1ra % | Arreglos | Mediana USD |
|---|---|---|---|---|
| implementar · gemini-4-hydrogen · s/m | 113 | 70 | 0,46 | 0,88 |
| implementar · gpt-6.2-sol · medium | 48 | 54 | 0,50 | 0,56 |
| implementar · opus-5-5 · medium (Antigravity) | 7 | 14 | 0,29 | 7,55 |
| implementar · astra · max | 5 | 100 | 0 | 1,81 |
| arreglar · hydrogen | 73 | 96 | - | 0,68 |
| arreglar · sol medium / low | 33 / 5 | 97 / 100 | - | 0,83 / 0,36 |
| concilio · hydrogen | 178 | 97 | - | 0,47 |
| concilio · sol medium / low | 31 / 12 | 97 / 92 | - | 0,32 / 0,10 |
| adversario · hydrogen / sol medium / helium | 20 / 7 / 6 | 95 / 57 / 100 | - | 1,34 / 0,49 / 1,15 |
| prueba final · hydrogen / sol medium / sonnet | 58 / 26 / 26 | 79 / 69 / 38 | - | 0,31 / 1,06 / 1,23 |

Ojo: hydrogen y sol no recibieron las mismas tareas. 70 % contra 54 % no alcanza para mover implementaciones de uno a otro.

**Calidad de revisiones** (hallazgos críticos o importantes aplicados por revisión, desde el 2026-12-17): sol medium 68/25 = 2,7 · helium high 22/6 = 3,7 · hydrogen high 14/5 = 2,8 · astra max 6/2 = 3 · fable xhigh 6/2 = 3. Muestras chicas sobre artefactos distintos: ningún modelo sobra. Los 4 escapes registrados no identifican el modelo que implementó.

## Caro que Sonnet podría haber hecho

Subagentes del mes (costo de lista):

| Subagente · modelo | n | USD |
|---|---|---|
| general-purpose · opus-5-5 | 100 | 213 |
| general-purpose · sonnet | 265 | 119 |
| analista-ruta · sonnet / opus (trading) | 245 / 15 | 180 / 63 |
| financial-code-reviewer · opus | 46 | 54 |
| workflow-subagent · opus | 84 | 40 |
| pr-review-toolkit (4 agentes) · opus | 53 | 105 |
| general-purpose · fable | 10 | 30 |
| ejecutor · sonnet | 58 | 38 |
| explorador · sonnet | 160 | 23 |
| explorador · haiku | 1122 | 9 |

- `general-purpose` en Opus es el candidato más claro: hereda el modelo de la sesión. Si cada tarea le alcanzaba a Sonnet: **sin medir** (no clasifiqué sus encargos).
- `explorador` corrió 160 veces en Sonnet: USD 0,15 por vez contra 0,008 en Haiku.
- docs/mecánico fue a workers 33 veces (USD 20); no consume cuota de Claude, así que no es un problema.

## Barato que se quedó corto

- Sol low (17 despachos), Haiku (11): sin señal.
- Sonnet en Orca: 25 de 42 despachos sin éxito, casi todos prueba final que rechazó (encontró defectos) o cortes deliberados.
- `gemini-4-carbon`: 2 de 3 sin éxito; n demasiado chico.

## Esperas por cuota

| Fecha | Espera | Fuente (`segundo-plano/avance.md`) |
|---|---|---|
| 12-22 | Codex hasta 14:47: 4 arreglos sin arrancar; los lanzaste con Sonnet a las 14:08 | «retomado: revisiones de toda la rama» |
| 12-22 | Gemini 12:58 a 14:42 (1 h 44 min) | ídem |
| ~12-20 | Codex hasta 21:29; el paso 9 pasó a Antigravity | traspaso del 12-20 |
| s/f | Cuarta prueba final esperando a Codex hasta las 15:22 | `msg_5bf74818e6d0` |

Además, 15 tareas fallidas del mes mencionan cuota en su resultado (11-27 a 12-18). Horas totales perdidas: **sin medir**. Hoy a las ~14:40: Codex 100 % usado (5 h), Gemini 0 % restante (5 h), Claude/GPT de Antigravity 0 % semanal, perfil principal de Claude 98 % semanal, personal 8 %.

## Fuentes de Anthropic

Lo que dicen:

- [Choosing a model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model): Sonnet 5.6 para «well-scoped coding» (bug fixes, generación de código acotada); Haiku 5.5 incluye «subagent tasks»; Opus 5.6 para código agéntico complejo y de varias horas; Fable si Opus en `xhigh`/`max` no alcanza.
- [Claude Code, costs](https://code.claude.com/docs/en/costs): empezar con Opus para trabajo complejo y pasar a Sonnet en tareas livianas y acotadas; `model: haiku` para subagentes simples; bajar effort en lo simple.
- [Subagents](https://code.claude.com/docs/en/sub-agents): controlar costo mandando tareas a modelos más baratos como Haiku.
- [Multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system): líder Opus 4 con subagentes Sonnet 4 superó 90,2 % a un Opus solo (tareas de investigación); multiagente usa unas 15 veces los tokens de un chat.
- [Advisor strategy](https://claude.com/blog/the-advisor-strategy): Sonnet ejecuta y consulta a Opus solo en lo difícil: +2,7 puntos en SWE-bench Multilingual y -11,9 % de costo contra Sonnet solo.
- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents): rutear lo común al modelo chico y lo difícil al grande.

Mi criterio (no está en las fuentes): repartir entre Codex, Gemini y Claude según cuota, los umbrales y la tabla de abajo. Las fuentes no comparan proveedores. «Dificultad decide» y «Fable como arquitecto» son compatibles con ellas.

## Propuesta: tabla por tipo de tarea

«Medio» = Codex `gpt-6.2-sol` medium o Antigravity `gemini-helium-high`, el que tenga cuota. Hydrogen es el grueso de los datos, pero tu tabla actual ya no lo nombra.

| Tipo | Modelo y esfuerzo | Motivo y dato | Costo esperado | Vueltas |
|---|---|---|---|---|
| Buscar, leer, resumir, checks | `explorador` / `verificador` (Haiku, fijar el modelo) | 1122 corridas, USD 9; en Sonnet 160 por 23 | -USD 20/mes | igual |
| Mecánico, docs, pin de release | `mecanico` (Haiku); worker si la cuota de Claude aprieta | 88 % a la primera en workers | igual | igual |
| Implementar con spec clara | Medio; `ejecutor` (Sonnet medium) como tercero, sin esperar, si la dificultad le da | 58 % a la primera, 0,42 arreglos; hoy ya lo decidiste | igual | sin medir: registrar |
| Arreglar con causa identificada | Sol low o `ejecutor` | sol low 5/5, hydrogen 96 % | mediana 0,71 → ~0,36 en low (n=5) | igual, a confirmar |
| Bug sin causa, seguridad | Medio; alto solo si se quedó corto | sin dato en contra | igual | igual |
| Concilio de pocas líneas | Sol low o `gemini-helium-medium` | 0,10 contra 0,32 a 0,47; 92 % | -USD 0,2 a 0,4 por concilio | igual |
| Otros concilios | Medio | 2,7 a 3,7 hallazgos serios por revisión | igual | igual |
| Adversario | Medio | 43 tareas, mediana 1,33; no hay base para bajar | igual | igual |
| Prueba final | Medio; `ejecutor` si no hay cuota y el diff no es crítico | Sonnet rechazó con defectos reales; evita esperas como la de las 15:22 | igual | igual |
| Análisis, relevamiento | Medio | n=14, sin señal | igual | igual |
| Subagentes de revisión y `general-purpose` en Claude | pasar `model: sonnet` explícito; Opus solo en cambios críticos (dinero, seguridad, pérdida de datos) | USD 318 en Opus | hasta -USD 160/mes (mitad de precio a igual uso de tokens) | riesgo de perder hallazgos: probar 2 semanas |
| Fable arquitecto y 8.4 | sin cambios | USD 16,6 en Orca y 50 en subagentes; sin problema visible | igual | igual |

Para poder decidir la próxima vez: anotar en cada despacho tipo, modelo, esfuerzo y si hubo arreglo. Hoy sale de cruzar logs y queda 35 % sin medir.

## Reparto dinámico por cuota

### Qué se puede leer sin atención (probado hoy)

| Proveedor | Comando | Confiabilidad |
|---|---|---|
| Antigravity | `agy usage` (~3 s; TSV en stdout, % **restante**, reset en UTC) | Buena. Gemini y «Claude and GPT» aparte. La ventana de 5 h puede decir `disabled`. |
| Codex | `codex app-server`, método JSON-RPC `account/rateLimits/read` (% **usado**, 300 y 10080 min) | Funciona, pero `app-server` es experimental. |
| Codex, respaldo | último `rate_limits` con `limit_id: codex` en `~/.codex/sessions/**/*.jsonl` | Pasivo y puede estar viejo; hay entradas `premium` en `null`. |
| Claude | `CLAUDE_CONFIG_DIR=<perfil> bash jam-noctura/skills/despertador-limite/scripts/uso-claude.sh` (% usado) | Buena por perfil. Usa un endpoint OAuth no documentado y lee las credenciales. |
| Status line | no usarla como fuente | Ver riesgo abajo; `context-window/` es contexto, no cuota. |

Codex, ejemplo (se mandan las tres líneas y se deja stdin abierto unos segundos):

```
{ echo '{"method":"initialize","id":1,"params":{"clientInfo":{"name":"quota","title":"quota","version":"0"}}}'; echo '{"method":"initialized"}'; echo '{"method":"account/rateLimits/read","id":2}'; sleep 8; } | timeout 20 codex app-server
```

### Regla propuesta

1. Antes de lanzar, leer la cuota del proveedor elegido.
2. Saltearlo si le queda menos de **15 % en 5 h** o menos de **5 % semanal**.
3. Pasar al siguiente del mismo nivel: Codex → Gemini → `ejecutor` (solo si la dificultad le da).
4. Si ninguno sirve, esperar el reset más cercano y avisar cuál y a qué hora.
5. Lectura que falla = «desconocida»: se lanza como hoy, no se asume cuota.

15 y 5 son mi punto de partida, no salen de un dato: cuánto % consume una tarea está sin medir.

### Qué gana y qué arriesga

- Gana: no lanzar workers que van a cortarse a mitad (como los `ctx_741690cc1468` y `ctx_597f2ed2a41c` de `avance.md`) y no esperar a un proveedor agotado habiendo otro. La regla fija solo reacciona después del corte.
- **Lectura cruzada, causa encontrada:** el respaldo de `statusline.sh` (igual en los dos perfiles) usa un caché compartido `/tmp/claude/statusline-usage-cache.json` (línea 233) y lee siempre `~/.claude/.credentials.json` (línea 264). Por eso la personal puede mostrar la cuota de la principal. No lo toqué; es un arreglo chico aparte.
- El mismo riesgo vale para cualquier lectura sin `CLAUDE_CONFIG_DIR` explícito.
- Unidades opuestas (restante contra usado): normalizar en un solo lugar.
- La cuota cambia mientras el worker corre: la regla baja los cortes, no los elimina.
- Si Codex cambia `app-server`, queda el respaldo pasivo.
- Costo de implementarlo: un script corto que imprima las tres cuotas normalizadas, con su test. No lo escribí.

## Para decidir

1. ¿Probar 2 semanas `model: sonnet` en subagentes de revisión y `general-purpose`?
2. ¿Aplicar la regla de cuota (con el script) y arreglar la status line?
3. ¿Sol low para arreglos con causa identificada?
4. ¿Registrar tipo, modelo y resultado por despacho?
