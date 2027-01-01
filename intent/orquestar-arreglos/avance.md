# Avance: `orquestar-arreglos`

## 2026-12-31 · traspaso · sesión 1a1104c9-adb0-4c2b-b0ff-00bbe5b9d35f
Run `run_f44bedd72a52`, supervisor `run_1da32e39e141`. Alta mandada como `intent/intent.md` (arreglo sin intent propio; la enmienda va en `orquestar/intent/intent.md`). Nivel: foco.

**Hecho:** hallazgos del informe comprobados en los archivos; `plan.md` y `textos.md` en borrador (`29a0a0f7`). No se cambió ninguna regla ni agente. La rama sale de `9dbbd70d`, igual a `main` ese día; ahí ya está la fila de `explorador.md` en `intent/deuda.md`. Sin pushear.

**Preguntas a Denis, sin respuesta:**
- `msg_8471526b975f`: aprobar el plan y la enmienda del intent. Solo vale la opción exacta.
- `msg_565b0ce07687`: verificador en Haiku con control (recomendada) o en Sonnet. Con Sonnet cambian también `model` en `verificador.md`, su línea en `orquestar/tests/check.sh` (se declara en «Pruebas existentes que cambian» antes de aprobar), las tablas de `SKILL.md` y del README de `orquestar`, y el README raíz.
- `msg_c28b1b63562f`: aplicar el texto B1 en la regla 8.2, en el repo `house-rules`.

Las tres salieron sin gate: no hay tarea creada que frenen.

**Decisiones:**
- El control del verificador es el archivo que escribe el shell (`exit=`), probado a mano con un comando que pasa y otro que falla.
- El `CLAUDE.md` global no se toca: ya manda los checks al verificador.
- `check.sh` rechaza una familia seguida de un número: no enlazar la system card de Haiku en la skill ni en el README de `orquestar`.

**Descartes:**
- Puntajes de la web de Artificial Analysis: mi lectura de sus datos no cerraba; el plan usa los de las system cards.
- Las otras contradicciones de la tabla 3 del informe (workflow, herencia de `general-purpose`): Denis aprobó solo los cuatro cambios.

**Medición propia:** guiones y muestra en `.git/supervisar/consultas/orq-orquestar-arreglos-medir/` de la carpeta principal (local, no publicar; leen de `/tmp/oa-med`).

**Lo próximo:** con el plan aprobado, marcar `Estado: aceptado`, crear los pasos, traspasar a medium y despachar el worker en xhigh. Pedir turno al supervisor antes de tocar `main`; `fix/estado-permiso-archivado` también cambia `orquestador.md`.

## 2026-12-31 · encargo de Fable que se cruza con el plan
El supervisor avisó (`msg_e5dcbcce4229`) que Fable le pasó sus cinco cambios como aprobados (`msg_7e97520e5baa`; Denis: «Dale y pásale al supervisor»). El trabajo sigue acá y no se aplica nada todavía. Ese «Dale» no contesta las tres preguntas abiertas.

**Comparación con `textos.md`:**
- Cambios 1, 3, 4 y 5: mismo contenido; `textos.md` no cambia. El 1 y el 5 de acá suman los comandos exactos y el permiso de `curl` a una carpeta temporal.
- Cambio 2: se contradice con A5 y B1. Fable: corre los checks quien lanzó, y el `verificador` solo con salidas largas o varios en paralelo. Acá: siempre el `verificador` (`msg_1dcdf9ae3f05`, b). El supervisor le preguntó a Denis cuál vale.

**Si vale el de Fable:** se reescriben A5 (también el README y `orquestador.md`), la enmienda A7, las filas y metas de checks del plan; B1 no va, se retira `msg_c28b1b63562f`, y B2 pasa a proponer un texto. A6 (salida guardada) sirve en los dos casos. El plan cambiado se vuelve a presentar con `reemplaza a msg_8471526b975f`, aunque ya tenga una «a».
**Si vale la respuesta b:** el plan queda como está.

