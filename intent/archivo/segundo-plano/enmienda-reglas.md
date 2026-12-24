# Enmienda propuesta de reglas y configuración
Estado: borrador · Requiere aprobación explícita de Denis antes de aplicar.

Las reglas corresponden a REQ-2 a REQ-10 de segundo-plano. El playbook de Anthropic mantiene
aprobación humana de spec y plan; Denis aceptó delegarla para las features cuyo intent aprueba
en segundo plano (intent, sección Cambios, 2026-12-19). Fuente:
[The AI-native SDLC playbook, Plan, Design y Build/plan mode](https://claude.com/resources/articles/the-ai-native-sdlc-playbook).

## En llano: qué cambia

**Lo que dejás de hacer:** en un proyecto en segundo plano ya no ves el spec ni el plan antes de que se
escriba el código. Aprobás el intent, con todas sus preguntas juntas; el resto lo ves en el resumen de cierre.

1. **Spec y plan** (`AI-NATIVE-SDLC.md`): hoy los aprobás vos siempre. En segundo plano los firma el
   orquestador, después de que los revise un agente que no los escribió. En foco sigue como hoy.
2. **Plan antes de tocar código** (`CLAUDE.md`): hoy espera tu OK, también en un arreglo chico. En segundo
   plano, dentro de una feature cuyo intent aprobaste, no lo espera.
3. **Lo que sigue siendo tuyo en cualquier nivel** (los dos archivos): dinero real, publicar, borrar, secretos,
   cambiar un intent aceptado y cambiar reglas o permisos de los agentes. Cada OK vale para una sola operación.
4. **Agentes en segundo plano** (`CLAUDE.md`): corren aislados y solo si pasaron la prueba de frenos.
   Antigravity no la pasó, así que ahí no trabaja. Nunca se saltean los permisos.
5. **Dos servicios en tu PC** (cuatro unidades de systemd): uno mira cada 3 minutos si se cayó un
   orquestador y te avisa; el otro frena lo que necesita tu OK.

Se aplica después del merge, en los dos perfiles. Los proyectos en foco no cambian. Sin tu OK no se
activa ningún proyecto en segundo plano. Se deshace con los pasos de «Vuelta atrás».

## AI-NATIVE-SDLC.md global (ambos perfiles)

```diff
--- a/AI-NATIVE-SDLC.md
+++ b/AI-NATIVE-SDLC.md
@@ -5,11 +5,25 @@
   que diga (preguntá solo lo que falte) y me lo mostrás para confirmar. No hace falta que lo pida.
   Si no estamos en un proyecto, proponé dónde crearlo (p. ej. `~/Proyectos/<nombre>/`).
 - Cadena de artefactos en `intent/`: `intent.md` → `spec.md` → `plan.md`. Cada artefacto arranca
-  como `Estado: borrador`. Intent, spec y plan necesitan mi aprobación explícita para pasar a
-  `Estado: aceptado`: no derives el spec sin intent aceptado, no armes el plan sin spec aceptado
-  y no implementes sin plan aceptado. Nunca tomes el silencio como aprobación.
-- Cuando corran superpowers brainstorming o writing-plans, mandan sus formatos y puertas de
-  aprobación. Su spec y su plan se guardan en `intent/` (no en `docs/superpowers/`). La skill
+  como `Estado: borrador`. Consultá `nivel` del proyecto al arrancar, retomar y en cada puerta,
+  con la skill supervisar. Sin nivel válido rige foco, con aviso. Nunca tomes el silencio como
+  aprobación. Solo se delega una feature cuyo intent acepté en segundo plano. Las puertas son:
+
+  | Puerta | Foco y feature no delegada | Segundo plano delegado |
+  | --- | --- | --- |
+  | Antes del spec: intent | Denis | Denis: tanda completa y aprobación aparte; firma intent |
+  | Antes del plan: spec | Denis | Orquestador con revisión fresca y firma spec |
+  | Antes de implementar: plan | Denis | Orquestador con revisión fresca y firma plan |
+  | Cada worker y prueba final | Plan aceptado | Firma verificar hasta plan |
+  | Antes de integrar | Revisión de cierre | Cierre frena y freno comprobar |
+  | Dinero real, publicar, borrar, secretos, cambiar intent o reglas/permisos | Denis | Denis |
+
+  Si cambia a foco, las firmas pendientes las doy yo. Durante turno-noche rigen sus reglas
+  de borradores, sin firma, push ni merge. En segundo plano delegado seguí el archivo
+  `assets/segundo-plano.md` de supervisar para las firmas, revisión, decisiones y frenos.
+- En foco y features no delegadas, cuando corran superpowers brainstorming o writing-plans,
+  mandan sus formatos y puertas de aprobación. En segundo plano delegado usá las plantillas de
+  ai-native-sdlc y las revisiones/firmas de supervisar, sin esas puertas ni plan mode. Su spec y su plan se guardan en `intent/` (no en `docs/superpowers/`). La skill
   `ai-native-sdlc` solo agrega la ubicación y la trazabilidad al intent, incluidos los REQ y su
   relación con los tests; no reemplaza esos formatos ni sus revisiones.
 - Antes de cada plan o cambio, contrastá el pedido con `intent/intent.md` raíz y con el intent
```

## CLAUDE.md global (ambos perfiles)

```diff
--- a/CLAUDE.md
+++ b/CLAUDE.md
@@ -4,18 +4,23 @@

 ## Skills de proceso (superpowers): cuándo aplican

-- `superpowers:brainstorming` y su HARD-GATE aplican solo a features nuevas, proyectos
+- En segundo plano delegado, supervisar/segundo-plano.md fija las puertas de spec y plan;
+  conserva la revisión de arquitectura y los checks. En foco y features no delegadas,
+  `superpowers:brainstorming` y su HARD-GATE aplican solo a features nuevas, proyectos
   nuevos o cambios de comportamiento cuyo diseño yo no especifiqué. No aplican a: bug fixes
   con causa identificada, refactors sin cambio de comportamiento, docs, config, tests,
   dependencias, ni tareas donde ya dije qué cambiar.
-- Aunque brainstorming no aplique, antes de tocar código siempre presentá un plan (plan mode)
-  e implementá recién cuando lo apruebe. Vale también para bug fixes chicos y cuando digo "seguí".
-- En el camino "Architectural": aprobación del spec y del plan; no pidas que elija método de
+- Antes de tocar código siempre presentá un plan. En foco o feature no delegada, usá plan mode
+  e implementá recién cuando lo apruebe; en segundo plano delegado, revisá y firmá el plan según
+  supervisar. Vale también para bug fixes chicos y cuando digo "seguí".
+- En el camino "Architectural": aprobación del spec y del plan según nivel; no pidas que elija método de
   ejecución (default: Native), salvo que yo lo pida.
 - Commit, push, PR, merge, archivar un intent, cerrar pestañas que terminaron su trabajo y borrar worktrees o
   ramas ya mergeados y sin cambios pendientes los hacés sin preguntar: el harness los controla. Seguí
   confirmando antes de publicar (crear un repo o cambiar su visibilidad; pushear a uno existente no cuenta) o
-  de borrar otra cosa.
+  de borrar otra cosa. Con cualquier nivel, dinero real, secretos, cambios al intent aceptado o a
+  reglas/permisos de los agentes requieren mi OK. Aplicá los frenos de supervisar; una aprobación
+  vale para una operación, destino y versión. Las operaciones irreversibles fuera de los frenos las hago yo.
 - Antes de mergear a `main` o `develop` la rama de una feature, de un intent o de un fix no
   trivial, con PR o sin él, corré `/code-review medium <destino>...<rama>` (`high` si el cambio es
   grande o riesgoso) y esperá su resultado; si el flujo tiene prueba final, antes de ella. Los
@@ -110,13 +115,15 @@
   una sola cuota; en Antigravity, los Gemini comparten una y Opus y Sonnet otra (`agy usage`).
   Opus solo sin cuota de Gemini: `--model claude-opus-5-5-medium` en bajo y medio, `claude-opus-5-5-high` en alto.
 - Pueden hablar entre ellos por Orca; decíselo en la tarea.
-- Lanzalos en el workspace del proyecto: `--worktree current` si estás en él; si no, `--worktree`
+- En segundo plano lanzá todo agente mediante aislado, terminal create y worker-start --terminal,
+  según supervisar/segundo-plano.md; sin ejecutor certificado, frená. En foco conservá los
+  lanzamientos sin cambios. Lanzalos en el workspace del proyecto: `--worktree current` si estás en él; si no, `--worktree`
   con el selector del proyecto, o avisame. Al crear uno nuevo, pasá `--base-branch`: sin él, Orca parte de `main`.
 - Si Codex frena con "Hooks need review", avisame para que lo apruebe yo (Orca no deja que lo conteste
   un agente) o relanzá la tarea con Antigravity; no uses `--dangerously-bypass-hook-trust`.
 - Un worker de Claude en una pestaña propia va con `--permission-mode auto`, no con
   `--dangerously-skip-permissions`. Si se traba por permisos, pedime el bypass con `pregunta:`
-  y usalo solo con mi OK para esa vez. En los comandos va el binario (`claude-personal`,
+  y usalo solo con mi OK para esa vez y en foco; en segundo plano nunca salgas de aislado. En los comandos va el binario (`claude-personal`,
   `claude`), nunca los alias `clp` o `cl`.
 - Como orquestador, validá lo que armes (skills, reglas, cambios) con el concilio (Codex y
   Antigravity, en solo lectura) antes de darlo por terminado; cuando aplique 6.4, cubrila en
```

## Agentes de Orca (decisión 1)

No hay diff de configuración global de agentes: se eligió el lanzamiento por pestaña con
`aislado` y `worker-start --terminal`, sin cambiar los comandos ni argumentos predeterminados.
Los ejecutores deben tener certificación vigente antes de trabajar en segundo plano. El modelo
y esfuerzo se pasan al ejecutor en el comando de la pestaña, tal como describe
[assets/segundo-plano.md](../../../supervisar/skills/supervisar/assets/segundo-plano.md).

## Unidades de systemd de usuario

Copias propuestas desde los assets de supervisar; resolver los marcadores (`<RUTA_FRENO>`,
`<RUTA_GUARDIA>` y `<DIR_ORCA>` con `dirname "$(command -v orca)"`) con las rutas absolutas
instaladas, conservar el resto. Tras aprobación, instalar las cuatro unidades en el directorio
de unidades de usuario, recargar systemd y habilitar/iniciar `supervisar-guardia.timer` y
`supervisar-freno.socket`. Verificar ambos activos; el servicio de guardia se dispara por timer
y el del freno por socket. No instalados durante esta tarea.

### supervisar-freno.socket

```ini
[Unit]
Description=Socket del freno de Supervisar

[Socket]
ListenStream=%t/supervisar-freno.sock
SocketMode=0600
Accept=yes

[Install]
WantedBy=sockets.target
```

### supervisar-freno@.service

```ini
# Sustituir <RUTA_FRENO> por la ruta absoluta al script instalado y <DIR_ORCA> por el directorio de orca (dirname "$(command -v orca)").
[Unit]
Description=Intermediario del freno de Supervisar

[Service]
Type=exec
Environment=PATH=<DIR_ORCA>:%h/.local/bin:/usr/local/bin:/usr/bin:/bin
ExecStart=/usr/bin/env python3 <RUTA_FRENO> servir
StandardInput=socket
StandardOutput=socket
StandardError=journal
TimeoutStartSec=60
RuntimeMaxSec=60
```

### supervisar-guardia.service

```ini
# Plantilla de unidad systemd de usuario para la guardia de caídas (REQ-10).
# No instalar automáticamente: al activar, copiar a ~/.config/systemd/user/,
# reemplazar <RUTA_GUARDIA> por la ruta absoluta a supervisar/skills/supervisar/scripts/guardia
# y <DIR_ORCA> por el directorio de orca (dirname "$(command -v orca)").

[Unit]
Description=Guardia de caídas de Supervisar

[Service]
Type=oneshot
Environment=PATH=<DIR_ORCA>:%h/.local/bin:/usr/local/bin:/usr/bin:/bin
ExecStart=/usr/bin/env python3 <RUTA_GUARDIA>
TimeoutStartSec=90
```

### supervisar-guardia.timer

```ini
# Plantilla de timer systemd de usuario para la guardia de caídas (REQ-10).
# Se dispara cada 3 minutos para que aviso + reintento entren en los 10 minutos de REQ-10.

[Unit]
Description=Ejecuta la guardia de Supervisar cada 3 minutos

[Timer]
OnBootSec=1min
OnUnitActiveSec=3min
AccuracySec=15s

[Install]
WantedBy=timers.target
```

## Vuelta atrás

Detener y deshabilitar timer y socket, retirar las cuatro unidades instaladas, recargar systemd,
aplicar los diffs de reglas a la inversa y volver a foco antes de relanzar agentes. Para quitar
los hooks del freno, Denis ejecuta `freno desinstalar` en cada repo habilitado. Conservar registros.
