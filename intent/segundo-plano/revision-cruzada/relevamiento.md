# Revisión cruzada (8.4) · segundo-plano · relevamiento común

Repo: `~/orca/workspaces/project-supervisor/segundo-plano`, rama `feat/segundo-plano`, commit base
`97ebbc7`. Solo lectura: no edites nada salvo tu archivo de respuesta.

## Fuentes que Denis escribió o aprobó
- `intent/segundo-plano/intent.md` (aceptado el 2026-12-18). Leelo entero: es lo que hay que diseñar.
- `intent/intent.md` (intent raíz, aceptado).
- `~/.claude/AI-NATIVE-SDLC.md`, `~/.claude/HOUSE-RULES.md` y `~/.claude-personal/CLAUDE.md`: sus reglas
  globales, fuera de este repo. Cambiarlas pide su OK.
- Denis, 2026-12-17: `ai-native-sdlc` sale de
  https://claude.com/resources/articles/the-ai-native-sdlc-playbook y «no lo puede contradecir en su
  mayoría. Puede tomarse ciertas atribuciones».

## La pregunta
Diseñá, a nivel de contrato y comportamiento (no código), cómo un proyecto pasa a segundo plano y
cómo trabaja ahí. Decidí como mínimo:
1. **Nivel:** dónde vive, alcance, valor si falta o es inválido, quién lo cambia y cómo, quién lo
   lee y cuándo, y qué pasa si cambia con una feature en curso.
2. **Aprobación:** qué reemplaza la firma de Denis en spec y plan, cómo se distingue en el artefacto
   quién aprobó, y cómo conviven las reglas globales, las de superpowers y las skills sin que una
   anule a la otra.
3. **Frenos:** cómo se reconoce lo que siempre espera a Denis (dinero real, publicar, borrar,
   secretos, cambio de intent, reglas o permisos que controlan a los orquestadores) y qué lo hace
   cumplir.
4. **Tanda inicial y dudas tardías:** cómo se juntan las preguntas, dónde se anota lo que decidió el
   agente y cómo se sabe después si Denis lo revirtió.
5. **Caídas:** qué corre fuera de las sesiones y cómo le llega el aviso a Denis, en la PC y afuera,
   en cada caso: cae un orquestador con supervisor vivo; cae el supervisor; se cierra o falla Orca;
   se reinicia la PC; la PC queda apagada o sin sesión iniciada. Decí qué casos quedan sin cubrir.
6. **Resumen de cierre y piloto:** de dónde sale cada dato, cómo se entrega y cómo se miden los
   umbrales del intent.
7. **Entrega:** en qué orden se habilita, qué toca en cada perfil y cómo se vuelve atrás.
Para cada una: opciones, tu elección y por qué, y qué se puede romper.

Diseñá para el intent tal como está aceptado. Cerrá con una sección corta «Si Denis firma el spec»:
qué cambiaría si él decide seguir aprobando el spec (ver «Tensión abierta»).

## Relevamiento (verificado el 2026-12-19, salvo lo que dice «sin verificar»)
**Dónde se exige hoy su firma**
- `~/.claude/AI-NATIVE-SDLC.md:7-10,21` (enlace a `~/Proyectos/house-rules`, repo público propio).
- `~/.claude-personal/CLAUDE.md:13` y la parte de 8.3/8.4 (enlace a sus dotfiles).
- `ai-native-sdlc/skills/ai-native-sdlc/SKILL.md:21-26,105`; `supervisar/skills/supervisar/SKILL.md:17`
  y el alta de pasos, que exige `plan.md` aceptado; `handoff-clear/skills/handoff-clear/SKILL.md:28`;
  `jam-noctura/skills/turno-noche/SKILL.md:33-37`. Las skills de superpowers (de terceros) también
  frenan hasta que el usuario aprueba el diseño.
- `supervisar/SKILL.md` está en 33,9 kB y hay un tope de 34.000 bytes fijado por `menos-tokens`.

