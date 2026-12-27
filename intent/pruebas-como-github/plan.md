# Plan: que las pruebas en la PC vean lo que falla en GitHub (desde spec.md 2026-12-27 e intent.md 2026-12-26)
Estado: borrador

## Textos exactos de las instrucciones
1. `supervisar/skills/supervisar/assets/prueba-final.md`, al final de la viñeta «Suites completas»:

   > Si el repo corre pruebas en un pipeline (p. ej. `.github/workflows/`), usá el mismo comando del
   > pipeline, sin saltear ninguna, y sin lo que tiene la PC y el pipeline no: herramientas,
   > identidad y configuración de git, y carpeta personal. Si el comando no lo aísla solo, aislalo
   > vos (`HOME` vacía, `GIT_CONFIG_GLOBAL` y `GIT_CONFIG_SYSTEM` en `/dev/null`, y un `PATH` sin
   > esas herramientas). Corré a la vez las partes que no dependan entre sí.

2. `ai-native-sdlc/skills/ai-native-sdlc/SKILL.md`, viñeta nueva después de la que mueve la carpeta a
   `intent/archivo/`:

   > - Con el archivo commiteado y antes del push, corré otra vez todas las pruebas del repo, como en
   >   la prueba final: hay tests que leen `intent/`. Si algo falla, arreglalo antes de pushear.

3. `supervisar/skills/supervisar/SKILL.md`, paso 6: «Commiteá `docs: archive the <slug> intent` y
   avisá.» pasa a:

   > Commiteá `docs: archive the <slug> intent`, corré las pruebas que pide `ai-native-sdlc` antes del
   > push y avisá.

4. `supervisar/skills/supervisar/assets/segundo-plano.md`, orden del cierre, punto 2: «y commitealo en
   tu rama de trabajo.» pasa a:

   > y commitealo en tu rama de trabajo. Antes de integrarlo, corré las pruebas que pide
   > `ai-native-sdlc`.

## Archivos que cambian
Los cuatro de arriba; `tests/ci.py`; `tests/test_ci.py`; `README.md` (sección Checks);
`supervisar/tests/test_responder.py`; `supervisar/tests/test_telegram.py`;
`supervisar/tests/test_skill.py`. Nuevos: ninguno.

## Cómo queda `tests/ci.py`
Cada carpeta y cada script corren con una carpeta personal nueva y vacía, sin identidad ni
configuración de git, y sin las variables de Orca, de Claude y de configuración personal de la PC.
Primero en el `PATH` va un `orca` que solo anota la llamada y falla. Tras cada test, una llamada
anotada es una falla con el archivo, el test y los argumentos. Rige igual en GitHub.

## Tests a escribir
| Test | REQ que cubre |
| --- | --- |
| Un test que commitea sin autor da rojo aunque quien corre tenga identidad de git | REQ-1 |
| Un test ve vacía su carpeta personal y no ve las variables de Orca y Claude | REQ-1 |
| Un test de Python que llama a `orca` y pasa da rojo, con archivo, test y llamada | REQ-2 |
| Lo mismo con un script de shell | REQ-2 |
| Un test con su propio `orca` simulado queda en verde | REQ-2 |
| Los dos tests de hoy comprueban lo mismo sin llamar al `orca` del sistema | REQ-3 |
| Los cuatro textos están, y ninguno nombra `tests/ci.py` | REQ-4, REQ-5, REQ-6 |

## Orden de trabajo
1. Entorno limpio y aviso de llamadas en `tests/ci.py`, sus tests, los dos tests que llaman a `orca` y
   el README (REQ-1, REQ-2, REQ-3).
2. Los cuatro textos y su test (REQ-4, REQ-5, REQ-6). A la vez que el 1: no comparten archivos.
3. A la vez: concilio de Codex y Antigravity, que además intenta romper el cambio, y `/code-review medium`. Después, los arreglos.
4. `/pr-review-toolkit:review-pr tests errors comments types` y prueba final, con todas las pruebas
   en partes paralelas (REQ-7).

## Riesgos
- Un test que dependía de la PC da rojo. Ensayado hoy: los 58 archivos de Python pasan y solo esos dos
  tests llaman a `orca`; los de shell pasan, salvo `tests/espejos.sh`, que es lenta y sigue corriendo.
- `intent/aviso-frenada/` toca `supervisar` a la par.
- `SKILL.md` crece unos 60 bytes; su tope sigue en `fix/tope-skill`, sin integrar.

## Entrega y vuelta atrás
Antes de la prueba final: `main` traído a la rama; los pasos 1 a 3 hechos; `chequeos` verde en la rama.
Después del merge: `claude plugin update` del plugin en los dos perfiles; avisar a los orquestadores
vivos.
Comprobación: `chequeos` y `espejos` en verde en `main`; las skills instaladas traen los textos.
Señal para volver atrás: `chequeos` falla en `main` por el entorno nuevo y no por un test roto.
Cómo deshacer: `git diff --binary <previo> <nuevo> | git apply -R --index`,
`git commit -m "revert: pruebas-como-github"`, push y los mismos pasos posteriores.

## Prueba
- `python3 tests/ci.py`, en partes paralelas que juntas cubren todo: verde.
- Con el `tests/ci.py` nuevo, en una copia de `cb6de2c3` fallan los cinco tests de aquel rojo; en una
  de `6465c1f5`, el que lee los archivados; con los dos tests de hoy sin arreglar, rojo con sus llamadas.
