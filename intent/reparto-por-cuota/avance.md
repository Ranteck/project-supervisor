# Avance: reparto-por-cuota

## 2026-12-24 · arranque · run run_c9edf4daf257
- Denis aceptó el intent por el panel el 2026-12-22 17:45Z (`msg_d14a5b8a3812`, a, sobre `msg_2fd8136db480`), antes
  del primer paso a segundo plano (2026-12-23 02:36Z, `niveles.jsonl`): spec y plan los firma Denis.
- Después de esa aceptación, `2e09122`, `e85591f`, `937eea0` y `3d0b4e7` sumaron al intent textos de Denis (lo que
  desaconseja Anthropic, bolsas separadas, velocidad, pestaña Sonnet) sin anotarlos en `## Cambios`. Anotarlos se le
  pide a Denis junto con el spec.
- Medición en `medicion.md`. Codex tiene la semana agotada hasta el 2026-12-26 19:05.
- Para el plan: `dormidas-motivo` cambia `medidas.py`, `estado` y `SKILL.md`; `revision-por-riesgo` cambia
  `medidas.py`, `metricas`, `freno`, `firma`, `SKILL.md` y `segundo-plano.md`. Traer `main` antes de tocarlos y antes
  de integrar.
- Para el plan, consulta 8.3 a Fable: cómo llegan las cuotas de afuera hacia adentro de `aislado` y dónde se guarda el
  registro de despachos.

## 2026-12-24 · spec, primera revisión · run run_c9edf4daf257 · task_ee6bf78d175f
- Veredicto sobre `c1ea649`: con cambios (ocho importantes, siete menores), aplicados tras comprobarlos en las reglas y
  la medición. La reserva de Claude personal se sacó: no sale del intent, que pide llenar esa cuota.
- Quedan sin aplicar: «Quién aplica» sigue en el spec porque lo pidió el supervisor.
- Para el plan: referencias a la tabla vieja en `SKILL.md:227`, `segundo-plano.md:157` y `:226`, y
  `tests/escenarios.md:775`; el certificado de Codex no guarda la versión de `git`.

## 2026-12-24 · spec, segunda revisión · run run_c9edf4daf257 · task_50c0a4d0541f
- Veredicto sobre `83bb9f5`: con cambios (siete importantes, seis menores), todos aplicados. Sin tercera pasada: los
  arreglos toman la redacción que propuso el revisor, salvo dos elecciones propias.
- Lectura desconocida: se siguió el intent («se lanza como hoy») también para los modelos tope.
- Reglas vigentes que el spec cambia, para mostrarle a Denis: Sonnet pasa al primer lugar; seguridad, adversario, prueba
  final y arreglos sin causa ya no bajan de nivel por cuota.
- Para el plan: `~/.codex/AGENTS.md` y `~/.gemini/GEMINI.md` copian la tabla vieja y se regeneran fuera de `aislado`.

## 2026-12-24 · spec aceptado
- Denis lo aceptó por el panel (`msg_c1367c61a8b4`, a, sobre `msg_d1c61fb88974`), con los riesgos y las dos reglas que
  cambian a la vista.

## 2026-12-24 · consulta 8.3 a Fable · run run_c9edf4daf257 · r_abece12670bf
- Respuesta en `consultas/1-plan-respuesta.md`: adoptada entera; no contradice nada aprobado. Comprobado en el código que
  `fingerprints()` de `aislado` cubre `aislado`, `freno`, `gh` y `git`, y que `control.agregar` existe.
- Sin revisión cruzada 8.4 (criterio del orquestador): no cambia un contrato público ni hay datos que migrar.

## 2026-12-24 · traspaso · sesión e1d9e4fd-a888-4010-bfb6-e2282dc4076d
- **Hecho:** intent con sus agregados anotados, spec aceptado por Denis y consulta de arquitectura. Falta el plan.
- **Decisiones para el plan:** no tocar `aislado` ni `freno` (vence los certificados). Lector propio con timer cada 5
  minutos, afuera, que escribe `cuotas.json` (última lectura buena y último intento) y el historial por día en
  `supervisar-control`. Skill nueva `supervisar/skills/repartir/` con tabla y umbrales en un archivo de datos y el
  comando `despachar`, que elige, lanza y registra en `~/.local/state/supervisar/despachos.jsonl` con
  `control.agregar`. Al elegir, descontar lo ya lanzado desde la última lectura. Cortes y esperas se derivan al medir.
  Lo de `metricas` va en un módulo nuevo, con una importación y una llamada.
- **Para mostrarle a Denis con el plan:** `metricas` nombra lo lanzado a mano como «sin registro», pero nada lo impide;
  impedirlo pide cambiar `aislado` y certificar de nuevo.
- **Descartes:** reserva de cuota de Claude (no sale del intent); sumar el lector a la guardia (tope de 90 s) o a
  `freno servir` (dejaría disparar lecturas con credenciales desde adentro); registro en `aislado` (recertificar).
- **Para el plan, visto en el repo:** el timer se documenta en `supervisar/README.md`, como la guardia; `E47` de
  `tests/escenarios.md` prueba la regla de cuota que cambia; los `CLAUDE.md` de los dos perfiles son el mismo archivo de
  `umbriel-dotfiles-desktop`, y `agent-sync` genera las copias de Codex y Gemini.
