# Intención: observabilidad del ciclo de agentes
Autor: Denis · Estado: aceptado · Fecha: 2026-12-13

## Problema
Denis: "hay muchas vueltas en este ciclo […] ¿Por qué tarda tanto? […] Por ahí estoy perdiendo
tokens en exploraciones que no valen la pena." Quiere "mayor visibilidad […] en el movimiento de los
bots". Hoy no se ve en qué se van el tiempo y los tokens: `descartar-conflictos` pasó 5 horas quieto
sin que nada lo avisara.

## Resultado esperado
"Así tenemos trazabilidad sobre todo lo que está sucediendo":
- Por intent, una línea de tiempo de punta a punta: fases, consultas al arquitecto, concilios,
  workers, preguntas y aprobaciones de Denis, con quién hizo cada cosa y cuánto duró.
- El tiempo bloqueado, separado en esperando a Denis y esperando a un agente quieto. Cuando un
  orquestador sigue quieto con mensajes sin leer, el vigía de `supervisar-orca` lo despierta con un
  mensaje de Orca y avisa al supervisor.
- Tokens y costo por agente, latencia y reintentos.
- Traces en Langfuse: "No descartes Langfuse porque es algo que tranquilamente podría implementar en
  un home log [homelab]".

## Usuarios y sistemas afectados
Denis; `supervisar` (`estado`), el panel de `supervisar-orca`, `orquestar`, los runs de Orca y las
sesiones de Claude Code y Codex que corren como supervisor, orquestadores y workers.

## Restricciones
De la propuesta que trajo Denis (2026-12-13 19:56):
- OpenTelemetry como estándar; "cada tarea tenga un único `trace_id` de punta a punta, incluso
  cuando pasa entre procesos", con el contexto propagado en los mensajes y links para lo asíncrono.
- Logs estructurados con `trace_id` y pocas métricas útiles.
- Nombres `gen_ai.*` encapsulados en un módulo propio, porque siguen en desarrollo.
- Sin prompts ni respuestas completos por defecto, ni secretos o datos personales.

## Fuera de alcance
- Cambiar el proceso de revisión con Fable y Astra: va en `house-rules`.
- Cambiar qué hacen los agentes o el flujo de supervisión; esto mide, avisa y despierta al
  orquestador quieto, sin decidir por él.

## Preguntas abiertas
Ninguna.

## Cambios
- 2026-12-13: Langfuse no corre en el homelab. La v1 exporta OTLP a un colector local que escribe
  a archivo, y el repo trae un docker compose para levantar Langfuse en local a demanda; Langfuse se
  conecta cambiando el endpoint. Denis: "1c pero podría ponerse un compose que corra en local
  langfuse" (msg_a56670210bb9).
- 2026-12-13: el aviso de orquestador quieto también lo despierta y avisa al supervisor, extendiendo
  el vigía de `supervisar-orca` en vez de crear otro mecanismo. Denis: "2b y que avise al
  supervisor" (msg_ab4522312936).
- 2026-12-13: preguntas 2 y 3 resueltas verificando. `orca orchestration inbox --json --full` trae
  `created_at` y `delivered_at` por mensaje. Claude Code 2.1.346 y Codex 0.177.4 exportan OTLP, pero
  Claude Code interactivo ignora `TRACEPARENT` entrante, así que el trace por intent se arma desde
  los registros de Orca y cada sesión se enlaza por atributos de recurso. Enmienda aprobada por
  Denis (msg_2417bdfd27a3).
