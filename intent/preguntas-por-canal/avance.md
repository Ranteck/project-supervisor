# Avance: preguntas por el canal elegido

## 2026-12-29 · intent y spec
- Run `run_ba0c469e776a`, sesión `291e639b-e2b1-49a1-8144-336147c733dc` (`claude-personal`). Denis aceptó el intent
  (`msg_8958233dec80`, a); la respuesta entró por el bot.
- **Comprobado:** de los ítems 198 a 222, tres guardaron el texto en `doneMeans` (212 a 214). Orca 1.4.326 rechaza `bot item add`
  de quien no es un chat del bot (`Dft` en `orcad-server.js`: «Only a bot writes items»). Hoy un envío sin ítem solo se ve en el panel.
- **Medido del 22 al 29/12,** en cuatro repos con supervisor: 90 turnos de sesiones sueltas terminaron con una pregunta. Sin respuesta
  a los 5 minutos, 45; a los 10, 39; a los 15, 37; a los 30, 27; nunca, 15. Ventanas de opciones: 7 del supervisor, 0 de
  orquestadores, 4 de sueltas.
- **Sin confirmar:** que el bot guarde mal por cómo está escrita su instrucción.
- **Revisión del spec** (subagente nuevo, Sonnet, solo lectura): aprobado con cambios, 3 críticos, 5 importantes y 2 menores. Aplicados
  todos: dos preguntas con el mismo texto, las que no se pudieron mandar, la respuesta escrita en el aviso, la ventana con panel y bot
  prendidos, las ya contestadas, el alcance de la medida y los orígenes.
- **Para el plan:** cómo se mandan los avisos de REQ-3 y REQ-6 es un contrato entre componentes; va a Fable (8.3) antes de los workers.
- **Corrección del supervisor** (`msg_9a34763d45bf`): REQ-3 prometía un aviso al celular por el push de Claude, que el 2026-12-27 llegó 1 de 7
  veces (`intent/archivo/guardia-celular/`). Ahora sale en la PC, por Orca con «a) Visto» y con un push que se anota como pedido. `estado` ya
  reconoce esa opción única como aviso de la guardia. La pregunta `msg_b23cd948adf7` se reemplaza.

## 2026-12-29 · traspaso · sesión 291e639b-e2b1-49a1-8144-336147c733dc
Pestaña `term_a5607223-271d-4850-a1d5-750556b91f7b`. Traspaso por contexto, a `claude-personal`, effort high. Sin workers, despertadores ni procesos
de fondo. Nada pusheado.
- **Pregunta abierta:** `msg_974732e89f6f`, la aprobación del spec (reemplaza a `msg_b23cd948adf7`). Solo vale `a` o `a)` con el texto de esa opción.
- **Decisiones:** reconocer el ítem por lo que Denis ve y, ante la duda entre dos preguntas, no aplicar; 10 minutos de espera; en las
  sueltas, avisar y no frenar; la parte 1 se entrega primero y los hooks, después de registrar la medida del 2027-01-01.
- **Descartado:** crear el ítem por código (Orca lo rechaza); corregir solo la instrucción al bot (depende del modelo); un aviso al
  celular asegurado (no hay cómo con el bot caído).
- **Hallazgos para el plan:** `traspaso` ya manda una `pregunta:` por código; `guardia` ya manda PC, push y un aviso con «a) Visto», que
  `estado` reconoce como opción única; `readItems` no trae `doneMeans` (`fuentes.ts:305`, `:336`); `matchesItem` compara también el evento
  `made`; el texto del bot no lleva `reemplaza a`, así que dos preguntas pueden verse iguales; `supervisor.md` (paso 3) manda abrir la
  ventana con el panel prendido y habrá que alinearlo con REQ-5.
- **Sin verificar:** que el arreglo recupere el ítem 212, que sigue abierto; cómo distinguir un worker de una sesión suelta desde el hook.
- **Lo próximo:** con el spec aprobado, marcarlo `aceptado`, consultar a Fable (8.3) por el contrato de los avisos de REQ-3 y REQ-6, y
  escribir el plan. `main` ya está integrado hasta `c4e16517`; tests-tocados sigue en curso.

## 2026-12-29 · spec aceptado · sesión 930f60d0-041c-4897-bb2d-c19f558ea7bf
Pestaña `term_92de8684-f0a0-46ca-9779-faf3657863b3`. Denis aprobó el spec con «a) Sí, lo acepto como está» (`msg_4778906c5108`, por el bot).
Sigue la consulta a Fable (8.3) por el contrato de los avisos de REQ-3 y REQ-6.
- **Consulta a Fable** (8.3): `ctx_2494e9942284`, `term_88853688-b91c-4ba2-a727-699c500e079e`, `claude-fable-5-2` en xhigh. La pregunta y la respuesta quedan en
  `.git/supervisar/consultas/preguntas-por-canal-fable.md` y `…-fable-respuesta.md`. Mi elección, para contrastar: el plugin escribe qué preguntas
  reconoció, `guardia` avisa por las que faltan, y las sueltas llegan como un mensaje con «a) Visto».