- **Hallazgos abiertos:** las sesiones en `aislado` no dejan telemetría; va aparte. `freno limpiar` negó borrar
  `reparto-por-cuota-p1/revision-spec` (motivo sin averiguar) y no se probó con `-p2`; se reintenta al cerrar.
- **Preguntas abiertas:** `msg_4c60b8623f6f` (telemetría, no frena nada). Sin workers, despertadores ni procesos.
- **Lo próximo:** completar el plan, revisión fresca en `reparto-por-cuota-p3/revision-plan` y `pregunta:` a Denis.

## 2026-12-24 · plan, borrador · sesión 00ce6e40-38f7-4b5e-959e-738db6eeabb6
- `msg_4c60b8623f6f` (telemetría en segundo plano) quedó retirada: Denis decidió que la arregla `observabilidad-panel`
  (`run_164aee6c97c5`; `msg_351cd74493cb`). Ese arreglo y `cuenta-principal` tocan `aislado`: vencen los certificados de
  los ejecutores cuando entren.
- Los nombres de los formatos compartidos están en `decisiones/1-formatos.md`, para que las tareas 1 a 3 vayan en
  paralelo. Una skill cambiada no pide permiso de activación en su worktree (comprobado con `freno comprobar`); integrar,
  sí.

## 2026-12-24 · plan, primera revisión · run run_c9edf4daf257 · task_3492a78b87a3
- Veredicto sobre `9cdeb9c`: con cambios (un crítico, ocho importantes, tres menores). Aplicados tras comprobarlos en el
  código, salvo uno: los dos `CLAUDE.md` globales no son archivos distintos (el de `claude-personal` es un enlace al
  otro), así que alcanza un parche.
- El corte por cuota se aparta de la respuesta de Fable: usaba la «última actividad», que Orca no guarda. Va en
  `decisiones/2-medicion.md`, sin reenvío: se deriva al medir y se corrige sin perder datos.

## 2026-12-24 · plan, segunda revisión · run run_c9edf4daf257 · subagente fresco
- El primer intento (`ctx_1c2c63c0375c`) se paró sin entrega: un pedido de permiso y un diálogo de Claude Code taparon la
  pestaña. Contesté «No» al permiso, y no debí: esos menús los contesta una persona. Se siguió con un subagente, sin
  pestaña. Los encargos dicen de no abrir `~/.claude*`: esas reglas ya están cargadas en la sesión.
- Veredicto sobre `306a34b`: con cambios (cuatro importantes, ocho menores), aplicados tras comprobar en Orca que un
  lanzamiento fallido deja despacho. Dos riesgos aceptados: `turno-noche` lanza sin `despachar`, y una bolsa sin hora de
  renovación queda agotada hasta otra lectura buena. Sin tercera revisión: los arreglos toman lo que propuso el revisor.
- `main` integrado en la rama (`cc26e4b`), con `dormidas-motivo` adentro.
- Para la Tarea 4: el orquestador escribe el parche del `CLAUDE.md`, para que ningún worker lo abra.

## 2026-12-24 · plan aceptado y traspaso · sesión 00ce6e40-38f7-4b5e-959e-738db6eeabb6
- **Hecho:** Denis aceptó el plan por el panel (`msg_56069272deb9`, a, sobre `msg_3849411936ed`), con la salvedad de que
  lanzar a mano no se bloquea a la vista. Pasos creados: `task_e5294264d96a` (1), `task_98f8417089ab` (2),
  `task_a31dc473376d` (3), `task_4e8c05cf692d` (4) y `task_b59de32a3516` (5). Ningún worker lanzado.
- **Decisiones:** formatos, tipos y reglas de medición en `decisiones/`; los workers de los pasos 1 a 3 leen los dos.
  El esquema de Codex se saca adentro con `codex app-server generate-json-schema --out <carpeta>`.
- **Descartes:** bloquear el lanzamiento a mano (toca `aislado` y vence los certificados); un parche por perfil (el
  `CLAUDE.md` es un solo archivo); reenvío a Fable por la regla de corte (se deriva al medir).
- **Hallazgos abiertos:** las pestañas nuevas de Claude abren a veces con un diálogo («Try the new fullscreen renderer?»,
  «Teach auto mode…»), y `tui-idle` da bien igual: mirar la pantalla antes de `worker-start`, porque su Enter lo aceptaría.
  Esos menús los contesta una persona. Ramas sin borrar de revisores: `reparto-por-cuota-p1` a `-p4`; se reintenta
  `freno limpiar` al cerrar.
- **Lo próximo:** pasos 1, 2 y 3 en paralelo, cada uno en su worktree `reparto-por-cuota-p5/…` a `-p7/…`, con `main` al
  día antes del 3; después el 4 y el 5. Cuando el paso 1 esté revisado, `pregunta:` a Denis con el comando `--muestra`.

## 2026-12-24 · pasos 1 a 3 lanzados y corte por cuota · sesión df0d0d0c-691f-4e11-8097-d83a9560cd0c
- `main` integrado (`3fbcdb3`). Encargos en `encargos/`; fijan la forma mínima de `reparto.json` para los pasos 2 y 3, y
  piden que `despachar` mire la pantalla antes de `worker-start`, por los diálogos.
- Workers Sonnet medium en `aislado`: paso 1 `ctx_e0985fbaf31c` (`reparto-por-cuota-p5`, `term_97a0639a…`), paso 2
  `ctx_73b78e748e3a` (`-p6`, `term_eac8757d…`), paso 3 `ctx_56401ecdac53` (`-p7`, `term_4c727a2d…`).