## 2026-12-31 · respuesta sobre la regla 8.2
`msg_c28b1b63562f`: «a) Sí, con el texto propuesto» (`msg_312220da41f2`, bot). Autoriza B1 tal cual está en `textos.md`; todavía sin aplicar.

**Por qué espera:** `msg_3bd0ead80219`, del supervisor, sigue abierta y le dice a Denis que hasta que conteste no se aplica nada. Con `a` (siempre al `verificador`) se aplica B1, sin volver a preguntar. Con `b` la 8.2 no se cambia y choca con esta respuesta: va una `pregunta:` de conflicto que `reemplaza a msg_c28b1b63562f`.

**Al aplicar B1:** repo `house-rules` (`main` limpia y al día con el remoto), `HOUSE-RULES.md:170-172`, en su propio commit y push. Vale enseguida para las sesiones nuevas de Claude. Las copias de Codex y Antigravity las genera `agent-sync`: regenerarlas y comprobar que traigan el texto nuevo.

**Siguen abiertas:** `msg_8471526b975f` (plan y enmienda) y `msg_565b0ce07687` (modelo del verificador).

## 2026-12-31 · la 8.2 espera la búsqueda
A `msg_3bd0ead80219` Denis contestó que antes se mire si sus investigaciones dicen algo (`msg_96fd14e62250`): no eligió opción. La búsqueda la hace un agente del supervisor, que pasa el resultado; acá no se repite. Hasta que Denis elija, no se aplica B1 ni A5 (`msg_9d49374f3f28`).

## 2026-12-31 · traspaso · sesión d16f6f41-b236-4ccd-ab3b-340ec5a58f28
Plan recién aceptado: se traspasa a medium.

**Respuestas (bot):** `msg_8471526b975f` a) plan y enmienda (`msg_633bbc2679ac`); `msg_565b0ce07687` a) Haiku con el control (`msg_bed6d87f4236`), así que el plan no cambia por eso.

**Pasos:** 1 `task_2faf3657bbab` · 2 `task_c6f2b0c3d578` · 3 `task_616ae08d837f` · 4 `task_7bad82b20099`. Ninguno despachado; sin workers.

**Freno:** el paso 1 tiene el gate `gate_fb51de2a8666` por `msg_3bd0ead80219` (quién corre los checks), pregunta del supervisor. La aprobación del plan llegó un minuto después de que Denis pidiera mirar antes sus investigaciones, pero no contesta esa pregunta, y el plan incluye A5. No se lanza el worker ni se aplica B1 hasta que elija.
- Con `a`: resolver el gate, despachar el paso 1 y aplicar B1 como dice la sección de la 8.2.
- Con `b`: ajustar plan y textos como dice «encargo de Fable», `pregunta:` que reemplaza a `msg_8471526b975f` y otra de conflicto que reemplaza a `msg_c28b1b63562f`; los pasos cuyo texto cambie se cancelan y se crean de nuevo.

## 2026-12-31 · comentario sobre el verificador · sesión nueva en medium
Run retomado y alta mandada (`msg_14fc872e0670`). Denis, sobre `msg_565b0ce07687` (`msg_4bdd65a9f09d`): «Y también agregarle observabilidad y trazabilidad». No autoriza nada por sí solo y cambia un texto aprobado, así que va como `pregunta:`.

**Mi lectura:** A6 deja la salida en `/tmp`, sin fecha ni commit: se pierde al reiniciar y no se sabe sobre qué versión se corrió. `traza` no registra lo que corre un subagente.

**Propuesta A6-bis, sin aplicar.** Reemplaza la regla nueva de A6 en `verificador.md`; el resto de A6 queda igual:

