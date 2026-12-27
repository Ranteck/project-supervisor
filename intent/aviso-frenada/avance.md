# Avance: aviso-frenada

## 2026-12-27 · traspaso · sesión 01cb87a1-563f-4b86-914b-b84983253681

Motivo: contexto sobre el umbral, antes de escribir el spec. Nivel foco. Rama sin pushear. Sin workers, preguntas ni gates abiertos.

**Hecho:** intent aceptado por Denis (`msg_6056c3d1ca0c`, respuesta `msg_73294e243707`, a, canal panel) y relevamiento en `relevamiento.md`.

**Decidido, para contárselo a Denis en el spec:**
- El aviso escondido se guarda en el worker del plugin, no en el panel: así la barra de estado y «Te necesitan» cuentan lo mismo.
- Lo que se muestra del pedido lo arma `estado` con el tipo de herramienta y, como mucho, el nombre del programa; nunca `message` ni `toolInput`.
- `orq-?` no cambia en `estado`: la skill `supervisar` lo usa. Se cambia cómo lo muestra el panel.

**Descartado:** esconder el aviso en el panel con un dato guardado (la barra seguiría contándolo); mostrar `message` recortado (lleva el comando).

**Abierto:**
- Reproducir el punto 5 con la pestaña `prueba-permiso`; el método está al final de `relevamiento.md`.
- Fijar el plazo (propuesta: 3 minutos) y dónde va la pista «Si no ves la pestaña acá…» cuando la fila se va.
- Leer cada cuánto actualiza su reloj `RelativeTime`, antes de elegir el arreglo de «dentro de 0 s».

**Lo próximo:** cerrar lo abierto, escribir spec y plan en borrador y mandárselos juntos a Denis como `pregunta:`, con la salvedad primero: si toca el aviso y no contesta, durante el
plazo nada le muestra que la pestaña sigue frenada. Sin tocar código hasta su OK.

## 2026-12-27 · traspaso · sesión d7069031-8118-4f7b-93fa-959f5d3bc8e3

Motivo: contexto sobre el umbral. Nivel foco. Rama sin pushear. Sin workers, tareas, preguntas ni gates abiertos.

**Hecho:** `spec.md` y `plan.md` en borrador, sin revisar y sin mostrar a Denis. Lo medido, en `relevamiento.md`, «Cerrado el 2026-12-27».

**Decidido, con su evidencia en el relevamiento:**
- Plazo de 3 minutos, igual para los tres tipos de aviso.
- El worker marca el aviso (`tocado`) en vez de sacarlo de la vista: el panel distingue «tocado» de «destrabado», y la pista se puede mostrar sobre los grupos.
- Clave: `terminal + since`. Corrige la propuesta del relevamiento, que sumaba `kind` y `pide`.
- Al vencer el plazo, el worker vuelve a leer: así se sabe si el cartel sigue abierto. Con temporizador propio, porque `schedule()` pisa el que haya pendiente.
- Corte en 76. «dentro de 0 s»: `key` con la hora en `RelativeTime`.

**Descartado:** armar `pide` desde `message` (lo escribe Claude Code y sus nombres no son los de las herramientas); una línea que avise «vuelve en 3 minutos»
(nadie la pidió; queda como salvedad para Denis); restar un segundo a la hora de la cabecera (el atraso llega a 15 s).

**Abierto: punto 5, sin reproducir.** La hipótesis de `ptyId` nulo del relevamiento es dudosa:
- La memoria 40621 dice que en la pestaña que no reanudó quedó una shell, así que puede tener `ptyId`, igual que una despierta sin foco (`connected: false`,
  `unverifiable`). No anotó `ptyId`.
- Leído en Orca 1.4.323: `ptyId` nulo da `exited`, salvo mientras está `starting` o `resuming`, que da `unverifiable` y `connected: false`. O sea que `ptyId` nulo con
  `unverifiable` también se ve unos segundos en una que está despertando bien.
