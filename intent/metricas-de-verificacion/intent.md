# Intención: métricas de las verificaciones en Langfuse
Autor: Denis · Estado: borrador · Fecha: 2026-12-31

## Problema
Con `orquestar-arreglos`, cada verificación deja un registro local, pero para saber cómo vienen hay que abrir
archivo por archivo. Denis: «Y también agregarle observabilidad y trazabilidad» (`msg_4bdd65a9f09d`).

## Resultado esperado
«A y b, registro, guardado en la PC, en trabajo aparte y verlo en langfuse. Posta tener métricas así se ve si hay
que optimizar» (`msg_8e99a1cdebc8`), confirmado con `a` en `msg_3deda52eacd0`: ver en Langfuse cuántas
verificaciones hay, cuántas fallan y cuánto tardan.

## Usuarios y sistemas afectados
Denis. Los registros de `verificaciones/` en la carpeta local de git, `traza` y Langfuse.

## Restricciones
- Depende de que `orquestar-arreglos` esté en `main`: el formato del registro sale de ahí.
- Propuesta, a confirmar: lo hace un script, sin gastar tokens, y a Langfuse van solo datos elegidos, no la salida
  completa de los comandos, que puede traer secretos.

## Fuera de alcance
- Cambiar quién corre los checks o el formato del registro.

## Preguntas abiertas
- ¿Alcanza con cantidad, fallas y duración, o querés también quién la corrió y a qué trabajo pertenece?
