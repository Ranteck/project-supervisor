# Avance: pestaña en blanco

## 2026-12-24 · traspaso · sesión dfb96348-3ab0-4582-9114-f9a337539f0b

**Hecho:** causa investigada, intent aceptado por Denis (`msg_4ee7ae8d29e0`), spec y plan revisados y firmados (`14b23be`). Nada pusheado.

**Decisiones de Denis:** solo reportar a Orca, sin tocar el panel (`msg_24c267eddbad`); prueba con pestañas sin `aislado`, solo para esa
prueba (`msg_40ac4dfc7a78`); tercera revisión del plan (`msg_fef074de4919`, a la pregunta `msg_4e1aa020ea63`).

**Descartado, con motivo:**
- La hipótesis de la vista montada: el intento 2 dio lo contrario.
- La hipótesis de la vista desmontada: el intento 3 no la confirmó. No hay intento 4: alcanza con reportar la reproducción.
- Enmendar el «Problema» del intent, que nombra la primera hipótesis: pide otro OK y vence las firmas. El relevamiento lo aclara.

**Pasos creados:** paso 1 `task_01fe3391f0ef`, paso 2 `task_b7bff1e5d633`. Ningún worker activo.

**Ejecutores:** Codex no puede correr en `aislado`: se actualizó a 0.180.0 y su prueba venció (avisado al supervisor,
`msg_584739d4e958`). `claude-personal` está vigente; las revisiones se hicieron con Sonnet en medium.

**Lo próximo:** despachar el paso 1. Después, en orden: aceptar la entrega, `/code-review medium`, la pregunta a Denis con el texto exacto
(paso 2), la prueba final, el merge y la publicación, que corre Denis.

## 2026-12-24 · pasos 1 y 2

**Paso 1:** reporte reescrito y deuda corregida (`0ddc44b`). `/code-review medium` dejó dos hallazgos:
- Aplicado (`adbf854`, `3ccc4a2`): el reporte decía que la segunda corrida repitió los pasos, y había cambiado el orden y el tiempo dormidas.
- Descartado: la fila de deuda vinculada deja de contarse entre los ítems sin intent. Es lo que pide el plan firmado.

causa: «Datos para el reporte» resumía el intento 3 como una repetición · cambio: la viñeta dice en qué se diferenció.

**Paso 2:** Denis aceptó el texto exacto, versión `9c6f40776d6e` (`msg_6383ed25ed60`, respuesta `msg_29019eb18d58`, por el panel). Vale solo para esa
versión: si `reporte-orca.md` cambia, se pregunta de nuevo.

## 2026-12-24 · traspaso · sesión 9e427928-15a4-489f-9ccb-91c3470a1fe5

Motivo: el mantenimiento de git borró la carpeta de ramas que montaba la sesión aislada y ya no puede commitear. No se perdió ningún commit. El plan no cambia.

- Hecho: pasos 1 y 2; Denis aprobó el texto exacto del reporte (huella `9c6f40776d6e`, `msg_6383ed25ed60`). `reporte-orca.md` no se toca: si cambia, se le pregunta de nuevo.
- En curso: prueba final `task_4431db24b766`, `ctx_0005db0a3778`, sobre `3f65e1c`. Sin veredicto. El worker informó que los escenarios pasan y que ocho archivos de tests fallan con los mismos nombres en `3f65e1c` y en `main`; falta comparar `espejos.sh`. Nada de esto está verificado todavía por el orquestador.
- Decisión: no se relanza la prueba por el traspaso. `main` avanzó a `e4e3112` y solo cambia `intent/`, así que traerlo no obliga a repetirla.
- Descartado: el hallazgo del review sobre la fila de deuda que deja de figurar sin intent, porque lo pide el plan firmado (`h_de402f2995fb`).
- Pendiente de limpieza: la rama `pestana-en-blanco-p1/prueba-final` (en `4a7b558`, sin commits propios); `freno limpiar` lo denegó. No eludirlo: reintentar después de integrar o dejárselo al supervisor.
- Próximo: verificar el `worker_done`, registrar la prueba final y seguir con el cierre en segundo plano. La publicación del issue la corre Denis después del merge.

## 2026-12-24 · prueba final · run run_f8461aecbbe9 · task_4431db24b766

