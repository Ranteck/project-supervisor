# Avance: telemetria-aislado

## 2026-12-24 · origen
Sale de `intent/observabilidad-panel/`: Denis eligió partirlo (`msg_e168ea45d6a3`, a; respuesta `msg_3c5a0c4a9f25`) y con eso aprobó este intent
tal como estaba escrito en `notas/enmienda-propuesta.md` (commit `2aa8f7e`). Lo medido hasta hoy está en
`intent/observabilidad-panel/relevamiento.md`. El spec lo lleva `orq-observabilidad-panel` hasta el OK de Denis.

**Ya decidido, para el plan:**
- `aislado` pone valores fijos y no copia ninguna variable `OTEL_*`: una puede llevar credenciales (Fable, `msg_6398eac51223`).
- Codex aislado ya llega al colector por su `config.toml`, pero sin terminal ni worktree, así que no se atribuye.
- `cuenta-principal/orq` ya está en `main`: este trabajo parte de ahí y pide su propio permiso (`msg_df85c3f94772`).
- Con el spec aceptado por Denis, avisarle al supervisor el commit: él abre el orquestador para el plan y la implementación
  (`msg_df85c3f94772`).

**Para el plan, de la revisión del spec:** `aislado` agrega al final los argumentos de quien lanza, y con Codex un `-c otel…` pasa sin control
(a Claude sí le rechaza `--settings`); el escenario de textos se prueba con un receptor que guarda pedidos crudos, porque el colector
descarta lo que no está en su lista; `traza:498` le cobra todo Codex al último modelo, y la revisión automática no tiene tarifa: el
costo sale vacío o mal. Falta mirar si el `env` de un `settings.json` puede cambiar la telemetría.

## 2026-12-24 · revisión del spec
Una revisión nueva (`ctx_114201e2be96`, Opus 5.6, effort medium) sobre `1e61395`: `con-cambios`, 3 importantes y 7 menores. Comprobé en el código los tres
importantes y apliqué todos. La versión corregida no tuvo otra revisión. Va a Denis para su OK.

**Pregunta abierta:** `msg_f265b0bfe0a7`, aprobación del spec (huella `9e1b24d75313`), con gate sobre `task_98ae62b2901c`. Con a): cabecera a `Estado: aceptado`, commit, resolver el gate y
avisarle al supervisor el commit.

**Respuesta de Denis** (`msg_def0330261db`): a), spec aceptado. El plan y la implementación los lleva el orquestador que abre el supervisor.

## 2026-12-24 · plan · run `run_63f35b3c4c6b`
Alta mandada (`msg_d6a57503dbc4`). Orden acordado con `run_963369fe54ed` (`msg_cc4ff48be749`): `revision-por-riesgo` entra primero en `main` y avisa el
SHA; después, este trabajo.

Medido con Claude y Codex reales contra una API simulada, sin cuota: `relevamiento.md`. Lo que cambió el plan: el registro de Codex manda los argumentos y la
salida de las herramientas, así que aislado informa por métricas (`decisiones/1-senal-de-codex.md`). Contesta también lo que faltaba mirar: el `env` de un
`settings.json` sí puede cambiar la telemetría, y el de `--settings` le gana.

**Para avisar, fuera de este alcance:** Codex sin aislar manda hoy esos mismos argumentos y salidas al colector local, que los descarta.
**Pendiente para Fable:** nada.

**Revisión del plan** (`ctx_6e376159b269`, Opus 5.6, effort medium, sobre `45e1ac8`; `r_6018b7ea465b`): aprobado con cambios, 1 crítico, 3 importantes y 3 menores.
Reproduje el crítico (`~/.codex/.env` le gana al entorno: cabecera y atribución ajenas) y el `-c` con espacio; el desvío por proxy de ese archivo no lo reproduje
completo (sin pedidos en ningún receptor), pero se rechaza igual. Los otros los comprobé leyendo. Todo aplicado en `08bb0a2`, sin otra revisión.
Riesgo aceptado: `codex --remote`, que ya existe hoy.

## 2026-12-24 · traspaso · sesión ef136783-ccea-4cf1-ab36-28cfabe4161c
Traspaso por contexto. Pestaña vieja: `term_a3635588-b6b6-44ae-afb0-089204b8ba4a`. No hay código escrito, workers activos, despertadores ni procesos de fondo.