> - Guardá la salida de cada comando en un registro que queda en la carpeta local de git (no se commitea), sin tuberías que tapen el código de salida: `d=$(git rev-parse --path-format=absolute --git-common-dir)/verificaciones; mkdir -p "$d"; log=$(mktemp "$d/$(date +%Y%m%d-%H%M%S)-XXXX.log"); { echo "inicio=$(date -Is) sesion=$CLAUDE_CODE_SESSION_ID carpeta=$PWD commit=$(git rev-parse HEAD) sin_commitear=$(git status --porcelain | wc -l)"; echo '$ <comando>'; <comando>; echo "exit=$? fin=$(date -Is)"; } >"$log" 2>&1; echo "$log"`. Fuera de un repo, usá `log=$(mktemp)` y omití los datos de git.

Probado a mano en un repo descartable: `exit=` 0, 1, 2 y 7 correctos, en bash y en zsh, y `git status` no lo muestra. Falta probarlo con el agente, que tiene que copiar una línea más larga: entra en la tercera prueba del plan. Los registros no se borran solos.

**Descarte:** mostrarlo en Langfuse o en el panel es código nuevo en `traza` o en el plugin; sería un intent aparte.

**Preguntado:** `msg_82d06c0c03d2` (a: registro local, recomendada · b: además verlo en Langfuse o el panel, en otro trabajo · c: dejar el plan), con `gate_631d0928a308` en el paso 1.

## 2026-12-31 · informe sobre quién corre los checks
Llegó con `msg_345bf3b2f19e`: `.git/supervisar/consultas/quien-verifica-informe.md`, en la carpeta principal (local). Recomienda que corra los checks quien lanzó, con la salida guardada, y el `verificador` solo para salidas largas; certeza media. El supervisor le repreguntó a Denis (la pregunta nueva reemplaza a `msg_3bd0ead80219`; no tengo su id). `gate_fb51de2a8666` sigue abierto y se resuelve con esa respuesta.

**Qué cambia en el plan, comprobado en `textos.md` y `plan.md`; nada aplicado:**
- **Error en A6:** el comando guarda la ruta en `$log` y nunca la imprime, así que el agente no puede informarla. A6-bis ya lo arregla. Si Denis contesta `c` a `msg_82d06c0c03d2`, A6 igual necesita `; echo "$log"` al final.
- **Repetir la corrida (A5, `SKILL.md:84`):** «ni repitas la corrida» no deja salida si el registro falla. Propuesta para el final de esa regla: «No aceptes un «OK» sin registro. Si el registro falta, está cortado o no coincide con el informe, mandá a correr los checks otra vez.»
- **Meta de 90 %:** es optimista: la regla ya estaba en el `CLAUDE.md` global y el uso medido fue 0 de 66. Propuesta (criterio propio): más de la mitad; si no se llega, el paso siguiente es un control por código, en un trabajo aparte, no más texto.
- **Límite del registro:** la línea `$ <comando>` la escribe el modelo. Protege de un resumen equivocado, no de un agente que hace trampa.

**Con las respuestas:**
- Checks siempre al `verificador`: una sola `pregunta:` con los ajustes de repetición y meta (y la ruta, si fue `c`), porque cambian el plan aceptado; gate nuevo en el paso 1 antes de resolver el viejo. B1 se aplica como dice «respuesta sobre la regla 8.2».
- Checks a quien lanzó: vale «Con `b`» del traspaso, y esos ajustes entran en el plan que se vuelve a presentar. El informe agrega que habría que ajustar la línea «correr checks» del `CLAUDE.md` global: solo se propone.

## 2026-12-31 · repregunta sobre el registro
A `msg_82d06c0c03d2` Denis contestó (`msg_8e99a1cdebc8`): «A y b, registro, guardado en la PC, en trabajo aparte y verlo en langfuse. Posta tener métricas así se ve si hay que optimizar». Nombra dos opciones, así que no es válida: va `msg_3deda52eacd0`, que la reemplaza, con su pedido como opción a. Con `a`: A6-bis entra en este plan y Langfuse con métricas arranca con un `intent.md` nuevo, en otro trabajo.

