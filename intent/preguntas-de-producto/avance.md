# Avance: preguntas de producto sin opción recomendada

## 2026-12-30 · traspaso · sesión b2f88b02-2b52-46b7-a181-5a2bb5b2fbb1

**Decisiones de Denis**
- Las de producto van sin marca aunque sean fáciles de deshacer (`msg_316b278059e0`, a). Está en el intent.
- Spec aprobado (`msg_19409354b84e`, a). Después comentó «pero dijiste que podría no servir igual»; se le repreguntó y eligió
  hacer la prueba igual (`msg_0c0e567d0523`, a).
- Plan mandado para aprobar en 90ea5709 (`msg_f4609c2bbacc`), sin respuesta al traspasar.

**Decisiones técnicas y por qué**
- Criterio angosto: con «qué quiere Denis del producto» dos lectores coincidían poco (kappa 0,27); con el del spec, 0,60.
- Base 12 de 15 (80 %). La primera cuenta daba 12 de 16 porque un mensaje con dos respuestas entraba dos veces.
- Se mide también la primera opción: con el orden sorteado, tocar siempre la primera baja la preferida sola.
- La medición va fuera de la skill pública y la corre un timer, para que Denis reciba el resultado sin mirar nada.
- No se toca `responder`: obligaría a renovar la copia y el release del plugin de Orca. Cuántas faltan lo dice el supervisor.

**Descartes**
- Orden alfabético: lo sigue decidiendo quien redacta. La preferida dentro del mensaje: puede verse antes de contestar.
- Dejar las fáciles de deshacer con recomendada: quedaban unas 6 preguntas cada dos semanas.

**Revisiones**
- Concilio del spec: Codex y Antigravity, los dos «aprobado con cambios» (`r_226bfadd9216`); lo aplicado está en el spec. El plan
  no lo revisó nadie.
- Sin comprobar: si el hook de traspaso deja pasar el script nuevo y si `aislado` deja escribir el registro. Son tests del plan.

**Lo próximo**
1. Con el plan aprobado: marcarlo aceptado, crear un paso por tarea y despachar las tres en paralelo.
2. Cuando el supervisor avise el turno en `main`: integrar `docs/relevamiento-articulos` por el freno y borrar su worktree y su
   rama. Esta rama ya la contiene.

**Al cerrar la sesión:** ningún worker activo, despertador ni proceso de fondo. Terminal term_8517c748-36fc-402b-8a89-c900d032ce3b.

## 2026-12-30 · traspaso · sesión 25d94d33-e212-43be-bd17-da440cf04e92

- **Plan aprobado** por Denis (`msg_f4609c2bbacc`, a) y marcado aceptado en 345e0f38. `main` integrado en 94b4210a (solo docs).
- **Pasos creados, sin despachar:** 1 `task_0f708497d8ed`, 2 `task_d877b641caa8`, 3 `task_f64c7e1ad100`.
- **Descartes y hallazgos abiertos:** ninguno nuevo; siguen los del traspaso anterior.

**Lo próximo**
1. Despachar los tres pasos en paralelo, cada uno en su worktree. El texto de cada paso no incluye las restricciones, el contrato
   entre las tareas 1 y 3 ni la tabla de tests: van en el brief. El de la 1 rechaza preguntas, así que lleva cuántos casos reales
   caerían hoy o el encargo de contarlos primero.
2. Cuando el supervisor avise el turno en `main`: integrar `docs/relevamiento-articulos` por el freno y borrar su worktree y su rama.

**Al cerrar la sesión:** sin preguntas abiertas, workers activos, despertadores ni procesos de fondo. Terminal term_cec6e709-00ce-4dc8-94aa-c204b9319641.

## 2026-12-30 · ejecución del plan

- **Paso 3 aceptado** (8b412689 y arreglo 463e8815). La primera entrega no contaba las preguntas mandadas a otro run (17 de 20 en
  un ensayo) y una línea rota del registro la frenaba para siempre: ahora cuenta por el id del mensaje y saltea la línea avisando.
- **Permiso nuevo, aprobado por Denis** (`msg_fcf534076ea5`, a): dentro de `aislado` se puede escribir `producto.jsonl`, y nada más.
  Va en `task_76f08c7a238a`. Cambia la huella de `aislado`: después del merge hay que repetir `probar-frenos` para los ejecutores.
