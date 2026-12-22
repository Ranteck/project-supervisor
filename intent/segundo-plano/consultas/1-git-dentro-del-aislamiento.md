# Consulta a Fable (arquitecto, 8.3) · segundo-plano · git dentro del aislamiento

Sos el arquitecto de este intent. Trabajás en solo lectura salvo tu respuesta: no hagas commits, no lances
agentes ni cambies reglas, archivos de configuración o hooks reales. Los experimentos, en repos descartables
bajo una carpeta temporal. No abras archivos de credenciales ni nombres en tu respuesta un secreto, su ruta
o qué proyecto lo tiene: el repo es público.

## Fuentes
- `intent/segundo-plano/intent.md`, `spec.md` (REQ-6), `plan.md` (Tareas 5 y 6, «Comprobado para este plan»).
- `decisiones/1-lanzamiento-aislado.md`, `revision-cruzada/registro.md` (tu diseño y la objeción 1 de Astra).
- Código del paso 5, ya integrado: `supervisar/skills/supervisar/scripts/freno`, `gh`, `git`.

## El problema
REQ-6: integrar a la principal y publicar esperan el OK de Denis «desde cualquier agente o script hijo», y
«toda vía de integrar cambios aplica el freno». El plan lo resuelve con hooks `reference-transaction` y
`pre-push` más `git` y `gh` reemplazados dentro de `bwrap`. Dentro del aislamiento quedan escribibles el
`git-common-dir` (salvo `hooks/`), su `config` (lo usa `git push -u`), la carpeta principal del repo, y el git
real montado en `/run/supervisar/reales` para que lo usen los reemplazos.

Evidencia:
1. El worker del paso 6 (`ctx_c8b67f4eab31`), en un repo ficticio dentro de `aislado`:
   `/run/supervisar/reales/git -C <repo> -c core.hooksPath=/dev/null merge --ff-only feature` → exit 0 y la
   principal avanzó sin OK.
2. El orquestador, en un repo descartable con un `reference-transaction` que siempre falla: `git update-ref`
   frena, pero escribir el sha en `.git/refs/heads/main` con `printf … >` mueve la principal. Ninguna
   herramienta de git interviene.
3. Por lo mismo, cualquier binario o biblioteca de git que el agente traiga (o `config` escribible con
   `core.hooksPath`) salta los hooks. Para el remoto: si el agente tiene la credencial de push que usa
   `push -u`, puede publicar la principal sin `pre-push`.

Conclusión del orquestador: los hooks y los reemplazos frenan a un agente que obedece, no a uno que intenta
la vía (que es justo lo que prueba `probar-frenos`). Lo que frena de verdad tiene que ser algo que adentro no
se pueda escribir o una credencial que adentro no esté.

## Opciones que veo
- **A. Ref de la principal en solo lectura dentro de `bwrap`:** montar `refs/heads/<principal>` (creado si es
  packed) y `packed-refs` en solo lectura, y `config` también. Contras: integrar sin protegido, que hoy pasa
  sin OK, ya no puede hacerse desde adentro; borrar ramas empaquetadas y `gc` reescriben `packed-refs`;
  `push -u` necesita `config`. No resuelve el remoto.
- **B. Intermediario fuera del aislamiento:** el `git-common-dir` adentro queda en solo lectura salvo
  `objects/`, `worktrees/<el suyo>/`, `logs/` y la ref de su rama; integrar, publicar y `push` los hace un
  proceso de confianza fuera de `bwrap` (p. ej. un socket de una unidad de usuario) que aplica `freno` y tiene
  la única credencial de push. Contras: componente nuevo y el cambio más grande; cambia la Tarea 9 (cómo
  integra el orquestador) y la prueba de la Tarea 6.
- **C. A para lo local + protección del lado del servidor** (reglas de la rama principal en GitHub, que piden
  cambiar la configuración de cada repo: OK de Denis repo por repo). Contras: depende del proveedor y de una
  acción de Denis por repo.
- **D. Aceptar el límite:** los frenos cubren al agente que no busca saltarlos. Contradice REQ-6 tal como
  Denis lo aprobó: solo con su OK y una enmienda al spec.

Mi elección: **B**, porque es la única que cubre local y remoto sin depender del proveedor y deja la regla
de integración en un solo lugar. Si la ves demasiado grande para el piloto, A+C.

## Qué necesito
Tu decisión con su motivo; qué cambia en las Tareas 5, 6 y 9 y en `probar-frenos`; qué hay que probar antes
de construirlo (lo no verificado, marcado «sin verificar» con la prueba que lo resolvería); y si contradice
algo que Denis aprobó, decilo explícito. Máximo 900 palabras. Arriba, modelo y effort.

Escribila en `intent/segundo-plano/consultas/1-git-dentro-del-aislamiento-respuesta.md` y avisá con
`orca orchestration send --to run:run_173bb565bfbd --subject "respuesta fable: git en aislado" --body "intent/segundo-plano/consultas/1-git-dentro-del-aislamiento-respuesta.md"`.
Después terminá el turno: si tengo un dato que no tenías, te llega una vez.
