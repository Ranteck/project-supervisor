# Intención: que los orquestadores gasten menos tokens
Autor: Denis · Estado: aceptado · Fecha: 2026-12-18

## Problema
Denis: "el gran consumo de tokens que esta habiendo, en que parte de la etapa es?". En los 10 intents
con datos, el 53 % del costo es del orquestador y sus subagentes (`metricas`, 2026-12-18):
- cada llamada al modelo manda en promedio 241 mil tokens, y unos 80 mil ya están al arrancar;
- el traspaso al 40 % nunca ocurre: el resumen automático llega antes, cerca de 367 mil;
- al retomar una sesión, el esfuerzo queda en `xhigh`, y la ejecución casi nunca corre en medium;
- los worktrees no tienen los índices de graphify ni de CodeGraph, y casi no se usan.

## Resultado esperado
1. El orquestador traspasa al 30 %, "como ya sucede con el supervisor, pero revisa que no se pierda
   info necesaria", y siempre antes que el resumen automático, que en los orquestadores pasa a 500 mil
   tokens y queda solo para cuando el traspaso falle.
2. Cada sesión activa "los que necesitan": los plugins y MCP "vengan desactivados por default y que
   se activen por proyecto", con una base común siempre prendida.
3. El esfuerzo es el de la regla al abrir, al retomar y al pasar a ejecutar: high para planear, medium
   para ejecutar.
4. "si es documentacion que use graphify o codigo codegraph", también en los worktrees.

Medida (propuesta): en los dos primeros intents que cierren después, el promedio de tokens por
llamada del orquestador baja al menos 20 % (de 241 mil a 193 mil o menos), sin más vueltas por paso.

## Usuarios y sistemas afectados
Denis. Las skills `supervisar`, `handoff-clear` y `orquestar`, los worktrees de Orca, y los
`settings.json` de los dos perfiles y de cada proyecto.

## Restricciones
- El traspaso va solo entre pasos, sin entregas a medio revisar, y antes se anota lo que no está en un
  archivo. La sesión vieja se puede consultar.
- Antes de apagar un plugin se revisa qué usa cada proyecto (Flock y trading incluidos), y Denis
  aprueba la lista y los cambios a `settings.json`.
- Los conectores de claude.ai se apagan solo por proyecto: apagados en general, ninguno puede
  prenderlos.
- Cada cambio de configuración se puede deshacer.

## Fuera de alcance
- Quitar o achicar revisiones, concilios o la prueba final.
- Cambiar la tabla de reparto de modelos.
- La deuda de `metricas` y el manejo de varios proyectos.

## Preguntas abiertas
- Base común. Propuesta: `project-supervisor`, `superpowers`,
  `pr-review-toolkit`, `claude-mem`, `context7`, `security-guidance`, `typescript-lsp` y `pyright-lsp`.
  Se cierra al revisar los proyectos.

## Cambios
- 2026-12-18: el cambio alcanza también al `.claude.json` de los dos perfiles. Claude Code no permite tener
  un MCP propio apagado por defecto, así que `railway`, `id-brain`, `taskflowhub` y `hex` pasan a los
  proyectos que los usan; `codegraph` y `serena` siguen en todos. Criterio de Denis para la lista: "los que
  son especificos como supabse, esos se apagan, Los que son tipicos de todas las sesiones [...] siguen
  prendidos". Aprobado por Denis (`msg_f2d380a0cf11`, reemplaza su respuesta anterior).
