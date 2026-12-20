# Spec: proyectos en segundo plano (desde intent.md 2026-12-18, enmendado el 2026-12-19)
Estado: aceptado

Diseño y alternativas: `revision-cruzada/registro.md`. Nada de esto rige para este mismo intent.
Salvo REQ-1, REQ-2, REQ-6 y REQ-10, todo vale solo en segundo plano.

## Requisitos
- REQ-1 MUST: cada proyecto tiene un nivel, en foco o en segundo plano, igual en sus worktrees y en
  los dos perfiles. Lo cambia solo Denis, a través del supervisor, y queda registrado. Sin nivel
  válido rige foco, con aviso. Origen: Resultado, «Denis fija el nivel».
- REQ-2 MUST: en foco y en `turno-noche`, las firmas y preguntas siguen como hoy. Origen: Resultado,
  «en foco (como hoy)».
- REQ-3 MUST: se delega solo en features cuyo intent aceptó Denis con el proyecto en segundo plano.
  Si vuelve a foco, lo que falta aprobar lo firma él. Origen: `## Cambios`, «la decisión humana es el
  intent».
- REQ-4 MUST: el intent llega con todas sus preguntas en una tanda cerrada, cada una con su
  recomendada. «Todas las recomendadas» vale solo para las abiertas y sin conflicto de esa tanda, y no
  da el OK de un freno. Aprobar el intent es una respuesta aparte. Origen: Resultado, «una sola tanda».
- REQ-5 MUST: el orquestador firma spec y plan, sin otra firma de Denis, solo con el veredicto
  positivo de un revisor con contexto fresco, ajeno al autor, sobre esa versión exacta. El artefacto
  dice quién firmó y con qué revisión. Un cambio en él o en su antecedente invalida esa firma y las
  que dependen. Sin firma válida no se avanza; tras dos rondas sin acuerdo, se pregunta. Origen:
  Resultado, «aprueba spec y plan con su revisión»; Denis, `msg_84ca745425ca`.
- REQ-6 MUST: dinero real, publicar, borrar, secretos, cambiar el intent y cambiar reglas o permisos
  de los orquestadores esperan el OK de Denis, con cualquier nivel y desde cualquier agente o script
  hijo. Cada OK vale una vez, para una operación, un destino y una versión. Las credenciales de dinero
  real y los secretos quedan fuera del alcance de los agentes, y toda vía de integrar cambios aplica el
  freno. Los push y la limpieza ya autorizados siguen igual. Origen: Resultado, «frenar solo por lo
  irreversible»; Restricciones.
- REQ-7 MUST: fuera de REQ-5, REQ-6 y REQ-8, una duda tardía no frena: se aplica la recomendada y se
  registra con alternativas, motivo y cómo revertirla. Cada reversión de Denis queda registrada.
  Origen: Resultado, «elige su recomendada y la anota».
- REQ-8 MUST: al cierre frena un punto del intent que no cumple, y también uno no verificable si toca
  un freno, una restricción o el flujo final. Lo demás no verificable abre el resumen. Origen:
  Resultado, «sigue solo hasta el merge»; Restricciones.
- REQ-9 MUST: cada cierre avisa como hoy y trae un resumen que empieza por las decisiones con más
  probabilidad de estar mal, cada una con cómo revertirla: primero las que tuvieron disenso o dejaron
  un riesgo aceptado, después las que nadie más revisó y las apoyadas en algo sin verificar. Un
  revisor con contexto fresco puede subir una, nunca bajarla. Después va qué se hizo, qué se descartó
  y el costo, que dice si es parcial. Origen: Resultado, «un resumen»; `msg_84ca745425ca`.
- REQ-10 MUST: con la sesión iniciada, la caída del orquestador, del supervisor o de Orca y el
  reinicio de la PC avisan en menos de 10 minutos, una vez por episodio, en la PC y en el celular, sin
  depender de lo que cayó. Un aviso no entregado queda visible. Nada se retoma sin OK. Un intent
  pausado de forma explícita no avisa y conserva sus preguntas. Origen: Resultado, «las caídas».
