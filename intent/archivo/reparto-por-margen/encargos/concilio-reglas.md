# Concilio: texto exacto de las reglas (REQ-11)

Revisá en **solo lectura**: no edites, no commitees, no delegues. No busques ni leas nada en `~/.config` ni en perfiles del navegador.

**Uso:** estas reglas las leen los agentes de una sola persona, Denis, en todos sus proyectos. Un texto ambiguo hace que un agente
decida mal sin que nadie lo vea. Denis tiene que aprobar el texto exacto después de este concilio.

**Leé:** `intent/reparto-por-margen/reglas.md` (los tres cambios y sus muestras); `enmienda-cuotas.md` (el mensaje textual de Denis
manda), `enmienda-respaldo.md`, `intent.md` y `spec.md` (REQ-7 y REQ-11) en la misma carpeta; el último commit de esta rama (`git show HEAD`); y
los archivos reales para ver el contexto de cada cambio: `/home/denis/Proyectos/house-rules/HOUSE-RULES.md` (8.3, 8.4 y 9.4) y
`~/.claude/CLAUDE.md` («Reparto con Codex y Antigravity»).

**Buscá:**
1. Que cada texto diga lo que Denis pidió, ni más ni menos.
2. Contradicciones con otra regla vigente o entre los tres cambios, y frases que dos agentes leerían distinto.
3. Situaciones normales sin respuesta. Por ejemplo: Fable se corta a mitad de una consulta; Neon es el tercero y no tiene cuota.
4. Si el test y el escenario E157 comprueban la regla o solo repiten su texto, y si el «antes» es literal.
5. Palabras que sobran.

**Ya decidido, no lo reabras:** Neon es el respaldo de Fable y de Astra, de a uno; integridad espera; Neon no sale en segundo plano
porque no tiene certificado; en segundo plano, un desacuerdo de diseño que no toca un freno ni el intent lo decide el orquestador
(`segundo-plano.md`, «Decisiones y frenos»).

Un hallazgo pide cambio si falla en el uso normal, pierde datos o expone secretos. Lo raro y reparable va en una línea como riesgo
aceptado. Cada hallazgo lleva severidad (critico, importante, menor), archivo y línea, el caso concreto que falla y el texto que
propondrías. Verificá cada cita antes de reportarla y marcá las opiniones como tales.

Cerrá con un veredicto: aprobado, aprobado con cambios o rechazado. Mandá todo en el cuerpo de `worker_done`, sin escribir archivos.
