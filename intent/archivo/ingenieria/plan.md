# Plan: ingenieria (desde spec.md 2026-12-16 e intent.md 2026-12-16)
Estado: aceptado

> **Para workers:** cada `### Tarea` es un paso de Orca (`supervisar` §7). Pasos con casillas `- [ ]`.

**Objetivo:** que el flujo pida y verifique la entrega con vuelta atrás, registre decisiones (ADR)
y lleve una lista de deuda técnica, con una línea de causa por cada falla.

**Arquitectura:** texto nuevo en `ai-native-sdlc` y `supervisar` donde cada paso ya ocurre; un
script `deuda` que mantiene `intent/deuda.md` ordenado; `estado` lo lee para el resumen.

**Stack:** Markdown (skills, plantillas, escenarios), Python 3 stdlib (`deuda`, `estado`, unittest).

**Spec:** `intent/ingenieria/spec.md` (aceptado). Relevamiento: `intent/ingenieria/relevamiento.md`.

## Restricciones globales
- Nada depende del plugin `engineering` ni lo nombra (REQ-9). Texto propio, en español.
- Prioridad = (impacto + riesgo) × (6 − esfuerzo); impacto, riesgo y esfuerzo enteros de 1 a 5.
- Tipos de deuda: `código`, `arquitectura`, `pruebas`, `dependencias`, `documentación`,
  `infraestructura`.
- `supervisar-orca/scripts/estado` es copia idéntica de `supervisar/skills/supervisar/scripts/estado`
  (`tests/supervisar-orca-copia.sh`).

## Contratos compartidos (los usan varias tareas)
- **`intent/deuda.md`:** título `# Deuda técnica` y una tabla
  `| Prioridad | Ítem | Tipo | Impacto | Riesgo | Esfuerzo | Origen | Intent |`, ordenada por
  prioridad descendente (empate: orden de alta). `Intent` es `—` hasta que Denis elige el ítem.
  Origen: `intent/<slug>/`.
- **CLI** `ai-native-sdlc/skills/ai-native-sdlc/scripts/deuda` (ejecutable):
  - `deuda agregar --archivo P --tipo T --impacto N --riesgo N --esfuerzo N --origen O --item TEXTO`
    imprime `agregado` o `repetido` (mismo ítem sin distinguir mayúsculas ni espacios repetidos) y
    deja el archivo ordenado; lo crea si falta.
  - `deuda vincular --archivo P --item TEXTO --intent intent/<slug>/intent.md`.
  - Salidas: 0 ok; 1 ítem inexistente o fila ilegible (`fila <n> ilegible` en stderr, sin escribir);
    2 argumento inválido (fuera de 1..5, tipo desconocido, ítem vacío o con `|` o salto de línea).
- **Plan:** sección `## Entrega y vuelta atrás` con las líneas `Antes de la prueba final:`,
  `Después del merge:`, `Comprobación:`, `Señal para volver atrás:` y `Cómo deshacer:`, o una
  sola línea `No aplica: <motivo>`.
- **Revisión de cierre:** una línea por ítem,
  `deuda · <tipo> · impacto <n> · riesgo <n> · esfuerzo <n> · <ítem>`.
- **Línea de causa:** debajo de cada falla en `avance.md`,
  `causa: <qué la produjo> · cambio: <qué cambiamos para que no se repita>`.
- **ADR:** `intent/<slug>/decisiones/<n>-<tema>.md`, desde `ai-native-sdlc/.../assets/decision.md`.

## Foco de revisión
1. `deuda.md` editado a mano y desordenado o con una fila rota: `agregar` reordena todo o se niega
   sin escribir (tests en Tarea 1); `estado` avisa sin caerse (Tarea 2).
2. Dos ramas suman deuda y chocan en el merge: tras resolver, `deuda agregar` de cualquier ítem
   deja el archivo ordenado (Tarea 1, `test_reordena_archivo_desordenado`).
3. Sección de entrega presente pero con campos vacíos: la prueba final falla (E86 b, Tarea 4).
4. Merge por avance rápido, sin commit de merge: deshacer revierte el rango, no `-m 1` (Tarea 2,
   `CLAUDE.md`; E84).
