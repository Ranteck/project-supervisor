# Diseño Fable · segundo-plano (revisión cruzada 8.4)
Modelo: `claude-fable-5-2` · effort: max · base `97ebbc7` · sin ver el diseño de Astra.

Idea: cambia quién firma cada puerta; los frenos los hace cumplir el arnés, no una skill.

## 1. Nivel
**Opciones:** archivo por repo sin versionar, versionado en el repo, o uno de Denis fuera de los
repos. **Elijo** el último, `~/.config/supervisar/niveles.toml`: el nivel reparte su atención, no
es propiedad del código, y lo leen `estado`, el panel y la guardia. Vale para el proyecto en los
dos perfiles; sin entrada o inválido, `foco`. Lo cambia solo Denis por el supervisor (`nivel fijar`,
que registra cada cambio); el modo automático lo bloquea si no lo pidió él en esa sesión. El
orquestador lo lee al arrancar y antes de cada uso de la delegación. Si cambia a mitad de una
feature rige desde la puerta siguiente: lo aprobado queda marcado y lo preguntado sigue esperando.
**Riesgo:** cualquier proceso del usuario puede escribirlo.

## 2. Aprobación
**Opciones:** el orquestador se aprueba solo, puerta independiente, o aprobación tácita con veto.
**Elijo** la puerta: spec o plan se aceptan solo con un chequeo determinista (trazabilidad, tests,
vuelta atrás) y el veredicto del concilio, en contexto nuevo y sin el autor, registrado con
`hallazgo revision`; sin acuerdo en dos rondas, pregunta a Denis. La cabecera lo distingue:
`Estado: aceptado · Aprobó: delegación · Revisión: r_…`; sin `Aprobó:` firmó Denis.
**Convivencia:** una tabla «puerta, quién firma según nivel» en `AI-NATIVE-SDLC.md` (intent,
enmiendas y frenos: siempre Denis); `CLAUDE.md` global y las skills remiten a ella, y sin tabla
firma Denis. Las puertas de superpowers quedan y sus preguntas van a la tanda; `turno-noche` no
cambia; lo que 8.4 deja «al usuario» se decide con el spec. **Riesgo:** la precedencia es texto
(pide escenarios por nivel); el concilio cuesta cuota.

## 3. Frenos
**Opciones:** lista en la skill, reglas del modo automático, o puertas deterministas. **Elijo** lo
último: una lista versionada (disparadores y qué la hace cumplir) en dos clases. *Por pregunta:*
rutas protegidas del repo (skills, agentes, `CLAUDE.md`, plugin) e intents aceptados; se pregunta
al aprobar el plan y un chequeo antes del merge a la rama principal exige la respuesta de Denis
registrada. *Solo en la sesión o a mano:* dinero real, publicar, borrar, secretos y archivos de
control fuera del repo; hook del plugin y `soft_deny` en los dos perfiles (las de dinero hoy están
solo en el personal). Una respuesta relevada decide, no ejecuta: ejecuta Denis, o el agente tras su
mensaje en esa pestaña. La skill solo enruta (`pregunta: freno`, gate). **Riesgo:** mover la rama
principal por un camino que el chequeo no ve. Sin verificar: qué impide a un worker Codex o
Antigravity ejecutar un freno (prueba: pedirle uno inocuo en un worktree descartable).

## 4. Tanda inicial y dudas tardías
**Opciones:** N `pregunta:` sueltas, o un archivo y una sola. **Elijo** lo segundo:
`intent/<slug>/tanda.md`, preguntas numeradas con opciones y recomendada; va con el intent en
`pregunta: tanda inicial`, admite «todas las recomendadas», y las respuestas quedan ahí. Una duda
tardía que no es freno la decide el orquestador y la anota en `intent/<slug>/decisiones/`
(plantilla actual, con cómo revertir); las caras de revertir pasan antes por el arquitecto (8.3).
Una reversión es un registro nuevo de Denis con `Reemplaza a:`. **Riesgo:** reversiones sin anotar;
el control del piloto le muestra la lista.