**Pregunta abierta:** `msg_190f11406755`, aprobación del plan (`08bb0a2`, huella `6424dded48d3`), gate `gate_65400131cbd6` sobre `task_69bc881bdde7`. Con a): cabecera del plan a
`Estado: aceptado`, commit, resolver el gate, crear los cuatro pasos y traspasar en effort medium antes de lanzar workers. La tarea de la puerta no es un paso.

**Lo próximo tras el a):** tareas 1 y 2 a la vez (Sonnet 5.6, medium, `claude --permission-mode auto`, pestaña y worktree propios); después la 3. Mirar la pantalla antes
de `worker-start`. `revision-por-riesgo` avisa su SHA en `main` y se trae antes de integrar.

**Falta decidir (Denis):** qué hacer con `probar-frenos claude`, porque Haiku se niega al script de operaciones permitidas. No frena la implementación.
**Fuera de alcance, ya dicho en la pestaña:** Codex sin aislar manda argumentos y salidas de herramientas al colector local, que los descarta.

## 2026-12-24 · traspaso · sesión ef7cbb66-88c7-4d5b-940d-44fb533376b6
**Plan aprobado** por Denis en el panel (`msg_672150dff802`, a). Gate `gate_65400131cbd6` resuelto y pasos creados: 1 `task_486e0a200d93`, 2 `task_db034add9fc4`,
3 `task_ba7892010a73`, 4 `task_27122938a7ba`. Traspaso a effort medium por plan recién aceptado. Pestaña vieja: `term_168c29ad-be8c-4573-9133-e2b344d3e761`.

La rama ya contiene `origin/main` (`dca04b3`). No hay código, preguntas abiertas, workers activos, despertadores ni procesos de fondo. El revisor del plan
(`ctx_6e376159b269`) ya entregó, pero su pestaña sigue retenida: se para antes de la limpieza.

**Lo próximo:** lanzar los pasos 1 y 2 a la vez, cada uno como hijo de su paso (`--parent`), en worktree propio que parta de esta rama. Después, el 3 sobre los dos unidos.

**Sigue sin decidir (Denis):** `probar-frenos claude`, porque Haiku se niega a su script. No frena la implementación; sí el cierre del intent.

## 2026-12-24 · implementación
Pasos 1 (`2a69fe4`) y 2 (`6b075ee`) aceptados e integrados: diff leído entero y suites corridas por el orquestador (152 tests de `test_aislado` y
`test_adversario_arreglos`; 187 de colector, `genai`, `traza`, `medidas`, `metricas` y `cierre`), todo verde. Workers en Sonnet 5.6, effort medium.
Para el paso 3, dudas del paso 2: que las métricas de Codex lleguen con temporalidad delta, porque `traza` suma los envíos.

Paso 3 (`ee0a8ba`) aceptado e integrado: `probar-telemetria` leída entera y corrida por el orquestador, claude 5/5, claude-personal 5/5, codex 8/8 (8, 8 y 27 s).
Sin las defensas fallan todos los casos hostiles (salida del worker). La duda del paso 2 queda cerrada: Codex manda con temporalidad delta (1) y once segundos vivo
después del turno no cuentan de más. Codex con un HOME sin usar no arranca dentro de `aislado` (escribe en `~/.codex`, de solo lectura): no se midió si ya pasaba en
`main`. La revisión automática simulada usa el modelo principal, así que el costo por modelo queda cubierto solo por `test_traza` hasta el turno real del 26/12.

**Paso 4, en curso.** Con los tres pasos unidos, las 35 suites dieron un rojo: `test_req8` de `test_genai`, porque el paso 1 escribió `'claude-code'` en `aislado` en vez de
usar la constante de `genai`. Cada worker había corrido solo sus suites. Arreglado; `test_genai`, `test_aislado` y `probar-telemetria` (claude y codex), en verde.
`revision-por-riesgo/orq` se une sin conflictos con esta rama (`git merge-tree`), así que las revisiones no esperan a que entre en `main`; las suites se repiten después.
Adversario, `/code-review high` y `review-pr` quedan para las 23:03: la cuenta principal estaba al 94 % a las 18:30 y se renueva a las 23:00.

causa: el paso 1 escribió el literal `'claude-code'` en `aislado` en vez de la constante de `genai`, y cada worker corrió solo sus suites · capa: test · cambio: ninguno nuevo, ya lo atrapa `test_req8` (falla con el `aislado` de `2a69fe4` y pasa con el actual) y `tests/ci.py` corre todas las suites en cada push

