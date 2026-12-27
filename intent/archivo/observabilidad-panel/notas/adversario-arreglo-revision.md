Intentá romper el arreglo de la línea de tiempo: `git diff 70ec3e18..ca75b46d -- supervisar supervisar-orca`. No participaste de él. Cada falla va con un test que la reproduzca; sin test, no cuenta.

Qué se pidió: `intent/observabilidad-panel/notas/arreglo-revision-traza.md` y `arreglo-revision-plugin.md`. Contrato: `intent/observabilidad-panel/decisiones/1-contrato-de-la-linea.md`. Lo descartado ahí y en `notas/arreglo-paso-5.md` no
se repite sin evidencia nueva.

Por dónde empezar: cabeceras de estado con otras formas reales del repo (`intent/` y `intent/archivo/`); un relanzamiento en la misma terminal y otro en una distinta, juntos; `run_not_found` en una sola de las dos lecturas; un trabajo
reabierto y vuelto a cerrar entre rondas, y una ronda abortada en el medio; `error` de proyecto que se va en la ronda buena sin tapar el error propio de un trabajo; una fila que quede «Calculando…» para siempre; dónde queda «parcial» con cada
combinación de nulos; títulos con emoji cortados a 500; y que ningún registro lleve nombres, rutas ni títulos.

Forma de trabajo: hacela vos, sin delegarla. Corré `python3 /home/denis/Proyectos/project-supervisor/supervisar/skills/supervisar/scripts/grafos` y esperá a que termine; para ubicar código, `codegraph explore "<símbolos>"` antes que grep.
Los tests nuevos van en `supervisar/tests/test_adversario_linea.py` y `supervisar-orca/test/adversario-linea*.test.ts(x)`. No arregles el código ni toques otros archivos. Corré solo los archivos de tests que cambies, con `timeout 300` y con
carga menor a 16 (`uptime`): la suite completa corre aparte. No busques en `~/.config` ni en perfiles del navegador. Repo público: si una falla es de seguridad, no la commitees; contala solo en la entrega. Sin push ni merge. `command ls`, no `ls`.

Entrega con `worker_done`: commits (los tests que pasan y los que fallan, separados), cada falla con severidad, archivo:línea, qué ve Denis y arreglo mínimo, y qué no probaste.