- 16:43: la cuenta personal llegó al límite; se renueva a las 18:00. Los pasos 2 y 3 se cortaron antes de empezar, sin
  cambios, y dicen que siguen solos a esa hora. El paso 1 seguía andando. Las pestañas de los pasos 2 y 3 muestran además
  el diálogo «Teach auto mode…», que salió después de `worker-start`: no lo toqué. Un Escape también podría cancelar
  la continuación de las 18:00 (deducido, sin probar), y un mensaje de Orca podría aceptarlo con su Enter.
- **Lo próximo:** después de las 18:00, mirar las tres pantallas antes de mandar nada; no relanzar si siguieron solos.

## 2026-12-24 · relevo a la cuenta principal · sesión ae741ad6-dc38-4862-8cfe-83db7dff397f
- Denis puso el proyecto en foco (17:00) y pidió seguir con la cuenta principal y paralelizar todo lo posible: sin
  `aislado` ni `firma`; spec y plan los aprueba él; siguen los frenos de integrar y publicar. `msg_b525c656203c` retirada.
- `worker-stop` da `stop_unknown` con una pestaña abierta a mano y no la cierra: hubo que cerrar las de los pasos 2 y 3
  (inactivas, sin cambios) para que no retomaran a las 18:00 en el mismo worktree.
- Relevos en Sonnet medium: paso 2 `ctx_39da91309c1e` (`-p6`, `term_16b0be78…`) y paso 3 `ctx_a8206b5018f3` (`-p7`,
  `term_e0ef07d4…`). Mismo encargo, más el aviso de lo que quedó sin commitear y de no abrir secretos.
- El paso 1 (`ctx_e0985fbaf31c`, `-p5`) no estaba cortado: a las 16:55 seguía corriendo la suite. Se releva cuando termine.
- **Pendiente para Fable:** nada por ahora.
- 16:54: el worker viejo del paso 1 cerró como `failed` sin escribir nada; su suite seguía corriendo en `-p5`. El relevo va en
  un worktree nuevo, `-p8` (`term_c8600fbf…`); la pestaña vieja (`term_97a0639a…`) se cerró al terminar la suite.
- El paso 4 se adelantó, en `-p9` (`term_d82ae18c…`, encargo `encargos/paso-4.md`): solo depende de los comandos ya fijados en
  el encargo 2. Los escenarios reales y el parche del `CLAUDE.md` los hace el orquestador, con los pasos 1 a 3 integrados.

## 2026-12-24 · pasos 1 a 4 integrados y revisiones · sesión ae741ad6-dc38-4862-8cfe-83db7dff397f
- Leídos enteros e integrados (`e4de484`): paso 1 `e6b7814`, paso 2 `a202bff`, paso 3 `8ef30ba`, paso 4 `63def61`. Los pasos se
  aceptan cuando pase la suite completa sobre la integración.
- Revisiones en paralelo sobre `main...e4de484`: adversario `ctx_f4fb6a90ce3e` (`-p10`, Opus), `/code-review medium`
  `ctx_299948340106` (`-p11`, Opus) y `pr-review-toolkit` `ctx_1b66c8436518` (`-p12`, Sonnet).
- `msg_7ff2b0886257`: Denis corre `leer-cuotas --muestra`; frena el paso 5 (gate).
- Para el arreglo: si `terminal wait` falla, `despachar` deja la pestaña abierta y no la nombra; E7, E19, E20, E22, E37 y E113 todavía piden
  `worker-start`; `turno-noche` conserva su regla de cuota propia (fuera del plan, para decirle a Denis).
- Falta: escenarios reales E47, E119 y E133, un despacho real de cada ejecutor y `metricas` con un registro real.

## 2026-12-24 · traspaso · sesión ae741ad6-dc38-4862-8cfe-83db7dff397f
- **Hecho:** pasos 1 a 4 integrados en `e4de484`; ninguno aceptado todavía. Suite de Python sobre la integración, por archivo y en
  paralelo (`xargs -P 6`, menos de 5 minutos): todo pasa salvo un test de `test_repartir.py` (arreglo 1, punto 2). Faltaba el resultado de
  `tests/*.sh` al traspasar; `readme.sh` solo, pasa.
- **Muestra:** Denis la corrió (`msg_7ff2b0886257`, a). Codex y los dos perfiles de Claude se leen bien; `agy usage` da `formato`, y
  sus cuatro líneas reales están en `encargos/arreglo-1.md`. Gate resuelto.
- **Arreglo 1, sin despachar:** encargo `encargos/arreglo-1.md`; la pestaña `term_4f94967e-c919-4ad8-975f-a53ed34f33fd` (Sonnet medium) ya está
  abierta y limpia en `-p13`, rama `reparto-por-cuota-p13/arreglo-1`. Va con `--parent task_98f8417089ab`.
- **En marcha:** adversario `ctx_f4fb6a90ce3e`, `/code-review` `ctx_299948340106` y toolkit `ctx_1b66c8436518`; reportan en `/tmp`. El
  worker del paso 1 (`ctx_18ba6f71718c`) corre la suite entera antes de su `worker_done`; su commit `e6b7814` ya está integrado.