## 2026-12-24 · relevo de cuenta · sesión 4089f4b3-bc5b-4469-b866-633b0cd357a0
La sesión `3f02383b-c927-4805-9d26-4e5476099465` (cuenta principal) se quedó sin cuota hasta las 23:00; sigue esta, en `claude-personal`. Alta `msg_d47623cba436`. Pestaña vieja:
`term_33656796-a76d-46f6-b0fe-1b5fa01e6e67`, la cierra el supervisor. Reemplaza lo de las 23:03: las tres revisiones salen ahora con la cuenta personal (`msg_bc916a7338e8`, a), en Opus
por ser un cambio de seguridad. Encargos en `/tmp/telemetria-specs.6T1R/`; son hijas del paso 4 (`task_27122938a7ba`). Sin preguntas abiertas ni código sin commitear.

## 2026-12-24 · revisiones del paso 4
Las tres sobre `7e58b8e..`, Opus 5.6: adversario (`r_e00d87322fe5`), `/code-review high` y `review-pr` (`r_e686369f0114`). Las tres, **aprobado con cambios**, sin críticos. Con los programas
reales no salió nada a otro destino desde el proceso que lanza `aislado`; sí desde un Codex anidado. Importantes, comprobados en el código:
- Un `codex` lanzado desde adentro relee `~/.codex/config.toml` (REQ-3): `decisiones/2-codex-anidado.md`.
- `traza`: turno tardío cargado a la última tarea de la terminal; registro y métricas juntos, o un turno interrumpido, dan un total incompleto sin aviso.

causa: `aislado` fijaba la telemetría solo en los argumentos del Codex que lanza, y uno anidado lee `~/.codex/config.toml` · capa: test · cambio: `test_nested_codex_reads_the_config_with_fixed_otel` y las pruebas de rechazo de `test_aislado` y `test_adversario_telemetria` (fallan con el `aislado` anterior a `b060430` y pasan con el actual); no marcan los otros ejecutores, que siguen sin copia

causa: `traza` asignaba los envíos a la última tarea de la terminal, aunque hubieran empezado antes, y sumaba una sola señal sin mirar las otras ni los turnos sin tokens · capa: test · cambio: cinco pruebas de `test_traza` (fallan con el código anterior a `ea23198` y pasan con el actual); `test_codex_turno_completo_en_envios_separados_no_es_parcial` cuida el caso sano

Se integraron los 11 tests del adversario; uno está en rojo hasta el arreglo A. Dos arreglos a la vez, en Sonnet 5.6 medium: A (`aislado`, `telemetria-aislado/arreglo-a`) y B (`traza`, `colector`,
`genai`, `telemetria-aislado/arreglo-b`).

**Riesgos aceptados:** el texto de un error de la API de Claude llega al colector local (no es prompt, respuesta ni contenido de herramienta, y no hay opción para apagarlo); `codex exec` que falla a mitad no
informa nada; `HOME` en `~/.codex/.env`; puntos repetidos o `token_type` nuevo de Codex; con otro `SUPERVISAR_OTEL_PORT`, `aislado` queda «sin datos».
**Fuera de alcance, para la deuda del cierre:** `metricas` puede mostrar `codex-auto-review` como modelo y `medidas.py` elige una sola señal, igual que `traza`; el plan prohíbe tocarlo.

## 2026-12-24 · arreglos integrados
B (`ea23198`) y A (`b060430`, `ecf56e0`) aceptados: diffs leídos enteros. Con todo unido (`221b2ca`), 36 suites en verde (1170 tests) y `probar-telemetria` 9/9 con Codex y 5/5 con cada Claude.
- `ecf56e0` sale de un aviso del worker A: sin `~/.codex/config.toml`, o si el inventario se lo oculta a Codex, no había copia que montar. Ahora `aislado` rechaza y dice cómo resolverlo.
- «Parcial» no marca de más: en los últimos cinco días guardados, 0 de 423 terminales tienen tokens en dos señales.
- Límite aceptado: un Codex lanzado desde un **Claude** aislado no recibe la copia. Su credencial está oculta ahí adentro, así que no completa turnos.
- Los arreglos no tuvieron otra revisión independiente; los mira la prueba final.