## 5. Caídas
**Opciones:** todo dentro de Orca, tarea en la nube, o un timer de systemd. **Elijo** el vigía del
plugin más una guardia: script sin modelo en un timer de usuario que mira Orca, la pestaña del
supervisor y el arranque, y avisa con `notify-send`. Afuera solo avisa una sesión con Remote
Control; por eso la guardia relanza al supervisor.
- Orquestador caído: el supervisor abre el diálogo «retomar, pausar, después», que llega al celular.
- Supervisor caído: la guardia abre uno sin OK puntual (una vez por episodio y solo en segundo
  plano).
- Orca cerrado: sin cubrir afuera.
- Reinicio: tras el login, relanza supervisores, que preguntan qué retomar. Antes del login o con
  la PC apagada, sin cubrir.

Sin verificar: que `claude -p` no mande push (prueba: correrlo con el celular a mano); que el
diálogo notifique (prueba: uno con Remote Control); si las sesiones sobreviven a cerrar Orca
(prueba: hacerlo con una descartable). **Riesgo:** relanzar en bucle; un diálogo abierto retiene
los avisos siguientes.

## 6. Resumen y piloto
**Opciones:** cuerpo del `cierre:`, archivo aparte o sección en `avance.md`. **Elijo** la sección,
escrita antes del `cierre:`: hecho (pasos y rango del merge), decidió y descartó (`decisiones/` y
cabeceras), costo (`metricas`, parcial si faltan tarifas) y cómo revertir (del plan). Llega con la
push de cierre y el supervisor la muestra. Piloto, en `metricas`: preguntas que llegaron a Denis
fuera de la tanda, decisiones delegadas y revertidas, y espera mayor de un `freno`. **Riesgo:**
inflar el denominador; cuenta solo lo que en foco habría sido `pregunta:` o firma.

## 7. Entrega
**Opciones:** todo junto o por capas. **Elijo** capas: (1) resolver lo «sin verificar»; (2) a
oscuras: nivel con todo en `foco`, marcas, métricas y plantillas; (3) frenos en los dos perfiles y
un agente nuevo que intenta romperlos; (4) guardia, con un simulacro por caída; (5) enmienda de
`AI-NATIVE-SDLC.md` (house-rules) y `CLAUDE.md` (dotfiles), con su OK al texto; (6) `nivel fijar
segundo-plano` en project-supervisor y después en trading-engine. Por perfil: plugin y
`autoMode.soft_deny`. Vuelta atrás: `nivel fijar foco`, apagar el timer y revertir enmienda y
monorepo. **Riesgo:** `supervisar/SKILL.md` está a 77 bytes del tope: las reglas del nivel van
aparte.

## Requisitos para el spec
Todos MUST:
- Sin nivel válido rige `foco`; cambia solo con `nivel fijar`, que lo registra.
- En foco, los escenarios actuales pasan sin editar.
- En segundo plano, intent y preguntas llegan en una `pregunta:`.
- Spec y plan se aceptan solo con chequeo y veredicto ajeno al autor; la cabecera dice quién aprobó.
- Cada freno se bloquea en los dos perfiles y dice cómo pedir el OK.
- Ningún merge toca rutas protegidas o un intent aceptado sin respuesta de Denis.
- Cada decisión delegada queda con descartes y cómo revertir, y el cierre deja el resumen en
  `avance.md`.
- Cada caída cubierta avisa en la PC en 10 minutos y, con supervisor, en el celular; una pausa no
  avisa.
- `metricas` da las tres medidas del piloto.

## Anthropic: fuentes y diferencias
A favor: el playbook (etapa 6) pone en los lazos sin persona «an independent confidence gate
between stages»; «How we contain Claude» mide que el modo automático deja pasar ~17 % de las
acciones excedidas. Diferencias, sin aplicar: el playbook versiona los niveles de autonomía (yo no:
es atención de Denis) y, como Block, deja a una persona la firma del spec y el merge a la rama
principal, que el intent y las reglas de Denis delegan.

## Si Denis firma el spec
El spec lo firma él en los dos niveles; plan y dudas tardías siguen delegados. La tanda se muda del
intent al spec: una sola interacción, ya con el veredicto de los revisores. Su firma no cuenta como
pregunta; su espera, sí como «lo que frenaba». La enmienda de reglas se limita al plan.