- Candidata a mirar: `agents[]` de `orca worktree ps` (`hasLivePty`, `state`, `programStatus`) y `agentIdentity`.

**Medición:** `prueba-permiso` (quieta desde las 10:33) y `prueba-control` (`term_45e8f7f4-7403-419c-9263-8811e260fa93`, sesión `39927034-08af-482a-bbdf-dd111f7400c7`,
quieta desde las 10:37) se duermen tras unos 30 minutos sin foco. Con las dos dormidas:
1. Guardar la fila de `terminal list` y la de `worktree ps` de cada una.
2. Apartar la transcripción de `prueba-permiso`: confirmar antes su id de sesión (probable, sin confirmar: `0e611738-1104-4e93-a235-c8bc90274999`).
3. Despertar las dos con `orca terminal send --terminal <t> --text $'\x15'`, sin `--enter`, y guardar las dos filas cada segundo durante 1 minuto, y otra vez a los 5.
4. Buscar qué separa a la que falló de la de control, también mientras despierta. Si nada las separa, decirlo en el spec y replantear REQ-11.
5. Devolver la transcripción, cerrar las dos pestañas y borrar `/var/tmp/aviso-prueba*` y `/var/tmp/traspaso-aviso-frenada*.txt`.

**Lo próximo:** la medición; ajustar REQ-11, la tarea 1 y sus archivos; una revisión fresca de solo lectura de spec y plan (`repartir`, tipo revisión); y mandarlos juntos a
Denis como `pregunta:`, con la salvedad primero: si toca el aviso y no contesta, durante 3 minutos nada le muestra que la pestaña sigue frenada. Sin tocar código hasta su OK.

## 2026-12-27 · spec a aprobación · sesión 7c6a9f4c-0019-43d7-8de7-388ce24969e1

- **Medición hecha:** la señal de una sesión caída es que la fila pierde `agentIdentity`, no `ptyId` nulo. Está al final de `relevamiento.md`. Pestañas de prueba cerradas,
  transcripción devuelta y temporales borrados; las muestras, en las notas locales.
- **Dos revisiones frescas (Codex, solo lectura):** la primera rechazó, la segunda dio el spec por aprobado y el plan por aprobado con cambios. Los hallazgos y su desenlace
  están en `hallazgo` (`r_a50d69a5c120` y `r_d3a99a1a18d8`). Los arreglos al plan de la segunda pasada no tuvieron otra revisión.
- **Van en dos preguntas, no juntas** (lo pidió el supervisor, `msg_e109022257ad`): el spec es `msg_7060ebc4b72c`; con su aprobación, la del plan.
- **Lo próximo:** con `a)`, marcar el spec aceptado y mandar la pregunta del plan. Sin tocar código hasta ese OK.

## 2026-12-27 · plan a aprobación

- **Spec aceptado** por Denis (`msg_518ea1853cb4`, canal panel). La pregunta del plan es `msg_30be4e875ca6`; con `a)`, marcarlo aceptado, crear los cuatro pasos y traspasar en
  medium antes de lanzar workers.
- **Para el encargo de la tarea 1** (supervisor, `msg_b8c608c37496`): el riesgo «dar por caído a uno que despierta» no lo frena siempre el OK de Denis, como dice el plan. Desde el
  2026-12-26 el supervisor retoma sin preguntar a los orquestadores de este proyecto que Orca no logra despertar, después de mirar que no haya un proceso con esa sesión.
  Probar bien el caso «despertando» y, ante la duda, no marcar caído.

## 2026-12-27 · traspaso · sesión 7c6a9f4c-0019-43d7-8de7-388ce24969e1

Motivo: plan aceptado; la ejecución sigue en medium. Nivel foco. Rama sin pushear. Sin workers, preguntas ni gates abiertos.

**Hecho:** spec (`msg_518ea1853cb4`) y plan (`msg_3fee7368fa8d`) aceptados por Denis en el panel. Los cuatro pasos del plan están creados en `run_ad7ecafa0d3b`: paso 1
`task_32eaa0fce25c`, paso 2 `task_7ee935f31947`, paso 3 `task_cf8ab7bcc70a`, paso 4 `task_3d7f63b10605`. Sin código tocado.

