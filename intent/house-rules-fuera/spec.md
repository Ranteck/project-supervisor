# Spec: house-rules fuera del monorepo (desde intent.md 2026-12-11)
Estado: aceptado · Fecha: 2026-12-11

## Requisitos
- REQ-1 MUST: `main` de `Ranteck/house-rules` tiene `HOUSE-RULES.md` y `AI-NATIVE-SDLC.md`, y su
  `main` de hoy (`8d4e299`, igual al `subtree split` de `house-rules/`) es ancestro: no se
  reescribe historia. Origen: Resultado esperado, "vuelve a ser el repo principal […] con
  `HOUSE-RULES.md` y `AI-NATIVE-SDLC.md`"; Restricciones, "No se pierde historial".
- REQ-2 MUST: `~/Proyectos/house-rules` es un clon de `Ranteck/house-rules` en `main`. Origen:
  Resultado esperado, "clonado en `~/Proyectos/house-rules`".
- REQ-3 MUST: en `~/.claude` y `~/.claude-personal`, `HOUSE-RULES.md` y `AI-NATIVE-SDLC.md` son
  symlinks a ese clon, con el mismo contenido que cargan hoy, y en ningún momento apuntan a un
  archivo inexistente. Origen: Resultado esperado, "Los enlaces […] apuntan a ese clon";
  Restricciones, "Las reglas nunca quedan sin cargar"; Fuera de alcance, "Cambiar el contenido".
- REQ-4 MUST: el monorepo no tiene `house-rules/` ni `ai-native-sdlc/AI-NATIVE-SDLC.md`, y
  `espejos.txt` no lista `house-rules`. Ese cambio se publica en `main` del monorepo antes de
  pushear cualquier commit nuevo a `Ranteck/house-rules`. Origen: Resultado esperado, "salen del
  monorepo; `house-rules` sale del workflow de espejos"; Restricciones, "antes de editar el repo
  suelto".
- REQ-5 MUST: el README de `Ranteck/house-rules` no dice que es espejo y presenta las dos reglas;
  su `install.sh` instala e importa las dos, con el mismo comportamiento que hoy tiene para
  `HOUSE-RULES.md` (rerunnable, no pisa un archivo real ni deja uno truncado). Origen: Resultado
  esperado, "se edita ahí", "dicen dónde vive cada cosa" y la viñeta de `Ranteck/ai-native-sdlc`
  (la regla tiene que poder instalarse desde GitHub).
- REQ-6 MUST: el README raíz del monorepo dice que las reglas viven en `Ranteck/house-rules` y
  cómo instalarlas, y ya no lista `house-rules` entre sus carpetas ni espejos; `tests/readme.sh`
  y `tests/espejos.sh` pasan sin depender de `house-rules/`. Origen: Resultado esperado, "El
  README raíz […] dice dónde vive cada cosa".
- REQ-7 MUST: quien llega a `Ranteck/ai-native-sdlc` desde GitHub tiene un camino de instalación
  que funciona. `install.sh` se borra: la skill y el hook `load-intent` ya los instala el plugin
  `project-supervisor`, y la regla, `Ranteck/house-rules`; ese script solo duplicaba ambos. El
  README remite a esos dos caminos, y las evals que asumían `install.sh` (`evals/run.sh`,
  `evals/perfil-test.sh`) se adaptan o se quitan con él. Origen: Resultado esperado, viñeta de
  `Ranteck/ai-native-sdlc` ("evalúa si `install.sh` sigue haciendo falta"); nota del supervisor
  en msg_c57ea984cf7d ("el spec puede quitarlo si ya no hace falta").
- REQ-8 SHOULD: el commit que suma `AI-NATIVE-SDLC.md` a `Ranteck/house-rules` cita su origen
  (ruta y commit del monorepo), porque su historial queda en el monorepo y en
  `Ranteck/ai-native-sdlc`. Origen: Restricciones, "No se pierde historial".

## Escenarios

### Repo principal (REQ-1, REQ-2, REQ-8)
- GIVEN `Ranteck/house-rules` en `8d4e299` WHEN se publica el cambio THEN `git merge-base
  --is-ancestor 8d4e299 origin/main` da 0 y `main` tiene los dos archivos.

### Reglas cargadas (REQ-3)
- GIVEN los cuatro symlinks apuntando al monorepo WHEN se cambian THEN `readlink -f` da rutas en
  `~/Proyectos/house-rules`, `cmp` contra el contenido anterior da igual, y una sesión nueva de
  cada perfil ve las dos reglas en contexto.

### Fuera del monorepo y de los espejos (REQ-4, REQ-6)
- GIVEN `main` del monorepo con el cambio WHEN corre el workflow de espejos THEN no toca
  `Ranteck/house-rules` y los otros seis espejos siguen sincronizados.
- GIVEN el monorepo WHEN corren `tests/readme.sh`, `tests/espejos.sh` y `tests/plugin.sh` THEN
  pasan.

### Instalación desde GitHub (REQ-5, REQ-7)
- GIVEN un perfil vacío (`CLAUDE_CONFIG_DIR` temporal) WHEN se corre el `install.sh` de
  `house-rules` dos veces THEN quedan los dos archivos y un solo import de cada uno en
  `CLAUDE.md`.
- GIVEN el README de `ai-native-sdlc` WHEN se siguen sus pasos THEN no referencia archivos que no
  existen en el repo.

## Fuera de alcance
El del intent: partir el marketplace o hacer de las reglas un plugin, y cambiar su contenido.

## Cambios
- 2026-12-11: aceptado (msg_de215e909a6c, a). Denis acepta que quien quiera solo `ai-native-sdlc`
  tenga que instalar el plugin `project-supervisor` entero; un marketplace aparte va en otro
  intent.
