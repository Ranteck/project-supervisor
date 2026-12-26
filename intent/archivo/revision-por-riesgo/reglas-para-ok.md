# Reglas del paso 2, para el OK de Denis

Cambios de `SKILL.md` y `segundo-plano.md` de supervisar respecto de `main`. No rigen hasta integrar.

```diff
diff --git a/supervisar/skills/supervisar/SKILL.md b/supervisar/skills/supervisar/SKILL.md
index bea683f..b191ba1 100644
--- a/supervisar/skills/supervisar/SKILL.md
+++ b/supervisar/skills/supervisar/SKILL.md
@@ -32,8 +32,9 @@ borradores y pasa a otra tarea. Los frenos rigen siempre.
 evento de `nivel` trae la ruta en `detail`). Con cualquier nivel, antes de:
 - revertir o revisar una decisión de `intent/<slug>/decisiones/`;
 - mostrar el `cierre:` de una feature que pasó por segundo plano;
-- atender una `pregunta: regresión crítica:`, o avisar que una feature delegada ya mergeada causó pérdida de
-  datos, dinero, un fallo de seguridad o dejó `main` inutilizable;
+- atender una `pregunta: regresión crítica:` o `pregunta: regresión importante:`, o avisar que una feature
+  delegada ya mergeada causó pérdida de datos, dinero, un fallo de seguridad, dejó `main` inutilizable o rompió
+  el uso normal;
 - trabajar en una rama `<slug>/orq`.
 
 Si sos el supervisor, tras fijar `segundo-plano` leé ese archivo y avisá a cada run `vivo` de
@@ -67,7 +68,7 @@ freno: `python3 <scripts>/freno pedir --operacion publicar --destino <objeto> --
 
 Para firmas y frenos, las respuestas explícitas de Denis deben quedar registradas con canal panel, bot o
 supervisor (una respuesta por reglas o un mensaje `decisión:` no autoriza).
-Para la aprobación del intent, los frenos, las excepciones de cierre y la regresión crítica, solo vale la opción exacta: `a`, o `a)`
+Para la aprobación del intent, los frenos, las excepciones de cierre y las regresiones críticas o importantes, solo vale la opción exacta: `a`, o `a)`
 con el texto de esa opción. Con un comentario o una condición, o si después llega otra respuesta distinta, no
 autoriza. El supervisor manda la etiqueta sola si Denis la eligió sin condiciones; si agregó algo, manda su texto
 tal cual y el orquestador lo atiende y repregunta con `reemplaza a <msg_id>`.
@@ -349,7 +350,10 @@ sin crear un supervisor.
    - Plan recién aceptado: traspaso a medium (Contexto).
    - Despachá al worker, no al paso: `worker-start --spec "<spec del worker>" --parent <id del paso>`, nunca con `--task <id del paso>`.
    - Una decisión cara de revertir que ni el spec aceptado ni el repo resuelven (contrato entre componentes, formato compartido, modelo de datos) va en `intent/<feature>/decisiones/<n>-<tema>.md` desde `assets/decision.md` de `ai-native-sdlc`, antes de despachar a quienes la usan.
-   - **Aceptar:** revisá la entrega (8.2 de las house rules).
+   - **Aceptar:** revisá la entrega (8.2 de las house rules). Un arreglo con `Fixes:` lleva en el mismo commit
+     `Severity: critico|importante|menor` (vale para todos sus `Fixes:`); si falta, se corrige antes de integrar.
+     Crítico: pierde datos, toca dinero o seguridad, o deja la principal inutilizable; importante: rompe el uso
+     normal; menor: lo demás.
    - Si la aceptás y el paso no tiene un gate abierto, `task-update --id <paso> --status completed --result "aceptado: <tarea hija> · <commit>"`.
    - Tras `completed`, borrá el worktree propio del worker si ya está integrado en tu rama,
      sin OK: `orca worktree rm --worktree <selector>` sin `--force`. Usá el selector dado.
diff --git a/supervisar/skills/supervisar/assets/segundo-plano.md b/supervisar/skills/supervisar/assets/segundo-plano.md
index 39754e5..e1ffab0 100644
--- a/supervisar/skills/supervisar/assets/segundo-plano.md
+++ b/supervisar/skills/supervisar/assets/segundo-plano.md
@@ -2,7 +2,7 @@
 
 Nivel, frenos y `<scripts>`: `SKILL.md` de supervisar.
 
-Índice: Intent y firmas · Regresión crítica · Decisiones y frenos · Lanzamientos en segundo plano ·
+Índice: Intent y firmas · Regresión crítica o importante · Decisiones y frenos · Lanzamientos en segundo plano ·
 Cierre en segundo plano.
 
 ## Intent y firmas
@@ -68,33 +68,44 @@ y su respuesta registrada) contra el historial en
    nueva, también tras un traspaso. Una salida 4 o un error impiden avanzar; `no-delegado` exige
    el flujo de foco. Solo se acepta `válida` para delegación.
 
-## Regresión crítica
+## Regresión crítica o importante
 