**Decidido, para los encargos (no está en el plan):**
- Paso 1: `is_live_terminal` queda como está; la caída se decide en el run, por la pestaña de su alta. Si se cambiara la regla general, las pestañas temporales «Supervisar · »
  dejarían de contarse y una pregunta sin run se perdería. Vale también lo de `msg_b8c608c37496`, más arriba: ante la duda, no marcar caído.
- Paso 2: el worker guarda `terminal + since` con su vencimiento y no lo borra porque falte en una lectura fallida. La barra no se actualiza mientras falla la lectura global, como hoy.
- Paso 3: `Text` de Orca solo acepta `tone, muted, size, weight, truncate`; no hay límite de dos líneas.

**Descartado:** milisegundos en `since` (dos carteles en el mismo segundo no pasan en el uso normal y el segundo vuelve a los 3 minutos); tocar `responder` (ante una
pestaña con una shell sin agente, Orca ya avisa `recipient_delivery_held`).

**Sin medir:** la fila de una sesión en `aislado`, la de una recién abierta y la de una que arranca tras un reinicio de la PC. Las dos primeras son el arranque del paso 1.

**Lo próximo:** encargos de los pasos 1 y 2, en paralelo y cada uno en su worktree, con `repartir`; después el 3 y el 4. Lo que sigue está en «Entrega y vuelta atrás» del plan.

## 2026-12-27 · pasos 1 y 2 lanzados · sesión ee7ef73d-ab30-443a-8d3c-a0468292d75a

- `main` (`8e47bdf8`) integrado: trae el corredor de pruebas que tapa la configuración de la PC y pone un `orca` falso.
- Medidas la sesión nueva y la de `aislado` (final de `relevamiento.md`): la regla de la caída queda como dice el plan.
- Paso 1: `ctx_95cdcc812ab1`, rama `feat/aviso-frenada-p1`. Paso 2: `ctx_d546532a7d8a`, rama `feat/aviso-frenada-p2`. Los dos en Sonnet medium.
- **Lo próximo:** revisar cada entrega (8.2), integrarla acá, borrar su worktree y lanzar el paso 3.

## 2026-12-27 · paso 1 integrado

- Paso 1 aceptado (`59f74d8d`, integrado en `e5b31752`). Diff leído, 181 tests de `test_estado.py` en verde y salida idéntica a la del `estado` anterior con los datos reales.
  En la suite de `supervisar` queda en rojo solo `test_catalogo`, hasta fijar el release en el paso 4.
- **Turno de `main` otorgado** por el supervisor (`msg_bf0fea95771e`): `main` está en `53698071`. Traerlo antes de la prueba final y avisarle el SHA antes de `freno pedir`.
- **Para el adversario:** una pestaña que Orca restaura tras reiniciar la PC y tarda en mostrar `agentIdentity` saldría caída en ese momento (sin medir).

## 2026-12-27 · paso 2 integrado, paso 3 y adversarios en curso

- Paso 2 aceptado (`9c723b33`, integrado en `8f99ceea`): código y tests leídos, `orca plugin test` 866 de 866 y `check` en verde.
- Fuera del plan, aceptado: en los 5 segundos después de tocar, el panel recibe la vista guardada, para que el aviso se vaya sin esperar a Orca; enseguida relee.
- Paso 3: `ctx_ff1b95f46e5f`, rama `feat/aviso-frenada-p3`. Adversarios de los pasos 1 y 2, en paralelo: ramas `feat/aviso-frenada-adv1` y `feat/aviso-frenada-adv2`.
- **Lo próximo:** revisar esas entregas y anotarlas con `hallazgo`; arreglos si hacen falta; paso 4 (release, README, captura).

## 2026-12-27 · traspaso · sesión ee7ef73d-ab30-443a-8d3c-a0468292d75a

