# Correcciones después de la revisión de integridad
Estado: aceptado · 2027-01-01 · Denis, `msg_a8357b7ab1b3` (a) · se aplican sobre `bdf69470` · acompaña a `correcciones.md`

Salen de integridad (`i_40ed3bf34d41`), de la revisión de cierre (`r_fb615af5a458`) y de la prueba de C1. No cambian quién corre los checks.

## D1. Un registro que dice `exit=0` sin haber corrido nada
Si la shell no puede crear archivos temporales (disco lleno, carpeta sin permiso), el comando queda vacío y el registro anota
`exit=0`. Reproducido en zsh con `false`. En el bloque de `orquestar/agents/verificador.md` y de `orquestar/skills/orquestar/SKILL.md`:

- Antes: `bash -e -o pipefail -c "$cmd"`
- Después: `bash -e -o pipefail -c "${cmd:?vacío}"`

Con el comando vacío, el registro queda sin `exit=` y §5 ya manda repetirlo. Probado en bash y zsh: `true`, `false`, una tubería
y comillas simples dan lo mismo que antes.

## D2. Los `;` de adentro de las comillas
En 1 de 3 pruebas el `verificador` reescribió un comando para sacarle los `;` que iban entre comillas. En los mismos dos archivos:

- Antes: ``sin `;`, `&&`, `||` ni `&` ``
- Después: ``sin `;`, `&&`, `||` ni `&` fuera de comillas``

## D3. Quién sigue cuando falla la verificación de un cambio propio (`orquestar/README.md`)
- Antes: `si vuelve a fallar, lo hace Opus.`
- Después: `si vuelve a fallar, lo hace Opus, salvo los checks de un cambio suyo: te avisa.`

## D4. De qué prueba sale la cifra (`orquestar/README.md`)
- Antes: `Con subagentes Sonnet el puntaje quedó casi igual y con Haiku bajó.`
- Después: `En su prueba de búsqueda de defectos, con subagentes Sonnet el puntaje quedó casi igual y con Haiku bajó.`

## Prueba
`orquestar/tests/check.sh` suma el caso del comando vacío, que no puede anotar `exit=0`. El caso de las comillas se repite 3 veces con
sesiones reales: pasa si el comando del registro es idéntico al pedido, 3 de 3. Después, las tres suites y otra pasada de integridad.

## Riesgo que propongo aceptar
Si falla `git status`, el registro dice `sin_commitear=0`. Fuera de un repo se distingue por `commit=ninguno`; con el índice de git
dañado, no.