## 2026-12-31 · la pregunta de los checks cambió de letras
Vigente: `msg_8abcd5296be1` (reemplaza a `msg_d31a515739d5`, que reemplazó a `msg_3bd0ead80219`), con `gate_c3723d4e6bec` en el paso 1; `gate_fb51de2a8666` quedó resuelto por reemplazo. **Las letras de las secciones anteriores ya no valen.** Segundo informe (local): `.git/supervisar/consultas/verifica-openai-anthropic-informe.md`.

- **`a` (recomendada): los corre alguien que no hizo el cambio,** es decir, quien lo lanzó o, si lo hizo él mismo, el `verificador`. Se reescriben A5 (con README y `orquestador.md`), A7, las filas y metas de checks del plan, B1 (8.2) y la línea de checks del `CLAUDE.md` global (B2, solo propuesta). Van en una sola `pregunta:` que reemplaza a `msg_8471526b975f` y a `msg_c28b1b63562f`, con los ajustes de repetición y meta. Los pasos cuyo texto cambie se cancelan y se crean de nuevo. A6 sirve igual.
- **`b`: siempre el `verificador`.** El plan queda como está y B1 se aplica tal cual; los ajustes de repetición y meta van en una `pregunta:`.
- En los dos casos quien implementa sigue corriendo sus pruebas: lo que no cuenta como verificación es su informe. Al encargar checks al `verificador`, pedir la suite completa y todas las fallas.

Sigue abierta también `msg_3deda52eacd0` (registro y Langfuse), con `gate_ec7d587ccdfb`.

## 2026-12-31 · decidido quién corre los checks
Denis contestó `a` a `msg_8abcd5296be1` (`msg_3fe040907401`, avisado en `msg_1246af030d16`): alguien que no hizo el cambio. Deja sin efecto la `b` de `msg_1dcdf9ae3f05`.

**Hecho:** `plan.md` y `textos.md` vuelven a borrador con A5, A6, A7, B1 y B2 reescritos, la regla para repetir una corrida y la meta nueva (80 % sobre un 65 % medido). La versión aceptada antes está en `1ab5b93a`. Nada aplicado.

**Preguntado:** `msg_8db9f3b741ae`, con `gate_49693159d96f` en el paso 1. Reemplaza a `msg_8471526b975f` y, en el texto de la 8.2, a `msg_c28b1b63562f`. Sigue abierta `msg_3deda52eacd0` (dónde queda el registro), con `gate_ec7d587ccdfb`.

**Cambios 1, 3, 4 y 5, sin separar:** ya están aprobados, pero tocan los mismos archivos que A5 y A6, comparten la enmienda A7 y son parte del paso 1. Adelantarlos obliga a cancelar ese paso y a correr dos veces las pruebas con sesiones reales.

**Con las dos respuestas:** completar el `msg_…` en A7 y la ubicación del registro en A5 y A6, marcar `Estado: aceptado`, cancelar y crear de nuevo los pasos 2 y 4 (cambió su texto) y despachar el paso 1 en xhigh. `main` lo tiene `estado-permiso-archivado`: pedir turno antes de integrar.

## 2026-12-31 · decidido el registro
Denis contestó `a` a `msg_3deda52eacd0` (`msg_66122168c1d0`): registro local ahora y Langfuse con métricas en otro trabajo. `gate_ec7d587ccdfb` resuelto.

- **A5 y A6:** el registro queda en `verificaciones/` de la carpeta local de git. Comando definitivo probado desde el texto, en bash y zsh, con un comando que pasa y otro que falla. Es la opción que `textos.md` ya describía para esta respuesta, así que no cambia lo que se pregunta en `msg_8db9f3b741ae`.
- **Langfuse:** intent en borrador en `intent/metricas-de-verificacion/`, para el backlog. Falta que Denis lo acepte; se le muestra con este trabajo ya en `main`, porque depende del formato del registro.