Motivo: contexto sobre el umbral. Nivel foco. Rama sin pushear. Sin preguntas ni gates abiertos.

**Hecho:** pasos 1 y 2 integrados y aceptados. Los dos adversarios revisados y anotados (`r_469640112696`, paso 1; `r_0b33473c1835`, paso 2). El arreglo del paso 1 está integrado
(`3b7fa9df`): 5 tests del adversario y 181 de `test_estado.py` en verde.

**En curso:** paso 3, worker `ctx_ff1b95f46e5f`, rama `feat/aviso-frenada-p3`. Al traspasar no había commiteado ni entregado.

**Arreglo del paso 2, decidido y sin lanzar** (hija de `task_7ee935f31947`; va después de integrar el paso 3, porque los dos tocan `panel.tsx`). Los tests en rojo están en
`feat/aviso-frenada-adv2` (`be11bade`), que conserva su worktree. Se arreglan tres:
- `h_13ea21126421`: si la lectura falla al vencer los 3 minutos, la barra queda sin el aviso hasta 4 minutos. Al fallar, `showAgain` escribe la barra con la última vista buena, ya
  sin `tocado` e incompleta. El test del adversario espera la recuperación de Orca; pedir además que la barra lo muestre apenas falla.
- `h_aef818fd2a26`: «Actualizar» en los 5 segundos después de tocar devuelve la vista vieja. Con `refresh: true` no vale el atajo.
- `h_6bfd3546f9f7`: la pista tapa el cartel «Te toca algo más abajo». La pista solo tiene que callar «Nadie te necesita».

Los otros siete tests del adversario se borran: riesgo aceptado o descartado. En especial, la PC suspendida (el plazo cuenta solo el tiempo despierto, a lo sumo 3 minutos más) y
la lectura lenta al vencer (segundos).

**Riesgos aceptados, para contárselos a Denis en el cierre:**
- Reabrir desde el panel a un caído cuya pestaña quedó abierta con una shell espera 30 segundos y pide cerrarla; cerrada, se reabre. Que el README lo diga.
- Una pestaña que Orca restaura tras reiniciar la PC y tarda en traer `agentIdentity` puede figurar caída un momento (ya estaba en el plan). La sesión que despierta lo trae siempre.
- Una palabra corta en minúsculas pegada en lugar del programa se ve en el aviso.

**Para revisar el paso 3:** el encargo no le decía que no commitee `graphify-out/`: mirarlo en el diff.

**Lo próximo:** revisar e integrar el paso 3; lanzar el arreglo del paso 2; paso 4 (release en el catálogo, README, captura antes y después a 371 y 320 px; el «antes» está en las notas
locales); después, «Entrega y vuelta atrás» del plan. `test_catalogo` queda en rojo hasta el paso 4. El turno de `main` ya es nuestro (`msg_bf0fea95771e`): traer `main`, recargar
`supervisar` y `ai-native-sdlc` antes de la prueba final, y avisarle el SHA al supervisor antes de `freno pedir`.

## 2026-12-27 · paso 3 integrado, arreglo del paso 2 en curso · sesión 51cd4257-4d0c-454d-a04e-77acb1d0b431

- Paso 3 aceptado (`c58b45d4`, integrado en `d20185cb`): diff leído, `orca plugin test` 872 de 872 y `check` en verde. Fuera del encargo, aceptado: el nombre con palabras también en
  los avisos de pestaña y en los avisos cerrados ya guardados, y la `key` en la antigüedad de las filas y en «Avisado».
- Arreglo del paso 2: `ctx_a92f48954863`, rama `feat/aviso-frenada-arr2`; encargo en las notas locales (`brief-arreglo-paso-2.md`).
- Paso 4: README hecho (`e44a1499`) y capturas «antes» en las notas locales. La captura «después» va tras el merge: `orca plugin shot --scenario` pide la ventana de Orca oculta. Ahí
  hay que mirar también el resaltado de las filas, que ahora tiene el aire solo abajo.