- **Comprobado en los ítems 212 a 214** (`orca bot item show`, solo lectura): `description` es null y `doneMeans` trae la descripción entera, con su renglón
  `Mensaje original: msg_…`; el título está bien. El 212 sigue en `needs_you`.
- **Respuesta de Fable:** C para REQ-3, A para REQ-6, el hook clasifica las sueltas y `guardia` manda los dos avisos. Contratos en `decisiones/1-quien-avisa.md`, con cinco
  cambios comprobados en el código. El supuesto del que dependía C está resuelto: el plugin ya escribe archivos en disco (`fuentes.ts:1075-1077`).
- **Plan en borrador:** 7 tareas en dos entregas. Falta la revisión en contexto nuevo y la aprobación de Denis.
- **Revisión del plan** (subagente nuevo, Sonnet, solo lectura): aprobado con cambios, 1 crítico, 7 importantes y 3 menores. Aplicados 10. Del 3 vale la mitad: las preguntas de
  un orquestador caído salen de la lista común y se suman, pero las de uno dormido ya están ahí (`estado`, comentario de «Un intent pausado no está caído»).
- **Medido:** en 60 sesiones del repo, los turnos que no abrió Denis empiezan con `<task-notification`, `Another Claude session` o `You have <n> orchestration message`.

## 2026-12-29 · traspaso · sesión 930f60d0-041c-4897-bb2d-c19f558ea7bf
Pestaña `term_92de8684-f0a0-46ca-9779-faf3657863b3`. Traspaso por contexto, a `claude-personal`, effort high. Sin workers activos, despertadores ni procesos de
fondo. Nada pusheado; todavía no hay código.
- **Pregunta abierta:** `msg_36b5c588b6dc`, la aprobación del plan. Solo vale `a` o `a)` con el texto de esa opción.
- **Decisiones:** contratos en `decisiones/1-quien-avisa.md`; un ítem editado después no se aplica; un aviso de caída sigue como hoy.
- **Descartado:** filtrar lo reconocido por la activación de la marca (avisos falsos); que un turno sin pregunta borre el archivo de la suelta (puede no ser de Denis).
- **Sin verificar:** los tres comienzos de `prompt` en la entrada real del hook (primer paso de la tarea 5).
- **Lo próximo:** con `a`, marcar `aceptado` en `plan.md` y firmar la decisión 1 con el `msg_…`, crear los 8 pasos en Orca, poner el gate de REQ-9 sobre la
  integración de la parte 2, y traspasar en medium antes de lanzar workers. Las tareas 1, 2 y 4 van en paralelo; la 3 espera a la 1 y la 2. Antes, traer
  `origin/main` (`eba01e8a` o posterior). tests-tocados sigue en curso: si entra antes, ver si pide declarar las pruebas que cambian.
- **Con `b`:** el plan se recorta a la entrega 1 y la parte 2 se repregunta después de la medida.

## 2026-12-29 · traspaso · sesión 7132a85f-dc43-4837-a338-47e25d3a2944
Pestaña `term_524afb82-f9cf-473c-94d3-027cff871af4`. Plan aprobado por Denis con «a) Sí, lo apruebo como está» (`msg_becfdbd3846f`, por el bot). Traspaso a `claude-personal`, effort
medium, para ejecutarlo. Sin workers activos, despertadores ni procesos de fondo. Nada pusheado; todavía no hay código.
- **Hecho:** plan aceptado, decisión 1 firmada y `origin/main` (`eba01e8a`) integrado. Pasos en Orca: 1 `task_c8f3c6e81f69`, 2 `task_2c9f6bf58b63`, 3 `task_555d5f6be197`,
  4 `task_351c4b919231`, 5 `task_d1928faafc4f`, 6 `task_153719c8ccd4`, 7 `task_3226aff14040`, 8 `task_83c7e113e5f7`.
- **Gate de REQ-9:** `gate_cf3484a66178` sobre `task_3fabbac260a0` («integración de la entrega 2», no es un paso). Se resuelve con la medida del 2027-01-01 registrada, el
  concilio y el OK de Denis.
- **Preguntas abiertas:** ninguna.
- **Lo próximo:** lanzar los pasos 1, 2 y 4 en paralelo, cada worker en su worktree con base en esta rama; el 3, tras aceptar el 1 y el 2. Después, la entrega 1 como dice
  el plan. Los pasos 5 a 8 se escriben después de esa entrega. tests-tocados sigue en curso: si entra antes a `main`, ver si pide declarar las pruebas que cambian (el paso 1 cambia una).

## 2026-12-29 · ejecución, parte 1 · sesión 02eb69d7-4472-4fca-a5c6-336c376b2143
- **Medido en los 225 ítems del bot:** 219 llevan el `msg_…` en la descripción, 3 solo en `doneMeans` (212 a 214) y 3 no lo llevan, todos cerrados. Hoy ninguna
  pregunta abierta caería en «no se aplica». Hay 14 títulos repetidos.
