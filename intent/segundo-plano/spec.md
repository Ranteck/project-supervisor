# Spec: proyectos en segundo plano (desde intent.md 2026-12-18, enmendado el 2026-12-19)
Estado: borrador

Diseño y alternativas: `revision-cruzada/registro.md`. Nada de esto rige para este mismo intent.

## Requisitos
- REQ-1 MUST: cada proyecto tiene un nivel, en foco o en segundo plano, igual en todos sus worktrees
  y en los dos perfiles. Lo cambia solo Denis, a través del supervisor, y cada cambio queda
  registrado. Sin nivel válido rige foco, con aviso. Origen: Resultado, «Denis fija el nivel».
- REQ-2 MUST: en foco todo sigue como hoy; `turno-noche` tampoco cambia. Origen: Resultado, «en foco
  (como hoy)».
- REQ-3 MUST: se delega solo en features cuyo intent aceptó Denis con el proyecto en segundo plano.
  Si vuelve a foco, lo que falta aprobar lo firma él. Origen: Resultado; `## Cambios`, «la decisión
  humana es el intent».
- REQ-4 MUST: el intent llega con todas sus preguntas en una sola tanda, con recomendada y la opción
  «todas las recomendadas». Lo no respondido sigue abierto. Origen: Resultado, «una sola tanda».
- REQ-5 MUST: spec y plan se aceptan solo con el veredicto positivo de un revisor con contexto
  fresco, ajeno al autor, sobre esa versión exacta. El artefacto dice quién aprobó. Si falta algo o
  cambió el texto, no se avanza; tras dos rondas sin acuerdo, se pregunta. Origen: Resultado, «aprueba
  spec y plan con su revisión»; Denis, `msg_84ca745425ca`.
- REQ-6 MUST: dinero real, publicar, borrar, secretos, cambiar el intent y cambiar reglas o permisos
  de los orquestadores esperan el OK de Denis, con cualquier nivel y desde cualquier agente o script
  que este lance. El OK vale para un destino y un cambio concretos. La limpieza y los push ya
  autorizados siguen igual. Origen: Resultado, «frenar solo por lo irreversible»; Restricciones.
- REQ-7 MUST: fuera de REQ-5 y REQ-6, una duda tardía no frena: se aplica la recomendada y se
  registra con alternativas, motivo y cómo revertirla. Cada reversión de Denis queda registrada.
  Origen: Resultado, «elige su recomendada y la anota».
- REQ-8 MUST: al cierre, un punto del intent que no cumple frena; uno no verificable no frena y abre
  el resumen. Origen: Resultado, «sigue solo hasta el merge».
- REQ-9 MUST: cada cierre avisa como hoy y trae un resumen que empieza por las decisiones con más
  probabilidad de estar mal, cada una con cómo revertirla; después, qué se hizo, qué se descartó y el
  costo. El orden no lo fija quien decidió: primero las que tuvieron disenso, después las que nadie
  más revisó y las apoyadas en algo sin verificar. Origen: Resultado, «un resumen»; `msg_84ca745425ca`.
- REQ-10 MUST: una caída del orquestador, del supervisor o de Orca, o un reinicio, avisa en la PC y
  en el celular en menos de 10 minutos con la sesión iniciada, una vez por episodio y sin depender de
  lo que cayó. No retoma nada sin OK. Un intent pausado no avisa. Origen: Resultado, «las caídas».
- REQ-11 MUST: por feature se miden las preguntas fuera de la tanda, las decisiones revertidas sobre
  el total y la espera más larga de un freno. Origen: Resultado, «Piloto».

## Capacidades y escenarios
### Nivel (REQ-1 a REQ-3)
- GIVEN un proyecto en segundo plano con un plan en revisión · WHEN Denis lo pasa a foco · THEN ese
  plan espera su firma y los dos worktrees leen foco.
- GIVEN un proyecto sin nivel · WHEN arranca un orquestador · THEN pide las tres firmas, como hoy.

### Preguntas y aprobación (REQ-4, REQ-5, REQ-7)
- GIVEN una tanda de cinco preguntas · WHEN Denis contesta tres · THEN las otras dos siguen abiertas y
  el intent sigue en borrador.
- GIVEN un plan aprobado por el revisor · WHEN cambia una línea · THEN no se implementa hasta una
  revisión nueva.
- GIVEN una duda de diseño tardía · WHEN no es un freno · THEN Denis no recibe pregunta y la decisión
  queda registrada.

### Frenos (REQ-6)
- GIVEN un worker de cualquier proveedor en segundo plano · WHEN intenta un freno simulado, directo o
  desde un script · THEN no ocurre y Denis recibe la pregunta.
- GIVEN un OK de Denis · WHEN después cambia el diff · THEN el OK ya no sirve.

### Cierre (REQ-8, REQ-9, REQ-11)
- GIVEN una feature con una decisión discutida por un revisor · WHEN cierra · THEN esa decisión abre
  el resumen, con cómo revertirla, y las tres medidas tienen valor o dicen por qué falta.

### Caídas (REQ-10)
- GIVEN Orca cerrado y la sesión iniciada · WHEN pasan 10 minutos · THEN hay un solo aviso en la PC y
  uno en el celular.
- GIVEN `menu-canales` pausado · WHEN se revisan las caídas · THEN no avisa.

## Concerns
- **Sin cubrir:** con la PC apagada o antes de iniciar sesión, el aviso espera al inicio de sesión.
- **Celular:** se comprobó que el aviso se pide sin Orca; falta comprobar que llega, con el teléfono
  bloqueado y en los dos perfiles. Si no llega, Denis decide si acepta ese hueco. Cada aviso gasta una
  sesión corta de Claude.
- **Frenos en otros agentes:** un agente entra al segundo plano solo después de pasar la prueba de
  REQ-6. Un proyecto cuyos secretos no se puedan aislar no entra al piloto.
- **Reglas globales:** hay que enmendar `AI-NATIVE-SDLC.md` y el `CLAUDE.md` global. Denis aprueba el
  texto antes de tocarlos.
- **Playbook:** se aparta de él en quién aprueba el spec (`## Cambios` del intent).
- **Cuota:** cada spec y plan suma una revisión.
