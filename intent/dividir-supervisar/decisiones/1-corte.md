# 1. Dónde se corta la skill
Estado: propuesta · Fecha: 2026-12-27 · Firmó: orquestador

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
- Antes de contestar por reglas, el supervisor lee `orquestador.md`.
- El paso 9, que explica los gates, queda en `orquestador.md`: el supervisor nunca usó uno (0 en su run).
- `assets/segundo-plano.md`, que cita el paso 3 de `SKILL.md`, pasa a citar `supervisor.md`.

La relectura tras un resumen la pide una línea fija en un hook `SessionStart` de `compact`, porque «recargá
`supervisar`» solo se cumplió 1 vez de 6. No hay tope de tamaño por archivo: Denis eligió dejarlo sin tope.
Sin verificar: que el agente obedezca esa línea; lo mide REQ-5.

## Consecuencias
Cambian los tests que buscan texto en `SKILL.md`. Si una corrida no abre su parte y el texto no lo arregla, no se
divide. Si vuelven a ser frecuentes los resúmenes, se revisa la opción de dos skills.

## Cómo revertirla
Revertir el cambio neto del rango mergeado y actualizar el plugin en los dos perfiles.

## Quién decidió
Fable 5.2 propuso el corte (consulta del 2026-12-25) y el orquestador lo aplica; Codex encontró el cruce de
`pregunta:`. Denis lo aprueba con el spec.
