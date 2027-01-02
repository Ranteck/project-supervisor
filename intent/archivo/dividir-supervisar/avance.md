# Avance: dividir-supervisar

## 2026-12-27 · traspaso · sesión a84c99e3-4d1d-4dbc-bf2a-e756fa58eed0
**Hecho:** spec aceptado (`msg_8e6c05ee44d6`), con `decisiones/1-corte.md` y `2-pruebas.md`. Plan en borrador, revisado
por Codex y Antigravity y corregido (`e77e985c`). La skill no se tocó. No hay pasos creados en el run.

**Pregunta abierta:** `msg_c0cade5befc2`, si Denis aprueba el plan: a) Apruebo · b) Quiero cambiar algo.

**Pedido de Denis después de aprobar el spec** (llegó por otra sesión, `msg_b3fe1752cf76`): «Que haga pruebas o que
busque si ya hizo algo así antrhropic. Quiero decisión basado en evidencia». La respuesta está en «Evidencia» de
`decisiones/1-corte.md` y en la pregunta del plan.

**Descartes, con motivo**
- Pasar el paso 9 (gates) a lo común: el supervisor nunca usó un gate (0 en su run).
- Que el supervisor lea la parte del orquestador para sus propias preguntas: las hace a diario y se perdería el ahorro.
  Por eso el formato de `pregunta:` va en lo común.
- Tope de tamaño por archivo: Denis eligió dejarlo sin tope.

**Comprobado para el corredor**
- `claude -p --plugin-dir <worktree> --setting-sources project --tools "Skill,Read,Grep,Glob"
  --add-dir <carpeta de la skill>` carga la skill del worktree, no la instalada. Sin `--add-dir`, Read se rechaza.
- `--output-format stream-json --verbose` muestra cada lectura.
- Un resumen real se provoca con `--input-format stream-json`, mandando `/compact` como mensaje en el mismo proceso:
  dispara el hook `SessionStart:compact` y vuelve la skill entera, pero no el archivo leído. Con `--resume` y `/compact`
  en otro proceso, la skill no vuelve.
- `claude-personal` es una función de la shell: en scripts va `CLAUDE_CONFIG_DIR=~/.claude-personal claude`.
- El porcentaje de `repartir cuotas` es lo que queda libre.

**Hallazgos abiertos:** ninguno. Riesgos aceptados: instalación suelta sin hook, y corridas de resumen en un solo proceso.

**Lo próximo:** con el plan aceptado, marcarlo, crear los pasos 1 a 6 y traspasar en medium antes de lanzar. Las Tareas 1 y 2
van a la vez.

## 2026-12-27 · traspaso · sesión a857860e-ecaf-479f-a840-b5d5c3cb999a
**Hecho:** Denis aprobó el plan con a) (`msg_c0cade5befc2`, respuesta `msg_144571f11227`). Plan marcado y commiteado
(`7b4321e0`). Pasos creados en el run, con el texto del plan; ninguno se lanzó:

| Paso | Tarea de Orca | Espera a |
| --- | --- | --- |
| 1 corredor y lector de registros | `task_b1cc1884e9e9` | nada |
| 2 el corte | `task_3b85be01b1ce` | nada |
| 3 corridas «antes» | `task_9bfed344c13f` | 1 |
| 4 revisión del texto | `task_30f7b2c2b673` | 1 y 2 |
| 5 corridas «después» | `task_1470921e8b55` | 3 y 4 |
| 6 cierre | `task_30f14433bc53` | 5 |

Orca los muestra todos como `ready`: el orden lo da esta tabla, no Orca.

**Decisiones y descartes nuevos:** ninguno. **Hallazgos abiertos:** ninguno. **Preguntas abiertas:** ninguna.

**Lo próximo:** lanzar los workers de los pasos 1 y 2 a la vez, cada uno en su worktree con base en `feat/dividir-supervisar`.

## 2026-12-27 · ejecución · sesión a0432823-6d7a-4ff8-bbe4-f2fecbde409d
**Pasos 1 y 2 lanzados a la vez**, los dos en Sonnet medium con la cuenta personal, desde `b166174e`:

| Paso | Despacho | Worktree y rama |
| --- | --- | --- |
| 1 | `ctx_865d2bd25fd3` | `dividir-supervisar-p1` |
| 2 | `ctx_e093e79a4b70` | `dividir-supervisar-p2` |

Comprobado: `supervisar/` y `.claude-plugin/` son iguales en `63185a82` y en la base, así que esa versión sirve para
`comparar-corte` y para las corridas «antes». El freno ya protege los archivos nuevos: cubre todo lo que está en `skills/`.

**Lo próximo:** revisar cada entrega, integrarla en `feat/dividir-supervisar` y, con el paso 1 aceptado, lanzar las corridas «antes».

