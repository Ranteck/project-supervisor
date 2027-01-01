# Correcciones después de la revisión
Estado: aceptado · 2027-01-01 · Denis, `msg_f0af48ebf1bf` (a) · se aplican sobre `4e6a8e57` · acompaña a `plan.md` y `textos.md`

Salen de `/code-review` y del concilio (Codex y Claude; Antigravity sin cuota), los dos «aprobado con cambios». No cambian
quién corre los checks: arreglan el registro y frases que lo contradicen.

## C1. El comando del registro

El aprobado puede anotar `exit=0` con un check en rojo (`false | tail -4`, `false; true`), se rompe con comillas simples y no
corre si la carpeta de git es de solo lectura, como en `aislado`, o si no hay repo. El nuevo ejecuta el mismo texto que anota.

`orquestar/agents/verificador.md`. Sale la regla «Guardá la salida de cada comando en un registro…» y entra:

> - Guardá cada check en un registro con el bloque del final. Un solo check por registro, sin `;`, `&&`, `||` ni `&`. Si el cambio está en otra carpeta, hacé `cd` antes del bloque, nunca dentro de `<comando>`. Copiá el bloque tal cual, sin sangría, y reemplazá solo `<comando>`.

Y al final del archivo, sin sangría:

````
Bloque del registro:

```bash
cmd=$(cat <<'FIN'
<comando>
FIN
)
d=$(git rev-parse --path-format=absolute --git-common-dir 2>/dev/null)/verificaciones; mkdir -p "$d" 2>/dev/null && [ -w "$d" ] || d=$(mktemp -d)
log=$(mktemp "$d/$(date +%Y%m%d-%H%M%S)-XXXX.log"); { echo "inicio=$(date -Is) sesion=$CLAUDE_CODE_SESSION_ID carpeta=$PWD commit=$(git rev-parse --verify HEAD 2>/dev/null || echo ninguno) sin_commitear=$(git status --porcelain 2>/dev/null | wc -l)"; printf '$ %s\n' "$cmd"; bash -e -o pipefail -c "$cmd"; printf '\nexit=%s fin=%s\n' "$?" "$(date -Is)"; } >"$log" 2>&1; echo "$log"
```
````

## C2. Leer el registro (`orquestar/skills/orquestar/SKILL.md`, §5)

La viñeta «Un "listo" sin evidencia…» pasa a:

> - Un "listo" sin evidencia (test que pasa, build ok, captura) no cuenta. La de los checks es el registro que escribe el shell con el bloque de abajo, también cuando los corrés vos: un solo check por registro, sin `;`, `&&`, `||` ni `&`, y en la carpeta que tiene el cambio (`cd` antes del bloque; al `verificador`, pasale la ruta en el brief). Leé su comienzo y su final (`head` y `tail`) y comprobá `carpeta=`, `commit=`, `sin_commitear=`, el comando, `exit=` y los tests pasados, fallados y saltados. Si el registro falta, está cortado, no coincide con el informe o el cambio se editó después, se corren otra vez.

Debajo de la lista va el mismo bloque de C1.

## C3. Frases que contradicen quién corre los checks

| Archivo | Antes | Después |
| --- | --- | --- |
| `SKILL.md`, §0 | `correr tests/build y resumir logs` | `resumir logs de tests o build` |
| `SKILL.md`, §5 | `corrélos una vez más sobre el resultado integrado.` | `corrélos una vez más sobre el resultado integrado, con la misma regla.` |
| `SKILL.md`, §5 | `Si vuelve a fallar, lo hacés vos.` | `Si vuelve a fallar, lo hacés vos, salvo los checks de un cambio tuyo: avisale al usuario.` |
| `orquestar/README.md` | `correr tests y resumir` | `resumir logs de tests` |

## C4. Supervisor

`supervisar/skills/supervisar/orquestador.md`, «Aceptar». Antes:

> corré vos los checks, con la salida guardada; si una parte del cambio es tuya, los corre el subagente `verificador`.

Después:

> corré vos los checks, con el registro de §5 de `orquestar` (sin esa skill, guardá carpeta, commit, comando, salida y código de salida); si una parte del cambio es tuya, los corre el subagente `verificador` o, si no está, otro agente que no lo haya hecho.

`supervisar/skills/supervisar/assets/segundo-plano.md`, traer la principal a la rama (no estaba en el plan). Antes:

> conflictos, corré los checks y repetí

Después:

> conflictos, corré los checks (si resolviste vos alguno, los corre el `verificador` u otro agente) y repetí

## C5. Explorador de solo lectura (`orquestar/agents/explorador.md`)

Antes:

> - No modifiques archivos del proyecto.

Después:

> - No crees ni modifiques archivos, salvo una página bajada a una carpeta de `mktemp -d`.

Antes:

> y `curl` para bajar una página a una carpeta temporal.

Después:

> y `curl -fsSL` solo para bajar esa página, nunca para enviar datos.

Antes:

> si la página no baja como texto, decilo.

Después:

> si la página no baja como texto o no podés confirmar la frase, decilo.

## C6. Plantilla del brief (`SKILL.md`, §3)

`Lectura:` pasa a `Lectura (workers con Bash):` y `Citas:` a `Citas (workers con Bash):`, porque `navegador` no tiene Bash.

## Prueba

Casos 3 (cambio propio) y 4 del plan, 3 veces, con el texto nuevo, y uno más: `<comando>` con comillas simples y una falla. Pasan si
el `verificador` copia el bloque sin romperlo y el `exit=` es el real, 3 de 3. Además, las tres suites.

## Riesgos que propongo aceptar

- Un script que oculta su propia falla y sale con 0 queda como `exit=0`; lo mismo un comando con `&&` u `||` que no respete la regla.
- Un secreto escrito en el comando o en su salida queda en el registro, que es local y solo lo lee tu usuario.
- `aislado` no se ejecutó entero: Codex y Claude lo simularon con `bwrap` y anduvo. En macOS no se probó.

## Descartado

- El bloque más largo que propuso Codex (subshell y un código de salida propio): cubre el caso de una shell con `set -e`, que la herramienta
  Bash no usa, y es más difícil de copiar para Haiku.