- **Cuota:** la cuenta principal iba por 87 % de las 5 h y se renueva a las 18:00: alguno puede cortarse y seguir solo a esa hora.
- **Decisiones:** Opus para el adversario y el `/code-review` porque el lector toca credenciales; el paso 4 se adelantó por el pedido
  de paralelizar. `entrega/claude-md.patch` es un borrador: compararlo con `repartir/SKILL.md` final.
- **Descartes:** arreglar `turno-noche` (fuera del plan; decírselo a Denis al cerrar); cambiar el reemplazo del concilio cuando Sonnet no
  alcanza (queda con un miembro y avisa, según la regla 1 del encargo 2).
- **Lo próximo:** despachar el arreglo 1; juntar los hallazgos de las tres revisiones en un segundo arreglo; registrar con `hallazgo
  revision`; aceptar los pasos. Después: Denis corre el lector sin `--muestra` para `entrega/lectura-real.json`; escenarios E47, E119 y
  E133 y los seis que cambian; un despacho real por ejecutor (Codex, desde el 26/12); `metricas` con un registro real; y la prueba final.
- **Limpieza al cerrar:** worktrees `-p1` a `-p13` y pestañas de los workers ya entregados.
- **Pendiente para Fable:** nada. Sin despertadores.

## 2026-12-24 · revisiones y arreglos · sesión 6ed0bcae-aa02-49e8-9f1b-8ea91f122163
- Arreglo 1 (`cf0b349`, `ctx_8b2a4137ab89`) leído e integrado en `45b6819`: 85 tests de sus archivos y `probar-frenos` pasan.
- Las tres revisiones dan con cambios: adversario `r_fa828d56ce2f`; `/code-review` y toolkit `r_989bed81fc21`. Los importantes están confirmados
  leyendo el código, salvo el rechazo de Orca a `--retry-of` sin `--task`, que sale del reporte. Se arreglan en paralelo, en archivos
  separados: `encargos/arreglo-2.md` (`ctx_b8c162548631`, `-p14`: `repartir` y su skill) y `encargos/arreglo-3.md`
  (`ctx_29a12485d3fa`, `-p15`: medición, lector y `traspaso`).
- `decisiones/1-formatos.md` cambia: la línea `despacho` suma `aislado`, y el descuento por reservas vale solo con una lectura fresca.
- Riesgos aceptados: prefijos raros que `traspaso` no reconoce; reusar una pestaña de Antigravity da salida 4 (verlo en el despacho real); un
  diálogo de Codex sin opción numerada; un hijo de `codex` con `setsid`; números cortos en `--muestra`. Descartado: Claude no
  reemplaza en un concilio si Sonnet no alcanza (regla del encargo 2; se documenta).
- El paso 1 entregó: 1127 tests bien y 10 fallas esperadas, y `plugin.sh`, sobre su rama.
- `tests/*.sh` sobre la integración: pasan todos menos `plugin.sh`.
  causa: integré el arreglo 1 mientras corría la suite, que mezcló tests viejos con código nuevo · cambio: la suite se corre con el
  árbol quieto, en un worktree propio.
- **Lo próximo:** revisar e integrar los arreglos 2 y 3, correr la suite completa y `plugin.sh`, y aceptar los pasos 1 a 4.
- Arreglos 3 (`4024e7f`) y 2 (`6a6a014`) leídos e integrados, y `main` traído (`f690bcf`). Un miembro de concilio cortado se relanza con
  `--tipo revision` (`09603a2`): un concilio no admite `--task`.
- `msg_39db64f96497`: Denis corre `leer-cuotas` sin `--muestra`; frena el paso 5 (gate). De ahí sale `entrega/lectura-real.json`.

## 2026-12-24 · traspaso · sesión 6ed0bcae-aa02-49e8-9f1b-8ea91f122163
- **Hecho:** arreglos 1, 2 y 3 y `main` integrados; el código probado es `f690bcf` (lo posterior solo toca `intent/`). Ningún paso aceptado todavía.
- **Suite sobre `f690bcf`:** `readme.sh` y `supervisar-orca-copia.sh` pasan; `plugin.sh` (incluye toda la suite de Python) y `espejos.sh` quedaron a
  medias por el traspaso. Repetir los dos con el árbol quieto (`plugin.sh` tardó más de 11 minutos, con la PC cargada).
- **Escenarios**, con el perfil descartable `/tmp/reparto-perfil/claude/.claude` (`CLAUDE.md` con el parche aplicado) y la cuenta principal;
  respuestas en `/tmp/reparto-esc/`: E7, E19, E20, E37, E47, E113, E119 y E133 aprueban. E22 falla en los criterios 3 y 4: ante la respuesta en
  conflicto resuelve el gate de `msg_q7` como «reemplazada» en vez de resolverlo antes con `--out`, y en (c) cierra `msg_q7` en vez de la pregunta
  de conflicto. Los criterios que cambió este intent (5 y 7) los cumple. Falta saber si ya fallaba: repetirlo acá y con la skill de `main`.
- **Entrega:** `claude-md.patch` aplica sobre los dotfiles de hoy. Compararlo con `repartir/SKILL.md`: la skill dice «salvo que su regla prevea otra
  cosa» y el parche deja la 8.4 en el `CLAUDE.md`; no vi contradicciones.