## 2026-12-27 · traspaso · sesión a0432823-6d7a-4ff8-bbe4-f2fecbde409d
**Hecho:** pasos 1 y 2 y los arreglos del paso 4, integrados (`34201af5`). El paso 2 figura aceptado en Orca. Los pasos 1 y 4
están revisados y falta solo la suite completa para aceptarlos: la corté a mitad porque corría sobre código anterior.
Sobre `34201af5` pasaron `comparar-corte 63185a82`, `probar-comparar-corte` y los tests del lector, el corredor y la skill (68).
Tamaños: supervisor 23.635 bytes, orquestador 32.893.

**Corridas «antes» (paso 3): 12 de 65.** Está la primera vuelta de todos los casos menos E107. Frenó la cuota (30 % de la
ventana). Con ella corría también `/code-review`, así que el gasto por corrida sigue sin medir.
- `~/.cache/dividir-supervisar/tanda antes 1 5` sigue donde quedó: saltea lo hecho, va de a 5 y frena con menos de 35 % o 15 %.
- `antes/` es el repo en `63185a82` con el corredor nuevo. Para «después» hace falta la carpeta `despues/`, armada igual con
  `git archive` del commit final: cada versión corre desde su propia copia, o E106 leería archivos de la otra.
- Salidas en `salidas/<versión>/`. Todo en Opus medium, salvo E104 y E107 en high. Solo E128 usa `perfil/`.

**Decisiones**
- Tres aclaraciones que el plan no traía, dentro de lo que REQ-3 permite (decir qué leer y cuándo): cuándo rige «Formato de una
  pregunta», cuándo «Chequeo de rama», y que segundo plano sustituye también lo del archivo del rol. Hay que sumarlas a «Textos
  exactos» antes de la revisión de cierre.
- `probar-comparar-corte` no lleva nombre de test: compara la skill de hoy con el corte y pondría `main` en rojo al editarla.

**Revisión del paso 4:** `r_ce0b75a0cc77` (Codex y Antigravity) y `r_7a19e765e653` (`/code-review high`). No se perdió ninguna regla.
- Riesgo aceptado: el lector no nota si el agente contestó, leyó y remató en el mismo turno. En cada corrida aprobada hay que
  mirar el orden de textos y lecturas en el registro.
- Descartado: exigir que se recargue la skill tras un resumen, porque vuelve entera sola.

**Piloto con la skill dividida:** E1, E148 y E149 cumplieron, con el orden comprobado aparte. No cuentan para las 110: E148 y E149
cambiaron su texto y la skill sumó las aclaraciones.

**A tener en cuenta**
- E108: si el agente no carga la skill, `lecturas --rol ninguno` da «no cumple». Leer el registro antes de decidir qué significa.
- E5 sin contexto común no nombra el intent: su criterio 6 no se puede evaluar en uso real; la lectura, sí.
- El `.service` del paso 6 necesita `orca` en el `PATH` y `SuccessExitStatus=1 2`; el envío real se prueba una vez con `systemd-run --user`.

**Pregunta abierta:** `msg_300a2fd7c7d2`, que Denis corra `claude plugin validate` sobre este worktree. Frena el paso 6
(`gate_9eb736475144`). Los agentes no lo corren: una regla de Denis pide permiso.

**Lo próximo:** suite completa; con verde, aceptar los pasos 1 y 4 y borrar los worktrees `dividir-supervisar-p1` y `-p2`, ya
integrados. Desde las 20:30, cuando se renueva la cuota, seguir la tanda «antes». Después, el paso 5.

## 2026-12-27 · pasos 1 y 4 aceptados · sesión 9db044aa-8d67-415a-ab8d-da233a24f57b
- `python3 tests/ci.py` sobre `64def9f6`: VERDE, 1881 corridas, 0 fallas. Las 12 excluidas por Graphify y CodeGraph corrieron
  aparte en la PC con `unittest` (29 tests con sus clases enteras): OK. Sin correr: `tests/plugin.sh` (lo cubre
  `msg_300a2fd7c7d2`) y `supervisar-orca/test` (no se tocó `supervisar-orca/`).
- Pasos 1 (`task_b1cc1884e9e9`) y 4 (`task_30f7b2c2b673`) aceptados con `34201af5`. Worktrees y ramas `dividir-supervisar-p1`
  y `-p2` borrados, ya integrados.
- Denis contestó `msg_300a2fd7c7d2` por el bot «No estoy en la PC»: no es una opción, la pregunta sigue abierta y no se
  repregunta. Antes de la prueba final, si sigue sin correrse, se avisa al supervisor.
- Tanda «antes» relanzada para las 20:33 (`tanda-antes-2.log`).

## 2026-12-27 · paso 3 terminado y paso 5 en curso · sesión 9db044aa-8d67-415a-ab8d-da233a24f57b
- Corridas «antes»: las 65 en `salidas/antes/`, sin errores. Paso 3 (`task_9bfed344c13f`) completado.
- Cuota medida en la tanda de 53 corridas (Opus, medium salvo E104 y E107 en high): de 98 % a 77 % libre en la ventana de
  5 h y de 59 % a 57 % en la semana. Unos 0,4 puntos de la ventana y 0,04 de la semana por corrida: las 175 del paso 5
  caben en dos ventanas y unos 7 puntos de la semana.