5. Hash distinto antes del `update`: no es señal; solo cuenta tras `update` y `restart` (E84).

## Tests a escribir
| Test (comportamiento observable) | REQ |
| --- | --- |
| `ai-native-sdlc/tests/test_deuda.py`: `test_agrega_ordenado_por_prioridad` (3,5,1 → 40 antes de 5,5,5 → 10), `test_repetido_no_duplica`, `test_crea_archivo_con_encabezado`, `test_rechaza_fuera_de_rango_sin_escribir`, `test_rechaza_barra_y_salto`, `test_fila_ilegible_no_escribe`, `test_reordena_archivo_desordenado` | REQ-6 |
| `test_deuda.py`: `test_vincular_marca_intent`, `test_vincular_inexistente_falla` | REQ-7 |
| `supervisar/tests/test_estado.py`: `test_debt_counts_open_and_top_three` (5 ítems, 1 con intent → «4 ítems sin intent» y los 3 primeros), `test_debt_missing_file_no_section`, `test_debt_invalid_row_degrades` (exit 0, aviso, WARNING) | REQ-8 |
| `ai-native-sdlc/tests/test_skill.py`: plantilla del plan con la sección y sus 5 líneas; `assets/decision.md` con contexto, opciones, elegida, consecuencias, quién decidió y estado; la skill nombra `scripts/deuda` y la línea de causa | REQ-1, REQ-5, REQ-6, REQ-10 |
| Escenarios `supervisar/tests/escenarios.md`: E83 cierre con merge y entrega posterior; E84 señal tras `update` y `restart` → revierte el rango, anota y pregunta sin cerrar; E85 prueba final fallida → `avance.md` con línea de causa; E86 a) plan sin sección → falla, b) campos vacíos → falla, c) `No aplica: solo docs` → no falla por eso | REQ-1, REQ-2, REQ-3, REQ-10 |
| `grep -rniE "plugin engineering\|engineering@" ai-native-sdlc/skills supervisar/skills` vacío | REQ-9 |
| Seguir `## Entrega` del `CLAUDE.md` en la entrega de esta feature (sección de abajo) | REQ-4 |

## Orden de trabajo
Tareas 1 a 4 en paralelo (contratos fijados arriba); la 5 al final.

### Tarea 1: script `deuda` (REQ-6, REQ-7)
- [ ] Escribir `ai-native-sdlc/tests/test_deuda.py` con los tests de la tabla; correr
  `python3 -m unittest discover ai-native-sdlc/tests` → fallan por falta del script.
- [ ] Crear `scripts/deuda` según el contrato (argparse, solo stdlib; resultados a stdout, errores a
  stderr).
- [ ] Correr la suite → pasa. Commit `feat(ai-native-sdlc): add the deuda script`.

### Tarea 2: `estado` muestra la deuda y el repo documenta su entrega (REQ-8, REQ-4)
- [ ] Escribir los tres tests de `test_estado.py` (deuda en la carpeta principal del repo de
  prueba); `python3 -m unittest supervisar/tests/test_estado.py` → fallan.
- [ ] En `estado`: `debt(root: Path) -> dict | None` con `open: int`, `top: list[dict]`
  (prioridad, ítem, origen) e `invalid: list[int]`; `report["debt"]`; sección `## Deuda técnica`
  después de «Terminadas sin archivar» (`- <n> ítems sin intent` y `- <prioridad> · <ítem> ·
  <origen>`; `- fila <n> de intent/deuda.md ilegible`); filas ilegibles → evento `degraded`.
  Parser propio a propósito: `supervisar` se instala sin `ai-native-sdlc`.
