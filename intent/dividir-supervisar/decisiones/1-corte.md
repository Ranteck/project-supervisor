# 1. Dónde se corta la skill
Estado: aceptada · 2026-12-27 · msg_8e6c05ee44d6 · Fecha: 2026-12-27 · Firmó: orquestador

## Contexto
La skill tiene cuatro secciones: lo común, el supervisor, el orquestador y el contexto. Hay que separar los
roles sin reescribir reglas y sin perder los frenos. Tras un resumen automático vuelve la skill invocada, pero de
un archivo leído vuelve solo la ruta (medido por Fable el 2026-12-25).

## Opciones
- **Dos archivos al lado de `SKILL.md`.** Pros: el texto se mueve tal cual, y es el patrón de
  `assets/segundo-plano.md`, que 40 de 41 sesiones abrieron. Contras: hay que asegurar la lectura y la relectura.
- **Dos skills propias.** Pros: vuelven enteras tras un resumen. Contras: obliga a reescribir los comandos que
  usan la carpeta de la skill, y el corredor de escenarios no prueba la carga encadenada.
- **Un solo archivo.** Pros: nadie puede saltearse su parte. Contras: es el problema del intent.

## Elegida y por qué
Dos archivos, `supervisor.md` y `orquestador.md`, como propuso Fable. En `SKILL.md` quedan el preámbulo, un bloque
«Tu rol» arriba de todo, «Con cualquier nivel» y «Contexto». Los cruces se resuelven así:
- El formato de `pregunta:` y el de los links y comandos para Denis (paso 2 del orquestador) pasan a `SKILL.md`: el
  supervisor hace preguntas propias (230 en su run, del 1 al 27/12, salieron de pestañas sin alta).
- El chequeo de rama del paso 5 del supervisor, que también usa la mudanza del orquestador, pasa a `SKILL.md`.
- Antes de decidir si una pregunta se contesta por reglas o va a Denis, el supervisor lee `orquestador.md`: ahí
  están las condiciones que lo impiden, como los cambios pendientes.
- El paso 9, que explica los gates, queda en `orquestador.md`: el supervisor nunca usó uno (0 en su run).
- Referencias que cambian: `assets/segundo-plano.md:90` cita `supervisor.md` y `:104`, `orquestador.md`; «paso 5» en
  «Contexto» y el chequeo de rama en la mudanza y en el paso 5 del supervisor dicen dónde está cada uno.

La relectura tras un resumen la pide «Tu rol» y una línea fija en un hook `SessionStart` de `compact` propio de
`supervisar`, que habla solo a quien cargó la skill. Hace falta porque «recargá
`supervisar`» solo se cumplió 1 vez de 6 y, aun
cumplido, no trae la parte del rol. No hay tope de tamaño por archivo: Denis eligió dejarlo sin tope.
Sin verificar: que el agente obedezca esa línea; lo mide REQ-5. Una instalación suelta, sin plugin, no tiene el
hook: riesgo aceptado, porque los dos perfiles de Denis usan el plugin.

## Consecuencias
Cambian los tests que buscan texto en `SKILL.md`. Si una corrida no abre su parte y el texto no lo arregla, no se
divide. Si vuelven a ser frecuentes los resúmenes, se revisa la opción de dos skills.

## Cómo revertirla
Revertir el cambio neto del rango mergeado y actualizar el plugin en los dos perfiles.

## Quién decidió
Fable 5.2 propuso el corte (consulta del 2026-12-25) y el orquestador lo aplica; Codex encontró el cruce de
`pregunta:` y Antigravity, las referencias y la excepción. Denis lo aprueba con el spec.
