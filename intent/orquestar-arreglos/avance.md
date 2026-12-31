# Avance: `orquestar-arreglos`

## 2026-12-31 · traspaso · sesión 1a1104c9-adb0-4c2b-b0ff-00bbe5b9d35f
Run `run_f44bedd72a52`, supervisor `run_1da32e39e141`. Alta mandada como `intent/intent.md` (arreglo sin intent propio; la enmienda va en `orquestar/intent/intent.md`). Nivel: foco.

**Hecho:** hallazgos del informe comprobados en los archivos; `plan.md` y `textos.md` en borrador (`29a0a0f7`). No se cambió ninguna regla ni agente. La rama sale de `9dbbd70d`, igual a `main` ese día; ahí ya está la fila de `explorador.md` en `intent/deuda.md`. Sin pushear.

**Preguntas a Denis, sin respuesta:**
- `msg_8471526b975f`: aprobar el plan y la enmienda del intent. Solo vale la opción exacta.
- `msg_565b0ce07687`: verificador en Haiku con control (recomendada) o en Sonnet. Con Sonnet cambian también `model` en `verificador.md`, su línea en `orquestar/tests/check.sh` (se declara en «Pruebas existentes que cambian» antes de aprobar), las tablas de `SKILL.md` y del README de `orquestar`, y el README raíz.
- `msg_c28b1b63562f`: aplicar el texto B1 en la regla 8.2, en el repo `house-rules`.

Las tres salieron sin gate: no hay tarea creada que frenen.

**Decisiones:**
- El control del verificador es el archivo que escribe el shell (`exit=`), probado a mano con un comando que pasa y otro que falla.
- El `CLAUDE.md` global no se toca: ya manda los checks al verificador.
- `check.sh` rechaza una familia seguida de un número: no enlazar la system card de Haiku en la skill ni en el README de `orquestar`.

**Descartes:**
- Puntajes de la web de Artificial Analysis: mi lectura de sus datos no cerraba; el plan usa los de las system cards.
- Las otras contradicciones de la tabla 3 del informe (workflow, herencia de `general-purpose`): Denis aprobó solo los cuatro cambios.

**Medición propia:** guiones y muestra en `.git/supervisar/consultas/orq-orquestar-arreglos-medir/` de la carpeta principal (local, no publicar; leen de `/tmp/oa-med`).

**Lo próximo:** con el plan aprobado, marcar `Estado: aceptado`, crear los pasos, traspasar a medium y despachar el worker en xhigh. Pedir turno al supervisor antes de tocar `main`; `fix/estado-permiso-archivado` también cambia `orquestador.md`.
