# Respuesta de Fable: supervisor a pedido (2026-12-22)

**Veredicto: a) descartar el intent.** El borrador no pasa a aceptado. Coincide con lo que Denis dijo a
las 11:10: nada vuelve a él.

**Por qué no c).** No hay razón fuerte contra dejarlo abierto: en segundo plano es obligatorio y afuera
de la PC junta en una sesión las preguntas que Denis contesta por Claude Code Remote. En contra solo
está el costo: unos US$ 90 en 26 sesiones, 29 % en reescrituras de caché
(`docs/revision-tokens-2026-12-16.md`, §5). Si el piloto muestra que pesa, se reabre con ese dato.

**Por qué no b).** «Buzón sin supervisor» sí depende de cerrarlo: la guardia descubre proyectos por el
archivo `run` y, con runs abiertos y sin pestaña viva, avisa «supervisor caído» (`guardia:788-794`, en
la rama). Quedan dos cambios de una oración en `SKILL.md`, chicos para un intent. Van a
`intent/deuda.md`, para después del merge, con el OK de Denis por ser reglas de orquestadores:
1. «En foco, cada `pregunta:` que elige entre alternativas marca una opción con `(recomendada)`, que
   `estado` ya lee. Las de aprobación y los frenos no la llevan.»
2. «Un orquestador que arranca sin archivo `run` avisa en una línea que sus preguntas no salen en el
   panel y propone abrir un supervisor. No crea el buzón.»

**Punto 2: está bien.** El filtro de criterio va en el orquestador.
- El supervisor recibe una línea y un puntero. Anthropic, de su sistema multiagente: la salida directa
  «produces better results than filtering through a general coordinator»
  (anthropic.com/engineering/multi-agent-research-system). Habla de resultados de subagentes;
  extenderlo a decisiones es criterio mío.
- `segundo-plano.md:45-47` toma como OK de Denis solo las respuestas con canal panel, bot o supervisor.
  Si el supervisor contestara por criterio propio, ese canal dejaría de probar que habló Denis.

El error fue concluir de ahí que el supervisor se podía cerrar: `segundo-plano` lo hace operador del
orquestador fuera del aislamiento.

**Preguntas previas al spec.**
1. Sí, obligatorio en segundo plano: fija el nivel, prepara `<slug>/orq`, relanza con `aislado`, limpia
   y muestra el resumen; REQ-10 avisa su caída.
2. No: siguen en su chat por el diálogo, que llega al celular (Denis, 2026-12-16: «me sirve que las
   preguntas las hagas con askuserquestion»).

**En paralelo.** Nada que escriba: en la rama, `SKILL.md` está a 26 bytes del tope. Hoy, sin código:
abrir un supervisor en los proyectos con orquestadores y sin buzón (tienen `run` project-supervisor,
trading-engine_v3 y website-personal).