- `main` integrado hasta `53698071`.
- **Lo próximo:** revisar e integrar el arreglo; release en el catálogo; las revisiones y audits de «Antes de la prueba final» del plan.

## 2026-12-27 · arreglo del paso 2 integrado, revisiones hechas, arreglos en curso

- Arreglo del paso 2 aceptado (`5528a22b`, integrado en `0c0393f6`): diff leído; `orca plugin test` y `check` en verde sobre la rama integrada.
- `/code-review medium` (`r_795e86bfc2ba`) y `pr-review-toolkit` más los tres audits (`r_71ea9dded03f`), sobre `53698071..0c0393f6`. Los importantes del código, comprobados: un trabajo con alta de
  más de 7 días y la pestaña en una shell desaparecía con sus preguntas; y otro cartel con la misma hora podía quedar escondido (no se pudo confirmar en Orca; se arregla igual).
- Arreglos: `ctx_69ad5005d5f8`, rama `feat/aviso-frenada-arr3`; encargo en las notas locales (`brief-arreglos-revision.md`).
- **A mirar en la captura de después del merge:** el ícono con la primera línea, el corte a 76, la insignia «?» con dos líneas, si el resaltado queda descentrado y si la pista sin su fila se
  entiende sola.
- **Para la limpieza:** `feat/aviso-frenada-adv2` tiene tests descartados y no se integra.
- **Lo próximo:** revisar e integrar los arreglos; repetir los audits sobre el commit final si cambió el panel; release; prueba final.

## 2026-12-27 · arreglos integrados, release fijado y prueba final lanzada

- Arreglos de las revisiones aceptados (`08471389`, integrado en `a4c674ee`): diff leído. Los audits se repitieron sobre lo que cambió: Unslop Anything e Impeccable sin hallazgos; Unslop, una frase
  del README, corregida. Release fijado en `9883ac54`; después no cambió `supervisar-orca/`.
- Sobre `9883ac54`, en verde: `tests/ci.py` en todas sus carpetas, los cuatro `tests/*.sh`, `orca plugin test` 880 de 880 y `check`.
- El plan dice ahora que el aviso tocado se anota también con su tipo y su pedido.
- Paso 4: README y release hechos. La captura «después» queda para después del merge.
- **Lo próximo:** con la prueba final aprobada, avisarle el SHA al supervisor, `freno pedir`, integrar y hacer «Después del merge».

## 2026-12-27 · prueba final · run run_ad7ecafa0d3b · task_5b463094200e

prueba final: aprueba · commit 90c085d999f544c112905457be35394e7f265f41

### Comprobación previa
- `git rev-parse HEAD` → `90c085d999f544c112905457be35394e7f265f41` (coincide), `git status --porcelain` → vacío (al inicio y al final).
- `python3 .../supervisar/scripts/nivel` → `foco` (origen: `archivo`); sin `firma verificar` requerido.
- `python3 .../supervisar/scripts/grafos` → `exit 0` (`graphify: creado`, `codegraph: creado`).
- `origin/main` (`53698071`) es ancestro de `HEAD` (`git merge-base --is-ancestor origin/main HEAD` → exit 0).

### Comandos y suites
- `python3 tests/ci.py` → exit 0 (`resultado: VERDE`, 1837 corridas en 7 carpetas de Python, 0 fallas, 13 excluidas, 1 salteada por falta de pytest en caché de uv del host).
- `bash tests/espejos.sh` → exit 0.
- `bash tests/plugin.sh` → exit 0 (`Ran 1685 tests`, `OK (expected failures=10)`).
- `bash tests/readme.sh` → exit 0 (`OK: root README and 6 folder READMEs verified`).
- `bash tests/supervisar-orca-copia.sh` → exit 0 (las 9 copias idénticas, incluido `estado`).
- `cd supervisar-orca && orca plugin test` → exit 0 (880/880 en 28 archivos).
- `cd supervisar-orca && orca plugin check` → exit 0 (`orca-plugin.json: ok`, 22 escenarios).