- **Lanzados en paralelo desde `b02b8bc7`:** paso 1 `ctx_ad80a3cfb766` (Antigravity, Opus 5.5), paso 2 `ctx_7888c24d5991` y paso 4 `ctx_2a5e67e2bd12` (`claude-personal`, Sonnet 5.6),
  en los worktrees `preguntas-por-canal-p1`, `-p2` y `-p4`. Encargos en `.git/supervisar/briefs/ppc-paso<n>.md`.
- **Paso 4, primera entrega** (`c71f05bb`): informó 9 respuestas sin llegar el 2026-12-29. Contrastadas con los ítems y el inbox: 213 y 214, las conocidas; 200, nueva; 167, 168, 171,
  172 y 182, textos libres de la mañana (desde las 15:00 UTC llegaron 8 de 8; causa sin confirmar, puede ser la versión del plugin cargada); 169, falsa, contestada con la pregunta ya
  reemplazada. No se acepta hasta separar ese último caso.
- **Cambio en el plan, tarea 1:** el ítem 200 quedó sin texto al crearse, el bot lo corrigió a los 10 s y Denis contestó dos veces después; se rechazó por estar editado. Es 1 de 225. REQ-1
  pide aplicarla, porque el ítem mostraba lo que se mandó, y la fila del plan lo impedía. Lo decidió el orquestador con esa evidencia.
- **Corte por cuota** (15:16): Antigravity rechazó pedidos con el medidor en 24 %. Relanzados con `claude-personal`, Sonnet 5.6: paso 1 `ctx_1b599a3e1a27` (`task_071cbb93964f`, reemplaza a
  `task_d45aaf1520f2`, que no llegó a escribir código) y el arreglo del paso 4 `ctx_9625bc6fd2cc`. Las decisiones sobre el paso 1 están en su encargo, `.git/supervisar/briefs/ppc-paso1.md`.
- **Paso 4 aceptado** (`c158278c`). Desde el 2026-12-29: 59 revisadas, 8 sin llegar (167, 168, 171, 172, 182, 200, 213, 214), 2 antes por otra vía, 1 retirada (169), 3 sin revisar.
  Es la base contra la que se compara a los siete días de la entrega 1. La receta de `--help` se corre con bash: en zsh trae solo 100 ítems.
- **Coordinación con `fix/eco-propio`** (`run_fe0ea99a4f21`, `msg_9d6b2ce21a47`): entra antes que la parte 2 y toca `responder` (las dos copias), el paso 3 de `supervisor.md` y el README.
  Para la tarea 5: el comando que dicta `sin-mandar` tiene que nombrar su script si el supervisor pasa a usarlo. Los avisos de `guardia` tienen que seguir despertando al supervisor.
- **Paso 2 aceptado** (`1e6bd031`). Probado además en seco con el `estado` real de cinco proyectos, sin mandar nada: deja afuera los «a) Visto» y los textos libres. Mientras vive `bot-relevo`, una
  pregunta nueva no suma otro aviso, como pide el contrato 1. Riesgo aceptado: una pregunta en conflicto de un orquestador caído entra al universo; solo avisaría si el bot nunca la mostró.
- **Sin push de Claude en `guardia`** (`msg_453221fa4e3a`, del supervisor; decisión de Denis en `msg_89f15a6ffb3c`, comprobada en la bandeja): enmendados REQ-3 y su concern, y sumada la tarea 9 a la
  entrega 1. «Sin entregar» dependía del push; ahora lo define el envío por Orca (tarea 9). `SKILL.md` cambia una frase que nombra el celular: pasa por el freno al integrar.
- **Lanzado el paso 9** (`task_ffdcbfcfb2b4`): `ctx_2091d7a161b7`, Codex `gpt-6.2-sol` medium, worktree `preguntas-por-canal-p9`. El paso 1 ya commiteó (`e1fac661`) y está terminando sus pruebas.

## 2026-12-29 · traspaso · sesión 02eb69d7-4472-4fca-a5c6-336c376b2143
Pestaña `term_2e5a6e6e-c828-4bb0-a7ac-062e926fded2`. Traspaso por contexto, a `claude-personal`, effort medium. Nada pusheado. Sin preguntas abiertas, despertadores ni procesos de fondo.
- **Pasos:** 2 y 4 aceptados e integrados. 1 (`task_c8f3c6e81f69`) en revisión. 9 (`task_ffdcbfcfb2b4`) en curso: `ctx_2091d7a161b7`, Codex, `term_83a7c19d-be2b-4f02-b46b-852b1a450c31`, worktree
  `preguntas-por-canal-p9`. 3 (`task_555d5f6be197`) sin lanzar: espera aceptar el 1.
- **Paso 1, revisión de `e1fac661`** (`ctx_1b599a3e1a27`, hija `task_071cbb93964f`, `term_1fe9e033-5008-4bbd-bf83-2c5eb894dfe2`, worktree `preguntas-por-canal-p1`): leí el diff de `src` y de las pruebas y cumple las decisiones del
  encargo. Los ítems reales 200 y 212 a 214 cumplen todas sus condiciones (contrastadas con un script; no corrí el código del plugin sobre ellos). Mandó `worker_done` pero sigue trabajando: arregla que un
  reintento borraba `refused` y con eso podía aplicar una respuesta ya avisada como no aplicada. **Falta** su commit, leerlo y la suite en verde.
