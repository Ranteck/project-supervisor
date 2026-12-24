# Spec: que una pestaña despertada no quede en blanco (desde intent.md 2026-12-23)
Estado: aceptado · Firmó: orquestador · Revisión: ctx_80f684f97ed6

## Requisitos
- REQ-1 MUST: queda escrito que la falla es de Orca, con la reproducción, cuántas veces se dio y qué no se sabe. Origen: Resultado
  esperado, «Queda dicho si la falla es de Orca, con una reproducción o con la constancia de que no se logró».
- REQ-2 MUST: hay un reporte en inglés que alguien de Orca puede seguir sin conocer este proyecto. Origen: Resultado esperado, «un reporte
  para Orca listo para publicar».
- REQ-3 MUST: el reporte separa lo medido de lo supuesto y no afirma una causa. Origen: Resultado esperado, «Queda dicho si la falla es de
  Orca, con una reproducción o con la constancia de que no se logró»: la causa no se determinó.
- REQ-4 MUST: nada de lo que se commitea o publica trae datos personales, rutas personales, nombres de otros proyectos ni capturas del
  escritorio.
  Origen: Restricciones, «sin datos personales, rutas ni nombres de otros proyectos».
- REQ-5 MUST: el reporte se publica solo con el OK de Denis sobre el texto exacto; sin él, queda en el repo. Origen: Restricciones,
  «Publicar en GitHub pide el OK de Denis sobre el texto exacto».
- REQ-6 MUST: el ítem de `intent/deuda.md` ya no dice que no se repitió, y apunta a lo que se sabe de la causa y al reporte. Origen: Resultado esperado,
  «`intent/deuda.md` deja de decir que "no se repitió" y apunta a la causa y al reporte».
- REQ-7 MUST: el plugin `supervisar-orca` queda igual. Origen: Fuera de alcance, «Un rodeo en el panel».

## Capacidades y escenarios
### Entender la falla (REQ-1)
- GIVEN alguien que ve otra pestaña en blanco
- WHEN abre el relevamiento de este intent
- THEN encuentra que es de Orca, que se reprodujo en 1 de los 5 despertares de los intentos 2 y 3, sin el panel, que la causa no se determinó y qué
  hipótesis ya se descartaron

### Reportarla (REQ-2, REQ-3, REQ-4)
- GIVEN alguien que mantiene Orca y no conoce este proyecto
- WHEN lee el reporte
- THEN encuentra, en inglés, versión y sistema, los pasos, lo esperado y lo que pasa, la frecuencia, qué la recupera y qué no, y los eventos del
  registro que distinguen una pestaña en blanco de una sana
- AND toda explicación posible figura como no confirmada
- AND ni el reporte ni los demás documentos de este intent traen datos personales, rutas personales, nombres de otros proyectos o capturas

### Publicarla (REQ-5)
- GIVEN el texto final commiteado
- WHEN Denis acepta ese texto
- THEN se publica tal cual y queda anotado el enlace
- WHEN Denis lo rechaza
- THEN no se publica y queda anotado que no se reportó

### Deuda al día (REQ-6, REQ-7)
- GIVEN la lista de deuda
- WHEN se busca la pestaña en blanco
- THEN el ítem dice que es una falla de Orca, que se repitió, que la causa no se determinó y dónde están el relevamiento y el reporte
- AND el plugin no tiene ningún cambio

## Concerns
- La pestaña en blanco puede volver a pasar hasta que Orca lo arregle. Denis lo aceptó al elegir no tocar el panel. Reabrir Orca la
  recupera; ir a otro workspace y volver, no.
- Una reproducción en cinco puede no alcanzarle a Orca para encontrar la causa. Igual aporta los eventos del registro, y se puede ampliar
  si preguntan.
- Va como issue nuevo que menciona stablyai/orca#73557, y no como comentario ahí: ese está cerrado y su falla era otra, porque Orca mataba
  la sesión. Denis puede cambiarlo al aprobar el texto.
- Un issue publicado queda a nombre de la cuenta de GitHub de Denis y puede seguir visible aunque después se borre.
