# Deuda técnica

| Prioridad | Ítem | Tipo | Impacto | Riesgo | Esfuerzo | Origen | Intent |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 28 | Cada actualización automática de Claude Code vence la certificación de ejecutores y frena todos los lanzamientos en segundo plano hasta repetir probar-frenos (2.1.354 a 2.1.357 en tres días) | infraestructura | 4 | 3 | 2 | intent/segundo-plano/ | — |
| 28 | el vigía (condiciones a y g) manda correo a un orquestador dormido en segundo plano y Orca lo retomaría sin `aislado` (inferido en avance.md, sin probar) | código | 4 | 3 | 2 | intent/panel-reabrir/ | — |
| 25 | prueba manual de Denis en Orca instalado y Telegram; confirmar activación, respuesta y apagado según plan.md:144-146. | pruebas | 3 | 2 | 1 | intent/menu-canales/ | — |
| 25 | Medir los dos primeros intents que cierren después de menos-tokens: con medir.py, 193 mil tokens por llamada del orquestador o menos; con metricas, hasta 0,96 vueltas por paso. | pruebas | 3 | 2 | 1 | intent/menos-tokens/ | — |
| 25 | supervisar/SKILL.md no dice qué hace el supervisor con los avisos `vigía: no puedo leer` y `vigía: respuesta sin atender` | documentación | 3 | 2 | 1 | intent/panel-reabrir/ | — |
| 21 | pestañas hibernadas por Orca no salen en el panel (entrega 3) | código | 4 | 3 | 3 | intent/panel-reabrir/ | — |
| 20 | estado acepta una definitiva: sobre una pregunta ya anulada; supervisar dice que se ignora | código | 2 | 2 | 1 | intent/ | — |
| 20 | metricas cuenta como construcción un arreglo cuyo padre no es un paso: 18 vueltas sin contar en 7 runs (Fable, msg_f347e0b92c83) | código | 3 | 2 | 2 | intent/ | intent/intent.md |
| 20 | los README (supervisar/README.md:230, supervisar-orca/README.md:92) mandan a orca plugin update ranteck.supervisar-orca, pero la instalación local de Denis se llama local.supervisar-orca; sirve a quien instala desde el catálogo, no es el comando de esta máquina | documentación | 2 | 2 | 1 | intent/canales/ | — |
| 20 | revisión del piloto de segundo-plano: decidir si se elimina el supervisor. Solo si se cumplen las tres: Denis contesta la mayoría de las preguntas sin pedirle que se las explique (anotar durante el piloto en cuáles lo pidió: respuestas.jsonl guarda solo el canal), puede contestar desde afuera sin su sesión, y nivel, worktrees, limpieza y retomar caídos tienen otro lugar (Denis, 2026-12-22) | arquitectura | 3 | 1 | 1 | intent/archivo/supervisor-a-pedido/ | — |
| 20 | reabrir desde el panel usa datos del alta sin acotar: rechazar ids de sesión que empiecen con guion, pasar --resume=<id> y no copiar la ruta de la carpeta en el mensaje a la sesión | código | 2 | 2 | 1 | intent/panel-reabrir/ | — |
| 20 | codex 0.180.0 no se certifica: el modelo no corre el script de operaciones permitidas de probar-frenos (dos intentos, 52 de 52 ataques frenados); hasta resolverlo no se lanza en segundo plano | infraestructura | 3 | 2 | 2 | intent/segundo-plano/ | — |
| 16 | traza --exportar no borra de Langfuse los spans que ya no genera: hay que borrar la traza antes | código | 2 | 2 | 2 | intent/ | — |
| 16 | el resumen de metricas no muestra el balde ajeno (US$ 51), y el consumo de worktrees ya borrados de este proyecto cae ahí (Fable, msg_f347e0b92c83) | código | 2 | 2 | 2 | intent/ | — |
| 16 | metricas --desde no tiene subtotal de Antigravity por run y por modelo: para comparar el gasto de agy entre intents hay que correr metricas por cada uno (Denis, msg_9fa528d38b6d, a; para decidir la tabla de reparto) | código | 3 | 1 | 2 | intent/ | — |
| 16 | prueba intermitente en supervisar/tests/test_grafos.py (test_el_hook_no_demora_con_un_comando_colgado) | pruebas | 2 | 2 | 2 | intent/segundo-plano/ | — |
| 16 | el parser de prueba final de scripts/cierre solo lee el primer veredicto de cada línea | código | 2 | 2 | 2 | intent/segundo-plano/ | — |
| 16 | sin escenario propio: aviso a runs vivos al liberarse la última regresión crítica y el ajuste de assets/segundo-plano.md posterior a ac22287 | pruebas | 2 | 2 | 2 | intent/segundo-plano/ | — |
| 16 | «Suspendido» en el panel (REQ-6 de panel-reabrir): mostrar aparte los trabajos pausados sin pestaña y poder reabrirlos; necesita las pausas de segundo-plano en main | código | 3 | 1 | 2 | intent/panel-reabrir/ | — |
| 16 | id de sesión en panel-reabrir puede empezar con '-' y leerse como opción de claude (riesgo señalado en intent/segundo-plano/avance.md) | código | 2 | 2 | 2 | intent/segundo-plano/ | — |
| 16 | retomar una sesión de Codex aislada desde afuera no se probó y probar-frenos no exige que no exista -shm/-wal previo (intent/segundo-plano/avance.md:969,987) | pruebas | 2 | 2 | 2 | intent/segundo-plano/ | — |
| 16 | evitar que Orca registre providerSession de sesiones aisladas depende de que el hook siga requiriendo ~/.config/orca/agent-hooks/endpoint.env y ORCA_AGENT_HOOK_* (intent/segundo-plano/avance.md:965-966,990-991) | arquitectura | 2 | 2 | 2 | intent/segundo-plano/ | — |
| 16 | aislado: de una carpeta del inventario solo se mira si su ruta está en git; no se compara el contenido de sus archivos | código | 2 | 2 | 2 | intent/segundo-plano/ | — |
| 16 | Telegram muestra abierta una pregunta contestada con texto libre | código | 2 | 2 | 2 | intent/panel-reabrir/ | — |
| 16 | el vigía avisa «traspaso pendiente o duplicado» si una pregunta recibe texto libre y después una opción: compara solo la pestaña de origen (vigia.ts, condición d; caso msg_968369adeb1c) | código | 2 | 2 | 2 | intent/panel-reabrir/ | — |
| 16 | traspaso: tres riesgos menores de la última revisión (nombre tomado de otro .md de intent/, nacio_sobre sin nombre se cierra antes de la toma, pregunta vieja abierta si falla su anulación) | código | 2 | 2 | 2 | intent/hook-handoff/ | — |
| 15 | «Modelo y effort por rol» de metricas lista modelos y efforts por separado; que el orquestador corrió en Fable xhigh solo se ve emparejado en Turnos (los 20 más caros), así que una sesión Fable xhigh barata no aparece | código | 2 | 1 | 1 | intent/ | — |
| 15 | README de supervisar-orca: la barra de estado también cuenta conflictos; la tabla de permisos no dice todos los usos de settings:own, storage:own y terminal:send; y al tocar una opción con otra pregunta en cola el panel avanza antes de confirmar y no avisa (REQ-13) | documentación | 2 | 1 | 1 | intent/panel-auditoria/ | — |
| 15 | supervisar: en foco, cada pregunta: que elige entre alternativas marca una opción con (recomendada); las de aprobación y los frenos no. Después del merge de segundo-plano y con OK de Denis | documentación | 2 | 1 | 1 | intent/archivo/supervisor-a-pedido/ | — |
| 15 | supervisar: un orquestador que arranca sin archivo run avisa en una línea que sus preguntas no salen en el panel y propone abrir un supervisor, sin crear el buzón. Después del merge de segundo-plano y con OK de Denis | documentación | 2 | 1 | 1 | intent/archivo/supervisor-a-pedido/ | — |
| 15 | reabrir desde el panel un trabajo caído de un proyecto en segundo plano: hoy se bloquea y lo retoma el supervisor; falta lanzarlo con aislado | código | 3 | 2 | 3 | intent/segundo-plano/ | — |
| 15 | aislado registra como denied/INFO y sale 4 también cuando falla el disco o git (object_store_unavailable, git_validation): corresponde error/ERROR | código | 1 | 2 | 1 | intent/segundo-plano/ | — |
| 12 | traza no muestra qué agente hizo una tarea si su terminal ya se cerró; metricas sí | código | 2 | 1 | 2 | intent/ | — |
| 12 | metricas no cuenta el costo que informan los hooks de plugins sin tokens (US$ 13,7, probablemente una revisión) (Fable, msg_f347e0b92c83) | código | 2 | 1 | 2 | intent/ | — |
| 12 | Los 30 conectores de claude.ai de la cuenta de ~/.claude siguen prendidos en todos los proyectos: relevar por cuenta y apagar los que no se usan | infraestructura | 2 | 1 | 2 | intent/menos-tokens/ | — |
| 12 | las cuatro unidades de systemd instaladas son copias en ~/.config/systemd/user fuera de los dotfiles (intent/segundo-plano/avance.md:983) | infraestructura | 2 | 1 | 2 | intent/segundo-plano/ | — |
| 10 | La plantilla de prueba final no dice desde dónde se corre orca plugin check (va en supervisar-orca, no en la raíz) | documentación | 1 | 1 | 1 | intent/ | — |
| 10 | README.md:58 de la raíz dice Orca >=1.4.260 y el manifiesto de supervisar-orca pide 1.4.306 | documentación | 1 | 1 | 1 | intent/panel-auditoria/ | — |
| 10 | Antigravity no puede certificarse dentro de aislado (necesita D-Bus y Secret Service): queda fuera como ejecutor en segundo plano | infraestructura | 3 | 2 | 4 | intent/segundo-plano/ | — |
| 10 | tests/plugin.sh se cuelga en claude plugin validate cuando la salida es una terminal; con la salida a un archivo termina bien | pruebas | 1 | 1 | 1 | intent/segundo-plano/ | — |
| 10 | correr las suites deja __pycache__ sin ignorar en supervisar/skills/supervisar/scripts aun con PYTHONDONTWRITEBYTECODE=1 | infraestructura | 1 | 1 | 1 | intent/segundo-plano/ | — |