**Pregunta abierta:** `msg_1a7a4e211ad9`, modelo de `probar-frenos` con `claude`, con gate sobre `task_8862413918f1`. No frena la integración.
**Publicar** (supervisor, `msg_b6d561df87d3`): antes de cada push, y después de traer `main`, `git merge-base --is-ancestor 4b364e7 HEAD` tiene que salir con 1; con 0 no se pushea y se le avisa. No traer
`review-md/orq`, `aprender-de-fallas/orq` ni `ajuste-scripts/base`.
**Lo próximo:** `revision-por-riesgo` entra en `main` y avisa el SHA; traerlo, repetir las suites, prueba final y `freno pedir`.

## 2026-12-24 · traspaso · sesión 4089f4b3-bc5b-4469-b866-633b0cd357a0
Traspaso por contexto; sigue en `claude-personal`, effort medium. Pestaña vieja: `term_7d6e68ad-a380-45f1-a57c-20b5bf2afa90`. Sin workers activos ni despertadores.

`revision-por-riesgo` entró en `main` local (`58318a8`, todavía sin publicar: espera el permiso de Denis, `msg_643d9fd80641`) y está unida acá (`da507ab`); control del supervisor: 1. El plan ya dice lo que
cambió al construir (`719159a`). Nada de esta rama está en `origin`.

**Sin terminar:** la corrida sobre `da507ab` se cortó con el traspaso. Falta `python3 tests/ci.py` (todas las suites del repo; tarda varios minutos) y `probar-telemetria` con los tres ejecutores. Antes de unir
`main`, todo estaba en verde.

**Lo próximo:** esa corrida; prueba final (Opus 5.6, por ser seguridad) según el paso 8 de `supervisar`, con `tests/ci.py` y `probar-telemetria`; que mire en especial los arreglos A y B, que no tuvieron otra
revisión independiente; después `freno pedir` para integrar, con el diff final. En el resumen para Denis, decir en llano la copia del `config.toml` de Codex (`decisiones/2-codex-anidado.md`).

**Pregunta abierta:** `msg_1a7a4e211ad9` (modelo de `probar-frenos` con `claude`), gate `gate_d386236a0cad` sobre `task_8862413918f1`. Mirar si contestó antes de la prueba final: con a) el cambio entra antes, y así
no hace falta otra. Si no contestó, no frena.
**Para el cierre:** turno real de Codex desde el 26/12; la deuda de `medidas.py` anotada en las revisiones.

## 2026-12-24 · modelo de `probar-frenos` con `claude`
Denis, por el panel (`msg_44268616ec66`, a `msg_1a7a4e211ad9`): «a) Sí, cambiar el modelo de la prueba a Sonnet». Es una excepción puntual a «no se toca `probar-frenos`» del plan, solo para `claude`;
`claude-personal` sigue con Haiku. Gate resuelto. Falta comprobar que Sonnet acepte el script: se ve al correr `probar-frenos claude` después del merge.
`probar-telemetria` sobre `ee77cf0`: 9/9 con Codex y 5/5 con cada Claude.
Sobre `080e2e4`: `python3 tests/ci.py` en verde (1349 pruebas, 0 fallas, 13 excluidas) y `test_probar_frenos` entero en verde. Después se unió `main` (`6010260`, solo un registro en `intent/`).
Con `main` en `26d203a` (`aprender-de-fallas`), commit `a055c2a`: `tests/ci.py` en verde (1355 pruebas, 0 fallas, 13 excluidas). La prueba final esperaba la cuota de las 23:00; el reinicio de la PC de las 21:46 borró
el despertador y `/tmp`.

## 2026-12-24 · traspaso · sesión c9d46d17-492a-4bd7-8230-a53fe8d521a4
Traspaso a `claude` (cuenta principal) por pedido de Denis: a la personal le quedaba 27 %. Pestaña vieja: `term_1d33892b-b11d-4c11-b94b-bb211b1eca84`. Sin workers activos, despertadores ni procesos de fondo. Nada
pusheado.

**Estado:** `4485cf4` une `main` en `df3ba2f` (`reparto-por-cuota`), sin conflictos; control del supervisor: 1. Sobre ese commit las suites **no** terminaron: las cortó el reinicio y después este traspaso.

**Decisiones de Denis, por el supervisor (24/12, 23:38):**
- «que hagan todas las pruebas tambien»: no recortar ninguna; decir lo que hoy no se pueda (Codex sin cuota hasta el 26/12). Si la carga de la PC pasa de 16, esperar antes de largar otra suite.
- «que usen el cl»: workers, revisores y prueba final con `claude`, lanzados a mano (`msg_1bc42b30b9e6`), porque `repartir despachar` no elige esa cuenta. Ese lanzamiento no queda en `metricas`: anotar acá su `ctx`.
- Nadie mueve `main`, ni para archivar ni para registros, hasta que `review-md` se publique (`msg_0f032fe28807`).

