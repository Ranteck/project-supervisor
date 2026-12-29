# Intención: que toda pregunta salga por el canal elegido y ninguna respuesta se pierda
Autor: Denis · Estado: aceptado · Fecha: 2026-12-29

## Problema
Denis (2026-12-29): «me estoy dando cuenta que algunos no usan el bot si no les decis y usan el panel. Algunos
proyectos, hay forma de poner eso en codigo, asi es deterministico y no depende de andar avisandole a cada uno de los
supervisores?». Aprobó «Sí, las dos cosas» (`msg_b4a39f339324`):
1. El bot pierde respuestas. Ese día guardó mal 3 de 25 preguntas; dos respuestas no llegaron, sin aviso.
2. El control de preguntas sueltas en el chat siempre nombra al panel y no cubre las ventanas de opciones ni las
   sesiones sueltas.

## Resultado esperado
- Una respuesta en el bot llega a quien preguntó aunque el bot haya guardado mal la pregunta, también en las ya
  publicadas. Si no se la reconoce, Denis se entera sin mirar el panel.
- Las preguntas del supervisor y de los orquestadores, también las de ventanas de opciones, salen por el canal que él
  eligió, sin avisarle a cada supervisor.
- Si una sesión suelta de un proyecto con supervisor pregunta y él no contesta ahí, le llega un aviso por su canal
  con la pestaña. No la frena.
- Medida: a los siete días de instalada cada parte, ninguna respuesta perdida y ninguna pregunta que quedó
  solo en un chat.

## Usuarios y sistemas afectados
Denis; el bot Supervisor, el plugin `supervisar-orca` y los hooks de `supervisar`.

## Restricciones
- «Determinístico»: por código, no por una regla que el agente recuerde.
- El bot está en uso: no se pausa, no se le reinicia el chat ni se prueba sobre él.
- Los avisos no copian texto de la pestaña.
- Un texto libre sigue sin autorizar un freno ni un intent.
- Se entrega en dos partes: primero las respuestas perdidas; los hooks, después de la medida del 2027-01-01 de
  `intent/preguntas-al-panel/`, para no alterarla.
- Los hooks cambian reglas de agentes: concilio y OK de Denis.

## Fuera de alcance
- Los workers, los proyectos sin supervisor y `turno-noche`.
- Cambiar cómo se elige el canal.
- Arreglar Orca: solo el bot puede crear sus ítems.

## Preguntas abiertas
Las responde el orquestador en el spec:
- Cuánto se espera antes de avisar por una sesión suelta.
- Por dónde se avisa cuando lo que falla es el bot.

## Cambios
2026-12-29: Denis lo aceptó como está (`msg_8958233dec80`, a). Amplía lo que eligió el 2026-12-24 (`msg_1cde5ae41e30`:
solo supervisor y orquestadores).