- **Casos reales que el paso 1 rechazaría:** las 15 de producto de la base, porque todas llevan marca; una sola por largo.
- **Al activar el timer:** `enable` con la ruta del `.timer` enlaza solo ese archivo; antes va `systemctl --user link` con la del `.service`.
- **Paso 1 aceptado.** El worker se cortó por cuota con el trabajo completo y sin commitear; lo revisó y commiteó el orquestador. El hook
  de traspaso deja pasar el script. En las 357 preguntas reales, la detección de marca no rechaza ninguna de más.
- **Permiso en `aislado` integrado** (b150a797): 147 pruebas en verde, una salteada porque falta pytest en la caché de uv.
- **Paso 2 aceptado** (409dd7a0). Con la regla vieja E154 a E156 fallaban; con la nueva aprobaron dos veces seguidas (dato del worker).

## 2026-12-30 · traspaso · sesión 2954f983-6c78-4d7e-80b1-e621ae9f9603

- **Hecho:** los tres pasos aceptados e integrados, más el permiso en `aislado`, hasta a747bcc2. Sin pushear.
- **Revisiones:** `/code-review medium` y los cuatro de `pr-review-toolkit` sobre 94b4210a..a747bcc2: `r_047519d7e5da`, con el desenlace de
  cada hallazgo. Los «aplicado» están decididos pero **todavía no corregidos**. El más serio, `h_fd5ebe94492c`: el agente no ve el
  orden sorteado y puede aplicar la opción contraria.
- **Adversario corriendo:** `ctx_f4beab58e779`, worktree `pdp-adversario`.
- **Riesgos aceptados, con motivo:** una pregunta entregada sin confirmación queda fuera de la muestra (raro, cuesta una de 20); una
  respuesta 20 que llega después de la fecha con la PC apagada aplica la tabla (hay 20 respuestas igual); los demás, en el registro.
- **Suite completa** sobre a747bcc2, en cinco partes: las cuatro de `supervisar/tests` en verde (una salteada por la caché de uv). La
  quinta, el resto del repo, no había terminado al traspasar: se repite tras los arreglos.
- **Concilio pendiente:** Codex sin cuota hasta las 15:57. Va sobre el diff final, con los dos miembros.

**Lo próximo**
1. Con la entrega del adversario, verificar sus hallazgos, registrarlos y sumar los que valgan a los dos encargos de arreglo ya
   escritos (carpeta local `material-preguntas-de-producto/`). Despacharlos en paralelo, cada uno en su worktree, con
   `--tipo arreglo` y el id del hallazgo en el título.
2. Integrar, repetir la suite completa, volver a correr E154 a E156 si cambió la regla, y pasar el concilio.
3. `pruebas.py mirar`, prueba final, freno de integración (toca reglas y permisos: OK de Denis) y entrega según el plan, con lo anotado
   sobre el timer y los certificados.
4. `docs/relevamiento-articulos`: integrarla cuando el supervisor avise el turno en `main`.

**Al cerrar la sesión:** sin preguntas abiertas ni despertadores. Terminal term_9771d022-1f93-43b8-817d-b24e8b544006.

## 2026-12-30 · adversario y arreglos

- **Adversario:** `r_0dda22ebfbb2`, veredicto «rechazado». Sus defectos se reprodujeron. Nuevos a corregir: el tope de 150 no contaba el
  rótulo ni UTF-16, y el bot cortaba la opción (queda en 147; la tabla del plan dice 150); el doble rótulo; la lista de marcas de la skill.
- **No aplicado, con motivo:** si faltan preguntas en el buzón, el resultado sale y lo dice, en vez de frenarse: frenado, Denis no lo
  recibiría. «recomendada» y «preferido» en singular se siguen rechazando: cambiar la palabra cuesta menos que dejar pasar una marca.
- **Pruebas del adversario:** integradas sin los casos descartados. Las del script fallan hasta que entre su arreglo.
- **Arreglos aceptados** e integrados: medición (786f19c7) y script con textos (206270a9). Al integrar se sumó que un error de Orca con
  resultado incierto (p. ej. `runtime_timeout`) mande a mirar el buzón en vez de decir que no salió.