**Falta una sola respuesta:** `msg_8db9f3b741ae` (`gate_49693159d96f`). Con `a`, seguir «Con las dos respuestas» de la sección anterior.

## 2026-12-31 · plan aceptado y paso 1 sin cuota
Denis aprobó el plan y los textos, con B1 y B2: `a` a `msg_8db9f3b741ae` (`msg_00ed4c3ffb71`). `gate_49693159d96f` resuelto; no quedan gates.

**Pasos:** 1 `task_2faf3657bbab` · 2 `task_62a844bda7bc` · 3 `task_616ae08d837f` · 4 `task_f3a1c7e0484e`. Los viejos 2 y 4 se cancelaron porque cambió su texto. Sin traspaso: esta sesión ya es la de medium.

**Paso 1 sin lanzar:** `repartir` salió con `sin_cuota` (Claude personal 23 % de la ventana de 5 horas, mínimo 24 %; las otras bolsas tampoco). No va al subagente `ejecutor`: las sesiones de prueba gastan la misma bolsa y el encargo pide xhigh. Brief: `.git/supervisar/consultas/brief-orquestar-arreglos-1.md`. Programado para la 01:14 en esta sesión (se pierde si se cierra); aviso a Denis en `msg_5e481d0f0531`.

## 2027-01-01 · paso 1 despachado
01:14, renovada la cuota: worker `ctx_3694db780cf7` (Claude personal, Sonnet 5.6 en xhigh, `term_fd0f334a-0fd9-424f-8de4-1d9274a509a0`), en este worktree. `msg_5e481d0f0531` retirada. Mientras trabaja, acá no se edita nada más. Al recibir su `worker_done`: paso 2.

## 2027-01-01 · paso 1 aceptado, paso 2 en curso
**Entrega:** `4e6a8e57`, igual palabra por palabra a `textos.md`. Casos con sesiones reales, antes → después: índice 0 → 3, citas 0 → 3, checks de un cambio ajeno 3 → 3, de uno propio 2 → 3, registro 0 → 3. Revisado en las transcripciones. Evidencia local en `.git/supervisar/consultas/orq-orquestar-arreglos-pruebas/`; sus sesiones (`sesiones.txt`) quedan fuera de la medición posterior.

**Checks corridos por el orquestador sobre ese commit:** `check.sh`, `tests/readme.sh` y `tests/plugin.sh`, los tres con `exit=0`; registros en `.git/verificaciones/`. Tres registros con `exit=127` de las 02:10 son un error del bucle que los lanzó, no de las suites.

**`/code-review medium`:** cuatro importantes y cinco menores. Los importantes están reproducidos, salvo `aislado` (leído, no ejecutado): el comando del registro anota `exit=0` con un check en rojo dentro de una tubería o de una cadena con `;`, se rompe con comillas simples, no corre si la carpeta de git es de solo lectura, y la regla no pide comprobar en qué carpeta se corrió. Correcciones sin aplicar: `.git/supervisar/consultas/orq-orquestar-arreglos-correcciones.md`. Cambian texto aprobado, así que necesitan el OK de Denis. Falta cargarlos con `hallazgo` cuando esté su desenlace.

**Lo próximo:** concilio a las 03:13 (Codex renueva a las 03:09; Antigravity, el 3 de enero, así que lo reemplaza Claude) sobre el diff y las correcciones; una sola `pregunta:` con todo; worker que aplica; suites; revisión de integridad.

## 2027-01-01 · concilio y correcciones
Codex (`ctx_14f1c52aa344`, GPT-6.2 Sol) y Claude (`ctx_8be98705851d`, Sonnet 5.6, en lugar de Antigravity por cuota): los dos «aprobado con cambios». **Veredicto del concilio: aprobado con cambios**, los de `correcciones.md`, que junta también los del `/code-review`. Comando final probado en 56 casos (bash y zsh; repo normal, de solo lectura, sin commits y sin repo), todos bien.