### Escenarios
- Permisos y secretos (`git push origin rama` → `correr git push`; clave delante o URL con token → `correr un comando`; sin claves ni tokens en JSON ni registros) → pasa (probado directo con `tab_notices`, `command_request` y claves inventadas: `git_push='correr git push'`, `CLAVE=<inventada> curl https://sitio.invalid/?token=<inventado>='correr un comando'`, URL sola con token=`'correr un comando'`, `curl https://sitio.invalid/?token=<inventado>='correr curl'`; `secret1_in_json=False`, `secret2_in_json=False`, `secrets_in_logs=False`; además `test_avisos_permiso_dice_que_pide`, `test_avisos_pide_llega_solo_en_el_permiso` y `test_avisos_pide_no_deja_salir_nada_mas_del_comando`).
- Tocar un aviso sale de lista, «Te necesitan» y barra; vuelve a los 3 minutos si sigue el mismo cartel; no vuelve si se destrabó; se ve si falla la lectura → pasa (`worker.test.ts` y `panel.test.tsx` REQ-3/REQ-4, `vigia-worker.test.ts` REQ-3).
- Otro cartel de la misma pestaña se ve enseguida, también con la misma hora → pasa (`worker.ts:74-75` usa `[terminal, since, kind, pide ?? null]`; tests REQ-5 en `worker.test.ts:5573-5625`).
- Orquestador en shell figura caído con sus preguntas, también con alta de más de 7 días, y uno dormido o despertando no → pasa (`test_caidos_por_shell_en_la_pestana_del_alta`, `test_caidos_por_shell_no_figura_vivo_en_ninguna_parte`, `test_caidos_por_shell_con_mas_de_7_dias_sigue_visible`, `test_caidos_por_shell_queda_como_hoy_sin_datos` y `test_adversario_aviso_frenada.py`).
- Pregunta sin trabajo anotado nunca muestra «?» ni «orq-?», y corte en 76 solo en la lista → pasa (`panel.tsx:88-94, 139, 355, 371, 381, 791, 794, 834, 1039, 1065, 1138`; grep confirma `title(..., 76)` solo en `panel.tsx:791`; tests REQ-8 y REQ-9 en `panel.test.tsx:4882-4962`).
- Copias de `estado` idénticas y `supervisar/orca-catalog.json` coincide con `orca plugin release-entry supervisar-orca --json` y `git subtree split --quiet --prefix=supervisar-orca HEAD` → pasa (`diff -u` sin diferencias; `subtree_split=8048b0f051e3d3960238e4f2ce490717be52a173` igual a `releases[0].commit`; `contentHash=ca98e6c5593d8c87ff0e358ba2a05082f3439a3189f71957a52225b678a3b6fb` y el resto de campos coinciden).

### Entrega y vuelta atrás
- `intent/aviso-frenada/plan.md:62-67` tiene los cinco campos completos (`Antes de la prueba final:`, `Después del merge:`, `Comprobación:`, `Señal para volver atrás:`, `Cómo deshacer:`) → cumple.
- `Antes de la prueba final:` verificado: `main` (`53698071`) integrado; adversario presente (`supervisar/tests/test_adversario_aviso_frenada.py` y `avance.md`, `r_469640112696`, `r_0b33473c1835`); `/code-review medium` (`r_795e86bfc2ba`), `/pr-review-toolkit` y audits `unslop`, `unslop-anything` e `impeccable` registrados en `intent/aviso-frenada/avance.md` (`r_71ea9dded03f` y repetición tras `a4c674ee`); release en catálogo coincidente con `release-entry` y `git subtree split`. Turno de `main` y `freno` aplican al integrar.