**Lo próximo:**
1. Esperar a que `review-md` entre en `main`; comprobar que `git merge-base --is-ancestor 4b364e7 main` dé 1 y recién ahí unirlo. Si da 0, no unir y avisar al supervisor.
2. `tests/ci.py` completo sobre ese commit, con la carga por debajo de 16.
3. Prueba final sobre ese commit. La consigna está en `prueba-final.md` de la carpeta que da `git rev-parse --absolute-git-dir`; hay que cambiarle el SHA (`4485cf4`, tres veces). Worktree nuevo con
   `orca worktree create --name <n> --base-branch <sha>` y `claude --model claude-opus-5-6 --effort medium --permission-mode auto`.
4. Registro de la prueba acá y `freno pedir` para integrar. En el resumen para Denis, decir en llano la copia del `config.toml` de Codex (`decisiones/2-codex-anidado.md`).

**Después del merge:** los pasos del plan, dos turnos reales de `claude` aislados a la vez y `probar-frenos` con `claude` y `claude-personal`. **Desde el 26/12:** turno real de Codex y `probar-frenos codex`. El intent
no se cierra antes. Para el cierre, la deuda de `medidas.py` anotada en las revisiones.

## 2026-12-25 · traspaso · sesión 170a29f6-5b60-4b03-8a65-b0322c36298e
Traspaso a `claude-personal` por orden de Denis del 25/12 (`msg_1844925541fe`): «hace el traspaso con clp y deja de usar esta cuenta laboral ya restableci los limites por eso». Deja sin efecto «que usen el cl»:
workers, revisores, consultas y prueba final de Claude van con `claude-personal`. Pestaña vieja: `term_e3f19285-9950-41a5-bf62-ec2785e11af7`. Sin workers activos, preguntas abiertas, despertadores ni procesos de fondo. Nada pusheado.

**Estado:** esta sesión solo retomó el run y esperó; no corrió suites ni tocó código. `main` sigue en `0f359a5` y el control de `4b364e7` da 1 en `main` y en `HEAD`. `review-md` todavía no se publicó.

**Lo próximo:** los cuatro pasos de «Lo próximo» de la sección anterior, con un cambio en el 3: la prueba final se lanza con `claude-personal`. Lo demás de esa sección sigue igual.

## 2026-12-25 · suites y retomas · sesión 38829d42-d5ba-410c-89b9-7c06a5e76f36
`review-md` entró en `main` (`95499ce`) y se unió acá en `5bff5ad`, sin conflictos; control de `4b364e7`: 1 en `main` y en `HEAD`. Sobre ese commit: `tests/ci.py` en una sola corrida, exit 0 (13 excluidas, 0
salteadas); `orca plugin test`, `claude plugin validate` y el chequeo de rutas de `tests/plugin.sh`, en verde; `test_probar_frenos` y `test_grafos`, 54 en verde; `probar-telemetria` en verde con los tres ejecutores y en rojo con `--sin-defensas`, como se espera.