- **Sin confirmar:** en mi corrida de `orca plugin test .` falló por tiempo (5 s) una prueba ajena del panel, `test/adversario-panel.test.tsx:671`, con la PC cargada; el worker vio otra distinta y dice que la primera pasó
  al repetir. Hay que verla en verde con la PC tranquila. Falta `tsc`, si el repo lo tiene.
- **`python3 tests/ci.py supervisar-orca` no corre las pruebas del plugin** (las excluye): los encargos de `supervisar-orca` van con `orca plugin test .` y `orca plugin check .` en esa carpeta.
- **Riesgos aceptados del paso 1:** a las 24 h una pregunta cerrada sin ítem deja de contar para la ambigüedad; un ítem sin `msg_…` ya vinculado no se reevalúa si aparece un duplicado. El programa Python de lectura
  está cerca del límite de 4096 de Orca, que `test/isolated-python.test.ts` controla.
- **Para el paso 3:** el fixture `universo-bot.json` ya está en la rama. `reconocidas` son los `msg_…` de las marcas con `item` (`mark.item`), sea cual sea su activación.
- **Cuota:** la personal estaba al 85 % de las 5 horas y renueva 19:10; Codex, cerca de 30 % y renueva 20:22; Antigravity, agotado hasta 20:10 aunque el medidor diga otra cosa. Si se corta, relanzar con `--retry-of`.
- **Pruebas de `supervisar/tests`:** por archivo y en paralelo (`xargs -P 6`) tardan 3 minutos y medio; `test_catalogo.py` falla hasta refijar el release.
- **Lo próximo:** aceptar el 1, lanzar el 3, revisar el 9 e integrarlo, y cerrar la entrega 1 como dice el plan. `SKILL.md` cambia en el paso 9, así que el freno puede pedir el OK de Denis.

## 2026-12-29 · ejecución, parte 1 · sesión 48e3b518-c20d-405b-a1f2-5c61a843e951
Pestaña `term_6eb6e331-294a-47c8-802e-1292602562c6`.
- **Paso 1 integrado** (`e1fac661`, `b8d727f1`), todavía sin aceptar. `b8d727f1` conserva en un reintento las respuestas ya rechazadas; el worker vio 1014 de 1014. En mi corrida, 1013 y una falla por tiempo
  (5 s) en `test/adversario-panel.test.tsx:671`, que esta rama no toca; carga de la PC, 31. Falta verla en verde.
- **Falta en el paso 1:** una pregunta sin botones, con las opciones solo en el texto, se aplicaba aunque el ítem las mostrara cambiadas. REQ-2 lo prohíbe: se exige el bloque completo, como en los recortados.
  No rechaza nada que antes se aplicara. Lo arregla un subagente en `preguntas-por-canal-p1`.
- **Paso 3 lanzado** con un subagente (`ejecutor`, Sonnet) en `preguntas-por-canal-p3`, porque ninguna bolsa habilitada alcanzaba. Encargo: `.git/supervisar/briefs/ppc-paso3.md`.
- **Paso 9 cortado por cuota de Codex** (`ctx_2091d7a161b7`), con cambios sin commitear en `guardia`, `test_guardia.py` y `test_adversario_guardia.py` de `preguntas-por-canal-p9`; faltan README, `SKILL.md` y
  `escenarios.md`. Se relanza con `--task task_8289776eb270 --retry-of ctx_2091d7a161b7` cuando renueve la personal (19:10) o Codex (20:22). No borrar ese worktree.
- **Paso 1 aceptado** (`f165057f`). Leí los diffs y corrí la suite del plugin con la PC tranquila: 1016 de 1016, y `orca plugin check .` pasa; la falla por tiempo del panel no se repitió. El repo no tiene
  `tsconfig.json`, así que no hay `tsc` que correr. Riesgo aceptado: con las opciones cambiadas, la nota dice «cortada, sin su texto completo», que no describe del todo el caso, pero manda a la pestaña correcta.
- **Paso 3 aceptado** (`d1d01e27`, integrado en `66ff53be`). Suite del plugin sobre la rama integrada, con el arreglo del paso 1: en verde, y `orca plugin check .` también.
  Riesgo aceptado: al caerse un orquestador, el bot cierra el ítem de su pregunta y borra la marca; `guardia` cuenta esa pregunta y puede avisar que no aparece en el bot, además de avisar la caída. Es cierto, y el
  plan pide avisar por las de un orquestador caído.
- **Paso 9:** se relanza a las 16:57 con Gemini (renueva 16:53) o, si no alcanza, a las 19:16.
- **Paso 9 relanzado** (16:58): `ctx_398be62806f7`, Antigravity `gemini-helium-high`, `term_c0d9a3ab-1e84-4e04-8f98-dea7e04626fe`, mismo worktree. Sigue desde el trabajo a medias, con copia en
  `.git/supervisar/briefs/ppc-paso9-a-medias.patch`.
- **Paso 9 aceptado** (`90eb1e1b`). Leí el diff y corrí `supervisar/tests` por archivo, de a 6: solo falla `test_catalogo.py`, hasta refijar el release. El worker sacó además un bloque que retiraba el
  episodio de Orca caído; no hacía nada, porque el reinicio ya limpia esos episodios. `guardia-envios/` queda en disco, sin uso; no lo borra el código.