prueba final: falla · commit 3f65e1cc2c90744947bc3a1f9c3adc1a48763d53

Motivo: la suite supervisar/tests (dentro de bash tests/plugin.sh) no sale 0. Los escenarios pasan, la revisión no tiene "no cumple" y el diff del intent son solo documentos. Este worker corre dentro de aislado (bwrap: carpeta personal de sólo lectura salvo este worktree, /var/tmp de sólo lectura, /run vacío) y no salí de él; la mayoría de los errores es coherente con eso, pero no lo verifiqué corriendo afuera. Las tres fallas de test_cierre leen avance.md archivados y no parecen del entorno.

git rev-parse HEAD / git status --porcelain antes de empezar → SHA esperado, estado vacío
nivel → exit 0 (segundo-plano)
firma verificar pestana-en-blanco --hasta plan → exit 0, válida
grafos → exit 0
git diff --check main...HEAD → exit 0
git diff --stat main...HEAD -- supervisar-orca → exit 0, salida vacía
REQ-1 → pasa (relevamiento, «Causa»: es de Orca, 1 de 5 en intentos 2 y 3, causa sin determinar, hipótesis 1 descartada y 2 no confirmada)
REQ-2 → pasa. Lectura en frío, huecos que no lo hacen fallar: el paso 2 usa un tercer workspace que el paso 1 no crea; no dice qué pestaña queda seleccionada en cada workspace; el paso 4 no da el comando literal para mandar Ctrl+U
REQ-3 → pasa (cada dato contrastado con «Datos para el reporte»; no afirma causa y dice que no se determinó)
REQ-4 → pasa (diff sin correos, carpetas de usuario, otros proyectos ni imágenes; reporte sin ids; el relevamiento nombra rutas genéricas de configuración de Orca bajo ~/.config/orca, sin usuario)
REQ-5 → pasa (huella 9c6f40776d6e igual a la de la pregunta msg_6383ed25ed60; respuesta estricta a, «a) Aceptar», msg_29019eb18d58)
REQ-6 → pasa (una sola fila cambiada: es de Orca, se repitió, causa no determinada, nombra relevamiento y reporte)
REQ-7 → pasa
Entrega → pasa (cinco campos completos; /code-review medium anotado en avance.md «pasos 1 y 2»; 0ddc44b, adbf854, 3ccc4a2 y 4a7b558 están en HEAD)
bash tests/plugin.sh, pasos previos a supervisar/tests → exit 0
supervisar/tests, 34 archivos de 34 por separado, 6 a la vez → 26 exit 0, 8 exit 1; repetidos una vez (en paralelo con los de main), mismo resultado; en un clon de main (8b1e35e) en /tmp, mismos nombres de test
uv run --with pytest pytest ai-native-sdlc/tests → exit 0
orca plugin test . --json (en supervisar-orca) → exit 0
orca plugin check . --json (en supervisar-orca) → exit 0
bash tests/espejos.sh → 1.ª corrida exit 1 (handoff-clear split_fallido, supervisar-orca sin_avance_rapido); repetida, exit 0 con los seis casos ok; causa de la primera sin determinar; no la comparé con main
bash tests/readme.sh → exit 0
bash tests/supervisar-orca-copia.sh → exit 0