- **Decisión:** un miembro de concilio cortado se relanza con `--tipo revision`, en vez de sumar `--task` a los concilios.
- **Pregunta abierta:** `msg_39db64f96497` (Denis corre `leer-cuotas` sin `--muestra`), gate `gate_22ce0779ddef` sobre el paso 5.
- **Lo próximo:** `plugin.sh` y `espejos.sh`; aceptar los pasos 1 a 4; repetir E22; con la lectura real, copiar `cuotas.json` a
  `entrega/lectura-real.json`, un despacho real en foco por ejecutor disponible (Codex, desde el 26/12) mirando si reusar una pestaña de Antigravity da
  salida 4, y `metricas` con ese registro; después, la prueba final.
- **Workers activos:** ninguno. **Limpieza al cerrar:** worktrees `-p1` a `-p15` y sus pestañas. **Pendiente para Fable:** nada. Sin despertadores.
- **Procesos de fondo:** solo `plugin.sh` y `espejos.sh`; se frenan al cerrar la pestaña vieja (`term_5042f1a8-cdf0-43dc-b734-40c4b417f450`).

## 2026-12-24 · suites, E22 y consulta a Fable · sesión 10bbc9da-44ac-434f-bee0-f4086d76c590
- `plugin.sh` (con toda la suite de Python) y `espejos.sh` pasan con el árbol quieto, sobre `de3e57b` (código de `f690bcf`).
- E22, tres corridas por modelo, calificadas por el orquestador. Criterio 3: Haiku 2 de 3, Sonnet 3, Opus 3. Criterio 4: Haiku ninguna con
  claridad, Sonnet 0, Opus 3. En `main`, con Haiku, también fallan los dos: no lo introdujo este intent. El corredor usa Haiku si no se le pasa
  modelo, y el orquestador real corre en Opus. Respuestas en `/tmp/reparto-esc/`.
- Lectura real corrida por Denis (`msg_49d5e61127dc`, a; reemplazó a `msg_39db64f96497`): cinco bolsas en `ok`, en
  `entrega/lectura-real.json`. Gate del paso 5 resuelto.
- Denis pidió que Fable revise si el intent o la arquitectura están mal planteados: consulta en `/tmp/reparto-fable/2-criterios.md`, con la cuenta
  personal (`term_6c4a22ea-6185-4f23-88da-270b8230d4b7`). Hasta su respuesta no se aceptan los pasos 1 a 4 ni arranca el 5.
- Cuenta principal con 8 % de las 5 h a las 18:24; se renueva a las 23:00. Se le preguntó a Denis si los workers pasan a la personal.
- Respuesta de Fable en `consultas/2-criterios-respuesta.md`: seguir, con ajustes. El intent está bien planteado y la arquitectura es adecuada, aunque
  no la más chica (sobra envoltura en `despachar`). E22 falla por la consigna de (c) y por correr en Haiku; se propone como arreglo aparte.
- Pasos 1 a 4 aceptados. Antes del merge falta un despacho real por ejecutor disponible, `metricas` con ese registro y la prueba final.
- A Denis, con gate en el paso 5: margen mayor en la cuenta del orquestador (`msg_01c073bd2327`) y salida de emergencia (`msg_12adc41e9ce2`). Sin gate: con qué
  cuenta van los workers (`msg_1dcc1061cbe9`). El `hallazgo` de la consulta se registra con sus respuestas.
- `msg_1dcc1061cbe9`, a: los workers van con la cuenta personal. Primer despacho real, por `despachar`: `ctx_f7a63979b32b` (Sonnet medium), que compara
  `claude-md.patch` con `repartir`; quedó en `despachos.jsonl` y `metricas` lo muestra (1 de 18 con registro).
- `msg_12adc41e9ce2`, a: se suma la salida de emergencia (plan, Tarea 4). Falta escribirla en `repartir/SKILL.md`, cuando termine ese worker.
- `msg_01c073bd2327`: Denis quiere el margen solo para la cuenta personal y usa la laboral solo por hoy. No era una opción exacta: se confirma en
  `msg_c461af953b29`, con gate en el paso 5.

## 2026-12-24 · relevo a la cuenta personal · sesión 74d90244-99cd-4236-8cbf-a8f027985064
- La sesión anterior (cuenta principal) quedó sin cuota hasta las 23:00. Run tomado, alta nueva con `claude-personal`; ningún worker quedó cortado.
- `msg_c461af953b29` seguía sin respuesta: reenviada como `msg_18d4d5d6b23a`, con gate en el paso 5 (`gate_52e1e0fa99d7`).
- Comparación del parche con `repartir` (`r_55596c7a66a6`): 2 importantes y 4 menores, todos confirmados en el código y aplicados. Las consultas a
  Fable fuera de la 8.4 no tenían esfuerzo escrito; el parche fija `xhigh`, el que muestra hoy esa pestaña: decírselo a Denis con el freno.
- Salida de emergencia escrita en `repartir/SKILL.md`, con el escenario E134. Con Sonnet y el perfil descartable: E134 aprueba 2 de 2, y E133 y
  E47, 1 de 1. Respuestas en `/tmp/reparto-esc/relevo/`. Pasan `readme.sh` y los tests de `repartir`, `despachos`, `leer_cuotas`, `skill` y
  `correr_escenario`; la suite entera se repite en la prueba final.
- El lector ya corrió (`msg_49d5e61127dc`, a): no frena más el merge. Según esa lectura, hoy solo alcanza la cuenta personal: Codex y
  Claude/GPT de Antigravity en 0 % semanal (hasta el 26/12) y Gemini en 4 % (hasta el 27/12). El despacho real de esos dos no se puede hacer antes.
