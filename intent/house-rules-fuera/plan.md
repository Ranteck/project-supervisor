# Plan: house-rules fuera del monorepo (desde spec.md 2026-12-11 e intent.md 2026-12-11)
Estado: borrador · Fecha: 2026-12-11

## Tests a escribir
| Test (comportamiento observable) | REQ que cubre |
| --- | --- |
| Tras el push, `git merge-base --is-ancestor 8d4e299 origin/main` da 0 en `~/Proyectos/house-rules` y `main` tiene las dos reglas; el commit de `AI-NATIVE-SDLC.md` cita ruta y commit del monorepo | REQ-1, REQ-8 |
| `~/Proyectos/house-rules` está en `main` con `origin` = `Ranteck/house-rules` | REQ-2 |
| `readlink -f` de los 4 enlaces da rutas en `~/Proyectos/house-rules` y `cmp` contra `git show a16479b:<ruta>` da igual; una sesión nueva de cada perfil nombra las dos reglas | REQ-3 |
| En el monorepo no existen `house-rules/` ni `ai-native-sdlc/AI-NATIVE-SDLC.md`, `espejos.txt` no lista `house-rules`, y tras el push el workflow sale verde sin mover `Ranteck/house-rules` | REQ-4 |
| `install.sh` de `house-rules` corrido dos veces en un `CLAUDE_CONFIG_DIR` temporal deja los dos archivos y un solo import de cada uno; un archivo real no se pisa | REQ-5 |
| `tests/readme.sh`, `tests/espejos.sh` y `tests/plugin.sh` pasan | REQ-6 |
| `ai-native-sdlc/install.sh` no existe, todo archivo que nombra su README existe, y `evals/perfil-test.sh` pasa | REQ-7 |

## Orden de trabajo
Las tareas 1, 2 y 3 van en paralelo, cada una en su worktree. La 4 espera a la 3, y la 5 a todas.

### Tarea 1: monorepo sin house-rules (REQ-4, REQ-6)
En una rama desde `feat/house-rules-fuera`: borrar `house-rules/`, sacar su línea de
`espejos.txt`, reescribir la sección de reglas del README raíz (viven en `Ranteck/house-rules`,
con su comando de instalación) y quitar `house-rules` de las listas de carpetas y espejos. Ajustar
`tests/readme.sh` y `tests/espejos.sh` (este usa `house-rules` como carpeta de ejemplo: usar otra).
No tocar `supervisar/`, `supervisar-orca/` ni `ai-native-sdlc/`. Correr los tres `tests/*.sh`.

### Tarea 2: ai-native-sdlc sin la regla ni install.sh (REQ-4, REQ-7)
En una rama desde `feat/house-rules-fuera`: borrar `ai-native-sdlc/AI-NATIVE-SDLC.md` y
`ai-native-sdlc/install.sh`. El README instala la skill y el hook con el plugin
`project-supervisor` y la regla con `Ranteck/house-rules`, sin secciones de install.sh ni de
desinstalarlo. `evals/run.sh` detecta un perfil por el import de la regla y el plugin habilitado
(el hook ya no está en `settings.json`), y `evals/perfil-test.sh` se adapta y pasa. Solo
`ai-native-sdlc/`.

### Tarea 3: repo principal house-rules (REQ-1, REQ-2, REQ-5, REQ-8)
El orquestador clona `Ranteck/house-rules` en `~/Proyectos/house-rules`. El worker, en una rama de
ese clon: suma `AI-NATIVE-SDLC.md` copiado byte a byte de `a16479b` del monorepo, con el origen en
el mensaje; saca el aviso de espejo del README y presenta las dos reglas (instalar, actualizar,
desinstalar); `install.sh` instala e importa las dos con el comportamiento de hoy. Para probarlo
sin red, `install.sh` acepta una base de URL por variable de entorno (default el raw de GitHub;
`curl` acepta `file://`). Sin push.

### Tarea 4: enlaces de los perfiles (REQ-3)
El orquestador integra la rama de la tarea 3 en `main` local del clon y recién entonces cambia
los 4 symlinks con `ln -sfn` (reemplazo atómico; el destino ya existe). Verifica con el test de
REQ-3.

### Tarea 5: publicar (REQ-1, REQ-4)
Con OK de Denis para cada paso: mergear `feat/house-rules-fuera` en `main` del monorepo y
pushearlo; verificar el workflow de espejos; recién después pushear `main` de
`~/Proyectos/house-rules`.

## Verificación
Los tests de la tabla, la prueba final (`supervisar` paso 8) y la revisión de cierre contra el
intent en `intent/house-rules-fuera/avance.md`.