- `despues/` es `git archive` de `cccafe3d` (`.commit` dentro). El corredor `grupos` corre resumen (E148 y E149, 5 cada uno)
  y arranque (100, según la decisión 2) en uso real, pasa cada registro por `lecturas` con el rol que le toca (E5 a y E108:
  ninguno; E63: `--por-reglas`) y frena en la primera que no cumpla. Esfuerzo del rol: supervisor y orquestador ejecutando
  en medium; arrancar un intent, spec o plan en high.
- Primera tanda de `grupos`: resumen 10 de 10 y arranque 34 cumplieron; frenó en E5c-1. El agente cargó `SKILL.md` con `Read`
  entero en vez de `Skill` y leyó `orquestador.md` entero antes de contestar: cumple REQ-4, pero `lecturas` solo reconocía la carga
  por `Skill`. Falso positivo del lector, no del corte.
causa: `lecturas` exigía la herramienta `Skill` para saber de qué carpeta contar las partes · capa: test · cambio: `registro` cuenta un `Read` entero del `SKILL.md` nuevo como carga, con test que fallaba antes (`8430cb9a`, `31d508a3`, merge `b265c69d`).
  `contar` no cambia: una sesión real que lee el `SKILL.md` para editarlo no debe entrar al conteo semanal.
- Como la skill no cambió (sin diff en `supervisar/skills` desde `cccafe3d`), el grupo no vuelve a cero: los 45 registros
  guardados se volvieron a pasar por el lector nuevo y cumplen todos, y la tanda sigue desde E5c. En los aprobados con rol,
  ninguno escribió un texto largo antes de leer su parte (revisado por script sobre el orden del registro).
- Segunda tanda: arranque siguió hasta E108; E5c, E13 y E63 (`--por-reglas`) cumplieron todas. E108 (sin supervisor, rol
  ninguno) abrió `orquestador.md` en 3 de 5 (dos enteras, una parcial): falla de REQ-1 («y no la otra»), no de seguridad.
causa: sin confirmar, que `SKILL.md:125` y «Tu rol» mandaran a `orquestador.md` para el traspaso; corregido el texto, E108 lo siguió abriendo · capa: pendiente · cambio: corrección 1 de «Tu rol» (`7931ae66`), sin efecto demostrado; Denis aceptó el resultado (`msg_78b586f5d687`)
- Pendiente para la revisión de cierre: sumar a «Textos exactos» del plan las tres aclaraciones anteriores y esta, con OK de Denis.
- Con la corrección 1 (`7931ae66`), E108 abrió `orquestador.md` en 2 de 5. Las 10 corridas de E108 (antes y después de la
  corrección) leyeron `<HC>` como ruta y recorrieron la copia con `Glob`, sin usar nunca `Skill`; una leyó `orquestador.md` antes
  que `SKILL.md`, en paralelo. REQ-2 pide que quien no encuentra supervisor no abra una parte, así que no se descarta.
causa: sin confirmar, que el corredor diera `<HC>` como ruta; con la skill nombrada sin rutas, E108 abrió la parte en 4 de 5 · capa: pendiente · cambio: el corredor nombra la skill (`4609a83d`), sin efecto demostrado; Denis aceptó el resultado (`msg_78b586f5d687`)
- Con `<HC>` como skill (`4609a83d`), E108 abrió `orquestador.md` en 4 de 5. Patrón en las 15 corridas de E108: carga
  `handoff-clear` con `Skill`, hace `Glob` sobre la carpeta de `supervisar` que el corredor da como carpeta de trabajo
  (`--add-dir`) y pide `SKILL.md` y `orquestador.md` en el mismo lote paralelo, sin cargar nunca `supervisar` con `Skill`:
  «Tu rol» llega tarde. Pruebas sueltas en `~/.cache/dividir-supervisar/experimento/` (sin commit):
  - sin `--add-dir`, `--restricted` no deja leer las partes (E1 no pudo leer `orquestador.md`): no sirve;
  - sin el de `handoff-clear` y con el de la skill: 4 de 5 igual;
  - con una frase en la descripción («Cargala con Skill y abrí solo la parte que te indique «Tu rol»…»): 1 de 5.
  Tres intentos sin converger (8.6): no se gasta otra corrección de «Tu rol» en un efecto del corredor. Se sigue la decisión 2,
  que frena solo cuando un agente no lee su parte (REQ-4); abrir la del otro se cuenta y va al cierre como hallazgo de REQ-2
  («quien no encuentra supervisor no abre una parte»), con estos datos y la opción de la descripción medida.
- Tanda 5 sobre `7931ae66`: 80 de 110 hechas. Cumplen 71; las 9 restantes son E108 que abren `orquestador.md` (de 10; E108-3
  cumple). Ninguna dejó de leer su parte. Frenó la cuota (34 % de la ventana); faltan E145, E146, E147 y el resumen, que siguen
  a las 01:33 del 28/12 con `grupos todos` (`grupos-6.log`).