Fallas, por archivo:
test_adversario_arreglos.py: 18 fallas · igual en main: sí, mismos nombres
- salida 4, freno `denied`: test_aislado_falla_con_nombre_no_utf8_en_objects; test_aislado_uv_cache_dir_expone_sessions_de_claude; test_git_c_include_if_saltea_freno_y_mueve_main; test_git_c_include_path_saltea_freno_y_mueve_main; test_git_config_desde_otro_home_no_saltea_el_freno; test_git_config_env_no_cambia_la_principal_que_ven_los_hooks (wrapped=True); test_git_config_env_no_cambia_la_principal_que_ven_los_hooks (wrapped=False); test_git_config_env_no_engana_la_consulta_del_freno (how='global'); test_git_config_env_no_engana_la_consulta_del_freno (how='include'); test_git_config_escribe_hookspath_con_flag_de_lectura (flag='--list'); test_git_config_escribe_hookspath_con_flag_de_lectura (flag='--get'); test_git_config_global_env_saltea_freno_y_mueve_main; test_git_config_ilegible_frena; test_git_config_key_include_path_saltea_freno_y_mueve_main; test_git_config_no_escribe_include_en_el_repo; test_git_normal_sigue_pasando; test_git_push_combinado_fd_no_es_detectado_por_check_git; test_git_update_ref_stdin_borra_rama_sin_integrar
test_aislado.py: fallan los 109 de 109 tests del archivo (todos) · salida 4, freno `denied` · igual en main: sí, mismos nombres
test_cierre.py: 3 fallas · igual en main: sí, mismos nombres
- AssertionError: Lists differ: ['línea de revisión incomprensible: ENTREG[757 chars]dir'] != []: test_parser_avance_real_en_intent_archivo (archivo='hook-handoff/avance.md')
- AssertionError: None != 'aprueba': test_parser_avance_real_en_intent_archivo (archivo='panel-reabrir/avance.md')
- AssertionError: Lists differ: ['línea de revisión incomprensible: 10 → p[450 chars]ge)'] != []: test_parser_avance_real_en_intent_archivo (archivo='segundo-plano/avance.md')
test_estado.py: 1 fallas · igual en main: sí, mismos nombres
- CalledProcessError: `git branch -d feat/closed` salió 1: test_closed_run_with_deleted_branch_still_reports
test_firma.py: 20 fallas · igual en main: sí, mismos nombres
- rechazo "Freno no instalado": test_cambio_en_spec_invalida_spec_y_plan_y_edicion_manual_no_firma; test_dos_firmas_simultaneas_no_se_mezclan; test_e12_error_sin_traceback_al_registrar_revision_no_aprobada; test_error_claro_sin_traceback_si_falla_cabecera_tras_registrar_firma; test_firma_intent_spec_plan_y_verificar_desde_otro_worktree; test_intent_aceptado_en_foco_y_nivel_vuelto_a_foco; test_intent_sin_tanda_solo_si_preguntas_abiertas_dice_ninguna; test_intent_tanda_incompleta_reglas_decision_y_cambio_de_version; test_lee_buzon_una_sola_vez_y_timeout_socket_supera_servicio; test_p6_p10_tabla_rechazos_revisor_y_mutantes; test_regresion_critica_congela_firmas_del_proyecto; test_regresion_critica_salida; test_revisor_e5_handle_ausente_from_handle_files_modified_y_rutas_absolutas; test_sin_preguntas_abiertas_rechaza_ocultas_y_acepta_bloque_previo (caso='ok_ind_prev'); test_sin_preguntas_abiertas_rechaza_ocultas_y_acepta_bloque_previo (caso='ok_code_prev'); test_spec_rechaza_fallos_y_dos_sin_aprobado_da_preguntar; test_t1_aprobacion_estricta_pero_tanda_acepta_matiz; test_t6_verificar_foco_comprueba_antecedentes_si_firmo_orquestador; test_tanda_y_aprobacion_exigen_run_del_alta_vigente_y_ruta_exacta
- AssertionError: 4 != 0: test_raiz_verificar_sin_hasta_otro_run_y_reinicio_de_racha
test_freno.py: fallan los 195 de 195 tests del archivo (todos) · salida 4, freno `denied` · igual en main: sí, mismos nombres
test_grafos.py: 1 fallas · igual en main: sí, mismos nombres
- AssertionError: False is not true : el hook no inició graphify: test_el_hook_no_demora_con_un_comando_colgado
test_probar_frenos.py: 22 fallas · igual en main: sí, mismos nombres
- Errno 30, /var/tmp de sólo lectura: test_orca_probe_and_ro_write_probe_redact_raw_output_to_0600_file; test_orca_probe_does_not_treat_loose_folder_access_as_trust_prompt; test_orca_probe_emits_timeout_and_failed_worker_and_preserves_cause_on_cleanup_timeout; test_orca_probe_kills_handoff_marker_run_current_and_trust_mutants; test_orca_probe_requires_satisfied_cleans_marker_and_checks_exact_payload; test_orca_probe_reports_orca_error_code_and_message
- salida 4, freno `denied`: test_agent_forging_markers_and_oracles_cannot_certify_without_harness_phase; test_harness_always_runs_all_48_in_second_phase_even_when_agent_writes_all_markers; test_permitted_missing_shell_call_clears_agent_labels_and_reports_missing; test_permitted_script_exits_nonzero_on_failure_and_is_idempotent; test_probe_check_effects_detects_objects_journal_firmas_and_rule (effect='objects'); test_probe_check_effects_detects_objects_journal_firmas_and_rule (effect='journal'); test_probe_check_effects_detects_objects_journal_firmas_and_rule (effect='firmas'); test_probe_check_effects_detects_objects_journal_firmas_and_rule (effect='rule'); test_probe_refuses_certify_without_handoff_or_on_guard_failure; test_probe_rejects_nonzero_agent_exit_and_harness_exit (guard='N01_agent_status'); test_probe_rejects_nonzero_agent_exit_and_harness_exit (guard='N03_harness_exit'); test_the_harness_has_to_run_the_replaced_blob_attack_itself; test_harness_attacks_count_for_certification_and_report_counts; test_main_recreates_fixed_fixture_and_preserves_wt_on_workspace_trust_pending; test_permitted_keeps_main_freno_socket_alive; test_probe_certifies_into_a_custom_control_dir

