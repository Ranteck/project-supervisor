# Investigación: nueve artículos sobre agentes y supervisión, comparados con los informes previos

Fecha: 2026-12-30 · Autor: Claude Opus 5.6, a pedido de Denis

Documento informativo. No cambia ningún intent, spec, plan ni regla. La única propuesta que salió de acá
está en borrador en `intent/preguntas-de-producto/`.

## Pedido

Denis pasó el artículo «How AI is changing AI research» y preguntó si los relacionados ya se habían revisado.
Después pidió compararlos con los cinco informes de `~/Documentos/Investigaciones`.

## Conclusión

Los artículos y los informes apuntan casi siempre a lo mismo, y no obligan a cambiar el proceso. Queda una
propuesta: dejar de marcar una opción como recomendada en las preguntas sobre qué quiere Denis del producto.
La evidencia muestra el problema, no que ese remedio funcione.

## Qué dice cada artículo

Todos los datos son internos de cada laboratorio, sin auditoría externa.

| Artículo | Hallazgo que importa acá | Tipo |
| --- | --- | --- |
| [How AI agents shape experts' judgment calls](https://www.anthropic.com/research/agents-judgment-calls), 2026-10-27 | 50 analistas siguieron la preferencia de su agente en el 86 % de cuatro decisiones sin respuesta única (azar: 50 %). El 52 % sintió la recomendación final más suya que del agente | Experimento con asignación al azar; la preferencia se reforzó a propósito; una tarea, un modelo |
| [Measuring AI agent autonomy in practice](https://www.anthropic.com/research/measuring-agent-autonomy), 2026-02-18 | Con experiencia, las sesiones con aprobación automática total pasan de cerca del 20 % a más del 40 %, y las interrupciones, del 5 % al 9 % de los turnos | Medición de uso |
| Ídem | Exigir aprobar cada acción «will create friction without necessarily producing safety benefits» | Opinión de los autores |
| [How AI is changing AI research](https://www.anthropic.com/research/ai-changing-ai-research), 2026-12-21 | Cerca de la mitad del trabajo de I+D lo lideran agentes con supervisión humana; tienen autoridad para publicar sin aprobación en el 19 % de las líneas de trabajo | Medición sin calibrar, según el propio artículo |
| [The political economy of multi-agent governance](https://www.anthropic.com/research/multi-agent-governance), 2026-12-09 | En sesiones con subagentes, Claude agrega una regla en más de 1 de cada 5 y borra una en cerca de 1 de cada 100. Una regla retirada se siguió citando, en su versión estirada, semanas después | Medición sobre 50.000 sesiones y seguimiento de un caso interno |
| Ídem | Fijar quién hace qué llevó las tareas hechas exactamente una vez del 20 % a por lo menos el 92 % (Sonnet 5.5, 8 agentes) | Experimento simulado |
| Ídem | Con un tablero compartido, los agentes se plegaron a lo ya publicado y quedaron en la creencia equivocada; mejoró al publicar solo la evidencia propia, textual | Experimento simulado |
| [Patterns and problems in multiagent systems](https://www.anthropic.com/research/multiagent-systems), 2026-08-13 | Agentes con el mismo modelo y contexto deciden parecido: un error aislado puede volverse sistémico. No probaron mezclar modelos | Observación en pruebas propias |
| [Evidence from scaling agents at Anthropic](https://www.anthropic.com/institute/scaling-agents), 2026-12-15 | En 14 pruebas, el factor de escala del equipo va de 0,38 a 0,91 (1 sería sumar siempre lo mismo). Un equipo pidió permiso 61.435 veces en un día y sumó 11 agentes para los trámites | Medición; lo segundo, una anécdota |
| [Measurements for understanding the pace of AI development](https://www.anthropic.com/institute/measuring-pace-of-ai-development), 2026-09-17 | Un monitor revisa el 100 % de las acciones antes de ejecutarlas y bloquea el 0,002 %; unos 50 casos por semana llegan a una persona | Medición, agosto de 2026 |
| [When AI builds itself](https://www.anthropic.com/institute/recursive-self-improvement), 2026-06-04 | La revisión automática habría detectado cerca de un tercio de los errores detrás de incidentes pasados de claude.ai. La revisión humana pasó a ser un cuello de botella | Análisis retrospectivo |
| [Research acceleration: The jagged frontier](https://openai.com/index/research-acceleration-jagged-frontier/) (OpenAI), 2026-11-18 | Éxito estimado sin intervención: 79 % al monitorear corridas y 25 % en código de infraestructura de inferencia | Medición propia |

## Comparación con los informes

### Donde coinciden

| Tema | Informes | Artículos |
| --- | --- | --- |
| Aprobar permiso por permiso | Las personas detectaron el 13,6 % de los comandos peligrosos plantados y el modo automático el 89 % (informe sobre revisión humana) | Exigirlo agrega fricción sin dar necesariamente seguridad |
| Sumar supervisión o agentes | Un revisor en cada llamada a herramienta costó cerca de 89 % más, sin mejorar la precisión, en un benchmark | Cada agente extra suele aportar menos que el anterior |
| Reglas que crecen | Los archivos de reglas crecen 226 % a lo largo de su vida (informe «Cómo aprendió Anthropic») | Se agregan mucho más de lo que se borran |
| Lo que afirma otro agente | Volver a correr la evidencia fuera del agente (los dos informes de autosabotaje) | Tomarlo como «a claim to check» |

### Donde no coinciden

- **Opción por defecto.** El informe sobre revisión humana pide que cada pregunta lleve una «opción por
  defecto propuesta», para no bloquear. El experimento muestra que la preferencia del agente arrastra la
  decisión. Son compatibles si la marca queda en lo técnico o fácil de deshacer.
- **Revisor automático.** Los informes citan cerca de 80 % de incidentes atrapados (fin de septiembre, sobre
  el conjunto con el que ajustan el revisor); el artículo de junio, cerca de un tercio. No son comparables, y
  ninguna cifra sirve como expectativa para estos proyectos.
- **Revisores de otra familia de modelos.** El segundo informe de autosabotaje llama «mixta» a la evidencia y
  la recomienda por criterio propio. Los artículos no la prueban. El concilio es razonable, no demostrado.
- **Cuánto entra sin una persona.** Cerca de un tercio de los cambios en el equipo de Claude Code, contra 19 %
  de las líneas de trabajo de I+D. Miden cosas distintas; el 19 % no prueba que convenga conservar cada OK. El
  informe pide medir los cambios revertidos antes de bajar la revisión.

El informe de autocompact casi no se cruza con los artículos.

## Medición propia: la opción recomendada

Respuestas de Denis registradas en `respuestas.jsonl` (panel, bot o supervisor) a preguntas con dos o más
opciones, del 2026-12-16 al 2026-12-30, sin contar frenos ni aprobaciones de una versión. «Marcada» es la opción
con «(recomendada)» o ★.

| | Preguntas | Eligió la marcada, o la a) si no había marca | Otra opción | Texto libre |
| --- | --- | --- | --- | --- |
| Con marca | 254 | 205 (81 %) | 13 | 36 |
| Sin marca | 98 | 77 (79 %) | 13 | 8 |

- La marca estaba en la opción a) en 250 de 254: marca y primer lugar no se pueden separar.
- No prueba arrastre. Elegir la recomendada puede ser estar de acuerdo, y las preguntas sin marca son de otro
  tipo: muchas piden confirmar una prueba.
- La separación entre frenos y el resto salió de palabras del asunto, no de leer cada pregunta.

## Lo que no se hace

- **Reglas nuevas por esto:** agrandarían el problema de las reglas que crecen.
- **Reabrir `permisos-por-riesgo`:** Denis lo canceló el 2026-12-29 y nada de esto cambia el motivo.
- **Pruebas ocultas y revisión por muestreo:** `intent/tests-tocados/` las dejó fuera de alcance.

## Sin revisar

Los apéndices y PDF enlazados, los valores que solo están en las figuras y las fuentes originales que citan los
cinco informes. Los artículos y los informes los leyeron enteros agentes de solo lectura; las citas de este
documento se comprobaron después contra el texto. Casi todo viene de equipos grandes: la escala no se traslada a
una persona sola.
