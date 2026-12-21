# Consulta a Fable (arquitecto, 8.3) · segundo-plano · quién escribe los registros desde el aislamiento

Sos el arquitecto de este intent. Trabajás en solo lectura salvo tu respuesta: no hagas commits, no lances
agentes ni cambies reglas, configuración o hooks reales. Los experimentos, en repos descartables bajo una
carpeta temporal. No nombres en tu respuesta un secreto, su ruta o qué proyecto lo tiene: el repo es público.

## Fuentes
- `intent/segundo-plano/intent.md`, `spec.md` (REQ-3, REQ-5, REQ-6, REQ-8), `plan.md` (Tareas 4, 5, 6 y 9).
- `decisiones/3-git-fuera-del-aislamiento.md` y tu respuesta `consultas/1-…-respuesta.md`.
- Código integrado en esta rama: `supervisar/skills/supervisar/scripts/{aislado,freno,firma,hallazgo,control.py,cierre}`.
- Reglas del paso 9, sin integrar: rama `Ranteck/segundo-plano-p9` (`651c139`), `assets/segundo-plano.md`.

## El problema
En segundo plano el orquestador corre dentro de `aislado` y firma spec y plan. `aislado` monta la carpeta común
de git en solo lectura salvo `objects/`, `logs/`, el gitdir del worktree y `refs/heads/<prefijo>/`. `firma`
agrega a `<común>/supervisar/firmas.jsonl` y `hallazgo` a `<común>/supervisar/hallazgos.jsonl`: adentro fallan con
«sistema de ficheros de solo lectura» (lo reprodujo el revisor del concilio, `ctx_e76f47d4b0d7`, y el
orquestador confirmó los montajes y las rutas en el código). Sin eso no hay firmas, ni `cierre frena`, ni
prioridad de decisiones en `cierre resumen`. La decisión 3 no lo resolvió.

Tensión: los workers corren en el mismo aislamiento. Si adentro se pueden escribir esos archivos, un worker
puede falsificar una firma o borrar un hallazgo. `firma` ya verifica la evidencia en Orca (el `worker_done` del
revisor, su commit y su veredicto; para el intent, la respuesta de Denis), y también cambia la cabecera
`Estado:` del artefacto en el worktree.

## Opciones que veo
- **A. Los dos archivos escribibles adentro** (bind por archivo; se agregan con `O_APPEND`). Mínima. Un worker
  puede agregar o truncar líneas; lo protegido y lo irreversible igual exige el OK de Denis en `frenos.jsonl`.
- **B. Verbos nuevos en `freno servir`** (`firmar`, `hallazgo`): afuera se vuelve a verificar la evidencia y se
  agrega la línea; adentro todo sigue en solo lectura. Más código en el punto que concentra permisos; el
  servicio lee un worktree que el agente controla y no debe ejecutar nada de ahí.
- **C. Mixta:** `firmas.jsonl` por B y `hallazgos.jsonl` por A, porque un hallazgo no habilita nada.

Mi elección: C. La firma abre puertas (pasos, workers, `cierre frena`) y el hallazgo solo ordena un resumen.

## Qué te pido
1. Cuál, o una mejor, con el contrato exacto: quién escribe, dónde vive cada archivo, qué verifica el servicio,
   quién cambia la cabecera y qué pasa si el socket no está.
2. Si hay otro archivo de `<común>/supervisar/` u otra ruta que el flujo del paso 9 escriba desde adentro
   (también al mandar mensajes, crear worktrees o traspasar) y que quede en solo lectura.
3. Qué prueba, vista desde afuera, demuestra que funciona y que un worker no puede falsificar una firma.
4. Si contradice algo que Denis aprobó (decisión 3 o plan), decilo: va a enmienda con su OK.

Respuesta en `/home/denis/orca/workspaces/project-supervisor/segundo-plano/intent/segundo-plano/consultas/2-registros-desde-aislado-respuesta.md`,
una página. Al terminar:
`orca orchestration send --to run:run_173bb565bfbd --subject "respuesta fable: registros desde aislado" --body "intent/segundo-plano/consultas/2-registros-desde-aislado-respuesta.md"`