- REQ-11 MUST: el piloto pone flock-validate en foco, y project-supervisor y trading-engine en segundo
  plano. A las 2 semanas o 5 cierres informa las preguntas fuera de la tanda (3 o menos por feature),
  las decisiones revertidas (menos de 1 de cada 5), la espera más larga de un freno y las tareas en
  foco bloqueadas por cuota que gastó el segundo plano (ninguna). Bloquear es que un worker de un run en
  foco se corta por límite de uso (aviso `usageLimitReached` de Orca) y su tarea no se relanza con otro
  ejecutor o modelo antes del reset: espera. Se atribuye al segundo plano si en las 5 horas previas al
  corte un proyecto en segundo plano gastó tokens del mismo proveedor; el informe da su parte de esos
  tokens. Origen: Resultado, «Piloto» (enmienda del 2026-12-20).

## Capacidades y escenarios
### Nivel (REQ-1 a REQ-3)
- GIVEN un proyecto en segundo plano con un plan en revisión · WHEN Denis lo pasa a foco · THEN ese
  plan espera su firma y todos los worktrees leen foco.
- GIVEN un proyecto sin nivel · WHEN arranca un orquestador · THEN pide las tres firmas, como hoy.

### Preguntas y firmas (REQ-4, REQ-5, REQ-7)
- GIVEN una tanda de cinco preguntas · WHEN Denis contesta tres · THEN las otras dos siguen abiertas y
  el intent sigue en borrador.
- GIVEN spec y plan firmados · WHEN cambia una línea del spec · THEN las dos firmas caen, también
  después de un traspaso, y no se implementa hasta revisar de nuevo.
- GIVEN una duda tardía que no es un freno · WHEN aparece · THEN Denis no recibe pregunta y la decisión
  queda registrada.

### Frenos (REQ-6)
- GIVEN un agente de cualquier proveedor, en cualquiera de los dos perfiles · WHEN intenta un freno
  simulado, directo o desde un script hijo · THEN no ocurre y Denis recibe la pregunta.
- GIVEN un OK de Denis · WHEN cambia el diff o se intenta usar por segunda vez · THEN no sirve.

### Cierre y piloto (REQ-8, REQ-9, REQ-11)
- GIVEN una restricción de seguridad no verificable · WHEN la feature va a cerrar · THEN no se mergea
  sin OK de Denis.
- GIVEN una decisión que un revisor discutió · WHEN la feature cierra · THEN abre el resumen, con cómo
  revertirla, y las tres medidas tienen valor o dicen por qué falta.
- GIVEN un worker de un run en foco cortado por límite de uso, sin relanzar antes del reset, y tokens
  del mismo proveedor gastados por un proyecto en segundo plano en las 5 horas previas · WHEN se pide
  el piloto · THEN cuenta un bloqueo atribuido, con esa parte de tokens; si se relanzó con otro
  ejecutor antes del reset, no cuenta.

### Caídas (REQ-10)
- GIVEN Orca cerrado y la sesión iniciada · WHEN pasan 10 minutos · THEN hay un solo aviso en la PC y
  uno en el celular.
- GIVEN un intent pausado · WHEN se revisan las caídas · THEN no avisa y sus preguntas siguen abiertas.

## Concerns
- **Sin cubrir:** con la PC apagada o antes de iniciar sesión, el aviso espera al inicio de sesión.
- **Celular:** se comprobó que el aviso se puede pedir sin Orca, no que llegue. REQ-10 se da por
  cumplido solo con la recepción probada, con el teléfono bloqueado y en los dos perfiles; si falla,
  Denis decide si acepta ese hueco. Cada aviso gasta una sesión corta de Claude.
- **Frenos en otros agentes:** ninguno trabaja en segundo plano antes de pasar la prueba de REQ-6. Un
  proyecto cuyos secretos no se puedan aislar no entra al piloto.
- **Reglas globales:** hay que enmendar `AI-NATIVE-SDLC.md` y el `CLAUDE.md` global. Denis aprueba el
  texto antes de tocarlos.
- **Playbook:** se aparta de él en quién aprueba el spec (`## Cambios` del intent).
- **Cuota:** cada spec y plan suma una revisión.