- **Entrega 1:** los cinco pasos (1, 2, 3, 4 y 9) aceptados. Sigue la revisión.

## 2026-12-29 · traspaso · sesión 48e3b518-c20d-405b-a1f2-5c61a843e951
Pestaña `term_6eb6e331-294a-47c8-802e-1292602562c6`. Traspaso por contexto, a `claude-personal`, effort medium. Nada pusheado. Sin workers activos, preguntas abiertas, despertadores ni procesos de fondo.
- **Pasos 1, 2, 3, 4 y 9 aceptados e integrados.** `origin/main` sigue en `eba01e8a`, ya integrado. Los pasos 5 a 8 son de la entrega 2.
- **Lo próximo, adversarios (sin lanzar):** dos en paralelo, con encargo y worktree listos sobre `1ed8489e`: `.git/supervisar/briefs/ppc-adv-plugin.md` en el worktree
  `ppc-adv-plugin`, y `ppc-adv-guardia.md` en `ppc-adv-guardia`. Van con `repartir despachar --tipo adversario --sonnet-alcanza --worktree branch:Ranteck/ppc-adv-<parte> --spec-file <encargo>`, sin `--parent`.
  A las 17:16 solo alcanzaba Gemini (85 % de las 5 horas).
- **Después de las 19:10,** cuando renueva la cuota personal (estaba al 6 %): `/code-review high origin/main...HEAD` y `/pr-review-toolkit:review-pr tests errors comments types`, con `model: sonnet`. No tocan dinero ni
  seguridad, pero sí pérdida de respuestas: decidir si van en Opus según `repartir`.
- **Audits** de Unslop, Unslop-anything e Impeccable sobre `supervisar-orca/`: el panel no cambió; cambian las notas del bot (`bot.ts`, `noteText`) y el README.
- **Al final:** registrar los hallazgos con `hallazgo revision`, arreglar, refijar el release en `supervisar/orca-catalog.json`, prueba final, freno (cambia `SKILL.md`), turno de `main` con el SHA y merge.
- **Descartado:** cambiar la retención de marcas a 24 h por los orquestadores caídos; el aviso es cierto y el plan lo pide.
- **Sin verificar:** nada probado contra el bot real; que el arreglo recupere el ítem 212 se mira después del merge.
- **Pruebas:** la suite del plugin tarda 4 a 5 minutos y no se puede correr por archivo (`ENOTDIR`); `supervisar/tests`, por archivo con `xargs -P 6`, 3 minutos y medio. Correr las dos a la vez si la carga lo permite: la
  PC tiene 16 núcleos, pero con mucha carga fallan por el tope de 5 s pruebas del panel.

## 2026-12-29 · revisión de la entrega 1 · sesión b980c9a7-c022-4844-9262-4ec39116c922
Pestaña `term_892e5a67-8348-4f9c-92b3-38a5acd90848`.
- **Adversarios lanzados** (17:20), los dos en Antigravity `gemini-helium-high`: plugin `ctx_1e9cceb25d6b` (`term_6cdf2a8c-644a-42f8-be3d-81eb38dbb26a`) y guardia `ctx_b29277222b15`
  (`term_a17ce39e-8fea-474d-b035-f858f7222c45`). A las 19:13, con la cuota personal renovada, van `/code-review high` y `pr-review-toolkit`.
- **Adversarios entregados.** Plugin: rechazado (`f7171d53`); guardia y medición: aprobado con cambios (`0b87995e`). Contrasté cada hallazgo con el código; los desenlaces quedaron en `hallazgo`.
  - **Se arreglan, plugin:** una descripción de solo espacios tapaba el `msg_…` (la respuesta podía ir a otra pregunta); un corte a mitad de un rechazo callaba el aviso y después aplicaba la respuesta; un ítem borrado o
    reusado seguía como reconocido; saltos `\r\n` y opciones agregadas al final.
  - **Se arreglan, `medir.py`:** decide la última elección y su hora; un `…` corto; ítems repetidos por el paginado.
  - **Riesgos aceptados:** un ítem ya avisado como ambiguo pasa a reconocido (Denis ya se enteró ahí); el tope de lectura por chat (el chat más grande de hoy usa 5 KB de 24); 102 caracteres de margen en el programa
    que lee ítems; un `reinicio` escrito por la versión nueva queda en la vieja hasta el próximo arranque; un proyecto que Orca omite una pasada repite su aviso.
  - **Descartados:** lo que exige datos que ni Orca ni el plugin escriben.
- **Arreglos lanzados** (Gemini `gemini-helium-medium`), en los worktrees de los adversarios: paso 1 `ctx_7d226b39c548` (`ppc-adv-plugin`) y paso 4 `ctx_d64c4d2ed48d` (`ppc-adv-guardia`).
- **Arreglo del paso 4 aceptado** (`4b10211b`). Leí el diff y corrí sus pruebas y las nuevas de `guardia`: 22 de 22. El worker corrió `supervisar/tests` entera: solo falla `test_catalogo.py`.
- **Arreglo del paso 1 integrado** (`c7b7a0f8`). Leí el diff. El worker vio 1039 de 1039 en el plugin. En mi corrida, con las pruebas de Python a la vez, solo falló por tiempo la del panel
  (`adversario-panel.test.tsx:671`). Repetida sola: 1039 de 1039. Decisión: una pregunta ya respondida que sigue abierta conserva su ítem, aunque el bot lo haya reusado.