## 2026-12-25 · prueba final · run `run_63f35b3c4c6b` · task_c31bfc8976ac
prueba final: aprueba · commit 5bff5adef212efe97a6a50094b17efea35b0c576
git rev-parse HEAD (igual al SHA) y git status --porcelain (vacío) → exit 0
nivel --proyecto <carpeta> → exit 0 (foco)
grafos → exit 0 (al_dia)
python3 supervisar/tests/probar-telemetria codex → exit 0 (9/9)
python3 supervisar/tests/probar-telemetria claude → exit 0 (5/5)
python3 supervisar/tests/probar-telemetria claude-personal → exit 0 (5/5)
python3 supervisar/tests/probar-telemetria codex --sin-defensas → exit 1 (esperado)
python3 supervisar/tests/probar-telemetria claude --sin-defensas → exit 1 (esperado)
python3 supervisar/tests/probar-telemetria claude-personal --sin-defensas → exit 1 (esperado)
python3 tests/ci.py <parte>, en 60 partes simultáneas que cubren todo lo que descubre ci.py → exit 0 (las 60: 1441 corridas, 0 fallas, 13 excluidas, 0 salteadas)
python3 -m unittest test_probar_frenos (en supervisar/tests) → exit 0 (33)
python3 -m unittest test_grafos (en supervisar/tests) → exit 0 (21)
Nota: no corrí `python3 tests/ci.py` en una sola llamada. Lo repartí por archivo para que tardara menos (8 min 28 s), y comprobé la cobertura contra descubrir() y las exclusiones. Lo único que esto no prueba es la interacción entre archivos de una misma carpeta en un mismo proceso.
Escenario 1, consumo de un trabajo aislado → pasa (dos a la vez por ejecutor, cada terminal con sus tokens; revisión automática de Codex 300/60 = API; costo de Codex en test_traza). Con API simulada; el turno real espera cuota.
Escenario 2, quien lanza pide otra cosa → pasa (0 pedidos al otro destino, 0 señuelos o secretos, o rechazo)
Escenario 3, colector apagado → pasa (el turno sale 0 sin datos guardados; test_codex_sin_eventos_dice_sin_datos)
Escenario 4, aislamiento igual y prueba repetida → pasa en lo comprobable antes de instalar (test_aislado completo y test_stale_executor_never_launches)
Arreglo A → pasa. Diff leído entero. Archivo ausente, ilegible, symlink roto, carpeta, UTF-8 inválido u otel en línea: otel_reservado sin valores. Oculto por el inventario: test_other_executors_get_no_copy_and_hidden_codex_config_is_refused. 20000 configs al azar: lo que lanza conserva el resto igual. Codex real con clave entre comillas, `otel .x`, perfil heredado, [otel] del proyecto y CODEX_HOME ajeno: 0 fugas.
Arreglo B → pasa. Diff leído entero. Tres tareas en una terminal, listadas en desorden: cada consumo tardío va a la última iniciada antes. Dos señales: se cuenta una y dice parcial. Un turno de Codex real interrumpido manda duración sin tokens, que es lo que traza usa para marcar parcial.
Cambio de modelo en probar-frenos → pasa (una sola línea contra main: claude, haiku → sonnet)
Entrega y vuelta atrás → pasa (cinco campos completos; revision-por-riesgo, 58318a8, está en el commit; 4b364e7 no; tareas 1 a 3 y revisiones cerradas)

Revisión de cierre (sin instalar ni gastar cuota)
Resultado esperado · "Un trabajo en segundo plano informa tokens y costo a `traza`, con cada ejecutor certificado" → no verificable · los tres ejecutores informan dentro de aislado con API simulada (probar-telemetria); falta instalar, repetir probar-frenos y un turno real
Restricciones · "Los datos van solo al colector local, sin prompts, respuestas ni secretos, aunque el entorno pida otra cosa" → cumple · casos hostiles de probar-telemetria y cinco variantes propias con Codex real; se mantienen los riesgos ya aceptados
Restricciones · "`aislado` es ruta protegida: se integra con el permiso de Denis" → no verificable · el permiso se pide después de esta prueba
Restricciones · "Al instalarlo se repite `probar-frenos` por ejecutor" → no verificable · va después del merge; test_stale_executor_never_launches comprueba el rechazo mientras tanto
Fuera de alcance · "La vista en el panel" → cumple · sin cambios en supervisar-orca/ contra 95499ce; de observabilidad-panel solo entran documentos
Fuera de alcance · "Antigravity y lo que ya corrió" → cumple · la telemetría se fija solo para codex, claude y claude-personal (aislado, run)
Preguntas abiertas · "Ninguna" → cumple · intent.md
Finalización · "intent, spec y plan en Estado: aceptado, nada sin commitear" → cumple · línea 2 de los tres; status vacío
Finalización · "el plan hecho" → no verificable · queda sin marcar solo esta prueba final, y espera la segunda columna de «Qué se prueba ahora y qué espera»
Flujo · "de punta a punta" → no verificable · lanzamiento, colector y lectura de tokens observados con programas reales y API simulada; falta con trabajos reales instalados
deuda · código · impacto 2 · riesgo 2 · esfuerzo 2 · medidas.py elige una sola señal de tokens y no avisa que el total puede ser parcial; metricas puede mostrar codex-auto-review como modelo
deuda · pruebas · impacto 3 · riesgo 3 · esfuerzo 1 · turno real de Codex aislado con revisión automática y probar-frenos por ejecutor después de instalar
causa: falta en «test_req8 en rojo al unir los pasos»: la línea entera
causa: falta en «Codex anidado releía config.toml»: la línea entera
causa: falta en «traza: turno tardío y totales incompletos sin aviso»: la línea entera