-Si una feature delegada ya mergeada causa pérdida de datos, dinero, un fallo de seguridad o deja
-`main` inutilizable, el worker que lo detecta avisa a su orquestador. El orquestador con alta
-vigente o el supervisor manda al supervisor la pregunta con asunto
-`pregunta: regresión crítica: <slug> · <qué se rompió>` y cuerpo
-`opciones: a) volver a foco (recomendada) · b) reanudar las firmas · resumen: …` (el de la aprobación del intent).
+Si una feature delegada ya mergeada causa un defecto crítico (pierde datos, toca dinero o seguridad,
+o deja `main` inutilizable) o importante (rompe el uso normal), el worker que lo detecta avisa a su
+orquestador. El orquestador con alta vigente o el supervisor manda al supervisor, al detectarlo, esté
+o no arreglado, la pregunta de su gravedad:
+
+- Crítica: asunto `pregunta: regresión crítica: <slug> · <qué se rompió>` y cuerpo
+  `opciones: a) volver a foco (recomendada) · b) reanudar las firmas · resumen: …` (el de la aprobación del intent).
+- Importante: asunto `pregunta: regresión importante: <slug> · <qué se rompió>` y cuerpo
+  `opciones: a) volver a foco (recomendada) · b) seguir en segundo plano · resumen: …`.
+
+Va una sola pregunta por cada defecto: antes de mandarla, mirá si ya hay una de ese defecto, y no mandes
+otra al arreglarlo. Si una importante resulta crítica, mandá la crítica con ` · reemplaza a <msg_id>`
+al final del asunto.
 Quien la manda mantiene abierto su intent hasta la respuesta de Denis.
 
 Solo cuenta la respuesta de Denis por el panel, el bot o el supervisor. Si contesta en la pestaña
 del orquestador, pedile que responda por uno de esos canales; nadie manda `decisión:` por esa respuesta, tampoco el
 supervisor (excepción al paso 3 de `SKILL.md`), porque dejaría la pregunta trabada.
 Si la pregunta quedó cerrada, anulada, en conflicto o con una respuesta no válida, mandá otra con
-el mismo comienzo de asunto (`pregunta: regresión crítica: …`, nunca `pregunta: conflicto`) y
-` · reemplaza a <msg_id>` al final; vale la respuesta a la nueva.
-
-`firma spec|plan` rechaza las firmas del proyecto con salida 4, `critical_regression_open` y el id de la
-pregunta mientras alguna siga pendiente. No vence. Si el buzón es ilegible, frena.
-Las firmas ya otorgadas siguen válidas. Con b), se libera esa pregunta, y se vuelve a
-firmar solo cuando no queda ninguna pendiente: entonces quien recibe la respuesta avisa a cada run
-`vivo` de `estado`, con `orca orchestration send --to run:<run> --subject "firmas reanudadas: <msg_id>"`
-y un cuerpo que pida reintentar la firma pendiente. Con a), quien recibe
-la respuesta avisa al supervisor con asunto `decisión: <msg_id>` y cuerpo `a) volver a foco`,
-aunque haya llegado por `reply` (excepción a `SKILL.md`); ante ese aviso o si la respuesta pasó
-por él, el supervisor corre `python3 <scripts>/nivel fijar foco --proyecto <worktree>`. Hasta entonces
-no se firma; en foco las aprobaciones pendientes son de Denis. El orquestador vuelve a firmar cuando Denis, después
-de ese paso por foco, pone otra vez el proyecto en `segundo-plano`.
+el mismo comienzo de asunto (`pregunta: regresión crítica: …` o `pregunta: regresión importante: …`,
+nunca `pregunta: conflicto`) y ` · reemplaza a <msg_id>` al final; vale la respuesta a la nueva.
+
+Solo la crítica congela las firmas: `firma spec|plan` rechaza las del proyecto con salida 4,
+`critical_regression_open` y el id de la pregunta mientras alguna crítica siga pendiente. No vence.
+Si el buzón es ilegible, frena. Las firmas ya otorgadas siguen válidas. Con b) en una crítica, se
+libera esa pregunta, y se vuelve a firmar solo cuando no queda ninguna crítica pendiente: entonces
+quien recibe la respuesta avisa a cada run `vivo` de `estado`, con
+`orca orchestration send --to run:<run> --subject "firmas reanudadas: <msg_id>"` y un cuerpo que pida
+reintentar la firma pendiente. Con b) en una importante no hay firmas que reanudar.
+
+Con a), en las dos, quien recibe la respuesta avisa al supervisor con asunto `decisión: <msg_id>` y
+cuerpo `a) volver a foco`, aunque haya llegado por `reply` (excepción a `SKILL.md`); ante ese aviso o
+si la respuesta pasó por él, el supervisor corre `python3 <scripts>/nivel fijar foco --proyecto <worktree>`.
+En una crítica no se firma hasta entonces, y el orquestador vuelve a firmar cuando Denis, después de
+ese paso por foco, pone otra vez el proyecto en `segundo-plano`. En foco las aprobaciones pendientes
+son de Denis.
 
 ## Decisiones y frenos
 
```
