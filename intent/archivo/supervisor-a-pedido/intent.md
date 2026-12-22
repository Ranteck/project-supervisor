# Intención: supervisor a pedido
Autor: Denis · Estado: descartado · Fecha: 2026-12-22

## Problema
Denis (2026-12-22): «vale la pena que haya supervisores en cada proyecto? o conviene que solo orq y le
caiga todo al bot?»; «si tengo un bot o el plugin, sigue valiendo la pena un supervisor o ese rol ya
estaria cubriendolo el bot o el plugin?».

El panel ya junta las preguntas y manda las respuestas al orquestador, pero un proyecto necesita haber
abierto un supervisor para tener buzón. Sin buzón, el orquestador pregunta solo en su pestaña y Denis
no se entera.

## Resultado esperado
- Un orquestador trabaja del alta al cierre sin supervisor abierto, y todas sus preguntas llegan al
  panel, también en un proyecto que nunca tuvo uno.
- El supervisor se abre cuando hace falta coordinar: trabajos del mismo proyecto que se cruzan,
  repartir ideas o prioridades. Cerrarlo después no cuenta como caída.
- Las dudas las filtra el orquestador, como en `segundo-plano`, y no un supervisor. Para eso cada
  pregunta con opciones trae su recomendada: desde el 2026-12-08 faltó en 158 de 223 respondidas.
- Medida: una feature de un proyecto en foco va del alta al cierre sin supervisor abierto, con todas
  sus preguntas en el panel y ningún aviso falso de caída.

## Usuarios y sistemas afectados
Denis; las skills `supervisar` y `handoff-clear`; `estado`, la guardia y el panel `supervisar-orca`.

## Restricciones
- Arranca con `segundo-plano` en `main` y su piloto revisado: tocan los mismos archivos.
- Los frenos y las firmas de `segundo-plano` no cambian: lo que hoy espera a Denis lo sigue esperando.
- Un proyecto con supervisor abierto funciona como hoy.

## Fuera de alcance
- Un supervisor que conteste por Denis, o uno que coordine varios proyectos.
- Reactivar el bot o Telegram.
- Que las sesiones sueltas, sin intent, pregunten por el panel.

## Preguntas abiertas
Previas al spec:
1. En segundo plano, el supervisor hace lo que el orquestador aislado no puede: fijar el nivel, preparar
   worktrees, limpiar y mostrar el resumen. ¿Sigue siendo obligatorio ahí? Propuesta: sí, y este intent
   vale solo en foco hasta ver el piloto.
2. ¿Las preguntas propias del supervisor también van al panel?

Para el spec: quién crea el buzón y cómo distingue la guardia un supervisor cerrado a propósito.

## Cambios
- 2026-12-22: descartado sin implementar. Denis: «ok, entonces no lo cerremos, dejemos al supervisor.
  Sino preguntale a fable y que lo vea el»; Fable coincidió (`respuesta-fable.md`). Dos cambios chicos
  pasaron a `intent/deuda.md`.
- El «158 de 223» no sirve como medida: unas 107 eran aprobaciones o confirmaciones, y varias de las
  otras, pruebas manuales o accesos (conteo por palabras del asunto).