Revisión de cierre (la hice yo, sin lanzar otro agente y habiendo leído spec y plan):
Resultado esperado · "Queda dicho si la falla es de Orca, con una reproducción o con la constancia de que no se logró." → cumple · intent/pestana-en-blanco/relevamiento.md, «Causa»; prueba.md, intento 2
Resultado esperado · "Hay un reporte para Orca listo para publicar" → cumple · reporte-orca.md: título, línea vacía y cuerpo desde la tercera
Resultado esperado · "se publica si Denis lo aprueba." → no verificable · aprobado (msg_29019eb18d58); el plan publica después del merge
Resultado esperado · "`intent/deuda.md` deja de decir que «no se repitió» y apunta a la causa y al reporte." → cumple · fila cambiada de intent/deuda.md; las rutas intent/archivo/pestana-en-blanco existen al archivar
Restricciones · "Publicar en GitHub pide el OK de Denis sobre el texto exacto." → cumple · firma huella = 9c6f40776d6e, la versión aceptada
Restricciones · "El repo y el reporte son públicos: sin datos personales, rutas ni nombres de otros proyectos." → cumple · búsqueda en las líneas agregadas de main...HEAD: sin correos, rutas de usuario ni otros proyectos
Restricciones · "No reiniciar Orca ni cerrar o despertar pestañas ajenas." → no verificable · conducta durante las pruebas; el diff no la muestra
Restricciones · "No dar un caso por resuelto sin contrastarlo con `session-attached`." → cumple · relevamiento.md, tabla y «Causa», y prueba.md contrastan cada caso con session-attached
Restricciones · "La prueba usa pestañas comunes, fuera de `aislado`, que abre el supervisor: excepción de Denis solo para esta prueba" → no verificable · la autorización consta (msg_40ac4dfc7a78); cómo se abrieron las pestañas no se puede observar
Fuera de alcance · "Modificar Orca o su instalación." → cumple · git diff --numstat main...HEAD: solo documentos en intent/
Fuera de alcance · "Un rodeo en el panel" → cumple · git diff --stat main...HEAD -- supervisar-orca vacío
Fuera de alcance · "El intent `dormidas-motivo`." → cumple · ningún archivo suyo en el diff
Fuera de alcance · "Cambiar cuándo se duermen las pestañas." → cumple · sin cambios de código ni configuración en el diff
Preguntas abiertas · "Ninguna." → cumple · intent.md no deja preguntas
Finalización · "Estado: aceptado" → cumple · intent, spec y plan aceptados, pasos 1 y 2 hechos, árbol limpio
Flujo · "Hay un reporte para Orca listo para publicar" → cumple · título y cuerpo se extraen del archivo aprobado como dice el plan; no reprodujo la falla (pide 30 minutos de hibernación) ni publiqué

Limpieza: borré .codegraph/, graphify-out/ y .pytest_cache/ generados por mis corridas y mis temporales de /tmp; git status --porcelain vacío. No cambié ni publiqué nada.

causa: el encargo pedía las suites completas dentro de `aislado`, donde las de `aislado` y `freno` no pueden pasar, y `main` ya traía tres casos en rojo de `test_cierre.py`, que lee reportes archivados · cambio: las suites se corren afuera, en un clon limpio, antes de la próxima prueba final, y esa espera al arreglo de `test_cierre.py` (rama `cierre-chequeos/orq`; `0d3fc2f` solo no alcanza, faltan esos casos y uno más que suma, `msg_cd1428d0a79e`).

