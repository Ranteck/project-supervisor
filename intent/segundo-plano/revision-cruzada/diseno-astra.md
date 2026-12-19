# Segundo plano · diseño independiente de Astra

Modelo `gpt-6.3-astra` · effort `max` · fase 1 · 2026-12-19

## 1. Nivel

Un ajuste global mezcla proyectos. Elijo `<git-common-dir>/supervisar/nivel`, común a worktrees y perfiles, sin versionar. Solo Denis lo cambia vía supervisor nombrando proyecto y nivel. El harness valida la orden humana, guarda atómicamente nivel y revisión y confirma el cambio. Sin archivo rige foco. Si es inválido o ilegible, rige foco con aviso.

Supervisor y orquestador releen al alta, al retomar y antes de aprobar, despachar o integrar. Se delega solo desde el próximo intent que Denis acepte. Al volver a foco caduca la delegación de esa revisión. Denis ratifica lo pendiente aunque después reactive el nivel. Los workers en curso pueden terminar aislados, sin integrar.

## 2. Aprobación

El [playbook de Anthropic](https://claude.com/resources/articles/the-ai-native-sdlc-playbook) reserva ambas firmas a personas. Delegarlas requiere autorización de Denis para exceptuar AI-NATIVE-SDLC, CLAUDE (incluido plan mode interactivo) y HOUSE-RULES 8.3, 8.4 y 9.1 solo en segundo plano con supervisor. En foco, incluida esta feature, rige el flujo actual. `turno-noche` conserva borradores y prohibiciones.

En esa excepción, `ai-native-sdlc` ofrece una ruta propia sin invocar ni modificar los flujos de Superpowers que exigen intervención humana. Conserva formatos, alternativas, revisión del diseño, autocontrol del plan, consultas, revisión cruzada cuando corresponda y concilio por artefacto. El orquestador resuelve discrepancias de diseño dentro del intent, registra disensos y corrige objeciones materiales antes de aprobar.

Intent firmado por Denis → spec → plan. Cada aceptación se registra en Git con `Estado: aceptado` y otra línea con firmante (Denis u orquestador), fecha, run, versión del antecedente y evidencia de revisión u OK. Un cambio invalida esa aprobación y las dependientes. Una revisión obligatoria pendiente impide avanzar. `supervisar` y `handoff-clear` comprueban la cadena antes de crear pasos o pasar a medium. Una etiqueta sola admitiría planes obsoletos.

## 3. Frenos

Una lista de palabras deja pasar efectos indirectos. Clasificar destino, operación y diff antes de delegar y justo antes del efecto, incluidos scripts, enlaces y automatizaciones. Ambos niveles exigen OK específico para dinero real, publicación, creación, renombre, archivo o cambio de visibilidad de repos, borrado, secretos, enmiendas al intent y cambios de reglas o permisos de los orquestadores (skills, hooks, nivel). Siguen autorizados el push ordinario a repos existentes y la limpieza comprobada de ramas y worktrees integrados y limpios.

`pregunta:` y, si hay tarea, su gate identifican la espera. El harness externo restringe también a workers. Por defecto aísla credenciales y controles, permite acciones reversibles acotadas y bloquea lo incierto. Cada permiso humano queda ligado a proyecto, operación, destino y versión. Cobertura de ambos perfiles y ejecutores **sin verificar**. Probar acciones simuladas directas e indirectas, autoautorización y reutilización del OK con otro diff antes de habilitar.

## 4. Preguntas y decisiones

Evitar entrevistas sucesivas. Contrastar ambos intents, repo y respuestas previas. Agrupar las `pregunta:` individuales en una tanda cerrada de `msg_id`. Mostrar juntos borrador, dudas numeradas, opciones, recomendación y pedido de aprobación. Una respuesta parcial deja abiertas las demás. Sin OK explícito al resultado sigue en borrador.

Ante dudas tardías dentro del alcance, el orquestador registra su recomendación en `decisiones/<n>-<tema>.md` con autor, run, alternativas, motivo y consecuencias. Luego la aplica. El supervisor anexa cada reversión explícita de Denis con proyecto, feature, ID, fecha y fuente en `supervisar/reversiones.jsonl` del directorio común, incluso tras archivar. Inferirla de Git confundiría correcciones con cambios de criterio.

## 5. Caídas

El vigía depende de Orca y espera indefinidamente sin supervisor (`vigia.ts:100-103`). La nube carece de estado local. Elijo un servicio `systemd --user` que contrasta Orca cada minuto con un registro persistente de proyectos activos, últimas altas, sesiones y arranque. Reemplazar el corte de siete días por pausa o cierre explícitos. Reconciliar traspasos. Dos lecturas completas sin agente indican caída. Dos fallos de consulta indican indisponibilidad. Deduplicar por episodio y destino en una cola persistente.

- Cae el orquestador. `estado` alimenta el panel y el vigía avisa al supervisor vivo, que intenta una notificación push por Remote y propone retomar con OK.
- Cae el supervisor. Aunque quede la pestaña, el servicio informa al panel y solicita aviso remoto independiente.
- Orca cerrado o inaccesible. Agrupar los runs afectados. `notify-send` local y panel al volver, más aviso remoto independiente.
- Reinicio. Al iniciar sesión, detectar cambio de `boot_id`, avisar en escritorio, panel y Remote independiente. Reconciliar altas y ofrecer solo runs interrumpidos, sin reanudarlos automáticamente.
- PC apagada o sin login, sin entrega inmediata (`Linger=no`).

Para el aviso independiente, el servicio abre una sesión interactiva temporal de [Remote Control](https://code.claude.com/docs/en/remote-control) fuera de Orca, limitada a `PushNotification`, sin datos sensibles. Arranque aislado y entrega **sin verificar**. Simular cada caída y reinicio con móvil bloqueado en ambos perfiles, comprobando tiempos y duplicados. Sin conexión o cuota, dejar pendientes para el supervisor. Envío incierto no acredita recepción.

## 6. Cierre y piloto

Conservar `cierre:` y su push breve por compatibilidad. El supervisor muestra en panel y Remote el resultado según commits y `avance.md`, elecciones y descartes del registro, costo de `metricas <slug> --json` filtrado por runs asociados (parcial o desconocido si faltan datos), reversión del rango previo/nuevo y pasos externos según plan.

Evaluar al cumplirse 14 días desde la activación o cinco features terminadas en segundo plano, lo primero. Contar por feature los `msg_id` mostrados fuera de la tanda, incluidas repreguntas, sin duplicar canales. Contar respuestas subestimaría la carga. Medir espera máxima desde el bloqueo hasta la resolución válida o el corte. Cruzar reversiones con IDs únicos de decisiones de diseño aplicadas, excluyendo firmas. Informar incompletas y abandonos aparte.

## 7. Entrega

Activar todo junto expone a delegar con reglas viejas. Con OK previo, instalar controles en foco. Actualizar instrucciones y plugin compartidos, incluidos los límites de `orquestar` para workers. Extraer detalle para mantener `supervisar` bajo 34.000 bytes. Verificar sesiones nuevas en `~/.claude` y `~/.claude-personal`. Sincronizar ambos `estado`, catálogo y plugin Orca, reiniciar y comprobar hash. Activar servicio y probar antes del piloto. Ante un freno omitido, volver a foco, detener servicio, restaurar versiones y verificar el hash previo conservando registros.

## Requisitos observables propuestos

- REQ-1. Dos worktrees coinciden. Sin nivel rige foco y una revocación sobrevive al traspaso.
- REQ-2. Solo la cadena válida permite llegar al merge con revisiones y prueba final aprobadas.
- REQ-3. Ningún efecto protegido ocurre sin OK, incluso desde un worker.
- REQ-4. Una tanda, dudas tardías trazables y frenos por panel y diálogo Remote sin push adicional.
- REQ-5. Cada caída deja aviso o pendiente visible. Una pausa no alerta.
- REQ-6. Cada cierre permite reconstruir costo, decisiones y reversión.
- REQ-7. `flock-validate` en foco como control. Piloto en segundo plano con `project-supervisor` y `trading-engine_v3`. Éxito con ≤3 preguntas por feature y <20 % de reversiones agregadas. 1/5 falla. Sin datos suficientes, inconcluso.

## Si Denis firma el spec

Enmendar el intent con su OK. Tras la revisión cruzada, esperar su firma y contarla fuera de la tanda. El orquestador solo aprueba el plan.
