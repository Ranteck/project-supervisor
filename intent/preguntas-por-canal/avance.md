# Avance: preguntas por el canal elegido

## 2026-12-29 · intent y spec
- Run `run_ba0c469e776a`, sesión `291e639b-e2b1-49a1-8144-336147c733dc` (`claude-personal`). Denis aceptó el intent
  (`msg_8958233dec80`, a); la respuesta entró por el bot.
- **Comprobado:** de los ítems 198 a 222, tres guardaron el texto en `doneMeans` (212 a 214). Orca 1.4.326 rechaza `bot item add`
  de quien no es un chat del bot (`Dft` en `orcad-server.js`: «Only a bot writes items»). Hoy un envío sin ítem solo se ve en el panel.
- **Medido del 22 al 29/12,** en cuatro repos con supervisor: 90 turnos de sesiones sueltas terminaron con una pregunta. Sin respuesta
  a los 5 minutos, 45; a los 10, 39; a los 15, 37; a los 30, 27; nunca, 15. Ventanas de opciones: 7 del supervisor, 0 de
  orquestadores, 4 de sueltas.
- **Sin confirmar:** que el bot guarde mal por cómo está escrita su instrucción.
- **Revisión del spec** (subagente nuevo, Sonnet, solo lectura): aprobado con cambios, 3 críticos, 5 importantes y 2 menores. Aplicados
  todos: dos preguntas con el mismo texto, las que no se pudieron mandar, la respuesta escrita en el aviso, la ventana con panel y bot
  prendidos, las ya contestadas, el alcance de la medida y los orígenes.
- **Para el plan:** cómo se mandan los avisos de REQ-3 y REQ-6 es un contrato entre componentes; va a Fable (8.3) antes de los workers.
- **Corrección del supervisor** (`msg_9a34763d45bf`): REQ-3 prometía un aviso al celular por el push de Claude, que el 2026-12-27 llegó 1 de 7
  veces (`intent/archivo/guardia-celular/`). Ahora sale en la PC, por Orca con «a) Visto» y con un push que se anota como pedido. `estado` ya
  reconoce esa opción única como aviso de la guardia. La pregunta `msg_b23cd948adf7` se reemplaza.