**Preguntado:** `msg_f0af48ebf1bf`, con `gate_a60687918120` en el paso 2 (`task_62a844bda7bc`). Con `a`: marcar `correcciones.md` aceptado, cargar los hallazgos (`agente:aa2dddd6a6cca1887` y los dos dispatch), despachar un worker en xhigh «arreglo paso 2» con `--parent` del paso 2, revisar, suites e integridad.

**Turno de `main`:** nuestro desde `msg_0732852be20c` (`main` en `fd2a6490`). Traída a la rama sin conflictos antes de aplicar las correcciones. Falta la respuesta a `msg_f0af48ebf1bf`. Al soltar `main`, avisar al supervisor con el `cierre:`.

## 2027-01-01 · traspaso · sesión 43f2bdea-9601-4779-b59e-6a95ab2510e3
Por contexto (30 %), con un worker trabajando.

**Aprobado:** `a` a `msg_f0af48ebf1bf` (`msg_67b1b1375145`): `correcciones.md` C1 a C6, la línea de `segundo-plano.md` y los riesgos. Gate resuelto; no queda ninguno abierto ni preguntas a Denis.

**Hallazgos cargados:** `/code-review` en `r_8980d2dcdcc2` y concilio en `r_ee6f80128470`, con su desenlace ya decidido. Si una corrección no se aplica como dice, `hallazgo cambio`.

**En curso:** «arreglo paso 2», `ctx_badd7566b58f` (`task_94617e7367ea`, `term_4b4868f5-a4e2-4982-89ee-be8263eaed94`), Sonnet 5.6 en xhigh, en este worktree. Brief: `.git/supervisar/consultas/brief-orquestar-arreglos-2.md`. Hasta su `worker_done` no se edita acá otra cosa que este archivo.

**Lo próximo, en orden:**
1. Con la entrega: leer el diff completo, comparar palabra por palabra con `correcciones.md` y comprobar que el bloque de C1 sea idéntico en los dos archivos.
2. Traer `main`: ya está libre en `7604357a` (`msg_bcf0b1c9bdb3`) y el turno es nuestro. Hacerlo cuando el worker termine, no antes: comparte este worktree.
3. Correr las tres suites con el registro nuevo (las corre el orquestador: el cambio lo hizo un worker). De a una y con carga menor que 16: lo pide el encargo; `plugin.sh` tarda 17 minutos. El guion `/tmp/oa-suites.sh` usa el comando viejo.
4. Paso 3 (`intent/deuda.md`: sacar la fila de `explorador.md`, sumar la medición posterior, sin contar `sesiones.txt`). Después `/pr-review-toolkit:review-pr tests errors comments types`, `pruebas.py mirar`, integridad (Codex: 78 % de 5 horas y 92 % semanal a las 03:40) y prueba final.
5. Paso 4: `freno`, integrar, B1 en `house-rules`, B2 en los dotfiles, `agent-sync`; avisar al supervisor que `main` queda libre.
6. Ya en `main`: mostrarle a Denis `intent/metricas-de-verificacion/intent.md`, en borrador.

**Avisado a Denis:** en las pruebas del paso 1 una sesión intentó lanzar un worker en el Orca real; falló y solo quedó una reserva anulada.

**Aprendido:** en zsh una variable con un comando y sus argumentos no se separa en palabras: usar una función o `bash`.

## 2027-01-01 · correcciones aceptadas
Sesión nueva, mismo run (alta `msg_532774cf1501`). Entrega `bbbc854e`: diff leído completo, igual a `correcciones.md`; el bloque de C1 es idéntico en los tres archivos (comparado por código).

**Prueba de las correcciones:** casos 3 y 4, 3 de 3. El de comillas simples cumple lo que pide `correcciones.md` (bloque entero y `exit=` real) en 3 de 3; el worker contó 2 porque midió además que el comando fuera idéntico. En `correccion-comillas-3` el `verificador` cambió los `;` de adentro de las comillas por saltos de línea y lo avisó en su informe.

