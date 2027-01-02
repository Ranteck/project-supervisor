# Intención: métricas de las verificaciones en Langfuse
Autor: Denis · Estado: aceptado · Fecha: 2026-12-31

## Problema
Con `orquestar-arreglos`, cada verificación deja un registro local, pero para saber cómo vienen hay que abrir
archivo por archivo. Denis: «Y también agregarle observabilidad y trazabilidad» (`msg_4bdd65a9f09d`).

## Resultado esperado
«A y b, registro, guardado en la PC, en trabajo aparte y verlo en langfuse. Posta tener métricas así se ve si hay
que optimizar» (`msg_8e99a1cdebc8`), confirmado con `a` en `msg_3deda52eacd0`.

Las métricas son sobre todo para los agentes: «No es tanto para mí sino para que vos puedas sacar métricas y encontrar
puntos de mejora u optimización» (`msg_fcbf12cef672`). Un agente puede contestar desde Langfuse, sin abrir los
registros, cuántas verificaciones hubo, cuáles fallan más y cuáles tardan más.

Por cada verificación van fecha, duración, si pasó o falló, qué check fue, de
qué trabajo y qué sesión la corrió. Sin el check, el trabajo y la sesión se ve que algo falla o tarda, pero no dónde mirar.

## Usuarios y sistemas afectados
Los agentes que buscan qué optimizar y Denis. Los registros de `verificaciones/` en la carpeta local de git, `traza` y
Langfuse.

## Restricciones
- El formato del registro es el que dejó `orquestar-arreglos`, ya en `main`.
- Lo hace un script, sin gastar tokens, y a Langfuse van solo los datos de
  arriba, no la salida ni el texto completo de los comandos, que pueden traer secretos.

## Fuera de alcance
- Cambiar quién corre los checks o el formato del registro.
- Aplicar por su cuenta las mejoras que muestren las métricas.

## Preguntas abiertas
Ninguna.

## Cambios
- 2027-01-01: aceptado por Denis, «a) Sí, apruebo el intent» (`msg_8c2a177e420f`, a `msg_86342a314cf8`).