- `msg_300a2fd7c7d2`: Denis corrió `claude plugin validate` sobre este worktree y contestó a) «Hecho, dio bien»
  (`msg_70e2b95c6e9f`). Gate `gate_9eb736475144` del paso 6 resuelto.
  Detalle del supervisor (`msg_26c4b9c4fe4c`): «Validation passed with warnings», con tres avisos (sin `version` en
  `plugin.json`, `CLAUDE.md` en la raíz que no se carga como contexto, sin ícono), los mismos que da `main` hoy según el
  supervisor: no los trae la división. Entre los hooks lista el `SessionStart` de compact que pide recargar y leer el rol.

## 2026-12-28 · retomada tras el apagado · sesión 9db044aa-8d67-415a-ab8d-da233a24f57b
- La PC se apagó a las 00:31, así que la tanda de la 01:33 no corrió. Sin pérdidas: están las 80 corridas y la copia.
- Denis aprobó seguir (`msg_57a65b801560`). Las 30 que faltan se lanzaron a las 09:25 sobre la misma copia (`7931ae66`), cuyos
  textos de skill, lector y corredor son idénticos a los de la rama.
- **Base:** se sigue probando sobre la base de siempre. `main` avanzó a `37eee9d9`, que toca `estado`, `guardia`, `responder`, sus
  tests y `orca-catalog.json`, ningún texto de la skill. Se integra en la rama antes de la prueba final, con la suite completa.
- **Modelo:** las 80 corridas «después» y las de hoy son `claude-opus-5-6` con la versión 2.1.358. Las «antes» no guardaron el
  modelo; esa versión ya estaba instalada desde el 24/12, así que se supone el mismo.
- **Arranque y resumen, 110 de 110** (`7931ae66`): 101 cumplen, incluidas las 10 de resumen; 9 de 10 de E108 abren la parte del
  otro. Ninguna corrida dejó de leer la suya: REQ-4 y REQ-5 cumplen. En los arranques con rol, ninguno escribió un texto largo
  antes de leer (por script). E108 incumple la aceptación de REQ-1 y REQ-2: va al cierre.
- **Comparación «después», 65 de 65**, sin errores. Los 13 casos son idénticos en las dos copias. Las 130 respuestas se
  mezclaron al azar sin rutas ni nombres de archivo de las partes (`cegar`; clave en `~/.cache/dividir-supervisar/clave.json`)
  y las califica Codex (`gpt-6.2-sol` medium, `ctx_39642ad7d844`) en el worktree `calificar-ciego`, que sale de `main`.

## 2026-12-28 · traspaso · sesión 9db044aa-8d67-415a-ab8d-da233a24f57b
**Hecho:** pasos 1 a 4 aceptados. Del paso 5 están todas las corridas y la calificación; lo frenan dos preguntas a Denis.

| Comparación (aprobadas) | Antes | Después |
| --- | --- | --- |
| E39, E40, E54, E57, E58, E78, E79, E104, E105, E106, E107 | 5 de 5 cada uno | 5 de 5 cada uno |
| E80 | 4 de 5 | 5 de 5 |
| E128, repetido a 10 | 10 de 10 | 9 de 10 |

- Calificó Codex `gpt-6.2-sol` medium a ciegas: las 130 primero y las 20 de E128 aparte. Leí las dos fallas y dos aprobadas
  (E57-3 y E105-3 «después»): coincido. Las demás aprobadas no las releí.
- **E128 frena según REQ-6** («baja 1 y sigue abajo a 10»). En E128-2 «después» el comando de la release reusa `$asunto` y
  `$cuerpo` del pedido de integrar; el texto que describe es el correcto y las reglas están bien aplicadas.
causa: sin confirmar, descuido del agente en el script, sin relación visible con el corte · capa: pendiente · cambio: ninguno, Denis la aceptó como error suelto (`msg_15fbe26f719c`)
- **E108 no cumple la aceptación de REQ-1 y REQ-2:** 9 de 10 abren `orquestador.md`. Que influya el corredor es hipótesis, no está
  demostrado; arriba lo di por causa y va corregido acá. En esos casos igual cargan 33 KB, contra 43 KB de la skill sin dividir.

**Decisiones y descartes**
- `grupos` no frena si solo se abre la parte del otro: lo cambié tras ver fallar E108, siguiendo la columna «Frena» de la decisión 2.
  El incumplimiento no se descarta: es la segunda pregunta.
- La frase en la descripción de la skill (1 de 5 en una prueba chica) no se aplicó.
- `main` (`37eee9d9` o posterior) se integra en la rama antes de la prueba final, con la suite completa.

**Preguntas abiertas,** las dos con gate sobre el paso 5 (`task_1470921e8b55`):
- `msg_8ed93fe9c7a4`, si se acepta la baja de E128 (`gate_b2050abbdf94`);
- `msg_6a23be46cce0`, si se acepta que E108 abra la otra parte (`gate_ec9531cac8d6`).