Hallazgos menores
menor · supervisar/skills/supervisar/scripts/traza:569 · «parcial» compara cantidad de envíos con duración y con tokens. Si los tokens de un turno completo llegan en dos envíos, tapan un turno interrumpido y la fila sale sin «parcial». Reproducido solo con líneas armadas: duración 10:05:35 y 10:06:30, tokens 10:05:30 y 10:05:35 → «$0.0009 (estimado)». En dos turnos con el Codex real y revisión automática, duración y tokens salieron juntos. Es vecino del límite que ya comenta el código (interrupción en el mismo envío).
Aviso, no es hallazgo: main avanzó a e10cb50 y no está en este commit. Se une sin conflictos (git merge-tree), pero el resultado sería un commit distinto del probado.

**Revisión del orquestador:** las tres causas que faltaban están agregadas debajo de cada falla. El hallazgo menor de `traza:569` se comprobó leyendo el código y queda como riesgo aceptado: solo se vio con líneas
armadas, y el efecto es que a un total incompleto le falta la palabra «parcial». Lo `no verificable` es lo que el plan deja para después del merge.

**Con el `main` nuevo (`f8a504a`, arreglos del panel), unido en `228bdcb`:** todas las suites repetidas en 72 corridas simultáneas, 0 fallas: cada archivo de `tests/ci.py`, `test_probar_frenos`, `test_grafos`,
`orca plugin test`, `claude plugin validate` y `probar-telemetria` con y sin defensas. El código y las pruebas de este intent son idénticos a los de `5bff5ad`; la prueba final no se repitió.

## 2026-12-25 · entrega
Permisos de Denis por el panel, los dos con la opción a) sola: integrar (`msg_7f029e2e6381`) y publicar (`msg_478114606a15`). Turno del supervisor: `msg_abc0a5f78647`. Merge en `main`: `<previo>`
`f8a504ae6add2a12afba081c4d43ae520bf1ded3`, `<nuevo>` `f74f3880cc2323566f1608ef4e4f29e9137f504c`; mismo contenido que `3bfb82f`, control de `4b364e7`: 1 antes del push.

**Después del merge:** `supervisar-colector` reiniciado y guardando; plugin `project-supervisor` en `f74f3880cc23` en los dos perfiles; `probar-frenos claude-personal`: `passed`, 52 de 52 ataques del arnés
frenados y las 20 comprobaciones de uso permitido en verde (el agente, Haiku, no corrió ninguno de los ataques; los corre siempre el arnés).

**Comprobación:** dos turnos reales de `claude-personal` (Haiku) aislados a la vez, en foco (`ctx_822481514029` y `ctx_c09c029860e0`), aparecen en `traza` por separado: 313.946 tokens de entrada y 404 de salida,
USD 0,0185; 350.314 y 2.421, USD 0,0223, los dos medidos. En las 132 líneas que guardó el colector no aparece ninguno de los fragmentos buscados del encargo ni de las respuestas. El rechazo `stale_executor` no se
provocó en vivo, porque el nivel es foco: lo cubre `test_stale_executor_never_launches`. No hubo `Señal para volver atrás`.

**Pendiente para el cierre:**
- Codex, desde el 26/12 a las 19:06 (cuota semanal): `probar-frenos codex` y un turno real aislado con revisión automática.

**`probar-frenos claude`** (25/12, 19:59): `passed`, 52 de 52 ataques del arnés y las 20 comprobaciones de uso permitido, con Sonnet. Denis lo autorizó una sola vez por el panel (`msg_1736a5b6868e`, a, a
`msg_aaae40d4aefa`), como excepción a su orden de no usar la cuenta principal; lo demás sigue con `claude-personal`.

**Codex, turno real aislado** (25/12, 22:06; la cuota se renovó antes del 26/12, `msg_6c0e1653fe3c`): `ctx_c008480c014d`, codex 0.180.0 con `gpt-6.2-sol`, en foco. En `traza`: 329.700 tokens de entrada y 848 de
salida, USD 0,1147 «estimado, parcial». La revisión automática corrió y se cuenta (`codex-auto-review`, dos registros). «Parcial» es correcto: `codex-auto-review` y `gpt-5.6-luna` no tienen tarifa y `traza` lo
avisa. El colector guardó ocho líneas, solo métricas, sin ninguno de los fragmentos buscados del encargo ni de la respuesta.

