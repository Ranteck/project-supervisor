# Revisión cruzada (8.4) · menu-canales · relevamiento común

Repo: `~/orca/workspaces/project-supervisor/menu-canales`, rama `feat/menu-canales`. Solo lectura:
no edites nada salvo tu archivo de respuesta. No leas `~/.config/supervisar/telegram.toml`
(secreto).

## Fuentes que Denis escribió o aprobó
- `intent/menu-canales/intent.md` (aceptado, commit `3703e2c`). Leelo entero.
- `intent/intent.md` (raíz), `intent/telegram/intent.md` y `intent/archivo/canales/intent.md`
  (la feature que creó la elección de canal; su diseño y su registro están en
  `intent/archivo/canales/revision-cruzada/`).
- Respuestas de Denis a las preguntas previas al spec (2026-12-17, por el supervisor):
  1. Varios canales a la vez (`msg_0f40ecfaa524`, b): "Tranquilamente son interruptores. Los 3
     puntitos actúan como algo de configuración, así que uno podría, como con un toggle, tendría
     que apagar varios de lo que quiera el usuario."
  2. Lo atrasado al prender un canal (`msg_a79e72f76052`, definitiva b): "si activas Telegram, te
     tiene que dar una opción ahí o un mensajito, una pregunta de querés enviarlas todas las que
     están acá. Pones que sí o que no y te llegan todas juntas. Pero a partir de que uno activa lo
     del Telegram, empiezan a llegar ahí."

## La pregunta
Diseñá, a nivel de contrato y comportamiento (no código), el menú de tres puntos con un
interruptor por canal. Decidí como mínimo:
1. El nuevo contrato de la elección: formato y ruta del estado de "canales prendidos", cómo se
   pasa el archivo actual (`panel|bot|telegram`, una palabra) al nuevo sin romper conectores
   viejos o desactualizados, y qué pasa con todo apagado.
2. Quién escribe ese estado: el menú del panel, `scripts/canal` (chat y `/canal` de Telegram) o
   ambos, y cómo se evita que pisen uno al otro.
3. Qué significa prender o apagar `panel` (el panel siempre muestra todas las preguntas; hoy
   `panel` decide si el supervisor abre `AskUserQuestion`) y cómo cambia el paso 3 de
   `supervisar` con varios prendidos.
4. La confirmación "¿querés enviarlas todas?" al prender un canal: dónde aparece, qué cuenta como
   atrasado, y qué pasa si no se contesta.
5. Un canal apagado no muestra errores ni acumula avisos: qué pasa con las marcas y avisos
   pendientes del bot ("Respuesta sin confirmar", "Envío sin confirmar") y de Telegram al apagar
   y al volver a prender.
6. Cómo es el menú con lo que Orca deja usar, y cómo deja lugar a otros botones que Denis nombre
   sin inventarlos.
7. Una respuesta que llega por un canal: cómo desaparece de los otros prendidos.
Para cada una: opciones, tu elección y por qué, y qué se puede romper.

## Relevamiento del código (verificado)
- Elección hoy: `~/.local/state/supervisar/canal`, una palabra. Único escritor
  `supervisar/skills/supervisar/scripts/canal` (`CANALES` :19, escritura atómica :85-103,
  `verificar_entrega` :229). Telegram lo llama con `/canal` (`scripts/telegram`:490-521).
- Lectores: el worker del plugin (`supervisar-orca/src/bot-worker.ts:31-59` `readChannel`, tope
  64 bytes; `worker.ts:254`), el servicio de Telegram (`scripts/telegram`:455-466, :613-616) y el
  supervisor (`supervisar/skills/supervisar/SKILL.md`, paso 3). README: "An older component
  ignores ... and keeps sending notifications outside the chosen channel" (`supervisar/README.md:242`).
- Atrasado hoy: al pasar a `bot`, `dueForward` (`bot.ts:40-45`) reenvía toda abierta sin marca
  de envío; al pasar a `telegram`, el servicio publica toda abierta no publicada
  (`scripts/telegram`:610-626). Ninguno pregunta antes.
- Avisos con otro canal: el relé sigue corriendo y relee las preguntas ya mandadas
  (`bot-worker.ts:330-336`). El panel oculta `envio_sin_confirmar` fuera de `bot` pero muestra
  siempre `respuesta_sin_confirmar` (`panel.tsx:407-409`, `BotPending` en :791).
- Panel: muestra «Avisos por: …» (`panel.tsx:444-451`) y la sección «Bot del celular» con
  «Reiniciar chat del bot» (`:472-486`). Nunca escribe el canal. Sus acciones van al worker por
  `orca.panels.handle` (`worker.ts:241, 369, 400, 497`); el worker corre comandos externos con
  una terminal temporal (`runOrcaCommand`, `fuentes.ts:812-830`). Capacidades del plugin en
  `supervisar-orca/orca-plugin.json:10-18`.
- Componentes de Orca para plugins (AppImage montado, `resources/plugins/declarative/`): no hay
  `Menu`, `Popover` ni desplegable; hay `IconButton` con ícono `'more'`
  (`orca-components.d.ts:63, 105-113`), `Collapsible`, `Toolbar`, `Switch`, `Select`, `List`,
  `Callout`, `Button`.
- Respuestas: `responder` registra `{reply_id, canal}` (`supervisar-orca/scripts/responder:15, 186`);
  el contrato de los conectores está en `supervisar/README.md`, «Channels as connectors».
