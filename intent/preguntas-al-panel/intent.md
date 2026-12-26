# Intención: preguntas al panel sin depender de la memoria del agente
Autor: Denis · Estado: aceptado · Fecha: 2026-12-24

## Problema
Denis (2026-12-24, pestaña del supervisor): «todas estas preguntas no me están llegando el plugin a
la pestaña, debería hacerlo» y «si dependo de que la IA se acuerde para recibir las pestañas,
estamos mal. ¿No hay forma de hacerlo más determinístico?».

El panel solo muestra lo que un agente manda como `pregunta:`. Ese día, según el supervisor, él
preguntó solo en su chat (el OK para borrar un worktree, un cartel de permiso). Ya había pasado el
2026-12-23: «porque no me aparecio esta pregunta en el panel?». La regla está escrita y se sigue
salteando.

## Resultado esperado
- Toda decisión que un agente del flujo espera de Denis aparece en el panel Supervisar aunque el
  agente no se acuerde de mandarla, sin que Denis mire las pestañas.
- Medida (propuesta): a los siete días de instalado, una revisión de las sesiones del supervisor y
  de los orquestadores no encuentra preguntas a Denis fuera del panel.

## Usuarios y sistemas afectados
Denis, en el panel de Orca. El supervisor y los orquestadores (sesiones de Claude); el plugin
`project-supervisor`, los scripts de `supervisar` y el panel `supervisar-orca`.

## Restricciones
- «Más determinístico»: no depende de una regla que el agente tiene que recordar.
- Lo que llega al panel no saca secretos de la pestaña.
- Convive con los hooks de traspaso y no rompe el panel, `responder` ni `metricas`.
- En un repo sin supervisor no hace nada.
- Cambia reglas de los agentes: pasa por el concilio y pide el OK de Denis.

## Fuera de alcance
Propuesto; lo confirma Denis al aceptar:
- Contestar un cartel de permiso desde el panel: se contesta en la pestaña.
- Telegram, el bot y cómo se contesta una pregunta.
- Los workers: le preguntan a su orquestador.

## Preguntas abiertas
Previas al spec:
1. ¿Qué pestañas entran: supervisor y orquestadores, o toda sesión de Claude del proyecto?
2. ¿Entran los carteles que frenan una pestaña (permiso, auto mode)? El agente frenado no puede
   avisar.
3. ¿Entra que el supervisor no repita en su chat lo ya contestado en el panel (pasó el 2026-12-24)?
4. Ante la duda de si algo es una pregunta, ¿que llegue de más al panel o que se escape?
5. ¿Vale la medida propuesta?

Para el spec: cómo se reconoce una pregunta (`hooks-comprobados.md`).

## Cambios
- 2026-12-24: Denis lo aceptó como está por el panel (`msg_3e464eb8ac36`, a).