- **Revisión de la entrega 1** (`/code-review high` y `pr-review-toolkit` en Sonnet, sobre `f937f1a1`): sin críticos en el código. Tipos, sin hallazgos. Desenlaces en `hallazgo` (`r_a764e3acd2d2`).
  - **Se arreglan:** con un `bot-relevo` abierto, las preguntas nuevas quedaban sin aviso (cambié el contrato 1: uno por pregunta, como pide REQ-3); un ítem sin `msg_…` republicado con otros botones perdía la
    respuesta sin nota; una lectura fallida apagaba el emparejado en todos los chats; dos lecturas de `doneMeans`; un docstring. Se suman dos tests de casos normales que nada cubría.
  - **Riesgo aceptado:** una repregunta igual a otra ya cerrada que nunca tuvo ítem, si además el bot omite el `msg_…`, sale como ambigua. No se aplica, y el ítem lo dice.
- **Arreglos lanzados:** paso 1 `ctx_4606ac52082f` (`ppc-rev-plugin`) y paso 2 `ctx_8998515e80f4` (`ppc-rev-guardia`).
- **Arreglo del paso 2 aceptado** (`7c99bea3`). Leí el diff y corrí las pruebas de `guardia` y de `medir.py` sobre la rama integrada, en verde. El worker corrió `supervisar/tests` entera: solo falla `test_catalogo.py`.

## 2026-12-29 · traspaso · sesión b980c9a7-c022-4844-9262-4ec39116c922
Pestaña `term_892e5a67-8348-4f9c-92b3-38a5acd90848`. Traspaso por contexto, a `claude-personal`, effort medium. Nada pusheado. Sin workers activos, preguntas abiertas, despertadores ni procesos de fondo. La PC se reinició a las 21:24.
- **Entrega 1:** pasos 1, 2, 3, 4 y 9 integrados; adversarios, `/code-review high` y `pr-review-toolkit` hechos y registrados. Arreglos integrados, salvo el de abajo. `origin/main` sigue en `eba01e8a`.
- **Lo próximo, a medias:** el arreglo de la revisión en el plugin. `ctx_4606ac52082f` se cortó con el reinicio (lo avisó Orca). Dejó las pruebas sin commitear en el worktree `ppc-rev-plugin` (no borrarlo; copia en
  `.git/supervisar/briefs/ppc-rev-plugin-a-medias.patch`) y `src` sin tocar. El encargo `.git/supervisar/briefs/ppc-rev-plugin.md` ya lo cuenta, pero la tarea `task_bec210886156` guarda el texto viejo:
  relanzar con `repartir despachar --tipo arreglo --sonnet-alcanza --worktree branch:Ranteck/ppc-rev-plugin --titulo "arreglo paso 1: hallazgos de la revisión (h_77616115d3ef)" --spec-file <encargo> --parent task_c8f3c6e81f69`.
  La rama sale de `de7b0f6e`.
- **Después:** leer el diff, integrarlo y, sobre ese commit, a la vez: suite del plugin, `supervisar/tests` por archivo y audits de Unslop, Unslop-anything e Impeccable (el panel no cambió; cambian las notas del bot,
  `noteText` en `bot.ts`, y el README). Luego refijar el release, `python3 tests/ci.py`, prueba final, turno de `main` al supervisor con el SHA, freno (cambia `SKILL.md`) y merge.
- **Suites a la vez:** con `supervisar/tests` en paralelo, `adversario-panel.test.tsx:671` pasa los 5 s y falla; sola da verde. Correr primero la del plugin o repetirla.
- **Contarle a Denis al cerrar:** cambié el contrato 1 (`bot-relevo` avisa por cada pregunta nueva), porque el que venía con el plan no cumplía REQ-3.
- **Sin verificar:** nada probado contra el bot real; que el arreglo recupere el ítem 212 se mira después del merge.

## 2026-12-29 · cierre de la entrega 1 · sesión 152eedb2-2435-44ca-85f3-db0cc26ce478
Pestaña `term_644d03f4-3353-4c9b-9e97-71657a524aad`.
- **Arreglo de la revisión en el plugin aceptado** (`e4bfd8fc`, `ctx_8bbd0d2638cb`, Sonnet; integrado en `13163d3d`). Leí el diff. El worker vio 1045 de 1045 y `orca plugin check .` en verde; antes del arreglo fallaban solo las
  tres pruebas de los defectos.
- **Falta en ese arreglo:** si falla la lista de un chat, `allRead` sigue apagando el emparejado en todos. Lo avisó el worker y lo comprobé en el código. Lanzado `ctx_9521241ccd1a` en el mismo worktree
  (`ppc-rev-plugin`); encargo `.git/supervisar/briefs/ppc-allread.md`.
