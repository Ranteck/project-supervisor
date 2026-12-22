# Intención: proyectos en segundo plano
Autor: Denis · Estado: aceptado · Fecha: 2026-12-18

## Problema
«si quiero apuntar a multiples proyectos, deberia poder delegar laburo y yo enterarme de lo mas
importante que tenga que decidir». Hoy cada feature le trae unas 15 preguntas y espera su firma
en intent, spec y plan: «hoy el pico de botella soy yo». Con más proyectos, «me vuelvo a meter con
varios cosas». Quiere «poder ofrecer servicios ademas de lo que me toca del laburo».

## Resultado esperado
- Denis fija el nivel de cada proyecto: en foco (como hoy) o en segundo plano.
- En segundo plano, el orquestador trae el intent con todas sus preguntas abiertas en una sola
  tanda. Después sigue solo hasta el merge: aprueba spec y plan con su revisión y, ante una duda
  de diseño tardía, elige su recomendada y la anota.
- Vuelve a frenar solo por lo irreversible (dinero real, publicar, borrar, secretos) o si hay que
  cambiar el intent.
- Al cerrar cada feature, un resumen: qué se hizo, qué decidió el agente y qué descartó, costo y
  cómo revertir.
- Se le notifica «lo que necesite decidir o algo que me tenga que enterar»: lo que frena, cada
  cierre (como hoy) y las caídas (orquestador caído, reinicio de la PC).
- Piloto: flock-validate en foco («donde toda mi atencion va»); project-supervisor y
  trading-engine en segundo plano. Se mira a las 2 semanas o a las 5 features cerradas. Sirve
  si, además de la tanda inicial, le llegan 3 preguntas o menos por feature y revierte menos de
  1 de cada 5 decisiones del agente; también se mide la espera más larga de algo que frenaba.

## Usuarios y sistemas afectados
Denis; las skills `supervisar`, `orquestar` y `ai-native-sdlc`; `AI-NATIVE-SDLC.md` y el
`CLAUDE.md` global, que hoy exigen su firma en spec y plan (fuera del monorepo).

## Restricciones
- Canal: panel de Orca en la PC y Claude Code Remote afuera, «como hoy».
- El dinero real en trading-engine sigue frenado hasta su OK, con cualquier nivel.
- Un cambio a las reglas o permisos que controlan a los orquestadores pide el OK de Denis, también en
  segundo plano: viven en project-supervisor, que entra al piloto en ese nivel (propuesta del
  supervisor, aprobada por Denis el 2026-12-18).
- Arranca cuando cierre `menos-tokens`: los dos tocan la skill `supervisar`.

## Fuera de alcance
- Telegram, el bot y una vista que junte proyectos en remoto.
- Definir qué servicio ofrecer y trabajar para clientes.
- Resumen diario y tope de gasto por feature: se evalúan con el piloto.

## Preguntas abiertas
Ninguna previa al spec. Para el spec: qué corre fuera de las sesiones para avisar una caída.

## Cambios
- 2026-12-19: desvío del playbook, aceptado por Denis. El playbook de `ai-native-sdlc` pide que una
  persona apruebe siempre el paso del spec a construir («A human team mate always makes this call»).
  En segundo plano, la decisión humana es el intent con su tanda de preguntas, y spec y plan los
  aprueba el orquestador. Denis eligió la opción a (respuesta a `msg_9ccce512604d`): «I can complete
  uh multiple projects at the same time. So I have to approve […] the intent».
- 2026-12-22: los OK de un freno cuentan para la meta de 3 preguntas o menos por feature; cada merge que
  toque una ruta protegida suma una. Denis aceptó que así la meta es más difícil de cumplir en
  project-supervisor (Denis, 2026-12-22, «si, tal cual»; en `main`, `intent/revision-por-riesgo/mapa.md`, `75d647b`).
- 2026-12-22: ante una regresión crítica de una feature delegada, el orquestador no firma spec ni plan en ese
  proyecto «hasta tu respuesta, sin vencimiento» (Denis, a en `msg_3e117a02f75d`; la regla, en `75d647b` de
  `main`). Al contestar elige volver a foco o reanudar las firmas. Lo ya firmado sigue.