### Revisión de cierre (contra `intent/aviso-frenada/intent.md`)
- Resultado esperado · "El aviso dice qué pide la pestaña." → cumple · `estado:829-896`, `panel.tsx:829`, tests REQ-1 verdes.
- Resultado esperado · "Al tocarlo, Orca abre esa pestaña y el aviso se va del panel y de la cuenta «Te necesitan»." → cumple · `worker.ts:813-832`, `panel.tsx:1172-1174, 1231-1235`, `vigia-worker.ts:138-140`, tests REQ-3 verdes.
- Resultado esperado · "Si a los pocos minutos la pestaña sigue en el mismo cartel, el aviso vuelve. Un cartel nuevo aparece como aviso nuevo." → cumple · `worker.ts:20, 74-75, 355-366`, tests REQ-4 y REQ-5 verdes.
- Resultado esperado · "el ícono de cada pregunta queda a la altura de su primera línea" → cumple · `panel.tsx:785-803, 825-845` (aire movido debajo con `RowSpace`); la verificación visual real en Orca queda no verificable hasta `Después del merge:`.
- Resultado esperado · "una pregunta larga no deja una palabra sola en una tercera línea" → cumple · `panel.tsx:791` corta en 76 solo en la lista (tests REQ-8 verdes); la captura a 371 y 320 px en Orca real queda no verificable hasta `Después del merge:`.
- Resultado esperado · "una pregunta sin trabajo anotado no muestra «?» donde va el nombre" → cumple · `panel.tsx:88-94, 139, 355, 371, 381, 794, 834, 1039, 1065, 1138`, tests REQ-9 verdes.
- Resultado esperado · "la cabecera no dice «Actualizado dentro de 0 s»" → cumple · `panel.tsx:780, 907, 1265` y `linea-panel.tsx:180, 388` con `key={at}` en `RelativeTime`, tests REQ-10 verdes.
- Resultado esperado · "un orquestador cuya sesión se cayó y Orca no pudo reanudar no figura «vivo»." → cumple · `estado:1317-1337, 1411-1464, 1537, 1545`, tests `test_caidos_por_shell_*` y `test_adversario_aviso_frenada.py` verdes.
- Restricciones · "Lo que pide la pestaña puede llevar secretos: el panel no lo muestra entero." → cumple · `estado:829-867`, `fuentes.ts:741-744`, sin `toolInput`/`toolName`/`pide` en logs; prueba directa con claves inventadas sin fugas.
- Restricciones · "Ante la duda, el aviso se ve: una pestaña frenada no puede quedar escondida para siempre." → cumple · `tocado` solo en memoria con plazo de 3 min, `panel.tsx:1173` y `worker.ts:346-352` muestran el aviso ante lectura fallida.
- Restricciones · "La caída del orquestador se reproduce antes de arreglarla." → cumple · `intent/aviso-frenada/relevamiento.md:56-85` registra la medición real previa (dormida, despertando, no reanudada, despierta sin foco, nueva y aislado).
- Restricciones · "Una sola entrega, con tests, captura real antes y después, y los audits de Unslop, Unslop Anything e Impeccable." → no verificable · tests verdes y audits registrados en `avance.md`; la captura real «después» va en `Después del merge:` (Orca no captura una versión sin instalar con la ventana a la vista).
- Fuera de alcance · "Botones Sí y No en el panel para contestar el permiso" → cumple · `panel.tsx:814-845` solo enfoca la pestaña.
- Fuera de alcance · "Retomar solo a un orquestador caído." → cumple · el diff no agrega reanudación automática.
- Preguntas abiertas · "Cuántos minutos son «pocos minutos»" → cumple · fijado en `spec.md` (REQ-4: 3 minutos) y `worker.ts:20`.
- Preguntas abiertas · "Qué parte del pedido se puede mostrar sin exponer secretos" → cumple · fijado en `spec.md` (REQ-2) y `estado:829-867`.
- Finalización · "intent, spec y plan en Estado: aceptado, plan hecho y nada sin commitear" → cumple · los tres en `Estado: aceptado` con firma de Denis, `git status --porcelain` vacío.
- Después del merge · "orca plugin update y restart; claude plugin update en los dos perfiles; captura real a 371 y 320 px" → no verificable · corresponde a después del merge, fuera del alcance pre-merge.
- Flujo · "ejecución en contexto nuevo" → cumple · corrido por este worker de prueba final sobre `90c085d999f544c112905457be35394e7f265f41`, sin editar archivos del repo ni `avance.md`.