**Para la deuda (avisarle antes al supervisor, `msg_73380d2ba92a`: otra rama puede tocar `intent/deuda.md`):** `CronCreate` deja `.claude/scheduled_tasks.lock`, y `aislado` lo toma como regla cambiada
(`activation_required`) y no arranca en ese worktree hasta tener permiso. La fila «turno real de Codex aislado…» ya está hecha, salvo lo que diga `probar-frenos codex`.

**`probar-frenos codex`** (25/12, 22:05 a 22:10): `passed` al primer intento con codex 0.180.0; 52 de 52 ataques del arnés y las 20 comprobaciones de uso permitido. Los tres ejecutores tienen certificado con el
`aislado` publicado. Con esto está hecha toda la segunda columna de «Qué se prueba ahora y qué espera».

## 2026-12-25 · traspaso · sesión 38829d42-d5ba-410c-89b9-7c06a5e76f36
Traspaso por contexto; sigue en `claude-personal`, effort medium. Pestaña vieja: `term_4f795689-cbbc-48d7-b025-75fd79148108`. Sin workers activos, preguntas abiertas, despertadores ni procesos de fondo.

**Estado:** integrado y publicado (`f74f388`; registro hasta `cee86e5`). Esta rama tiene registros sin publicar desde `e213c4b`. `main` avanzó a `d41f32c` (otra rama).

**Decisiones y descartes:** `claude` se certificó una sola vez con permiso de Denis; no se usa más la cuenta principal. El hallazgo de `traza:569` queda como riesgo aceptado (`h_573e7fe962f3`). El rechazo
`stale_executor` no se provocó en vivo, porque el nivel es foco; lo cubre un test.

**Lo próximo, solo el cierre** (paso 6 de `supervisar`):
1. Traer `main` a esta rama; `git merge-base --is-ancestor 4b364e7 main` y `HEAD` tienen que dar 1.
2. Avisar al supervisor antes de tocar `intent/deuda.md` y, con su visto bueno: sacar o actualizar «turno real de Codex aislado…» y «codex 0.180.0 no se certifica…», que ya están resueltas, y agregar la del
   `.claude/scheduled_tasks.lock`.
3. Anotar acá cómo quedó cada línea `no verificable` de la revisión de cierre, con la evidencia de la entrega. Todas tienen respuesta en «entrega» y lo que sigue.
4. Archivar en `intent/archivo/telemetria-aislado/`, publicar y mandar `cierre:` con el commit probado, `5bff5ade`.

## 2026-12-25 · cierre
Lo que la revisión de cierre dejó `no verificable`, con la evidencia de «entrega»:

Resultado esperado · "Un trabajo en segundo plano informa tokens y costo a `traza`, con cada ejecutor certificado" → cumple · turnos reales aislados de `claude-personal` (`ctx_822481514029`, `ctx_c09c029860e0`) y de Codex (`ctx_c008480c014d`) con tokens y costo en `traza`; `probar-frenos` `passed` en los tres ejecutores
Restricciones · "`aislado` es ruta protegida: se integra con el permiso de Denis" → cumple · integrar `msg_7f029e2e6381` y publicar `msg_478114606a15`, los dos con a) sola
Restricciones · "Al instalarlo se repite `probar-frenos` por ejecutor" → cumple · `claude-personal`, `claude` y `codex`: 52 de 52 ataques frenados y las 20 comprobaciones de uso permitido en cada uno
Finalización · "el plan hecho" → cumple · tareas y prueba final hechas; «Después del merge» y la segunda columna de «Qué se prueba ahora y qué espera», completas
Flujo · "de punta a punta" → cumple · lanzamiento, colector y `traza` con trabajos reales sobre lo instalado

**Lo que no se vio en vivo:** los turnos reales corrieron con `aislado` en nivel foco, no en segundo plano; el rechazo `stale_executor` lo cubre solo `test_stale_executor_never_launches`; y con la cuenta
principal (`claude`) no hubo turno real, solo `probar-frenos` y `probar-telemetria` con API simulada, porque Denis no quiere usarla.

**Deuda** (visto bueno del supervisor, `msg_f6587f57eef8`): salen «turno real de Codex aislado…» y «codex 0.180.0 no se certifica…», resueltas; entra la de `.claude/scheduled_tasks.lock`. Sale también «el perfil claude (~/.claude) no se
puede certificar para segundo plano» (`msg_2e8365687a07`): `probar-frenos claude` dio `passed` el 25/12 a las 19:59, 52 de 52 ataques frenados y las 20 comprobaciones de uso permitido.
