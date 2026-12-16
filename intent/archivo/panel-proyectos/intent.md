# Intención: plegar preguntas por proyecto en el panel
Autor: Denis · Estado: aceptado · Fecha: 2026-12-16

## Problema
En el panel de Orca, las preguntas de proyectos que Denis no está usando, como trading-engine,
ocupan lugar junto a las que sí le importan. Hoy el panel ya las separa por proyecto, con el
nombre arriba de cada lista, pero no hay forma de achicar un grupo.

## Resultado esperado
Denis, textual: "también me gustaría poder minimizar las preguntas de proyectos que no esté
usando como el de trading-engine". De las opciones que se le ofrecieron eligió «Plegar por
proyecto»: en el panel, las preguntas se agrupan por proyecto y se pliegan los grupos que no
interesan; siguen visibles, con su cantidad.

## Usuarios y sistemas afectados
Denis, en el «Panel de Orca» (~390 px). Solo `supervisar-orca/` (el panel).

## Restricciones
- Vale solo en el «Panel de Orca», elegido por Denis; el bot de Orca y Telegram no cambian.
- Siguen valiendo los REQ de `responder-desde-panel`, `bot-supervisor`, `descartar-conflictos`
  y `panel-claridad`, y las 8 reglas de diseño de `panel-claridad` (`tarea-critica.md`).
- Solo componentes del kit de Orca. Repo público: tests con nombres inventados.
- Ningún test se afloja; los que cambian dicen por qué pedido.

## Fuera de alcance
- El bot de Orca, Telegram y `estado`.
- Ocultar un proyecto del todo o dejar de recibir sus preguntas: un grupo plegado sigue a la
  vista con su cantidad.

## Preguntas abiertas
- Si el plegado de un proyecto se recuerda al cerrar y reabrir el panel o al reiniciar Orca.
- Si el título «Te necesitan N» sigue contando las preguntas de los grupos plegados.
- Qué pasa cuando llega una pregunta nueva a un grupo plegado (sigue plegado o se despliega).
- Si, tras responder, el panel salta a la siguiente pregunta aunque esté en un grupo plegado.

## Cambios
- 2026-12-16: aprobado por el supervisor (`msg_ef3a4a3a175c`, a): las 4 preguntas abiertas se resuelven en el spec.