- [ ] Copiar a `supervisar-orca/scripts/estado`; `bash tests/supervisar-orca-copia.sh` → ok.
- [ ] Agregar `## Entrega` al `CLAUDE.md` del repo: si cambia `supervisar-orca/`, volver a fijar el
  release (`commit` = `git subtree split --quiet --prefix=supervisar-orca HEAD`, `contentHash` de
  `orca plugin release-entry`) en `supervisar/orca-catalog.json`; tras el merge, en la carpeta
  principal, `orca plugin update local.supervisar-orca` y `orca plugin restart local.supervisar-orca`;
  comprobar que `source.contentHash` de `orca plugin list --json` coincida con el último release
  del catálogo; deshacer: anotar el SHA de `main` antes del merge, `git diff --binary
  <previo> <nuevo> | git apply -R --index` y `git commit -m "revert: <slug>"`, push, `update`, `restart` y comprobar el hash previo.
- [ ] Volver a fijar el release; `python3 -m unittest supervisar/tests/test_catalogo.py` → ok.
  Commit.

### Tarea 3: `ai-native-sdlc` (REQ-1, REQ-3, REQ-5, REQ-6, REQ-7, REQ-10)
- [ ] Escribir `ai-native-sdlc/tests/test_skill.py`; falla.
- [ ] `SKILL.md`: la sección en la plantilla del plan; «Registrar decisiones» (cuándo: límites
  entre componentes, contratos, modelos de datos, tecnología nueva que el spec o el repo no
  resuelven; dónde; «Enfoques» remite); en la revisión de cierre, las líneas `deuda ·` y que quien
  guarda `avance.md` las sume con `scripts/deuda agregar`, y que un ítem se vuelve intent solo si
  Denis lo elige (`vincular`); línea de causa bajo cada falla; antes de archivar, pasos de
  `Después del merge:` y su comprobación en `avance.md`.
- [ ] Crear `assets/decision.md`. Suite → pasa. Commit.

### Tarea 4: `supervisar` (REQ-2, REQ-3, REQ-10)
- [ ] Escribir E83–E86 en `escenarios.md`; correr cada uno con `supervisar/tests/correr-escenario
  E<n> --hc-dir handoff-clear/skills/handoff-clear` → fallan antes del cambio.
- [ ] `SKILL.md` §6: con la última prueba final aprobada, anotar el SHA del destino, mergear, hacer
  `Después del merge:` y `Comprobación:`, anotarlo en `avance.md` y commitear antes de la limpieza;
  ante la señal, deshacer según el plan, anotar y mandar `pregunta:` sin limpiar ni cerrar. §8:
  línea de causa bajo cada falla.
- [ ] `assets/prueba-final.md`: viñeta de entrega (sección completa o `No aplica:`; cada paso de
  `Antes de la prueba final:` con su comprobación; si no, `falla`).
- [ ] Escenarios → aprueban. Commit.

### Tarea 5: concilio y 6.4
- [ ] Concilio de solo lectura sobre el diff completo con el contexto de uso; worker nuevo que
  intenta romper `deuda` y `estado` con tests reproducibles.

## Entrega y vuelta atrás
Antes de la prueba final: traer `main` y volver a fijar el release según `CLAUDE.md` `## Entrega`.
Después del merge: en `~/Proyectos/project-supervisor`, `orca plugin update` y `restart` de
`local.supervisar-orca`.
Comprobación: `test_catalogo.py` y `tests/supervisar-orca-copia.sh` → ok antes; después, hash
instalado = último release del catálogo y `estado` → exit 0.
Señal para volver atrás: tras `update` y `restart`, hash distinto, `estado` con exit ≠ 0 o el
plugin en error en `orca plugin list`.
Cómo deshacer: `git diff --binary <main previo> <main nuevo> | git apply -R --index`, `git commit -m "revert: <slug>"`, push, `update`, `restart` y
comprobar el hash previo.

## Riesgos
- Cambiar `estado` rompe el resumen del supervisor en vivo: la entrega lo comprueba.
- Escenarios con LLM varían: 3 muestras, aprueba con 2.
- Codex sin cuota hasta el 19/12: workers en Antigravity o `project-supervisor:ejecutor`.

## Prueba
Suites: `python3 -m unittest discover ai-native-sdlc/tests`, `python3 -m unittest discover
supervisar/tests`, `bash tests/supervisar-orca-copia.sh`, `bash tests/plugin.sh`; E83–E86 con 3
muestras; el `grep` de REQ-9; revisión de cierre contra el intent.
