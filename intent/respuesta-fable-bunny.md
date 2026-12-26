# Respuesta de Fable: ¿vale tomar algo de Bunny?

Vale una cosa que no estaba en la lista (punto 3). El 1 y el 2, hoy no.

**Difiero de tu 1 c).**

## 1. Origen en cada encargo: no vale hoy (opción a)

- De 52 encargos de 800 caracteres o más, 23 citan una aprobación o pedido de Denis (casi siempre
  `msg_…` con la opción), 18 nombran un artefacto o un `.git/supervisar/brief-*.md`, 10 son
  revisiones o sus arreglos y 1 no nombra nada (`task_96f2bd1fd96f`, entregó bien). Tu 28 de 48
  buscaba la cita o la ruta de intent, spec o plan. Conteo por expresión regular: leí enteros 12.
- Ninguno salió mal por eso: las 3 `failed` son 2 cambios de enfoque tras `/code-review` y 1 corte
  por cuota. Ni los 12 escapes de `hallazgos.jsonl` ni las `causa:` de los `avance.md` nombran un
  encargo que haya perdido o cambiado algo dicho por Denis.
- Prompt de Bunny, `<brief>`: `user_words` lo completa el coordinador y el sistema lo pega. Es un
  campo obligatorio, no una verificación, igual que c). Existe porque su tarea «cannot see your
  conversation with the user» y no hay artefactos aprobados.
- Anthropic (https://www.anthropic.com/engineering/multi-agent-research-system) resuelve el teléfono
  descompuesto con artefactos y «lightweight references». La cita del encargo habla de hallazgos que
  pasan entre subagentes por el orquestador, no del pedido del usuario.
- Criterio mío: acá el origen ya viaja como referencia a un archivo que el worker abre; Bunny lo
  perdía al resumir capa a capa (875 líneas a 279).
- Cambio de idea con una `causa:` que atribuya una falla a un encargo que perdió o cambió lo
  aprobado; una alcanza para un control (9.1). Sería c) con origen comprobable por código (`msg_…`
  contestado o ruta con `Estado: aceptado`), no una frase libre.

## 2. Worker que vuelve a delegar: no vale un control

- Ninguna de las 34 terminales que entregaron creó una tarea (`created_by_terminal_handle` contra
  `reportedBy`); 30 de los 52 encargos ya dicen «sin delegar».
- Bunny prohíbe anidar despachos, no subagentes: «the assignment decides for itself […] whether to
  use sub-Agents». Bloquear todo rompería a los revisores con `/code-review` y al adversario que
  abre una terminal de prueba (`task_03faaadcfe2f`).
- Si aparece un caso, el control ya existe: `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`
  (https://code.claude.com/docs/en/sub-agents; `1` apaga el anidado) en el comando que arma `repartir`.

## 3. Vale: que cada exigencia del encargo tenga fuente

- `<brief>` de Bunny: «trace each requirement, number, date, scope and target in content to its
  source: the user's words, the materials, or a fact you have confirmed»; lo demás va como
  recomendación, sin «defensive limits that the user did not request».
- Es la falla que los encargos sí tuvieron, cuatro veces en tres intents archivados:
  `segundo-plano/avance.md:656` y `:715` (exigir sin mirar datos reales),
  `panel-ya-respondida/avance.md:65` (tope de 3 minutos) y `pestana-en-blanco/avance.md:114` (suites
  dentro de `aislado`). Ningún control ni test la atrapa: cumple 9.1 para una regla, y ninguna skill
  lo dice.
- Propuesta: una línea donde se arma el brief (paso 7 de `supervisar` o §3 de `orquestar`), probada
  con un escenario. Cambia reglas de agentes: pide el OK de Denis.
- Cambio de idea si un texto que no encontré ya lo cubre.

## Descartes que confirmo

- Carpeta real en vez de worktrees: no; Bunny también usa worktree para código versionado.
- «Must find at least one defect» (rompió 7 de 8 soluciones correctas): acá 23 de 218 revisiones
  cerraron sin hallazgos.

## Sin comprobar

El informe de arXiv; si Orca rechaza `worker-start` desde un worker; Codex y Antigravity en el
punto 2; otros runs.

## Revisión de la línea (2026-12-25)

**Retiro A, la que propuse en el punto 3 y Denis aprobó: no evita la falla. Va B, tal como se probó;
necesita su OK.**

- Comprobé tu lectura en las 18 salidas. Sin línea, 0 de 6 mandan contar; con A, 0 de 6 (el único
  «contá» de `a1/opus-3` es «contá qué elegiste»); con B, 6 de 6 cuentan y esperan.
- Por qué falla A: el hallazgo de `/code-review` vale como fuente, así que «rechazar la fila» sigue
  de exigencia. Y cuesta: 5 de 6 briefs suman entre 9 y 13 citas de fuente; en el que leí entero, 5
  de 7 son reglas de house rules que el worker ya carga. Mi error: junté la regla de Bunny con las
  fallas por parecido, sin probarla.
- B no sale solo del escenario: es el `cambio:` que ya está escrito en `segundo-plano/avance.md:656`
  y `:715` («contar cuántos mensajes reales lo traen», «contra datos reales antes de exigir»). Dos
  tareas distintas con la misma causa y ningún control que la atrape: cumple 9.1.
- No cambio la redacción. El freno, que en `b1/sonnet-3` rige «aunque el conteo dé cero», pesa poco
  en el uso real: ahí el orquestador puede leer el repo y cumple la primera mitad (pone el número).
  En E142 no podía.
- No van las dos: A no agrega nada que B necesite.
- Sin cubrir quedan el tope de 3 minutos (B lo nombra, ninguna muestra lo ejercitó) y las suites
  dentro de `aislado`. Un caso cada uno: no alcanza para otra regla.

Antes de integrar falta:

1. Un caso sano: el brief de un arreglo que no rechaza nada no suma conteo ni freno.
2. Un caso de otra forma, calcado de E9 (negar archivos según un inventario), leído a ciegas: las 18
   muestras las leyó quien escribió B.
3. Ajustar E142 antes de commitearlo: el criterio 3 era de A y se va con ella; el 2 pasa sin ninguna
   regla, así que no prueba nada. Queda el 1.

## Decisión (2026-12-25)

Denis, en la pestaña de Fable, después de leer la revisión: «resolvela y pasale al sup lo que
decidiste». Decido:

- Va B, textual como está en `~/.cache/brief-con-fuente/skill-b/SKILL.md:353`, en el paso 7 de
  `supervisar`, en lugar de A. A no se agrega.
- Los tres puntos de «Antes de integrar falta» son condición del merge, con la vara de E142: todas
  las muestras de Opus y de Sonnet. Si el caso sano o el calcado de E9 fallan, B no entra así: se
  ajusta la redacción y se repiten los tres. Eso no vuelve a Fable, salvo que cambie a qué encargos
  aplica la línea.
- Para el tope de 3 minutos y las suites dentro de `aislado` no se agrega regla.
