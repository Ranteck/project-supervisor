# Intención: observabilidad del ciclo de agentes
Autor: Denis · Estado: borrador · Fecha: 2026-12-13

## Problema
Denis: "hay muchas vueltas en este ciclo […] ¿Por qué tarda tanto? […] Por ahí estoy perdiendo
tokens en exploraciones que no valen la pena." Quiere "mayor visibilidad […] en el movimiento de los
bots". Hoy no se ve en qué se van el tiempo y los tokens: `descartar-conflictos` pasó 5 horas quieto
sin que nada lo avisara.

## Resultado esperado
"Así tenemos trazabilidad sobre todo lo que está sucediendo":
- Por intent, una línea de tiempo de punta a punta: fases, consultas al arquitecto, concilios,
  workers, preguntas y aprobaciones de Denis, con quién hizo cada cosa y cuánto duró.
- El tiempo bloqueado, separado en esperando a Denis y esperando a un agente quieto, con aviso
  cuando un orquestador sigue quieto con mensajes sin leer.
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
- Cambiar qué hacen los agentes o el flujo de supervisión; esto solo mide y avisa.

## Preguntas abiertas
- ¿En qué máquina del homelab corre Langfuse, y ya existe?
- Orca no da la hora de cada mensaje en `inbox --json`: ¿de dónde sale para medir esperas?
- ¿Qué telemetría exportan hoy Claude Code y Codex en estas versiones?
- El aviso de orquestador quieto, ¿solo avisa o también lo despierta?

## Cambios