- **Listos en `.git/supervisar/briefs/`:** `ppc-audits.md` y `ppc-prueba-final.md` (cambiar `__SHA__`), y `ppc-suites.sh <carpeta>`, que corre lo de `tests/ci.py` por archivo, de a 6.
- **Arreglo de `allRead` aceptado** (`b9d288e6`, `ctx_9521241ccd1a`, Sonnet; integrado en `2c62c666`). Leí el diff; la prueba nueva falló antes del cambio. El worker vio 1046 de 1046 en la segunda corrida; en la
  primera, con la PC cargada, venció por tiempo la prueba conocida del panel.
- **Suites de Python y shell** sobre `13163d3d`: 73 de 74 partes en verde; falla solo `test_catalogo.py`, hasta refijar el release.
- **Audits lanzados** sobre `2c62c666`: `ctx_c58923ad06a8`, worktree `ppc-audits`. La suite del plugin corre a la vez sobre el mismo commit.
- **Audits** (`ctx_c58923ad06a8`, Sonnet): Unslop-anything e Impeccable, aprobados sin hallazgos (no hay interfaz nueva); Unslop, 7 textos, comprobados en el código y corregidos: las notas de ítem ambiguo y cortado, los dos
  README y dos textos de `guardia`. Cambian con ellos tres textos esperados en las pruebas. Descartado: reponer dos comentarios de `fuentes.ts`; no entran en el programa que Orca limita a 4096.
- **Suite del plugin** sobre `2c62c666`: 1046 de 1046, y `orca plugin check .` en verde.
- **Release fijado:** `commit` `b45f0eea`, `contentHash` `9a34565f…`. En verde: `test_catalogo.py`, la copia de scripts y las pruebas de `guardia` y de `medir.py`. Sigue la prueba final.
- **Segunda pasada de los audits** (`ctx_cb6c3ec79510`, sobre `97ef2c84`): Unslop-anything e Impeccable, aprobados; Unslop, cuatro textos menores. Corregidos tres, en los README. Riesgo aceptado: con una pregunta y dos ítems
  posibles, la nota dice que no se sabe a qué pregunta corresponde el ítem; manda a la pestaña correcta.
- **Prueba final frenada** (`ctx_d2fa9bc35108`) a los pocos minutos y sin resultado: esos textos cambian el release. Se vuelve a fijar y se relanza sobre el commit nuevo.

## 2026-12-29 · prueba final · run run_ba0c469e776a · task_e41438e831aa
prueba final: aprueba · commit 9af68e598c5bdcdfc435a6411bd6d57a14b25bdc

Chequeos
git rev-parse HEAD → exit 0 (el SHA pedido); git status --porcelain → exit 0, vacío
nivel → exit 0 (foco)
grafos → exit 0 (al_dia)
orca plugin check . → exit 0
orca plugin test . (sola) → exit 0 (1046 de 1046)
ppc-suites.sh → exit 0 (74 de 74 partes)
python3 tests/ci.py tests → exit 0 (VERDE; 1 exclusión declarada, tests/plugin.sh)
Descripción vacía, texto en doneMeans, a) → pasa (un solo reply con `a)` a msg_alpha, igual tras otros dos refrescos; también tocando el botón y con la marca sin ítem previo)
Opción distinta de la mandada → pasa (sin reply; el ítem se vuelve a preguntar con «No se pudo saber qué opción elegiste»)
Dos preguntas iguales, ítem sin msg_ → pasa (sin reply; una sola nota que nombra orq-importar y orq-exportar)
599 s no, 600 s un aviso → pasa (notify-send y orchestration send con «a) Visto», «alpha: una pregunta de orq-feat-a», sin el texto; no se repite en tres pasadas más)
bot-relevo abierto, pregunta que vence después → pasa (su propio aviso, una sola vez)
Ningún aviso de guardia lanza claude → pasa (claude falso sin llamadas en caída, reinicio, bot-relevo y sin-item; el script no lo invoca)
Entrega y vuelta atrás → pasa (los cinco campos completos)
git subtree split --prefix=supervisar-orca → exit 0 (21c782d9…, igual al commit del último release)
orca plugin release-entry supervisar-orca --json → exit 0 (contentHash 13cd3714…, igual al catálogo)

Escenarios con orca falso y HOME temporal, en una copia fuera del repo, ya borrada.

