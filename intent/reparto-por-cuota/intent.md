# Intención: reparto de workers según la cuota del momento
Autor: Denis · Estado: borrador · Fecha: 2026-12-22

## Problema
Los orquestadores eligen el worker con una tabla fija y se enteran de que un proveedor no tiene cuota
cuando el worker se corta. Hoy `segundo-plano` estuvo parado esperando a Codex
(`intent/revision-por-riesgo/reparto-workers.md`, «Esperas por cuota»). Además, el registro no dice
qué tipo de tarea fue a qué modelo, así que no se puede medir si el reparto sirve.

## Resultado esperado
Con las palabras de Denis (2026-12-22):
- «Cuotas que se puedan leer, que sean dinámicos y también que influyan en la cantidad de esfuerzo.
  Si me queda 99%, no voy a lanzar Astra, por ejemplo. Y ahí tengo que revisar si vale la pena
  lanzarlo o no.»
- Reparto según la cuota del momento, con un script que lee las tres cuotas y la regla propuesta
  (`msg_7ca40b6cebc8`, a).
- Registrar el tipo, el modelo y el resultado de cada despacho (`msg_6d1b0a49a2c2`, a).

Métrica: menos workers cortados por cuota y menos esperas. El registro llega a cubrir el 100 % de
los despachos; hoy el 35 % no tiene modelo.

## Usuarios y sistemas afectados
Los orquestadores y el supervisor de cada proyecto, el CLAUDE.md global (tabla de reparto), Codex,
Antigravity y los dos perfiles de Claude.

## Restricciones
- Leer la cuota de cada cuenta con su perfil explícito. Nunca desde la status line, que comparte
  caché y credenciales entre perfiles.
- Si una lectura falla, la cuota queda «desconocida»: se lanza como hoy, sin suponer nada.
- La dificultad de la tarea sigue decidiendo si Sonnet alcanza (CLAUDE.md global, regla de cuota).

## Fuera de alcance
- Arreglar la status line (Denis: «Déjalo así»).

## Preguntas abiertas
- Umbrales: qué porcentaje frena un modelo tope (Astra, `max`) o baja el esfuerzo, y cuánto consume
  una tarea típica. Hoy no está medido.