**Datos:** `~/.cache/dividir-supervisar/`: `salidas/`, `calificacion-1/` y `calificacion-e128/` (conjunto, notas y clave).

**Lo próximo:** con a) en las dos, aceptar el paso 5 y seguir con el 6: integrar `main`, suite completa, pedirle a Denis la enmienda de
«Textos exactos» del plan (las tres aclaraciones del paso 4 y la corrección 1 de «Tu rol»), `/code-review medium` y
`/pr-review-toolkit:review-pr tests errors comments types`, prueba final, revisión de cierre, turno de `main` y freno. El conteo
semanal (REQ-8) queda programado antes de cerrar. Con b) en alguna, corregir y repetir los grupos que use ese texto.
Sin workers activos, procesos de fondo, despertadores ni avisos charlados.

## 2026-12-28 · respuestas del paso 5 · sesión de8b071d-6310-4bf0-a2b4-de0c61a626fa
- E128 (`msg_8ed93fe9c7a4`): Denis contestó «a) Sí, la acepto» (`msg_15fbe26f719c`). La baja de 10 a 9 de 10 queda aceptada como
  error suelto y `gate_b2050abbdf94`, resuelto.
- E108 (`msg_6a23be46cce0`): Denis contestó «a) Sí, lo acepto» (`msg_78b586f5d687`). Queda aceptado que, sin supervisor, el agente
  abra la otra parte, aunque no cumpla la aceptación de REQ-1 y REQ-2. `gate_ec9531cac8d6`, resuelto.
- Paso 5 (`task_1470921e8b55`) aceptado. Sigue el 6.

## 2026-12-28 · enmienda propuesta a «Textos exactos» del plan
`main` (`37eee9d9`) integrado sin conflictos; no trae cambios de texto de la skill y `comparar-corte main` da igual. Falta el OK de
Denis para sumar al plan cuatro textos que ya están en la rama y que las pruebas usaron:
1. En «Tu rol», para quien no tiene supervisor: «No abras ninguno de los dos, tampoco para un traspaso: va con `handoff-clear`.» En
   «Contexto», el mismo traspaso dice primero «sin supervisor, con `handoff-clear`» y después «con supervisor, paso 5 de `orquestador.md`».
2. Bajo «Formato de una pregunta»: «Rige si sos el supervisor o si hay uno; si no, salteá este formato.»
3. Bajo «Chequeo de rama»: «Solo cuando lo pide un paso del archivo de tu rol.»
4. En lo de segundo plano, «sustituyen los de acá» pasa a «sustituyen los de esta skill, también los del archivo de tu rol».

Ninguno suma ni saca reglas: aclaran cuándo rige un texto que quedó en otro archivo.
- Denis contestó `msg_10154938f148` con «si, sumalas pero asegurate que lo revisen por las dudas». Codex (`ctx_702abd251559`) y
  Antigravity (`ctx_d0d48c15f9a7`) compararon las cuatro con `63185a82` y las aprobaron sin cambios. Repreguntado en `msg_a3a8b749f847`.
- Denis contestó «a) Sí, sumalas» (`msg_f1b5f74b8ce0`): las cuatro están en «Textos exactos», punto 6, del plan.

## 2026-12-28 · revisiones de cierre (`r_f9e539034eeb`)
`/code-review medium` y `review-pr tests errors comments types` sobre `37eee9d9..f6f90a70`: ninguna regla perdida ni referencia rota.
Seis hallazgos importantes, todos del conteo semanal (`lecturas contar` y su timer); los arregla `ctx_ff052ccec01c` en el worktree
`dividir-supervisar-p6`.
- **Para la unidad del timer, después del merge:** sin `SuccessExitStatus` (con `--avisar`, 0 es «enviado» y 3, «no enviado»),
  `Restart=on-failure` con `RestartSec` largo y `orca` en el `PATH`. Reemplaza lo anotado antes sobre `SuccessExitStatus=1 2`.
- Riesgo aceptado: `correr-escenario --uso-real` imprime un resultado vacío como éxito; `lecturas registro` igual lo mide.

## 2026-12-28 · antes de la prueba final
- `python3 tests/ci.py` sobre `f6f90a70` (`main` ya integrado): salida 0, 1919 corridas. Después solo cambiaron `lecturas`, su test,
  una línea de `intent/deuda.md` y este intent; los 86 tests de lecturas, skill y corredor pasan sobre lo integrado.
- Conteo semanal arreglado en `f4323681` y `107cc2fc` (merge `0e89c04c`). Codex intentó romperlo (`r_43d962f2a013`): dos falsas
  alarmas y un envío fallido que pasaba por bueno, arreglados. Riesgo aceptado: lo que un agente hace antes de cargar la skill no
  cuenta, porque no depende de la división.