**Estado compartido**
- `<git-common-dir>/supervisar/` (uno por repo, igual en todos sus worktrees, sin versionar): `run`,
  `terminal`, `respuestas.jsonl`, `hallazgos.jsonl`. Hoy lo tienen trading-engine_v3,
  project-supervisor, website-personal, flock-validate y ai_hunting.
- `~/.local/state/supervisar/`: estado global de canales (hoy sin archivo: rige `panel`).
- No hay ningún dato de nivel o prioridad por proyecto.

**Qué detecta una caída hoy**
- `supervisar/skills/supervisar/scripts/estado:596-607`: caído = run sin `cierre:`, con la pestaña
  de su última alta ausente, sin sesiones en el worktree y alta de menos de 7 días. Un intent
  pausado a propósito también cae ahí (hoy, `menu-canales`).
- El vigía (`supervisar-orca/src/vigia.ts`, `vigia-worker.ts`) corre dentro del plugin de Orca, con
  cada `agent.status.changed`, al activarse y en el próximo vencimiento. Manda `vigía: orquestador
  caído` por correo de Orca **al supervisor**. Si la pestaña registrada del supervisor no existe, el
  vencimiento es infinito: no le avisa a nadie (`vigia.ts`, condición `f`). Instalado y activo, con
  `dryRun: false`.
- El supervisor, al recibirlo, propone el comando para retomar y espera el OK de Denis.
- `supervisar/SKILL.md` no manda push por `pregunta:` en ningún canal (decisión de Denis,
  `intent/archivo/canales/`); sí una push por cada `cierre:`. Con canal `panel`, el supervisor
  muestra las preguntas con un diálogo en su pestaña, que se ve en el celular por Remote Control.

**Cómo le llega algo a Denis**
- `PushNotification` es una herramienta de una sesión de Claude Code: notifica en el escritorio y, si
  esa sesión tiene Remote Control conectado, en el celular. Los dos perfiles tienen
  `remoteControlAtStartup: true` y `agentPushNotifEnabled: true`. Sin verificar: si una sesión no
  interactiva (`claude -p`) puede mandar push al celular.
- `notify-send` está instalado. El plugin no declara permiso de notificaciones; tiene
  `terminal:send` (abre terminales y corre comandos). La barra de estado muestra el conteo.
- `orca automations create` programa prompts con cron y `--precheck <comando>`. Telegram y el bot de
  Orca están pausados por Denis y fuera de alcance.
- Existen tareas programadas en la nube de Claude; corren sin acceso a la PC.

**Arranque de la PC**
- greetd pide usuario y contraseña (sin inicio automático). `Linger=no`: los servicios `systemctl
  --user` arrancan recién al iniciar sesión. Ya hay uno propio, `supervisar-colector.service`.
- Al iniciar sesión, el compositor abre Orca a los 10 s. Tras un reinicio, las pestañas de los
  agentes quedan desconectadas, el supervisor vuelve con otro handle y las sesiones no retoman
  solas. El 2026-12-19 Denis pidió retomar solo el proyecto activo.

**Métricas**
- `scripts/metricas <slug>` ya da espera por pregunta (mayor y mediana), canal, respuestas de Denis,
  tokens y costo por run. `scripts/hallazgo` registra hallazgos y desenlaces. No registra decisiones
  del agente ni si se revirtieron. Costo parcial: faltan tarifas de algunos modelos.
- Antecedente: de 12 specs, Denis no rechazó ninguno y cambió uno; sus cambios están en el intent
  (3 de 9) y en las preguntas de diseño previas al spec.

**Proyectos del piloto**
- trading-engine_v3 mueve dinero real; varias de esas acciones ya están bloqueadas por las reglas del
  modo automático del perfil personal, no por las skills.

## Tensión abierta (la decide Denis, no los arquitectos)
El playbook dice, en la etapa de diseño: «The product owner decides whether the spec and intent
progress to build […] A human team mate always makes this call», y que el plan lo aprueba el
ingeniero. El intent aceptado delega las dos aprobaciones. Se le preguntó a Denis el 2026-12-19.
