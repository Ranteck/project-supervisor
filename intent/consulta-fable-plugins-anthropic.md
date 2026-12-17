# Consulta a Fable: integrar los plugins `product-management` y `engineering` al proceso

Sos analista y arquitecto (8.3), a pedido de Denis. **Solo lectura:** no edites archivos salvo tu
respuesta, ni lances agentes ni workers. Repo: `/home/denis/Proyectos/project-supervisor`, rama
`main`. `~/Proyectos/skills/ai-native-sdlc` es un espejo de `ai-native-sdlc/`: no lo uses.

Respondé en `intent/respuesta-fable-plugins-anthropic.md` y avisá con
`orca orchestration send --to term_e1d9e45c-c25c-4b60-81ac-aacdd1ecbd72 --subject "fable: respuesta plugins" --body "<ruta y veredicto en una línea>"`.

## Pedido de Denis (textual, 2026-12-17)
> revisar cómo integrar los plugins de Anthropic Product Management y Engineering al proceso
> ai-native-sdlc, tomando como referencia el playbook
> https://claude.com/resources/articles/the-ai-native-sdlc-playbook.
>
> Propuesta de mapeo por etapa, a validar contra el repo:
> - Intent: brainstorm.
> - Spec: write-spec, que alimente spec.md y respete los gates de aprobación, sin reemplazarlos.
> - Plan: sprint-planning.
> - Diseño: architecture y system-design.
> - Testing y revisión: testing-strategy y code-review, antes del concilio.
> - Deploy: deploy-checklist.
> - Mantenimiento: debug, tech-debt, documentation e incident-response.
> - Reporte: stakeholder-update.
>
> Además, agregá a House Rules la regla de usar esos dos plugins cuando corresponda.

## Fuentes
- Proceso: `ai-native-sdlc/skills/ai-native-sdlc/` (SKILL.md, `assets/`, `scripts/deuda`),
  `supervisar/skills/supervisar/SKILL.md`, `~/Proyectos/house-rules/HOUSE-RULES.md` y
  `AI-NATIVE-SDLC.md` (también se pegan en `~/.codex/AGENTS.md` y `~/.gemini/GEMINI.md`, que no
  tienen estos plugins: README de house-rules, «Codex and Antigravity»), y `~/.claude/CLAUDE.md`,
  sección «Skills de proceso (superpowers)».
- Intents: `intent/intent.md` (raíz) y `ai-native-sdlc/intent/intent.md`, cuyo Fuera de alcance
  dice «Etapas Test, Deploy y Maintain del playbook para mis proyectos (evals en CI, `REVIEW.md`,
  production gate, `bands.yaml`)».
- Antecedente: `intent/archivo/ingenieria/` (2026-12-16), con `relevamiento.md` por etapa del
  plugin `engineering`. Restricción: «Las ideas útiles se copian a las skills del flujo, sin
  depender del plugin `engineering`» (REQ-9). En Cambios: revisión de código y depuración quedan
  en house rules y `CLAUDE.md` global; «La guía de tipos de prueba no entra»; de
  incident-response solo la línea «causa · cambio» en `avance.md`.
- Plugins (Anthropic): `product-management` 1.2.0 en
  `~/.claude/plugins/synced/f7d3b381-4cf6-4d98-82b2-c53cab586761_abb25cdc-fc0d-4c2d-abd2-3e1c7647ea82/43a45b16-b826-4a54-8c7e-b307c83f50bd/`
  (`skills/` y `commands/brainstorm.md`); `engineering` 1.2.1 en `.../engineering/skills/` de esa
  misma carpeta `synced/f7d3…`.

## Preguntas
1. Por etapa, ¿qué suma cada skill que el flujo no tenga? Para cada una: invocarla, copiar la
   idea (como hizo ingenieria) o descartarla, con evidencia (archivo:línea). Sumá las skills de
   PM que Denis no mapeó solo si cambian algo.
2. Choques con lo vigente: superpowers (brainstorming y su HARD-GATE, writing-plans,
   systematic-debugging), formato y límites de spec.md y plan.md, «el intent con mis palabras»,
   `/code-review` y `pr-review-toolkit` antes del merge, concilio, `scripts/deuda`, «Entrega y
   vuelta atrás». ¿Qué gana en cada choque?
3. ¿Dónde vive la integración? (a) en las skills del plugin `project-supervisor`, que instalan
   terceros; (b) en `AI-NATIVE-SDLC.md` y house rules; (c) mezcla. Pesá REQ-9 y el costo en
   tokens de cada invocación extra.
4. Alcance: ¿hay que enmendar el Fuera de alcance de `ai-native-sdlc/intent/intent.md`, reabrir
   la restricción de ingenieria o abrir un intent nuevo? Citá la línea.
5. Revisá el borrador de house rule: ubicación, texto y efecto en Codex y Antigravity.

## Borrador de house rule
> 1.4 When a product or engineering skill you have covers the step at hand (such as Anthropic's
> `product-management` and `engineering` plugins: specs, planning, architecture, test strategy,
> code review, deploy checklists, debugging, tech debt, documentation, incidents, stakeholder
> updates), use it. These rules and the project's process win where they disagree: the skill
> shapes the content, not the format, location or approval of the project's artifacts.

## Mi elección preliminar
(b). Las skills del plugin siguen sin depender de terceros (REQ-9); el mapeo por etapa va en
`AI-NATIVE-SDLC.md`, condicionado a que la skill esté instalada, y la house rule queda genérica
como la 4.4. Superpowers sigue mandando en brainstorming, planes y depuración; write-spec y
testing-strategy, como lista de chequeo del contenido de spec.md y de «Tests a escribir»;
sprint-planning, deploy-checklist e incident-response, solo en proyectos con equipo o deploy real.

Lo que ingenieria descartó sigue vigente salvo que tu respuesta muestre que el pedido lo reabre.

Respuesta: tabla por etapa (skill · invocar, copiar o descartar · dónde · motivo con evidencia),
respuestas a 2–5 y un veredicto (aprobado, aprobado con cambios o rechazado) sobre el mapeo y
sobre la house rule, con los cambios concretos. Hasta ~900 palabras.