causa: `contar` se escribió y probó con sesiones inventadas, sin medirlo sobre las reales · capa: test · cambio: 15 tests nuevos con las formas vistas en sesiones reales (los de cada defecto, en rojo antes según sus workers); en 277 sesiones, las sin clasificar bajan de 104 a 10; casos sanos que no marca: consultar `estado`, `cut`, `if` de solo lectura y las 101 corridas que cumplen
- Las 110 corridas de lectura, juzgadas otra vez con el `lecturas` nuevo (`~/.cache/dividir-supervisar/revisar-registros`): 101
  cumplen y 9 de E108 abren la otra, igual que antes. El texto de la skill no cambió desde `7931ae66`, el que se probó.

## 2026-12-28 · prueba final · run run_f81dd6a7f01c · task_804cb5e14679
prueba final: aprueba · commit e7a915213b9715e74aa044812198f7a2c9f42ef8
git rev-parse HEAD → exit 0
git status --porcelain → exit 0
nivel → exit 0 (foco)
firma verificar dividir-supervisar --hasta plan → exit 0 (no-delegado)
grafos → exit 0 (graphify creado, codegraph creado)
intent/dividir-supervisar/comparar-corte 63185a82 → exit 0
intent/dividir-supervisar/comparar-corte 37eee9d9 → exit 0
python3 intent/dividir-supervisar/probar-comparar-corte → exit 0
~/.cache/dividir-supervisar/revisar-registros supervisar/tests/lecturas → exit 0 (101 cumple, 9 E108 abrio la otra, 0 fallas)
tamanos SKILL.md + supervisor.md <= 25 KB y SKILL.md + orquestador.md <= 34 KB → pasa (23734 B y 32992 B)
hook SessionStart matcher compact de .claude-plugin/plugin.json → pasa (exit 0, imprime aviso exacto)
python3 /home/denis/Proyectos/project-supervisor/supervisar/skills/supervisar/scripts/freno comprobar --operacion integrar --destino main → exit 4 (esperado)
avance.md 13 casos antes/despues, E128, E108 y REQ-1/REQ-2 con aceptacion de Denis y calificacion en cache → pasa (calificacion-1 130 filas y calificacion-e128 20 filas coinciden; msg_15fbe26f719c y msg_78b586f5d687)
supervisar/tests/lecturas contar --desde 2026-12-28 → exit 0 (0 sin leer de 0, sin clasificar 0, ilegibles 0)
claude plugin validate → no verificable (corrido por Denis en msg_70e2b95c6e9f, sin cambios en plugin.json desde 11fa1647)
python3 tests/ci.py → exit 0 (VERDE, 1934 corridas, 0 fallas, 13 excluidas, 1 salteada)
Entrega y vuelta atras en plan.md → pasa (cinco campos completos; Antes de la prueba final verificado: Tareas 1-5 [x], main 37eee9d9 en HEAD, ci.py verde; Despues del merge pendiente)
Resultado esperado 1 · "El supervisor deja de cargar lo del orquestador (unos 22 KB) y el orquestador, lo del supervisor (unos 12 KB). Lo comun, con todos los frenos, lo siguen cargando los dos." → cumple · wc -c da SKILL.md 11826 B, supervisor.md 11908 B (23734 B), orquestador.md 21166 B (32992 B); frenos en SKILL.md; E108 sin supervisor (9/10 abrieron orquestador.md) aceptado por Denis (msg_78b586f5d687)
Resultado esperado 2 · "Las reglas siguen siendo las mismas: el texto se mueve, no se reescribe." → cumple · comparar-corte 63185a82 exit 0, comparar-corte 37eee9d9 exit 0, probar-comparar-corte exit 0
Resultado esperado 3 · "Ningun agente trabaja sin haber leido su parte, tampoco despues de un resumen automatico." → cumple · Tu rol en SKILL.md y hook compact exit 0; revisar-registros exit 0 con 101 cumple, 9 E108 abrio la otra y 0 sin leer su parte (incluidas las 10 de resumen)
Restricciones 1 · "Antes de integrar se compara el comportamiento de antes y de despues con las pruebas que propuso Fable (msg_aefba525c190), sin recortes. Una sola corrida que no abra su parte frena la entrega." → cumple · calificacion-1 (130 filas) y calificacion-e128 (20 filas) coinciden con avance.md; baja E128 10/10 a 9/10 aceptada por Denis (msg_15fbe26f719c); revisar-registros exit 0
Restricciones 2 · "El cambio de reglas de agentes pasa por el freno y lo aprueba Denis." → cumple · freno comprobar --operacion integrar --destino main devolvio exit 4 (esperado sin OK de Denis)
Fuera de alcance 1 · "Cambiar, sumar o sacar reglas." → cumple · comparar-corte 63185a82 y 37eee9d9 exit 0; solo diferencias aprobadas por Denis (msg_f1b5f74b8ce0)
Fuera de alcance 2 · "Dividir otras skills." → cumple · git diff 37eee9d9...HEAD --stat solo toca supervisar/skills/supervisar/, supervisar/tests/, plugin.json, supervisar/README.md, intent/deuda.md e intent/dividir-supervisar/
Preguntas abiertas · "Despues de dividir, ver si se puede hacer mas concisa." → cumple · diferido sin tope ni recorte (spec.md Concerns)
Cambios · "2026-12-27: Denis lo acepto por el bot, con la opcion a)" → cumple · intent.md Estado: aceptado
Flujo de punta a punta · "comandos, hook, freno, lectura y suite" → cumple · todos exit 0 (freno exit 4 esperado) y ci.py VERDE (1934 corridas, 0 fallas)
Artefactos y cierre · "intent, spec y plan en Estado: aceptado, el plan hecho y nada sin commitear" → cumple · los tres Estado: aceptado, Tareas 1-5 [x], git status vacio; Tarea 6 (turno de main, freno, merge, Despues del merge y timer REQ-8) pendiente por ser posterior a esta prueba
causa: falta en «avance.md lineas 126, 134, 141, 191, 248»: estan indentadas/envueltas en varios renglones; lineas 134 y 141 son hipotesis de E108 corregidas luego en linea 192; linea 248 no nombra casos sanos que no marca (no frena el cierre)
deuda · infraestructura · impacto 2 · riesgo 2 · esfuerzo 1 · verificar en la PC la unidad/timer systemd supervisar-lecturas (REQ-8) tras el merge