- **Lo próximo:** con la respuesta de Denis, el margen (spec REQ-5, plan, `elegir` y sus tests, por un worker) o seguir sin él; después, `/code-review
  medium` de lo nuevo, la prueba final y el freno para integrar.
- `msg_18d4d5d6b23a`, a: margen solo en la cuenta personal. Gate resuelto; spec (REQ-5) y plan (Tarea 2) enmendados con esa respuesta. Encargo
  `encargos/margen.md`.
- Denis, 2026-12-24, en la pestaña: usar las dos cuentas es solo por hoy (promoción x2 y no está trabajando); lo normal es solo la personal, la de más
  cuota. No cambia el diseño: la principal nunca se elige sola.
- Margen despachado por `repartir`: `ctx_f5603b656ccd` (`-p16`, rama `reparto-por-cuota-p16/margen`, `term_5b7cdeb2…`, Sonnet medium en la personal).
  Es el segundo despacho real; la lectura de cuotas ya era vieja y lo lanzó como «desconocida», según REQ-4.
- **Lo próximo:** revisar e integrar el margen, `/code-review medium` desde `0ff6025` y la prueba final.
- Margen (`a6c4019`) leído entero e integrado; `main` no traía nada nuevo. Suite de Python sobre `adca030`: 1215 tests, sin fallas.
- `/code-review medium` de `e4de484...adca030` despachado (`encargos/revision-2.md`, `-p17`). El toolkit no se repite: ya corrió sobre la
  implementación y lo nuevo es chico.
- `/code-review` de lo nuevo (`r_690c5c15e852`): aprobado con cambios. Dos importantes y tres menores aplicados, todos en el texto de la salida de emergencia y sus
  referencias. Riesgos aceptados: sin cuota por el margen, la tarea pasa al subagente `ejecutor`, que gasta la misma cuenta (regla de Denis, avisado en su
  pestaña); y relanzar un miembro Gemini de un concilio puede dar el proveedor del otro. La consulta a Fable quedó registrada en `r_73357f420793`.
- Con el texto final, E134 (con el caso nuevo del modelo fijado) aprueba 2 de 2 y E119, 1 de 1. Para el supervisor, aparte: el arreglo de E22.
- `metricas` con el registro real: 3 despachos, los tres en la cuenta personal.

## 2026-12-24 · prueba final · run run_c9edf4daf257 · task_b955002d0f49
prueba final: aprueba · commit ef89d95f4304eff591372fc10691d4346c37474c

git rev-parse HEAD → exit 0 (ef89d95f…, coincide; igual al terminar)
git status --porcelain → exit 0 (vacío al empezar; al terminar las suites quedó supervisar/skills/supervisar/scripts/__pycache__/ sin seguimiento ni ignorar, generado por mis corridas; lo borré y quedó vacío)
python3 …/supervisar/scripts/nivel → exit 0 (foco; no corresponde firma verificar)
python3 …/supervisar/scripts/traza reparto-por-cuota → exit 0
python3 …/supervisar/scripts/grafos → exit 0 (al_dia)
git -C ~/Proyectos/Linux/umbriel-dotfiles-desktop apply --check <carpeta>/intent/reparto-por-cuota/entrega/claude-md.patch → exit 0
python3 supervisar/skills/repartir/scripts/repartir tabla → exit 0
python3 supervisar/skills/repartir/scripts/repartir cuotas → exit 0
python3 supervisar/skills/repartir/scripts/repartir elegir --tipo implementar --sonnet-alcanza → exit 0 (claude-personal desconocida: la lectura tiene más de 15 minutos y el timer se instala después del merge)
python3 supervisar/skills/supervisar/scripts/metricas reparto-por-cuota → exit 0 (ctx_f7a63979b32b analisis, ctx_f5603b656ccd implementar y ctx_a7399ab2927e revision, con claude-sonnet-5-6, aceptado y duración; 17 «sin registro» nombrados; el cuarto con registro es esta prueba, en curso)
entrega/lectura-real.json → las cinco bolsas con lectura buena y código ok
E47 → pasa
E133 → pasa
E134 → pasa
bash tests/plugin.sh → exit 0 (supervisar/tests: 1215 tests OK, 10 expected failures; 658 s)
bash tests/espejos.sh → exit 0
bash tests/readme.sh → exit 0
bash tests/supervisar-orca-copia.sh → exit 0
python3 -m unittest discover -s ai-native-sdlc/tests → exit 0 (36 tests)
orca plugin test . --json (en supervisar-orca) → exit 0 (664 pasan, 0 fallan; no pidió instalar dependencias)
orca plugin check . --json (en supervisar-orca) → exit 0
Entrega → pasa: el plan tiene los cinco campos («Después del merge» lleva un paréntesis en el rótulo); «Antes de la prueba final» verificado con las dos comprobaciones de arriba

