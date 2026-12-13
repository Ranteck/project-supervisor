# Intención: bot Supervisor de Orca para responder desde el celular
Autor: Denis · Estado: aceptado · Fecha: 2026-12-13

## Problema
Fuera de la PC, las preguntas de los orquestadores no me llegan a la app de Orca del celular.
El bot no se descarta: "we don't discard the bot. This is why I was asking if it still worthing
to create the plugin or use the question command in Claude code". Claude Code ya corre en el
celular: "We could try how he received the questions, so I can answer it from the mobile app,
or even try the Claude Code questions from there too, and responding from the Orcas mobile app."

## Resultado esperado
Elegí "Dialog + build the bot":
- Diálogo: el supervisor me pregunta con AskUserQuestion, que llega al celular por el Remote
  Control (ya adoptado el 2026-12-13).
- Bot: las preguntas de los orquestadores de todos los proyectos aparecen como ítems «Needs you»
  en la app de Orca; respondo ahí y la respuesta vuelve al run que preguntó.
- Base probada el 2026-12-13 desde el celular: `orca orchestration send --to bot:Supervisor
  --chat new --type question` con instrucciones en el cuerpo publicó el ítem #9 «Needs you»,
  elegí desde la app y el `Re:` llegó al run del supervisor (msg_b339cc98333a).

## Usuarios y sistemas afectados
Yo, desde la app de Orca del celular. El bot `Supervisor` de Orca, `supervisar` (supervisores y
orquestadores de cada proyecto) y el plugin `supervisar-orca` (panel y vigía).

## Restricciones
- Cuesta tokens cada vez que el bot despierta (aceptado al elegir esta opción).
- El perfil del bot no carga `rules/`, `settings.json` ni la memoria de `claude-personal`
  (Cambios 2026-12-09 de `supervisar/intent/archivo/supervisar-orca/intent.md`).
- Sigue valiendo responder en la pestaña del orquestador, en el panel de Orca o al supervisor.
- La rama `feat/supervisar-orca-bot` (58acc93, skill `supervisar-bot`) es solo local: no se
  pushea ni se mergea sin mi OK; se puede leer como antecedente.

## Fuera de alcance
- Que el bot decida, responda por mí o lance orquestadores: solo publica y reenvía.
- Reemplazar el panel o el vigía de `supervisar-orca`.
- Hermes.

## Preguntas abiertas
- Quién le manda la pregunta al bot: el orquestador, el supervisor de cada proyecto o el
  worker del plugin.
- Si todas las preguntas van al bot o solo cuando no estoy en la PC.
- Qué modelo usa el bot, por el costo de cada despertar.

## Cambios
2026-12-13: el reenvío al bot por umbral no espera los 15 min del vigía: usa un umbral propio,
por defecto 5 min, con 0 = al instante, que se cambia sin tocar código. Denis: "Don't wait 15
minutes. A little closer, maybe 5 minutes or even instantly. When I say so, perhaps we should
change in an environment file, for example." (msg_3bdce97bdba9).
2026-12-13: el umbral del bot arranca en 0 (al instante); sigue configurable. Denis: "make it
instant by default" (msg_695baabb40d1). Corrige los 5 min del cambio anterior.
2026-12-13: al aprobar el spec, el bot solo publica y cierra ítems: la respuesta la manda el
worker del plugin leyendo la elección en el ítem, para que ningún LLM apruebe algo por Denis
(diseño de Fable). El bot usa Sonnet: "approve it but use sonnet" (msg_9a09c6e8185f).
Reemplaza "solo publica y reenvía" de Fuera de alcance.
2026-12-13: al aprobar el plan (msg_7f51c4e65b1d, opción a), Denis suma que el bot cierre el ítem
de una pregunta respondida en la PC (un despertar más) y acepta que en la app hay que tocar el
botón de la opción.
2026-12-13: las preguntas al bot van todas a su Inicio y aparecen en «Te necesita», sin pestañas
nuevas; el worker reinicia el Inicio para renovar el contexto (cada 12 preguntas o con un botón del
panel). Denis: "si queremos hacer un handoff podemos utilizar eso mismo y si queremos llegar las
preguntas tiene que ser por otro medio" (18:30), "no me manden así en varias pestañas porque no me
sirve. Mándenme las preguntas" (19:17), "las preguntas aparezcan no en tabs nuevos, sino en los
mismos" (19:26) y "¿No hay alguna cola en donde simplemente le mande ítems ahí y que el bot lo
rescata si tiene ganas?" (19:54). Aprobado con la enmienda REQ-12 (msg_e5ee26e695d9, a).