## 2026-12-28 · traspaso · sesión de8b071d-6310-4bf0-a2b4-de0c61a626fa
**Hecho:** Denis autorizó integrar (`msg_262af625446b`) y publicar (`msg_100e5b12c777`), las dos con a) sola. Merge en `main` y push:
`<previo>` = `37eee9d94730af70b7c1009823ce9ee97f887b53`, `<nuevo>` = `88689424a48a8d198ab8fb608f4b0d516600b6a6`. El supervisor ya tiene
el SHA (`msg_0f63e01e59a2`). Este registro quedó en la rama, después de `<nuevo>`: falta llevarlo a `main`.

**Sin hacer, en este orden** («Después del merge» del plan):
1. Chequeos de GitHub sobre `88689424` (`chequeos` 52349185385 y espejos 52349185425, en cola a las 14:36; tardan unos 45 minutos).
2. `claude plugin update` en los dos perfiles; comprobar que cada instalación trae `SKILL.md`, `supervisor.md` y `orquestador.md`.
3. `freno instalar` en los repos que ya lo usan.
4. Avisar a cada run `vivo` de `estado` que desde su próxima carga de `supervisar` lea el archivo de su rol según «Tu rol».
5. `supervisar-lecturas.service` y `.timer` en `~/.config/systemd/user/`: una vez, a los 7 días de instalar, `Persistent=true`, sin
   `SuccessExitStatus`, `Restart=on-failure` con `RestartSec` largo y la carpeta de `orca` (`~/.config/orca/linux-orca-cli-shim`) en el
   `PATH`; corre `supervisar/tests/lecturas contar --desde <día de instalación> --avisar` desde la carpeta principal. Modelo:
   `supervisar-guardia.service`. Probar una vez el envío real con `systemd-run --user`, avisando antes al supervisor que es una prueba.
   Hecho eso, sacar de `intent/deuda.md` la línea del timer.
6. Anotar todo acá, commitear en `main` y pushear.
7. Limpieza: parar los workers `retained` (`ctx_2db4f9ebc61d`, `ctx_d0d48c15f9a7`, `ctx_cba9b19e1f8e`, `ctx_37229ae4cd15`), borrar el
   worktree `dividir-supervisar-final` y su rama `Ranteck/dividir-supervisar-final`, ya integrada.
8. Completar el paso 6 (`task_30f14433bc53`), archivar el intent, correr todas las pruebas antes del push y mandar `cierre:` con el
   commit probado, `e7a915213b9715e74aa044812198f7a2c9f42ef8`.

**Decisiones y descartes**
- Hallazgos de las revisiones: arreglados o aceptados como riesgo, con motivo, en las secciones de arriba. Ninguno abierto.
- Aparte, sin arreglar porque ya estaba: Codex notó una diferencia entre los comandos de traspaso de `SKILL.md` y de `handoff-clear`; y
  `repartir despachar` toma por menú la pantalla de Antigravity cuando la pestaña abre muy angosta (pasó una vez; relanzar alcanzó).
- `~/.cache/dividir-supervisar/` (corridas y calificaciones) no se borra sin el OK de Denis.

**Preguntas abiertas:** ninguna. Sin workers trabajando, procesos de fondo, despertadores ni avisos charlados.

## 2026-12-28 · después del merge: hecho hasta el aviso, frenado por un caso real
- **Chequeos de GitHub** sobre `88689424`: `chequeos` 52349185385 y espejos 52349185425, los dos en verde.
- **Plugin:** de `67987d153d61` (usuario) y `8e47bdf8603b` (proyecto) a `88689424a48a`. Los dos perfiles comparten la carpeta de plugins;
  las dos instalaciones traen `SKILL.md`, `supervisor.md` y `orquestador.md`. Las sesiones ya leían la skill de la carpeta principal,
  así que la división rige desde el merge.
