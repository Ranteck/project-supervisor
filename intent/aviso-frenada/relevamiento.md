# Relevamiento para el spec (2026-12-27)

Medido en Orca 1.4.323 salvo donde dice «leído» o «sin comprobar».

## Qué da Orca de un cartel de permiso
Pestaña de prueba, `orca worktree ps --json`, cartel abierto por un `touch`:
- `state` y `mainAgent.state` = `waiting`; `programStatus` = `{state: blocked, kind: permission, message: "approve Bash: <comando entero>"}`;
  `toolName` = `Bash`; `toolInput` = el comando entero. `message` y `toolInput` pueden llevar secretos: ninguno sale tal cual.
- **Al aprobar, Orca pasa a `working` en el mismo segundo**, aunque el comando tarde (27 s en la prueba). Corrige el punto 4 del encargo («Orca no se
  entera hasta que el comando termina»): el aviso no vuelve en falso después de aprobar. Probado con un permiso de Bash, una vez.
- Cada cartel nuevo tras trabajar trae otro `stateStartedAt`. Dos carteles seguidos sin pasar por `working` podrían compartirlo (sin comprobar).

## Propuesta: qué se muestra
`estado` agrega `pide` al aviso `permiso`, armado de `toolName` y, en Bash, solo del nombre del programa (y el subcomando de una lista corta: `git`, `gh`,
`orca`, `claude`), con una expresión que acepta nombres simples. Si no encaja (asignación `X=…`, ruta, comillas), dice «correr un comando», sin
nombre. Editar o escribir: «editar un archivo». Herramienta desconocida: su nombre si es simple. `auto_mode` y `sin_mandar` ya dicen qué piden.

## Propuesta: dónde se esconde
En el **worker** (`src/worker.ts`), no en el panel: la barra de estado (`updateQuestionsStatus`, `vigia-worker.ts`) también cuenta los avisos y el panel se vuelve a
montar al cambiar de proyecto. Molde: `reopened` y `visible()`.
- `ir-a-pestana` hoy rechaza toda clave que no sea `terminal`; recibiría también qué aviso es. Se esconde solo si Orca respondió `focused: true`.
- Clave: `terminal + kind + since + pide`. Sin hora de Orca, `since` cambia en cada lectura y el aviso reaparece: lado seguro.
- Al vencer el plazo, el worker avisa al panel y actualiza la barra. Si el worker se reinicia, el aviso vuelve: lado seguro. `noticePoll` relee cada 4 minutos y
  `agent.status.changed` antes; el plazo necesita su propio temporizador.
- Plazo: sin fijar; propuesta, 3 minutos. Ahora que aprobar limpia el aviso, un plazo corto no molesta a quien ya contestó.
- La pista «Si no ves la pestaña acá…» (`Elsewhere`) vive en la fila: si la fila se va, hay que mostrarla en otro lado. Sale también cuando la pestaña es del
  mismo proyecto. `refresh()` llama a `touch()` cuando el aviso se va, y hoy eso borra la pista.

## Los cinco arreglos
1. **Ícono:** `ListItem` (leído) usa `items-start`, ícono `mt-0.5 size-4`: su centro cae a 10 px, igual que el de una línea de 14 px. Los 4 px de más son el
   `paddingY="xs"` de `QuestionRow` y `TabNoticeRow`. Hay que sacarlo y poner el aire entre filas.
2. **Corte:** `title(item.question, 90)` en `QuestionRow`; `title` se usa también en avisos y en el bot, que no cambian. Entre 76 y 80.
3. **Pie «?»:** `orchestrator` llega como `orq-?` y la skill `supervisar` usa `orq-?` a propósito: se cambia en el panel, no en `estado`. También sale en el detalle, en
   «se envía a orq-?», «Enviado a orq-?» y «orq-? no recibe nada».
4. **«dentro de 0 s»:** `RelativeTime` (leído) resta `at` de su propio reloj, que va atrasado: con `at` unos ms adelante da «dentro de 0 s». `set(readAt, Date.now())`. Falta leer cada
   cuánto actualiza ese reloj (1 s si la edad es menor a 1 minuto, 15 s hasta 1 hora) antes de elegir el arreglo. Mirar también «calculado» en `linea-panel.tsx`.
5. **Caído que figura «vivo»:** hipótesis fuerte, sin reproducir. `is_live_terminal` da por viva toda pestaña con `verdict` distinto de `exited`. Una prueba del
   2026-12-23 (memoria de sesión 40621) mostró que, tras una reanudación fallida, queda `connected: false`, `writable: false`, `verdict: unverifiable` y sin proceso. **Ojo:** una pestaña despertada
   sin foco también da `unverifiable` y `connected: false`, pero con `ptyId` (`awakeTab` en `test/reabrir.test.ts`): la señal a comprobar es `ptyId` nulo.
   La misma regla está copiada en `guardia` (L541) y `responder` (L301). Otro caso posible: dormida con reanudación fallida, que Orca sabe
   (`failedToWake`) y no muestra en `terminal list`.
   En el reinicio del 2026-12-27 la pestaña vieja desapareció de la lista y `estado` sí la dio por caída: ese caso anda bien.

## Reproducción en marcha
Pestaña `prueba-permiso` (`term_a8bf155c-8020-4700-aef5-6f2212e5ec1c`, Claude Haiku, este worktree), quieta desde las 10:33: Orca duerme a un agente quieto tras unos 30 minutos
fuera de foco. Cuando dé `ptyId` nulo, `connected: true`, `verdict: exited`: apartar su transcripción, mandarle texto para despertarla y anotar la fila de `orca terminal list`
y lo que diría `estado`. Después, devolver la transcripción, cerrar la pestaña y borrar `/var/tmp/aviso-prueba*`.