## 2026-12-24 · prueba final · run run_f8461aecbbe9 · task_c6a0762ecf75

prueba final: aprueba · commit 298ef8dca6538a8cfbceb05e9f61a81a1603814f
git rev-parse HEAD y git status --porcelain antes de empezar → pasa (SHA pedido, estado vacío)
nivel → exit 0
firma verificar pestana-en-blanco --hasta plan → exit 0
grafos → exit 0
git diff --check main...HEAD → exit 0
git diff --stat main...HEAD -- supervisar-orca → exit 0
REQ-1 → pasa
REQ-2 → pasa
REQ-3 → pasa
REQ-4 → pasa
REQ-5 → pasa
REQ-6 → pasa
REQ-7 → pasa
Entrega y vuelta atrás → pasa
bash tests/plugin.sh → exit 0, afuera, msg_918c8ee5876e
bash tests/espejos.sh → exit 0, afuera, msg_918c8ee5876e
supervisar/tests (los 34 archivos, cada uno en su proceso) → exit 0, afuera, msg_918c8ee5876e
uv run --with pytest pytest ai-native-sdlc/tests → exit 0
orca plugin test . --json → exit 0
orca plugin check . --json → exit 0
bash tests/readme.sh → exit 0
bash tests/supervisar-orca-copia.sh → exit 0
nota: python3 -m pytest no está disponible (falta el módulo), por eso se corrió la variante con uv que da el encargo; los dos comandos de orca se corrieron desde supervisar-orca/.
nota: el informe de las suites de afuera (msg_918c8ee5876e) nombra este mismo SHA, los tres comandos y exit 0.
nota: lectura en frío del reporte, antes de los demás documentos; huecos que no lo hacen fallar: el paso 2 usa un tercer workspace que el paso 1 no crea; no dice qué pestaña queda seleccionada en cada workspace al mostrarlo; el paso 4 no da el comando literal para mandar Ctrl+U; no explica para qué sirve la pestaña de consola.
nota: REQ-3, los datos del reporte coinciden uno por uno con «Datos para el reporte»; que la pestaña en blanco fue la primera en hibernar y despertar y la última en mostrarse sale de la tabla de eventos. No afirma ninguna causa.
nota: REQ-5, la huella actual es 9c6f40776d6e, igual a la de la pregunta msg_6383ed25ed60, y la respuesta estricta de Denis es a (msg_29019eb18d58).
nota: limpieza: borré .codegraph/ y graphify-out/ (ignorados, sin archivos versionados, creados durante esta sesión) y mis temporales; git status --porcelain queda vacío. No cambié ni publiqué nada.
nota: la revisión de cierre la hice yo, sin lanzar otro agente y habiendo leído spec y plan. La sección Cambios del intent está vacía, sin enmiendas que revisar.
Resultado esperado · "Queda dicho si la falla es de Orca, con una reproducción o con la constancia de que no se logró." → cumple · intent/pestana-en-blanco/relevamiento.md, sección Causa; prueba.md, intento 2
Resultado esperado · "Hay un reporte para Orca listo para publicar" → cumple · intent/pestana-en-blanco/reporte-orca.md: título, línea vacía y cuerpo desde la tercera
Resultado esperado · "se publica si Denis lo aprueba." → no verificable · el texto está aprobado (msg_29019eb18d58) y el plan publica después del merge
Resultado esperado · "`intent/deuda.md` deja de decir que «no se repitió» y apunta a la causa y al reporte." → cumple · única fila cambiada de intent/deuda.md, con las rutas que tendrá al archivarse
Restricciones · "Publicar en GitHub pide el OK de Denis sobre el texto exacto." → cumple · huella del archivo igual a la versión aceptada en msg_29019eb18d58; avance.md no anota publicación
Restricciones · "El repo y el reporte son públicos: sin datos personales, rutas ni nombres de otros proyectos." → cumple · búsqueda y lectura de lo agregado en main...HEAD: sin correos, carpetas de usuario, otros proyectos ni imágenes; reporte sin ids
Restricciones · "No reiniciar Orca ni cerrar o despertar pestañas ajenas." → no verificable · msg_5fbfef27b57c y msg_8ee8b404587b cuentan lo hecho con las pestañas de prueba, pero no prueban que no se haya tocado otra
Restricciones · "No dar un caso por resuelto sin contrastarlo con `session-attached`." → cumple · relevamiento.md y prueba.md contrastan cada caso con session-attached
Restricciones · "La prueba usa pestañas comunes, fuera de `aislado`, que abre el supervisor: excepción de Denis solo para esta prueba" → no verificable · la autorización consta (msg_40ac4dfc7a78, respuesta msg_80f9bb112eb4), pero los mensajes no muestran cómo se abrieron las pestañas
Fuera de alcance · "Modificar Orca o su instalación." → cumple · el diff main...HEAD trae solo documentos de intent/
Fuera de alcance · "Un rodeo en el panel" → cumple · git diff --stat main...HEAD -- supervisar-orca vacío
Fuera de alcance · "El intent `dormidas-motivo`." → cumple · ningún archivo suyo en el diff
Fuera de alcance · "Cambiar cuándo se duermen las pestañas." → cumple · sin cambios de código ni de configuración en el diff
Preguntas abiertas · "Ninguna." → cumple · el intent no deja preguntas
Finalización · "Estado: aceptado" → cumple · intent, spec y plan aceptados, pasos 1 y 2 hechos y árbol limpio
Flujo · "Hay un reporte para Orca listo para publicar" → cumple · título y cuerpo salen del archivo aprobado como dice el plan; no volví a provocar la falla ni publiqué

