# Intención: guardia-celular (que el aviso de caída llegue al celular)
Autor: Denis · Estado: borrador · Fecha: 2026-12-27

## Problema
La guardia avisa las caídas (orquestador caído, reinicio de la PC) con una notificación en la PC
y un push de Claude al celular. Desde la PC el push figura como pedido («Mobile push requested»)
y la guardia lo da por entregado, pero no siempre llega: Denis tiene la app de Claude con la
cuenta personal y las notificaciones prendidas, y de siete envíos del 27/12, todos pedidos bien,
le llegó uno («Recibí solo esto», «a) Solo E»). El 22/12 el mismo camino sí llegaba. Afuera, Denis se
entera de una caída solo si mira la PC. Lo que sí le llega al celular son los mensajes de Orca
(el bot Supervisor).

## Resultado esperado
Se le notifica «lo que necesite decidir o algo que me tenga que enterar», incluidas las caídas
(intent de segundo-plano), y le llega al celular aunque el push de Claude no funcione:
- con Orca andando, el aviso de una caída le llega por Orca, como las preguntas del bot;
- sin Orca, la guardia sigue avisando como hoy y no anota como entregado lo que no sabe si
  llegó.
Se comprueba con una caída simulada: Denis la ve en el celular y dice por dónde le llegó.

## Usuarios y sistemas afectados
Denis, fuera de casa. La guardia de usuario (`supervisar-guardia.timer`), el supervisor de cada
proyecto y su run de Orca, y el bot Supervisor de Orca.

## Restricciones
- La guardia sigue avisando aun sin Orca (decisión de Denis para este arreglo).
- Un aviso por episodio, como hoy; no duplicar avisos que ya llegan.
- Repo público: los avisos y registros no llevan detalles de fallas de otros proyectos ni de
  seguridad.
- No toca los archivos de bot-como-panel (`supervisar-orca/src/fuentes.ts`, `bot-worker.ts`,
  `bot.ts`) ni la división de `supervisar/SKILL.md` en curso.

## Fuera de alcance
- Arreglar el push de Claude al celular: falla después de salir de la PC, fuera de este repo.
- Configurar Telegram u otro canal nuevo.
- Que las sesiones temporales de la guardia cambien la versión instalada de Claude Code (hallazgo
  aparte, ver `avance.md`).

## Preguntas abiertas
- Para el spec: sin Orca (p. ej. tras un reinicio, antes de abrirlo), ¿alcanza con la
  notificación de la PC y el push sin confirmar, o hace falta otro camino al celular?
- ¿El aviso por Orca va al supervisor del proyecto caído aunque esté dormido, o solo si está vivo
  (como hoy el de chequeos en rojo)?

## Cambios