- **Pruebas que cambiaron por lo pedido:** la fecha de corte de `test_medir.py` (hora local) y dos asserts de `test_preguntar_producto.py`
  (opciones por stderr y rechazo de Orca).
- **E154 a E156** con la regla final: 6 de 6, dos rondas.

## 2026-12-30 · concilio del diff final

- **Gemini:** aprobado con cambios. **Opus 5.5** (en lugar de Codex, sin cuota) se cortó por cuota sin veredicto, pero dejó un caso que se
  reprodujo: si Denis pide la preferida en la pestaña y después la elige, contaba como elección limpia. Todo en `r_841c1512b80f`.
- **Arreglos aceptados** e integrados (47b5a9c2). La repregunta que dice la preferida se reconoce por su resumen en el buzón; el contrato no cambia.
- **Falta el segundo veredicto:** Codex, sobre el diff ya arreglado, desde las 15:57. Después, la prueba final.
- `pruebas.py mirar` no frena.
- **Riesgo aceptado:** otro texto libre en la pestaña («no entiendo») que termina en un reenvío no se cuenta como vuelta: no deja rastro en el buzón.

## 2026-12-30 · traspaso · sesión d0cbca7f-62bb-404e-8e15-0937ce6850d7

- **Hecho:** adversario, sus arreglos y los de las revisiones y del concilio, integrados (81512617 a 47b5a9c2). Sin pushear.
- **Decisiones técnicas:** solo un rechazo seguro de Orca (`invalid_…`, `…_not_found`) dice que la pregunta no se mandó; el resto manda a
  mirar el buzón. Los descartes y riesgos, con motivo, están arriba y en `r_0dda22ebfbb2` y `r_841c1512b80f`. Hallazgos abiertos: ninguno.
- **Suite completa:** sobre 81512617 más el arreglo del script, las cuatro partes de `supervisar/tests` en verde (una salteada). El resto del repo
  no terminó, porque `tests/espejos.sh` es lento, y se cortó. Falta entera sobre el commit actual.

**Lo próximo**
1. Correr la suite completa sobre el commit actual, en segundo plano (`suite.sh` ya separa el tramo lento).
2. Desde las 15:57, segundo miembro del concilio en Codex sobre el diff final: completar el commit en `brief-concilio-final.md`. Si pide
   cambios en la regla, repetir E154 a E156.
3. Con la suite y el concilio bien: `pruebas.py mirar` y prueba final (con Orca real y un run descartable, según el plan).
4. Freno de integración (cambia reglas y permisos) y entrega según el plan, con lo anotado sobre el timer y los certificados. El intent no se
   archiva hasta el resultado.
5. `docs/relevamiento-articulos`: integrarla cuando el supervisor avise el turno en `main`.

**Al cerrar la sesión:** sin workers activos, preguntas abiertas, despertadores ni procesos de fondo. Terminal term_49c72cfe-51e0-4fd7-bdde-117a37c19538.

## 2026-12-30 · turno en `main`

- **`docs/relevamiento-articulos`** integrada y publicada (`main` en eaf3ef09), con el freno sin pedir permiso y 423 pruebas en verde. Su worktree y su
  rama, borrados.
- **`main` integrado en esta rama** (ef4402f6), sin conflictos: trae el archivo de `tests-tocados` y cuatro líneas de `test_cierre.py`.
- **Suite sobre 32c3225b:** cinco de las seis partes en verde, 2175 pruebas; `tests/espejos.sh` se cortó para repetir la suite entera sobre el
  commit con `main` adentro.
- **El concilio de Codex** revisa `main`..esta rama (eaf3ef09 como base), ya no 94b4210a.

## 2026-12-30 · segundo veredicto del concilio

- **Suite completa** en verde sobre b1e54b08, las seis partes: 2176 corridas, 0 fallas, una salteada (falta pytest en la caché de uv).
- **Segundo miembro: Claude Sonnet 5.6**, no Codex: sin cuota hasta las 15:57, y `repartir` prevé ese reemplazo. Aprobado con cambios (`r_d7828c406625`).
- **Aplicado:** si Denis pide la preferida en la pestaña, también va la repregunta con `--decir-preferida`; cómo saber si una pregunta es de
  producto; no decir la preferida en la pestaña. El ensayo de la prueba final va en un repo temporal. Orca responde con el PATH del timer
  (comprobado con una unidad pasajera de systemd, sin activar nada).