**Riesgo que queda, menor:** «sin `;`» se puede leer como si incluyera lo que va entre comillas. No se toca el texto aprobado: el registro muestra el comando que corrió y §5 manda compararlo. Si se repite en el uso real, aclarar «fuera de las comillas».

## 2027-01-01 · suites, revisión de cierre y paso 3
**Suites** sobre `4c041566` (correcciones y `main` ya traída), corridas por el orquestador con el registro nuevo: `check.sh`, `tests/readme.sh` y `tests/plugin.sh`, `exit=0` las tres.

**`/pr-review-toolkit`** (`tests errors comments`; sin `types`, porque no hay tipos), hallazgos en `r_fb615af5a458`, ninguno crítico:
- Aplicado: ninguna prueba cubría el bloque duplicado del registro. `210c11c9` lo agrega a `orquestar/tests/check.sh`; comprobado con cuatro mutaciones propias. Solo suma chequeos. Falta verlo en `dash`, que usa el CI.
- Riesgo: un cambio sin commitear que se edita después del check no se nota en el registro; §5 manda repetirlo.
- Descartados: la enmienda del intent nombra la tabla alineada con `repartir`, y A3 se aprobó palabra por palabra; README:8 habla de archivos y logs, no del diff; archivar mueve una carpeta, no es un cambio que alguien pueda dar por bueno.

**Paso 3:** `intent/deuda.md` sin la fila de `explorador.md` y con la medición posterior.

## 2027-01-01 · integridad, pasada 1
`i_40ed3bf34d41` sobre `bdf69470`, como suelto con `--pedido msg_d54e8c68941f` (sin `intent.md` propio, `--intent` da `intent_invalido`): sirve al objetivo, nada frena, uno para arreglar antes de integrar y dos menores. El primero está reproducido: con el comando vacío el registro anota `exit=0`.

**Preguntado:** `msg_a8357b7ab1b3`, con `gate_2062a9821053` en el paso 2: `correcciones-2.md`, D1 a D4. Con `a`: marcarlo aceptado, cargar los hallazgos (`integridad:i_40ed3bf34d41`; los dos riesgos de `r_fb615af5a458` y el menor que pasan a aplicados, con `hallazgo cambio`), worker en xhigh, revisar, suites, pasada 2 y prueba final.

**Aprobado:** `a` a `msg_a8357b7ab1b3` (`msg_69c20f8fe817`): D1 a D4 y el riesgo. Gate resuelto y hallazgos cargados. El CI de la rama pasó sobre `bdf69470` (53105126279), con el chequeo nuevo del registro. Sigue el worker «arreglo paso 2: D1 a D4», en este worktree; brief en `.git/supervisar/consultas/brief-orquestar-arreglos-4.md`. Hasta su `worker_done` acá no se edita nada.

## 2027-01-01 · D1 a D4 aceptados
Entrega `90121651` (`ctx_56e6b9a9d3fc`): diff leído completo, igual a `correcciones-2.md`, más el caso del comando vacío en `check.sh`, que falla con el bloque anterior. Comillas simples: 3 de 3, leído en los registros. Siguen las suites, la pasada 2 de integridad (`--pedido` con un mensaje que suma `msg_a8357b7ab1b3`) y la prueba final.

## 2027-01-01 · paso 2 aceptado
**Suites** sobre `323bfed2`, corridas por el orquestador con el registro: `check.sh`, `tests/readme.sh` y `tests/plugin.sh`, `exit=0` las tres.
**Integridad, pasada 2** (`i_cc6ba097efe1`, `--pedido msg_db5234016d9b`): código correcto, sirve al objetivo, nada para arreglar. Un menor como riesgo: un comando hecho solo de espacios anota `exit=0`.
**Sigue:** prueba final sobre el commit que trae esta sección, en el worktree `orquestar-final`. Con `aprueba`, paso 4.