Revisión de cierre (la hice yo, en contexto nuevo; leí además plan y spec por los otros chequeos)
Resultado · "llega a quien preguntó aunque el bot haya guardado mal la pregunta, también en las ya publicadas" → cumple · escenario de doneMeans, con y sin marca de ítem previa; supervisar-orca/src/bot.ts (itemText, couldBelong)
Resultado · "Si no se la reconoce, Denis se entera sin mirar el panel" → cumple · guardia `_evaluar_bot`; escenarios 599/600 y bot-relevo
Resultado · "salen por el canal que él eligió" → no verificable · entrega 2
Resultado · "sesión suelta ... le llega un aviso" → no verificable · entrega 2
Resultado · "a los siete días ... ninguna respuesta perdida" (mitad de respuestas) → no verificable · faltan los siete días; medir.py está, sus pruebas pasan y `orca bot item show <n>` responde
Restricción · "Determinístico" → cumple · la lógica está en bot-worker.ts y guardia
Restricción · "El bot está en uso" → cumple · las pruebas usan orca falso; el diff no agrega pausa ni reinicio; yo solo leí ítems
Restricción · "Los avisos no copian texto de la pestaña" → cumple · los escenarios de guardia no hallan el texto inventado; las notas de ambiguo llevan solo nombres de pestaña
Restricción · "Un texto libre sigue sin autorizar" → cumple · el diff no toca estado ni freno; supervisar-orca/README.md lo mantiene
Restricción · "en dos partes" → cumple · el rango no toca hooks ni agrega --sueltas
Restricción · "concilio y OK de Denis" para hooks → no verificable · entrega 2
Fuera de alcance · workers, proyectos sin supervisor, turno-noche; canal; Orca → cumple · guardia saltea el proyecto sin run; el diff no toca canales ni Orca
Cambios 2026-12-29 · "Amplía ... solo supervisor y orquestadores" → no verificable · entrega 2
Preguntas abiertas · espera y vía con el bot caído → cumple · spec REQ-6 (10 min) y Concerns
Finalización · intent, spec, plan aceptados, plan hecho, nada sin commitear → cumple · los tres en `Estado: aceptado`; avance.md da por integrados los pasos 1, 2, 3, 4 y 9; status vacío. Las casillas del plan siguen sin marcar
Flujo · respuesta mal guardada y pregunta sin ítem → cumple · escenarios de arriba, aislados; contra el bot real no se probó (el ítem 212 se mira después del merge)
deuda · pruebas · impacto 2 · riesgo 2 · esfuerzo 2 · adversario-panel.test.tsx:671 pasa su tope de 5 s con la PC cargada (dato del encargo y de avance.md; hoy, sola, pasó)

- Lo «no verificable» es de la entrega 2 o de la medida a los siete días; el intent ya lo prevé («Se entrega en dos partes») y no se le repregunta a Denis. El intent sigue abierto: ni `cierre:` ni archivo hasta la entrega 2.
- **Sigue:** turno de `main` al supervisor, `freno pedir`, merge por fast-forward desde `eba01e8a`, push, update y restart del plugin, y la comprobación del plan. Después de `freno pedir` no se commitea nada hasta el push.
- **Unión con `eco-propio`** (2026-12-29, `18c7e565`), a pedido del supervisor (`msg_90702ba0b916`): entra primero `4d5995c3` y esta entrega, segunda. Sin conflictos; `supervisar-orca/` no cambia y el release sigue valiendo.
  `guardia` manda con `orca` directo, sin `sin-eco`, así que sus avisos siguen despertando al supervisor. Suites sobre la unión: 75 de 75 partes, y el plugin, 1046 de 1046.

## 2026-12-30 · traspaso · sesión 152eedb2-2435-44ca-85f3-db0cc26ce478
Pestaña `term_457e27c6-c39c-4daa-af76-3951889d97f3`. Traspaso por contexto, a `claude-personal`, effort medium, con la entrega 1 probada en `d5c74960` y los dos permisos del freno pedidos: `msg_cc19816fbf21`
(integrar) y `msg_40bd8a66d8b2` (publicar). Se escribió fuera de la rama, porque los permisos valen para ese contenido exacto.

## 2026-12-30 · merge de la entrega 1 · sesión f14bb19b-7d66-46b9-9800-f5d506ae2f3e
Pestaña `term_67aea900-4023-4423-bc5b-cb4d54dbe87d`.
- **Merge:** Denis autorizó los dos permisos con «a) Autorizar». `main` pasó de `4d5995c3` (previo, para deshacer) a `d5c74960` por fast-forward, y quedó publicado.
- **Plugin:** `orca plugin update` y `restart` hechos; está corriendo y su `contentHash` instalado es `13cd3714…`, igual al catálogo.
- **`bot-reconocidas.json`:** lo escribe el plugin nuevo y se renovó a los 48 s.
- **GitHub** en `d5c74960`: `chequeos` y la sincronización de espejos, en verde.
- **Guardia:** en las 11 pasadas de la primera media hora, ningún aviso nuevo, así que no avisó por preguntas que sí están en el bot.
- **`medir.py` del 2026-12-30, a las 09:56:** 8 respuestas revisadas y ninguna sin llegar. La cuenta toma el día entero, también lo anterior al plugin nuevo, así que todavía no prueba el arreglo.
- **Ítem 212:** el plugin nuevo reconoce su pregunta, que el bot guardó solo en `doneMeans`. No prueba que se recupere una respuesta: se contestó por otra vía y el ítem se canceló sin elegir opción.
- **Falta:** ver llegar una respuesta real de un ítem mal guardado, y correr `medir.py` el 2027-01-06. Señal para volver atrás, hasta ahora: ninguna.
- **Sigue abierto** por la entrega 2 (pasos 5 a 8), que espera la medida del 2027-01-01, el concilio y el OK de Denis (`gate_cf3484a66178`).