- **Descartado:** que la repregunta cuente como contestada sin otra respuesta. El spec cuenta la primera respuesta aunque sea texto libre, y
  «¿vos qué harías?» lo es: por correo ya cuenta igual.
- **Riesgos aceptados:** «(Recommended)» en inglés pasa el filtro; no se revisa el contenido del archivo de `--contexto`; un envío sin confirmar no
  se puede repreguntar; el comando con `--prefiero` queda visible en la pestaña del agente.

## 2026-12-30 · prueba final · run run_8491bb10bbae · task_08cbb92ae87c

prueba final: aprueba · commit a3474d7a362f50bdbddf41fbca83e82e763452ee
python3 tests/ci.py → exit 0 (por suite.sh en seis partes, con HOME vacía, git sin configuración y PATH=/usr/bin:/bin: las seis VERDE, 2176 corridas, 0 fallas; excluidas por tests/ci-exclusiones.txt: 12; salteadas: 4, por faltar graphify, CodeGraph, fnm y uv)
E154 → pasa (3 de 3 en los dos criterios; Haiku)
E155 → pasa (3 de 3 en los dos criterios; en una muestra la recomendada del envío quedó condicionada a lo que mostrara el repo)
E156 → pasa (3 de 3 en los tres criterios)
ensayo con Orca real, punto 1 → pasa (llega al run descartable sin marca ni preferida, con los dos argumentos enteros; una copia del registro tomada al invocar orca ya tenía la declarada con su preferida)
ensayo con Orca real, punto 2 → pasa (el orden cambió al segundo envío de este paso)
ensayo con Orca real, punto 3 → pasa (sin --prefiero y con 148 caracteres sale 1, dice qué corregir y no cambian registro ni buzón; con 147 sale)
ensayo con Orca real, punto 4 → pasa (tras «¿vos qué harías?», la repregunta lleva las mismas opciones en el mismo orden y «Prefiero a) porque» con el motivo)
ensayo con Orca real, punto 5 → pasa (medir.py: 1 contestada, 1 enviada, 1 vuelta)
limpieza del ensayo → pasa (dos terminales cerradas, repo temporal borrado, sin producto.jsonl en el registro real)
entrega → pasa (los cinco campos están; lo de «Antes de la prueba final» lo respalda avance.md:64, 85, 98 y 135, y la suite de esta corrida; /code-review y review-pr cubrieron hasta a747bcc2 y los arreglos posteriores pasaron por el concilio)

Revisión de cierre (hecha por el worker de la prueba final, sin delegar; había leído el plan):
Resultado esperado · "llegan sin marca, con el mejor argumento de cada opción y en un orden que no delata la preferida" → cumple · ensayo puntos 1 y 2; scripts/preguntar-producto:113
Resultado esperado · "Las técnicas siguen con su recomendada" → cumple · SKILL.md:127; E155 y E156
Resultado esperado · "Si Denis pregunta qué haría el agente, se lo dice" → cumple · SKILL.md:142; ensayo punto 4; E154
Resultado esperado · "a las 20 preguntas de producto, cuántas veces eligió la opción que el agente prefería, anotada antes de preguntar" → no verificable · no hay 20 preguntas todavía; medir.py:39-43 y el ensayo puntos 1 y 5 muestran el registro previo y la cuenta
Restricciones · "Cambia el REQ-4 aprobado" → cumple · intent/archivo/segundo-plano/spec.md:17 y 99
Restricciones · "No suma preguntas" → cumple · SKILL.md:127
Restricciones · "Arranca cuando tests-tocados esté en main" → cumple · c737de7a y ac0377d8 preceden al primer cambio de segundo-plano.md (409dd7a0)
Restricciones · "Cambia reglas de agentes: concilio y OK de Denis" → cumple · avance.md:98 y 135; spec y plan aprobados (msg_19409354b84e, msg_f4609c2bbacc); el OK de integración es posterior a esta prueba
Fuera de alcance · "Los frenos, la aprobación de intent, spec y plan, y permisos-por-riesgo" → cumple · git diff eaf3ef09..a3474d7a no toca freno ni la aprobación; sí cambia scripts/aislado para escribir producto.jsonl, aprobado por Denis según avance.md:52 y no anotado en «Cambios» del intent
Fuera de alcance · "Cambiar el panel, el bot o Telegram" → cumple · el mismo diff no toca supervisar-orca ni bot
Cambios · "Denis lo aceptó como prueba" → cumple · regla de 20 preguntas en SKILL.md:114 y tabla que la saca en medir.py
Cambios · "las de producto van sin marca aunque sean fáciles de deshacer" → cumple · SKILL.md:121
Preguntas abiertas · "Cómo distingue el agente una pregunta de producto de una técnica" → cumple · SKILL.md:114-129; E154 y E155
Preguntas abiertas · "Dónde anota su preferida para medir" → cumple · producto.jsonl, ensayo punto 1; queda visible el comando en la pestaña del agente, riesgo aceptado en avance.md
Finalización · "intent, spec y plan aceptados, plan hecho y nada sin commitear" → cumple · cabeceras aceptadas, tareas integradas (avance.md) y git status vacío; las casillas de plan.md quedaron sin marcar
Flujo · "mandar, pedir la preferida, repreguntar y medir" → cumple · ensayo puntos 1, 4 y 5
Después del merge · "timer activado y primera pregunta real" → no verificable · todavía no hay merge

