# Plan: project-supervisor (desde spec.md 2026-12-09 e intent.md 2026-12-09)
Estado: aceptado

## Archivos que cambian
Existentes (verificados):
- `~/Proyectos/{ai-native-sdlc,jam-noctura,house-rules,handoff-clear,skills/supervisar}`: fuente
  de los imports; solo se leen. `claude-orquestador` no tiene clon completo (el del marketplace es
  shallow): se clona entero desde GitHub.
- `jam-noctura/skills/apagado-seguro/SKILL.md` y `jam-noctura/skills/turno-noche/SKILL.md` (ya en
  el monorepo): rutas `~/.claude/skills/...` → `${CLAUDE_SKILL_DIR}/...` y
  `${CLAUDE_SKILL_DIR}/../despertador-limite/...`, que resuelven igual en el plugin y con symlinks.
- `orquestar/skills/orquestar/SKILL.md`: el ejemplo `orquestar:explorador` pasa a `<plugin>:<worker>`.
- Cada `README.md` de carpeta: aviso de espejo.
- `~/.claude/settings.json` y `~/.claude-personal/settings.json`: sale el hook `load-intent.sh` y
  `orquestar@claude-orquestador`; entra el plugin nuevo.
- Symlinks en `~/.claude/skills` (compartido por los dos perfiles) y `~/.claude/HOUSE-RULES.md`,
  `~/.claude/AI-NATIVE-SDLC.md`.
- CLAUDE.md de los dos perfiles (en `umbriel-dotfiles-desktop`): convención de skills y nombres de
  los agentes, con OK sobre el texto.

Nuevos:
- `.claude-plugin/marketplace.json` y `.claude-plugin/plugin.json`: plugin `project-supervisor`
  con rutas a las `skills/` de cada carpeta, los cinco agentes y el hook `SessionStart` con
  `${CLAUDE_PLUGIN_ROOT}`.
- `README.md` raíz, desde el de `supervisor-orchestrator`.
- `espejos.txt`: carpeta → repo espejo, única fuente para el script y el workflow.
- `scripts/espejos`: por carpeta, `git subtree split` y comparación con el `main` del espejo
  (`--verificar`) o push sin forzar (`--publicar`).
- `.github/workflows/espejos.yml`: en cada push a `main`, corre `scripts/espejos --publicar` con
  el secreto `MIRROR_TOKEN`.
- `tests/`: chequeos de abajo.

## Tests a escribir
| Test (comportamiento observable) | REQ que cubre |
| --- | --- |
| Por carpeta, `git log` contiene todos los commits del repo de origen | REQ-1 |
| `scripts/espejos --verificar`: el split de cada carpeta es el `main` del espejo o un avance rápido sobre él | REQ-1, REQ-8 |
| Con un espejo local que tiene un commit propio, `--publicar` falla, avisa y sigue con los demás | REQ-8 |
| El README raíz nombra cada skill y su espejo; cada README de carpeta tiene el aviso | REQ-2, REQ-8 |
| `claude plugin validate` aprueba la raíz y `orquestar/` | REQ-3, REQ-9 |
| En cada perfil, `claude plugin list` muestra el plugin; no quedan symlinks ni `orquestar@claude-orquestador` de las skills migradas | REQ-3, REQ-5 |
| Ningún `SKILL.md` migrado contiene `~/.claude/skills` | REQ-6 |
| Pasan los tests propios: `jam-noctura/**/*.test.sh`, `orquestar/tests/check.sh` | REQ-6 |
| `readlink` de las reglas apunta al monorepo | REQ-7 |
| `supervisar` y `handoff-clear` siguen enlazados a sus repos y `.git/supervisar/` no cambió, hasta la fase B | REQ-10 |
| Los clones viejos siguen en `~/Proyectos/` | REQ-12 |

## Orden de trabajo
1. Importar con historial (`git subtree add` sin `--squash`) `orquestar`, `ai-native-sdlc`,
   `jam-noctura` y `house-rules`, desde el clon local si está adelantado (REQ-1, REQ-12).
2. Plugin raíz, hook, rutas entre skills y ejemplo de prefijo (REQ-3, REQ-6, REQ-9).
3. README raíz y avisos de espejo (REQ-2, REQ-8).
4. `espejos.txt`, `scripts/espejos` y workflow, con sus tests contra espejos locales (REQ-8).
5. Publicar, cada acción con su OK: crear `Ranteck/project-supervisor`, push, secreto
   `MIRROR_TOKEN` (lo cargás vos), primera sincronización (REQ-8, REQ-11).
6. Corte en los perfiles: marketplace local e instalación, fuera symlinks, plugin viejo y hook de
   `settings.json`, reglas al monorepo, CLAUDE.md con OK (REQ-4 a REQ-7, REQ-11).
7. Fase B, tras cerrar `supervisar-orca`: importar `supervisar` y `handoff-clear`, ruta de
   `contexto` dentro del plugin, sumarlas a `espejos.txt` y cortar sus symlinks (REQ-10).

## Riesgos
- `ai-native-sdlc` tiene 21 commits sin pushear y `supervisor-orchestrator` 3: la primera
  sincronización los publica. Entran en el OK del paso 5.
- Si el split no reproduce el `main` del espejo, el push se rechaza (no se fuerza); el test del
  paso 4 lo detecta antes de publicar.
- Entre el paso 6 y su verificación, una skill puede faltar o duplicarse en sesiones abiertas:
  se corta con las sesiones cerradas y se verifica en una nueva.
- El paso 7 queda pendiente hasta cerrar `supervisar-orca`, y con él el cierre del intent.
- La ruta `${CLAUDE_PLUGIN_ROOT}` de `supervisar` a `handoff-clear` no resuelve en el espejo
  suelto; se decide en la fase B.

## Prueba
- `tests/` y los tests propios de cada carpeta en verde; `claude plugin validate` en la raíz.
- Tras el paso 5: el workflow en verde y el `main` de cada espejo igual al split (REQ-8).
- Tras el paso 6, en una sesión nueva de cada perfil: `/turno-noche` y `/ai-native-sdlc`
  responden a su nombre suelto, los agentes figuran como `project-supervisor:<agente>`, el hook
  muestra el intent al arrancar en este repo y un cambio en un `SKILL.md` se ve con
  `/reload-plugins` (REQ-3 a REQ-6).
- REQ-11 se verifica en el registro de preguntas del supervisor: un OK por acción en GitHub.
