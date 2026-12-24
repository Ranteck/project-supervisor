# Consulta a Fable: cómo evitar el sobreajuste en `aprender-de-fallas`
2026-12-24 · solo lectura, salvo tu archivo de respuesta

**Encargo de Denis (textual):** «Lo del aprender-de-fallas ojo con caer en un overfitting. Imagino que están siguiendo el
documento de la investigación de antrhropic que cree para revisar eso» y «los cambios con evidencia y siguiendo los 2
documentos». Pidió consultarte antes de aplicar el cambio.

**Qué decidir:** si las dos restricciones propuestas para el intent aceptado son correctas, alcanzan y se pueden cumplir.
Son las dos últimas viñetas de `## Restricciones` de `intent/aprender-de-fallas/intent.md` (`git diff main -- <archivo>`,
sin commitear). Todavía no hay spec, plan ni código.

**Fuentes:**
- Los dos informes, en texto: `.consulta/informe-1.txt` y `.consulta/informe-2.txt`.
- `intent/revision-por-riesgo/mapa.md`: filas H8, H10, H12, M13, M14, M16, M21, M27 y S8.

**Preguntas:**
1. ¿Cada punto propuesto se apoya de verdad en los informes? Marcá lo que sea criterio nuestro o esté mal citado. El
   contraste con un caso aparte es una adaptación mía del «held-out», que en la fuente usa 12 meses de incidentes.
2. ¿Qué cuenta como «casos distintos» y como «un caso que no se usó», con pocas fallas? Proponé un criterio que un agente
   pueda aplicar sin preguntarle a Denis.
3. ¿La exigencia frena algo que no debería? P. ej., una falla única y grave (dinero, seguridad, pérdida de datos), o el
   test de regresión que ya pide la regla 6.3 de house rules con una sola falla.
4. ¿Falta otra vía de sobreajuste? Las reglas viejas que ya no sirven hoy quedan fuera de alcance (M16).

**Restricciones que ya fijó Denis:** sin registro, base de datos, repo ni rutina nuevos; sin más preguntas ni firmas para
él. El intent tiene que quedar chico: la plantilla pone un tope de 400 palabras y ya lo pasa.

**Caso concreto de hoy:** la pestaña en blanco se reprodujo una vez en cinco despertares y la primera causa propuesta
resultó falsa (`intent/pestana-en-blanco/prueba.md`, rama `pestana-en-blanco/orq`).

**Respuesta:** en `intent/aprender-de-fallas/respuesta-fable-sobreajuste.md`, hasta 500 palabras: veredicto, respuesta a
cada pregunta con su cita (informe y línea) y el texto exacto que pondrías en el intent. Separá lo que dicen los informes
de tu criterio. No cambies otros archivos, no commitees ni lances agentes. Al terminar, avisá con
`orca orchestration send --to run:run_1da32e39e141 --subject "respuesta de Fable: sobreajuste" --body "<veredicto en una línea y la ruta>"`.