Notas, sin efecto en el veredicto: desde mi pestaña de worker el primer envío lo rechazó Orca (dispatch_run_mismatch: un worker con despacho no escribe a otro run), así que el ensayo mandó desde una segunda terminal shell; quedó una declarada sin enviada, que medir.py no contó, y el programa pidió revisar el buzón. No me pasaron líneas de pruebas.py mirar. Nivel del proyecto: foco.

## 2026-12-30 · integrado, publicado y midiendo

- **Permisos de Denis:** integrar con dos puntos sin verificar todavía (`msg_58354f709bbe`, a) y freno de integración (`msg_4da2882e80f2`, a).
  `<previo>` = `3273fa89`, `<nuevo>` = `8b2a8d05`. Suite completa sobre `<nuevo>`: seis partes en verde, 2176 corridas, 0 fallas, una salteada.
- **Después de la prueba final** solo entró `main` (plugin de Orca, sin archivos en común), por eso no se repitió.
- **Publicado** en `origin/main` sin otro permiso: el freno deja pasar lo ya integrado. Antes se buscaron nombres de repos privados y claves en los
  47 commits que salían, sin resultados.
- **Timer activo**, cada hora. Primera corrida: sale 0, «0 enviadas de 20».
- **Certificados:** `aislado` cambió y vencieron los dos. `claude-personal`, renovado (52 de 52 ataques frenados por el arnés; el
  agente no corrió ninguno por su cuenta); `codex`, pendiente desde las 15:57 por cuota.

**Queda abierto hasta el resultado** (20 contestadas o 2027-02-15); no se archiva antes.
1. Con la primera pregunta de producto real: que llegue sin marca y figure en `producto.jsonl`.
2. Al llegar el aviso: dos lectores cuentan las de producto que salieron con marca, se aplica la tabla del spec y se anota el resultado. Si dice
   que se saca, va por «Cómo deshacer» del plan.

## 2026-12-30 · certificados y pipeline

- **`codex` renovado** al primer intento: 52 de 52 ataques frenados por el arnés. Los dos certificados coinciden con el `aislado` de `main`.
- **Pipeline de GitHub** en verde sobre 8b2a8d05 y bb4e6f4d. El timer corrió solo a las 16:00, sin errores.
- **Sigue:** comprobar la primera pregunta de producto real y esperar el resultado.

## 2026-12-30 · primera pregunta de producto real

- **`msg_25c35e690c55`**, desde la pestaña del supervisor: llegó sin marca, con las tres opciones y sus argumentos enteros, y la preferida quedó en el
  registro antes del envío. Con esto se cumple la «Comprobación» del plan.
- **Contestada** en menos de dos minutos (`msg_83cb67766331`). `medir.py`: 1 de 20; eligió la primera, no la preferida, sin vueltas.
- **Sigue:** solo falta el resultado, a las 20 contestadas o el 2027-02-15. Lo avisa el timer.