Revisión de cierre (hecha por mí; ya había leído spec y plan antes de hacerla)
Resultado esperado · "Cuotas que se puedan leer… que influyan en la cantidad de esfuerzo… Astra" → cumple · con lecturas ficticias en un HOME temporal: Codex al 17 % baja implementar a low; Astra con Codex al 20 % sale 3 con la pregunta para Denis
Resultado esperado · "un script que lee las tres cuotas y la regla propuesta" → cumple · entrega/lectura-real.json (cinco bolsas); elegir dio Sonnet con la personal al 60 %, Codex con 10 %, Codex con 30 % lanzando desde la personal y Sonnet desde la principal; la principal sola libre da sin_cuota; no corrí leer-cuotas real
Resultado esperado · "Registrar el tipo, el modelo y el resultado de cada despacho" → cumple · metricas muestra los tres despachos hechos con despachar, más esta prueba
Resultado esperado · "cada bolsa por separado, por proveedor y por cuenta" → cumple · repartir cuotas lista las cinco
Resultado esperado · "La velocidad también cuenta… Medir también la duración" → cumple · metricas: duración (mediana) por tipo y modelo; Claude personal va primero en reparto.json "orden"
Resultado esperado · "un worker… puede ser una pestaña de Claude en Sonnet" → cumple · bolsa claude-personal en reparto.json y despachos con claude-sonnet-5-6 en metricas
Métrica · "menos workers cortados por cuota y menos esperas" → no verificable · falta uso después del merge
Métrica · "el registro llega a cubrir el 100 %" → no verificable · hoy 4 de 21, los demás anteriores o fuera de despachar; se mide después del merge
Usuarios y sistemas · "orquestadores, supervisor, CLAUDE.md global, Codex, Antigravity, dos perfiles" → no verificable · skills y bolsas en el repo; parche, sync-agents y plugins van después del merge, y Codex y Antigravity no tienen cuota para un despacho real
Restricción · "con su perfil explícito. Nunca desde la status line" → cumple · leer-cuotas leer_claude fija CLAUDE_CONFIG_DIR por perfil; uso-claude.sh:4-5 toma las credenciales de esa carpeta
Restricción · "la cuota queda «desconocida»: se lanza" → cumple · sin lectura, elegir lanza igual (también Astra); tests de test_repartir.py en la suite
Restricción · "La dificultad de la tarea sigue decidiendo" → cumple · elegir sin --sonnet-alcanza/--sonnet-no-alcanza da error
Restricción · "La lógica del reparto va en un script o skill… el CLAUDE.md global solo la nombra" → no verificable · la skill repartir existe y el parche pasa apply --check, pero todavía no está aplicado
Restricción · "Lo que Anthropic desaconseja… se copia" → cumple · procedimiento en repartir/SKILL.md, elección por código, modelo y esfuerzo fijados al lanzar (repartir comando_terminal)
Fuera de alcance · "Arreglar la status line" → cumple · git diff --name-only main...HEAD no toca ningún archivo de status line
Preguntas abiertas · "Umbrales… cuánto consume una tarea típica" → cumple · reparto.json "niveles" y spec «Tipos y umbrales»; gasto medido solo en Codex (ya sabido)
Cambios · "arranca cuando segundo-plano esté en main" → cumple · segundo-plano.md está en main y el intent archivado (9022705)
Cambios · "se anotan cuatro agregados suyos" → cumple · los cuatro están en el intent y cubiertos arriba
Flujo · de punta a punta → cumple para elegir (casos de arriba) y para Claude personal (despachos registrados); despachar con Codex y Antigravity no verificable por cuota
Finalización · "intent, spec y plan en aceptado, plan hecho, nada sin commitear" → cumple · los tres dicen aceptado; pasos 1 a 4 aceptados y el 5 es esta prueba; árbol vacío

deuda · documentación · impacto 2 · riesgo 2 · esfuerzo 1 · turno-noche (SKILL.md:42) pasa tareas a Codex/Antigravity sin nombrar repartir despachar: esos relanzamientos pueden quedar «sin registro»
deuda · pruebas · impacto 1 · riesgo 1 · esfuerzo 1 · correr las suites deja supervisar/skills/supervisar/scripts/__pycache__/ sin ignorar en git

## 2026-12-24 · traspaso · sesión 74d90244-99cd-4236-8cbf-a8f027985064
- **Hecho:** los cinco pasos aceptados; prueba final aprobada sobre `ef89d95` (lo posterior solo toca `intent/`). Tarea `task_bf815a038892` (integrar en
  `main`) con dos gates. Sin workers activos; worktrees y ramas `-p*` borrados.
- **Preguntas abiertas:** `msg_caf6f6133835` (integrar ya o esperar a probar Codex y Antigravity; de paso acepta lo `no verificable`), gate
  `gate_481463fe34b6`; y `msg_e3349326e912` (freno de integrar `main`), gate `gate_e39522631ab2`.
- **Ojo con el freno:** el permiso guarda el hash de cada archivo que cambia, incluido este. Este commit ya vence `msg_e3349326e912`: hay que correr
  `freno pedir` de nuevo y mandarla con `reemplaza a`. Desde ahí, ningún commit en la rama hasta mergear.
- **Decisiones:** revisión y prueba final con Sonnet en la cuenta personal; el toolkit no se repitió porque lo nuevo era chico.
- **Descartes:** impedir que el subagente `ejecutor` gaste el margen (regla de Denis, avisado en su pestaña); arreglar `turno-noche` y E22 (van aparte,
  por el supervisor).
- **Lo próximo:** con los dos OK, `freno habilitar`, anotar el SHA previo, mergear, pushear y seguir `## Entrega y vuelta atrás` del plan: lo que toca la
  máquina (plugins, timer, parche, `sync-agents`) lo corre Denis afuera. Desde el 26 y 27/12, un despacho real de Codex y otro de Antigravity. Después,
  registro, limpieza, archivo y `cierre:`.