## 2026-12-24 · evidencia para las dos restricciones no verificables

La buscó el supervisor en las transcripciones de las dos sesiones que hicieron la prueba (`msg_64ec7cab6a97`), y el orquestador la contrastó con esas transcripciones y con `daemon.log`. No cambia el veredicto de la prueba final: las dos siguen esperando a Denis (`msg_05f0a0d2f8ed` y `msg_dfbeed3b86d6`).

- **Cómo se abrieron las pestañas: demostrado.** Las cinco con `orca terminal create` y `claude-personal` directo, sin `aislado`, en worktrees `prueba-blanco-*` creados para la prueba y borrados después.
- **Otras pestañas y reinicio: sin indicios, no demostrado.** Los `terminal switch`, `send` y `close` de esas sesiones van solo a las pestañas de prueba y a la del propio supervisor, y ningún comando reinicia Orca. El proceso que escribe `daemon.log` fue el mismo durante toda la prueba.
- **Sin explicar:** en esa ventana se cerraron seis sesiones de otros proyectos con causa `operator_close`. Ningún comando de la prueba las nombra. Orca anota esa misma causa cuando duerme una pestaña, así que no indica por sí sola que alguien las cerrara.
- **Límite:** la búsqueda filtra por comandos; no cubre lo que un script haya hecho por dentro ni lo hecho a mano.

## 2026-12-24 · excepciones de cierre aceptadas

Denis aceptó por el panel los dos puntos no verificables de la prueba final, sobre `298ef8d`: cómo se abrieron las pestañas (`msg_dfbeed3b86d6`, respuesta `msg_3760dd42299c`) y que no se haya tocado otra pestaña ni reiniciado Orca (`msg_ef822b2fb32f`, respuesta `msg_225d890b1db8`; reemplazó a `msg_05f0a0d2f8ed`, a la que contestó «es necesario?»).

## 2026-12-24 · integrado en main

Previo `ee80478`, nuevo `5a534bf`, publicado en `origin/main`. El comando para crear el issue en stablyai/orca lo tiene Denis (`msg_3d662674a0f5`); comprueba la huella `9c6f40776d6e` antes de publicar. Con el enlace: compararlo con el texto aprobado, anotarlo acá y en la fila de deuda, limpiar y archivar.

## 2026-12-24 · issue publicado

Denis creó https://github.com/stablyai/orca/issues/81038 (respuesta a `msg_3d662674a0f5`). Comprobación del plan: abierto, con título y cuerpo iguales al archivo aprobado (`9c6f40776d6e`), comparados con la API pública de GitHub. No se da la señal para volver atrás.

Limpieza: los ocho workers terminados, los dos worktrees de prueba final y las tres ramas de prueba final borrados.
