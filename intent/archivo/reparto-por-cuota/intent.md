# Intención: reparto de workers según la cuota del momento
Autor: Denis · Estado: aceptado · Fecha: 2026-12-22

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

- La cuota de Claude es una sola para todos sus modelos, pero Antigravity tiene la suya propia para
  Claude y GPT, separada de Gemini y de la cuenta de Claude Code (`agy usage`). Denis: «if there are
  less quota in other models, for example Antigravity, perhaps the use from their own quota is
  possible or is worth it». El reparto cuenta cada bolsa por separado, por proveedor y por cuenta.

- La velocidad también cuenta, no solo el ahorro. Denis (2026-12-22): «por ahí son más lentos al
  utilizar esos dos agentes. Por ahí vale la pena llenar la cuota de la cuenta personal de Claude porque
  puede ser más rápido. La restricción de usar solo los workers para ahorrar tokens era más que nada
  cuando tenía el plan de $20. Ahora tengo el de 100». Medir también la duración de cada despacho.

- Un worker de implementación también puede ser una pestaña de Claude en Sonnet (Denis, 2026-12-22:
  «remember a worker could be also a sonnet tab for code implementation»). El reparto la cuenta como
  un worker más, con la cuota de la cuenta personal.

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
- La lógica del reparto (tabla por tipo de tarea, cuota, esfuerzo, Sonnet sin cuota y prueba de
  subagentes) va en un script o una skill propia, no pegada en el CLAUDE.md global, que solo la
  nombra. Denis (2026-12-22): «esto mismo tiene que ir en un script aparte, donde sea, o en el mismo
  skill, pero que no quede todo pegote». Incluye mudar ahí lo que se sumó hoy al CLAUDE.md.

- Lo que Anthropic desaconseja explícitamente se copia (Denis, 2026-12-22). Relevamiento en
  `fuentes-anthropic.md`: los procedimientos van en skills y no en CLAUDE.md, el modelo lo elige el
  código cuando la regla es simple, y modelo y esfuerzo se fijan al lanzar cada worker, no a mitad
  de su tarea.

## Fuera de alcance
- Arreglar la status line (Denis: «Déjalo así»).

## Preguntas abiertas
- Umbrales: qué porcentaje frena un modelo tope (Astra, `max`) o baja el esfuerzo, y cuánto consume
  una tarea típica. Hoy no está medido.

## Cambios
- 2026-12-22: aceptado por Denis en el panel (`msg_2fd8136db480`, a): arranca cuando `segundo-plano` esté en `main`.
- 2026-12-24: con el OK de Denis (`msg_c1367c61a8b4`, a, sobre `msg_d1c61fb88974`) se anotan cuatro agregados suyos del
  2026-12-22, posteriores a la aceptación: lo que Anthropic desaconseja (`2e09122`), bolsas separadas por proveedor y
  cuenta (`e85591f`), la velocidad y el plan de USD 100 (`937eea0`) y la pestaña de Sonnet como worker (`3d0b4e7`).
