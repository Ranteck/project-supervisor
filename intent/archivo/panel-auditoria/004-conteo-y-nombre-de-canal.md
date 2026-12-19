# 004 · Conteo de plegadas y nombre del canal
Estado: aceptado (Denis, 2026-12-19: «Fix them all», sobre las dos propuestas de «Your call»)

## Problema
1. La barra de estado cuenta todas las abiertas (`supervisar-orca/src/vigia-worker.ts:124`) y el título, solo las de
   proyectos desplegados (REQ-6 de `intent/archivo/panel-proyectos/spec.md`). Con 3 plegadas se lee «5 preguntas» en la
   barra y «Te necesitan 2» en el panel.
2. `channelLine` (`supervisar-orca/src/panel.tsx:463-467`) muestra el id interno («Avisos por: panel») y el menú llama al
   mismo canal «Diálogo en la PC».

## Resultado
- Debajo del título, si hay preguntas o conflictos en proyectos plegados: «1 plegada» o «3 plegadas», en
  `Text muted size="sm"`. Sin plegadas, no sale nada. El título y la barra siguen contando igual que hoy.
- «Avisos por: Diálogo en la PC, Telegram», con los nombres de `channelLabels`. «Sin avisos» no cambia.

## Pasos
1. Tests en `supervisar-orca/test/panel.test.tsx`, primero y fallando: un proyecto plegado con 3 y otro desplegado con 2
   muestra «Te necesitan 2» y «3 plegadas»; con 1, «1 plegada»; todo desplegado, nada. Los asserts que esperan «Avisos
   por: panel», «bot» o «telegram» quedan desactualizados por este cambio pedido: pasan al nombre del menú.
2. En `Panel()`, `const hidden = entries.length - expanded.length` y la línea debajo del `Row` del título.
3. En `channelLine`, `active.map(canal => channelLabels[canal]).join(', ')`.
4. README (línea del contador) y catálogo.

## No tocar
REQ-6 (el título no suma las plegadas), la barra de estado ni el estado vacío.