## 2026-12-27 · traspaso · sesión 51cd4257-4d0c-454d-a04e-77acb1d0b431

Motivo: contexto sobre el umbral, con la prueba final aprobada. Nivel foco. Rama sin pushear. Sin preguntas ni gates abiertos, workers activos, despertadores ni procesos de fondo.

**Hecho:** los cuatro pasos aceptados, release fijado y prueba final aprobada sobre `90c085d9`. Después de ese commit solo cambia este archivo.

**Lo próximo, en orden** (paso 6 de `supervisar` y «Entrega y vuelta atrás» del plan):
1. Traer `main` si avanzó de `53698071` (si trae más que documentos, repetir las pruebas). Avisarle el SHA al supervisor: el turno ya es nuestro (`msg_bf0fea95771e`).
2. `freno comprobar` y, si lo pide, `freno pedir` para integrar y para publicar; el OK de Denis va por el panel, con gate.
3. Anotar el SHA previo, integrar, `orca plugin update` y `restart`, `claude plugin update` en los dos perfiles, comprobar `contentHash` (`ca98e6c5…`) y un permiso real que se va y vuelve.
4. Captura «después» a 371 y 320 px con `orca plugin shot local.supervisar-orca --width <px> --out <archivo>`, contra `antes-371.png` y `antes-320.png` de las notas locales. Mirar lo de «A mirar en la
   captura», más arriba. Si el resaltado queda descentrado o la pista sin fila no se entiende, es un arreglo aparte.
5. Limpieza: worktrees `aviso-frenada-pf` y `aviso-frenada-adv2`. La rama `feat/aviso-frenada-adv2` no está integrada, a propósito: tiene los tests descartados, y borrarla sin integrar pide el OK
   de Denis. Después archivar, repetir las pruebas, pushear y mandar el `cierre:`.

**Para contarle a Denis en el cierre:** los riesgos aceptados del traspaso anterior; durante los 3 minutos nada muestra que la pestaña sigue frenada; y que otro cartel con la misma hora y el mismo
pedido también espera esos 3 minutos.

## 2026-12-27 · integrado, instalado y publicado · sesión 7b49b965-1afa-4876-aa14-570dc61dbcd1

- `<previo>` `53698071` → `<nuevo>` `67987d15`, por fast-forward, con los OK del freno para integrar (`msg_fceb12d01c97`) y publicar (`msg_bbf0367909bd`). Pusheado.
- Después del merge: `orca plugin update` y `restart`; `claude plugin update` en los dos perfiles (`67987d153d61`). El `contentHash` instalado es el del release (`ca98e6c5…`).
- Captura «después» a 371 y 320 px, en las notas locales: el ícono está a la altura de la primera línea, los títulos largos terminan en dos líneas y la cabecera dice «Actualizado hace 10 s». La de 320 sale
  cortada a la izquierda, igual que la de «antes». No había ningún aviso de pestaña: su fila, el resaltado y la pista siguen sin verse en Orca real.
- Permiso real en una sesión descartable: `estado` la da por frenada y arma «correr claude plugin». En modo auto ese pedido no frena.
- **Sin comprobar en vivo:** que el aviso se vaya al tocarlo y vuelva a los 3 minutos. El aviso sale solo para orquestadores y el supervisor, y `orca plugin shot --act` pide la ventana oculta. Denis aceptó
  publicar y cerrar así (`msg_731a9b02169a`, a); queda en la deuda. Con el próximo aviso que toque, `orca plugin logs` debe mostrar `panel.focus` con `hidden: true`. Si no vuelve, se deshace según el plan.
- Limpieza: borrados los worktrees y ramas `aviso-frenada-pf` (integrada) y `aviso-frenada-adv2` (`be11bade`, sin integrar, con el OK de `msg_68aca4e9a9de`).
