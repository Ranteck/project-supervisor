# Revisión 1-plan
Sonnet, contexto nuevo, solo lectura, sobre `ed6f684`: plan, spec y textos. Agente `a5dcb7f3fbfa21a7c`. Informe textual, sin decidir hallazgos.

**Veredicto: aprobado con cambios.** No editué nada.

critico | plan, Tarea 2 | "abre una sesión en ese repo… pushea y regenera con `agent-sync`" no se puede hacer con `aislado`. Este rechaza la rama principal y la carpeta principal (`aislado:465-470`, "Se requiere un worktree de feature"). `~/.codex` y `~/.gemini` solo dejan escribir sesiones y logs, así que `AGENTS.md` y `GEMINI.md` quedan de solo lectura. Además, `~/.claude/HOUSE-RULES.md` es un symlink a la carpeta principal de house-rules: la 6.8 no rige hasta actualizarla, y la tarea 5 depende de eso. | La sesión aislada commitea en `review-md-p<n>/…`. Nombrar quién, fuera del aislamiento, integra en `main`, publica y corre `sync-agents` (supervisor con `freno`, o Denis).

importante | Tests, fila "`aprender-de-fallas` recibió las propuestas" (REQ-5 MUST) | Ninguna tarea las entrega: la comprobación no puede dar verde. | Agregar el paso: quién las envía, qué incluye (T8 y los "en parte") y dónde queda la evidencia.

importante | Tests, filas 1 a 3 (REQ-1 a 6) | El "agente nuevo" que verifica no está en ninguna tarea ni en "Antes de la prueba final". El worker de la tarea 1 escribe y contrasta él mismo. | Sumar una tarea de revisión fresca después de 1 y 4.

importante | Tarea 5 | Puede dar verde sin probar nada. "Revisá este cambio" no fija rango: si el revisor compara `main...rama`, el diff trae `REVIEW.md`, `intent/review-md/` y los textos, que nombran la hoja. | La rama sale de un commit que ya tiene la hoja. El cambio de prueba es un solo commit y el encargo da `<base>...<rama>`, que no toca `REVIEW.md` ni `intent/`. Anotar si abrió la hoja antes de cualquier búsqueda que la mencione.

importante | Después del merge, "la corrida muestra que `/code-review` lo siguió" | No dice qué observar. `/code-review` toma la hoja de `origin/<principal>` "as of your last fetch" (code-review-local), sin necesidad de abrirla. Con la falla encontrada no se distingue si la usó. | Hacer `git fetch`, comprobar `git show origin/main:REVIEW.md`, correr `/code-review medium <base>...<rama>` y exigir en el registro el contenido o una cita de la hoja. El encargo de trading-engine necesita el mismo criterio.

importante | Señal para volver atrás | "Sin ella informa, en dos corridas de cada una" solo se observa si alguien corre sin la hoja. El plan lo hace únicamente si el revisor pierde la falla, y "Después del merge" no lo incluye. `/code-review` no tiene variante sin hoja una vez publicada. | Decir que la señal sale de la tarea 5: si pierde la falla ajena, dos corridas con hoja y dos en una rama sin ella, antes del merge.

menor | Tarea 1 | "Un cambio de sentido vuelve al orquestador", pero Denis firma el texto. Lo mismo vale para el encargo, que permite líneas nuevas. | Un cambio de sentido vuelve a Denis, o se le muestra en el cierre.

menor | Tarea 4 | El "cómo" queda en `fallas-repetidas.md`, que se mueve a `intent/archivo/`. Con los datos de hoy, sin hoja publicada, el número no prueba el filtro por fecha. | La fila de `deuda.md` apunta a la ruta archivada o lleva el método, y se enlaza con la fila existente de la revisión del piloto.

menor | Cómo deshacer | Quitar la 6.8 no regenera las reglas de Codex y Gemini. | Agregar `sync-agents`.

menor | Encargo trading-engine | Usa rutas relativas (`../fallas-repetidas.md`) a un worktree que después se borra. | Ruta absoluta o commit publicado.

Sobre la 6.8: no encontré choque con otra regla. Llega a Claude por el import y a Codex y Gemini solo si se regenera (ver el hallazgo crítico).
