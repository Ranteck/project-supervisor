# Consulta a Fable: ¿vale la pena tomar algo de Bunny (MiniMax)?

Sos analista y arquitecto (8.3), a pedido de Denis. **La decisión de si vale la pena es tuya**: Denis
te la delegó. Lo que no decidís es implementarlo: si vale, sale un intent que acepta él.

**Solo lectura:** no edites archivos salvo tu respuesta, no commitees ni lances agentes ni workers.
Repo: `/home/denis/Proyectos/project-supervisor`, rama `main`.

Respondé en `intent/respuesta-fable-bunny.md` (máx. 600 palabras) y avisá con
`orca orchestration send --to term_20bc05be-d242-45d8-a931-7987ae12342f --subject "fable: respuesta bunny" --body "<ruta y veredicto en una línea>"`.

## Pedido de Denis (textual, 2026-12-24)
> busca sobre que se trata, que hay, como es el informe, etc. Para aprender sobre eso y si hay algo
> para agregar, aprender, etc

> abri una tab con fable que lo analice y tome la decision si vale la pena

## Qué decidir
Para cada punto: vale, no vale o vale de otra forma, con el motivo y qué te haría cambiar de idea.

1. **Origen del pedido en cada encargo a un worker.** Bunny exige un campo con las palabras textuales
   del usuario y el código las pega al encargo. Acá las pone, o no, el orquestador. Opciones:
   - a) no hacer nada;
   - b) una regla escrita en `repartir` o `supervisar`;
   - c) `repartir despachar` exige el origen (frase textual o ruta del intent, spec o plan) y lo pega;
   - d) `repartir despachar` solo avisa si falta.
2. **Que un worker no pueda volver a delegar.** Bunny lo bloquea en código. Acá es la regla 8.1.
3. **Algo más de Bunny que valga y yo no haya visto**, o que haya descartado mal.

## Evidencia
- **Muestra propia:** en `run_680ec345818f` y `run_1da32e39e141`, de 48 encargos de 800 caracteres o
  más, 28 no citan a Denis ni nombran la ruta de un intent, spec o plan. Es un conteo por expresión
  regular, no leí los 28; varios son arreglos de una revisión, sin frase suya para citar. **No sé si
  alguno salió mal por eso**: es lo primero que conviene mirar. Se listan con
  `orca orchestration task-list --run <run> --full --json`.
- `supervisar/skills/repartir/scripts/repartir`: por lo que vi, al encargo solo le agrega
  `frase_codex`. Con `--task` no agrega nada.
- No encontré un control en código contra delegar de nuevo (busqué en `supervisar/skills/*/scripts`,
  no a fondo en `aislado`). Tampoco un caso en que haya pasado.
- `intent/archivo/reparto-por-cuota/` se archivó hoy y es el último que tocó `repartir`.

## Fuentes
- Artículo del 2026-12-24, en chino: https://sopilot.net/zh/x/2135958034560291222 (4.1 y 4.2 son
  encargo y revisión; la tabla con Orca es una imagen).
- Artículo del 2026-12-10, sección 3.1: con tres capas, un plan de 875 líneas quedó en 279.
  https://xieshijie.cn/en/writing/bunny-attention-scaling/
- Prompt de Bunny, bloques `<dispatch>` y `<brief>`: `MiniMax-AI/minimax-code`,
  `packages/local-runtime-v2/assets/agents/bunny/system-prompt.md`.
- Informe técnico: https://arxiv.org/abs/2612.13801 (4.1 y 4.3).
- Anthropic: https://claude.com/resources/articles/multi-agent-coordination-patterns («After several
  such handoffs, critical details are often lost or summarized away») y
  https://claude.com/resources/articles/building-always-on-agents
- `HOUSE-RULES.md` 8.1, 8.2, 9.1 (control antes que test y test antes que regla) y 9.2;
  `intent/intent.md`, por el alcance.

## Cuidado con estos datos
- El 31–41% más de tokens con una sola tarea lo afirma el artículo; no está en el informe que cita.
- Con 3 y 5 tareas Bunny también gasta más tokens que sesiones sueltas (tabla 9). Lo que baja es la
  atención estimada, con usuario simulado y una corrida por condición.
- CooperBench (arXiv:2601.13295) mide a dos agentes pares, no capas de mando: no prueba lo de un
  solo nivel.

## Lo que recomendé yo, para que lo discutas
1 c); 2 dejarlo anotado sin hacer nada; no copiar que trabaje en la carpeta real en vez de
worktrees, porque acá corren varios orquestadores sobre el mismo repo.