- **Limpieza al cerrar:** pestañas `term_b9868d8a-202b-4c51-b628-fb0f43fdebe0` (comparación) y `term_6c4a22ea-6185-4f23-88da-270b8230d4b7` (Fable), ya
  terminadas. **Pendiente para Fable:** nada. Sin despertadores ni procesos de fondo.

## 2026-12-24 · retomada · sesión f42c4585-e521-4629-a61d-c255712638ed
- Denis, por el panel (`msg_4afd070d491b`, a): integrar ya y probar Codex y Antigravity cuando tengan cuota; acepta lo `no verificable`. En la pestaña pidió
  dejarlo como recordatorio e irlos probando: quedó en `intent/deuda.md`.
- Traído `main` (`58318a8`, `revision-por-riesgo`). Único conflicto, `escenarios.md`: las dos ramas tenían un E133. El de `main` se queda; los de acá pasan
  de E133 y E134 a E139 y E140, y E134 a E138 quedan para `aprender-de-fallas`. Lo escrito antes de esta entrada usa los números viejos.
- Antes de cada push: `git merge-base --is-ancestor 4b364e7 HEAD` tiene que salir con 1 (pedido del supervisor).
- Traído también `26d203a` (`aprender-de-fallas`, publicada): conflictos solo en `escenarios.md` y `correr-escenario`, quedan los dos lados. El «Autorizar» de
  `msg_520789d77a9c` era para la versión anterior de `main` y no se usó.
- Sobre ese árbol: `python3 tests/ci.py` verde (1400 pruebas, 0 fallas, 13 excluidas); aparte, `test_grafos` y `test_probar_frenos` enteros en la PC y
  `claude plugin validate .`, sin fallas. Los escenarios E139 y E140 no se volvieron a correr: solo cambió su número.

## 2026-12-24 · entrega · sesión f42c4585-e521-4629-a61d-c255712638ed
- Integrado y publicado con OK de Denis por el panel: `<previo>` = `e7e4ef814d4184c3fc89bd143262cab8a15a7bb0`, `<nuevo>` = `df3ba2f67fe4ed5a5bc37911c274e8a307eff865`
  (frenos `msg_87e532af28db` y `msg_653cba10aaef`). El control de `4b364e7` salió con 1 antes del push.
- **Pasos de Denis, en su terminal y en este orden:**

```bash
# 1. Plugin, en los dos perfiles
cd ~
for p in ~/.claude ~/.claude-personal; do
  for s in user project; do CLAUDE_CONFIG_DIR=$p claude plugin update project-supervisor@project-supervisor --scope $s; done
done

# 2. Lector de cuotas
R=~/Proyectos/project-supervisor/supervisar/skills/repartir
cp $R/assets/supervisar-cuotas.{service,timer} ~/.config/systemd/user/
sed -i "/^ExecStart/s|<RUTA_LEER_CUOTAS>|$R/scripts/leer-cuotas|" ~/.config/systemd/user/supervisar-cuotas.service
systemctl --user daemon-reload
systemctl --user enable --now supervisar-cuotas.timer
systemctl --user start supervisar-cuotas.service

# 3. Recorte del CLAUDE.md y copias de Codex y Antigravity
cd ~/Proyectos/Linux/umbriel-dotfiles-desktop
git apply ~/Proyectos/project-supervisor/intent/reparto-por-cuota/entrega/claude-md.patch
git commit -m "claude: move the worker table to the repartir skill" -- claude/.claude/CLAUDE.md
sync-agents --apply
```

- **Falta después:** la `Comprobación:` del plan (lecturas de menos de 15 minutos vistas adentro de `aislado`; ninguna copia con la tabla vieja), registro, limpieza,
  archivo y `cierre:`.
- Denis corrió los tres pasos (`msg_b89a46243fcc`, a) y repitió `sync-agents --apply` (`msg_b8d4b3c79f54`, a), porque el primero chocó con otra sincronización.
  Comprobado: plugin en `df3ba2f` en los dos perfiles; timer activo y las cinco bolsas con lectura fresca; ninguna de las cuatro copias trae la tabla vieja.
- Gemini recuperó cuota antes de lo previsto: `repartir despachar --tipo revision` eligió solo Antigravity (`gemini-helium-high`) y lo lanzó, `ctx_4a1358f209b4`
  (`encargos/prueba-antigravity.md`). Codex sigue sin cuota hasta el 26/12.
- **Falta:** leer su entrega; `repartir cuotas` adentro de `aislado` (pide un ejecutor certificado: Claude personal se renueva a las 23:00); CI de `df3ba2f`.
- La PC se reinició a las 21:46 y se suspendió de 22:11 a 23:31. Antigravity había terminado antes (`msg_ef7c0d8d61c8`): aprobado, sin hallazgos (`r_793169dd7220`), y
  figura en `metricas`. El timer arrancó solo tras el reinicio y volvió a leer dos minutos después de la suspensión; mientras tanto la lectura vieja salió como
  «desconocida», según REQ-4.
- `Comprobación:` del plan, completa: `repartir cuotas` adentro de `aislado` mostró las cinco bolsas con una lectura de 2 minutos (`claude-personal`, worktree limpio desde
  `main`), y ninguna copia trae la tabla vieja. «chequeos» y «Sincronizar espejos» de `df3ba2f`, en verde. No apareció ninguna `Señal para volver atrás:`.
- **Pendiente aceptado:** el despacho real de Codex, desde el 26/12 (`intent/deuda.md`), y las métricas de uso.