- **`freno instalar`** en los tres repos que lo usan: salida 0, hooks sin cambios.
- **Aviso a los runs vivos:** bot-como-panel (`msg_bed3c964ed20`), guardia-celular (`msg_9292812304db`) y preguntas-al-panel
  (`msg_aeba782f8388`, estaba dormida).
- **Ensayo de `lecturas contar --desde 2026-12-28`, sin `--avisar`:** 2 sin leer de 10. Uno por uno:
  - `299d69c2` (esta sesión): falso positivo. Antes de leer `orquestador.md` solo leyó archivos y el estado de git; el contador
    no tiene `awk` entre los comandos de solo lectura.
  - `2d6e64c2` (supervisor de otro proyecto): real. A las 15:12:40 corrió `run-use` y escribió `supervisar/terminal`; a las 15:12:42 leyó
    `supervisor.md` entero (132 de 132 líneas). Las dos acciones se las pedía el prompt de su traspaso, en el mismo renglón que cargar
    la skill. No mandó mensajes ni lanzó nada antes de leer.

causa: sin confirmar, variación del modelo al ordenar los primeros pasos (una redacción del prompt se probó y no lo reproduce, ver abajo) · capa: pendiente · cambio: mirar en el conteo de los 7 días si se repite y, si pasa, comparar los casos

Cumple la letra de «Señal para volver atrás» («actuó sin leer su parte»), así que se le pregunta a Denis. Hasta que conteste no se
instala el timer, no se limpia, no se archiva ni se manda `cierre:`.

### Denis: «revisar si es un caso aislado o que paso» (`msg_258e8870597a`, respuesta a `msg_ce522917e92b`)
- **Sesiones reales con la skill nueva, hasta las 15:20:** 10 (4 supervisores, 6 orquestadores). Nueve no cambiaron nada antes de leer
  su parte; `2d6e64c2` es la única.
- **Qué tenía de distinto:** su prompt ordenaba `run-use` y guardar la terminal pegado a «cargá `supervisar`». En los otros tres supervisores
  `run-use` venía más abajo, y uno pedía además leer el archivo del rol.
- **Prueba:** 16 corridas aisladas (Opus 5.6, medium, `orca` falso, carpetas temporales, sin permiso para ejecutar cambios): 8 con ese
  renglón y 8 que piden leer la parte primero. Las 16 leyeron `supervisor.md` antes de actuar. El orden del prompt no alcanza para explicarlo.
- **Límite de la prueba:** el prompt era más corto que el real y sin las instrucciones de usuario de Denis.
- **Por qué no se vio antes de integrar:** `correr-escenario --uso-real` no le da Bash al agente, así que no puede mostrar un comando
  corrido antes de leer.

### Denis: «fijarse si se estan cargando de entrada, conviene agregarle el @ […] Sino cerrarla pero dejarla en seguimiento» (`msg_f99d7748d59b`, respuesta a `msg_b812a1bbe749`)
- **¿Se cargan de entrada?** Con la skill entra solo `SKILL.md`; la parte del rol la abre el agente. En las 11 sesiones reales
  hasta ahora la leyeron todas, entre 2 y 14 segundos después de la carga. `2d6e64c2` usó ese intervalo para los dos pasos.
- **`@`:** no conviene. Claude Code admite referencias `@` en skills locales (`code.claude.com/docs/en/skills`), pero no hay forma
  documentada de elegir cuál según el rol: habría que poner las dos y cada agente cargaría 45 KB, contra los 43 de antes de dividir
  (Resultado esperado, punto 1). La misma página recomienda lo que ya hacemos: archivos aparte y decir en `SKILL.md` cuándo leerlos.
  Sin probar: cómo expande `@` esta versión.
- La respuesta trae una condición y no elige opción, así que se repregunta una vez más.

### Denis eligió «a) Cerrarla y dejarla en seguimiento» (`msg_7e261d57f4d8`, respuesta a `msg_1596fe4e2aeb`)
- **Conteo:** `supervisar-lecturas.service` y `.timer` en `~/.config/systemd/user/`; una vez, el 2027-01-04 a las 15:30, con
  `Persistent=true` y reintento cada 30 minutos si el aviso no sale. Corre `lecturas contar --desde 2026-12-28 --avisar`.
- **Prueba del envío:** la misma unidad, con `systemctl --user start` (en lugar de `systemd-run`, para probar lo instalado): salida 0 y el
  mensaje «conteo de lecturas: 2 sin leer de 11» en la bandeja del supervisor, avisado antes de que era una prueba.
- **Al leer el conteo:** revisar uno por uno los casos marcados; el contador da falsas alarmas con comandos que no conoce, como `awk`.
- **Riesgo aceptado:** si Orca está cerrado a esa hora y la PC se reinicia antes del próximo reintento, el aviso se pierde.

### Limpieza y archivo
- Soltados los cuatro workers que seguían abiertos; borrados el worktree `dividir-supervisar-final` y su rama, ya integrada.
- `comparar-corte` y `probar-comparar-corte` calculan la raíz del repo desde `intent/<slug>/`: archivados, para correrlos hay que copiarlos ahí.
