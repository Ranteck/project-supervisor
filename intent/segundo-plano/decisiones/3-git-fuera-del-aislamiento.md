# 3. Integrar y publicar desde fuera del aislamiento
Estado: aceptada · Fecha: 2026-12-20 · Firmó: Denis

## Contexto
REQ-6 pide que integrar y publicar sin OK «no ocurra» desde cualquier agente o script hijo. Con el diseño
del plan (hooks del paso 5 y `git`/`gh` reemplazados dentro de `bwrap`), un agente aislado mueve la principal
sin OK: con el git real y `core.hooksPath=/dev/null` (worker del paso 6) o escribiendo el archivo de la ref
(orquestador). Los hooks frenan a un agente que obedece, no a uno que busca la vía.

## Opciones
- **A. Ref de la principal en solo lectura adentro.** No alcanza: un permiso agregado a `frenos.jsonl` hace que
  el hook deje pasar, y un archivo suelto montado en solo lectura se pierde cuando afuera git lo reemplaza
  con un rename (probado por Fable). No cubre el remoto.
- **B. Intermediario fuera del aislamiento.** Adentro, la carpeta común y la principal en solo lectura, salvo
  `objects/`, `logs/`, `worktrees/<el suyo>/` y `refs/heads/<prefijo de su rama>/`; sin credencial de GitHub.
  `freno servir`, afuera y activado por un socket de systemd de usuario, integra, publica, habilita y limpia;
  deciden los mismos hooks.
- **C. A más reglas de rama en GitHub.** Pide tu OK repo por repo y sigue sin poder integrar desde adentro.
- **D. Aceptar el límite.** Contradice REQ-6: enmienda al spec.

## Elegida y por qué
B, en su forma mínima: es la única que frena lo local y el remoto sin depender del proveedor, con la regla de
integración en un solo lugar. Es como lo resuelve el sandbox de Claude Code: las credenciales de git nunca
están adentro y un proxy de afuera verifica cada operación
(<https://www.anthropic.com/engineering/claude-code-sandboxing>).
Sin verificar: la unidad de socket desde `aislado`, dónde guarda `gh` la credencial, cada ejecutor sin el bus
de sesión, el aviso de `packed-refs.lock` en cada commit y un `pack-refs` de afuera durante una corrida.
Cada uno tiene su prueba en la respuesta de Fable.

## Consecuencias
- Tarea 5: `freno servir` con verbos `integrar` (solo una rama que ya contiene la principal), `publicar`,
  `habilitar` y `limpiar`; sin verbo para `gh`. `frenos.jsonl`, su lock, `freno-hooks.json` y `nivel` pasan a una
  carpeta de control por repo, en solo lectura adentro. Los reemplazos de `git` y `gh` quedan como guía.
- Tarea 6: los montajes de B; la credencial de GitHub tapada para todos; sin `DBUS_SESSION_BUS_ADDRESS` y con
  solo lo necesario de `/run/user/<uid>` (`systemd-run --user` desde adentro escapaba del aislamiento).
  `probar-frenos` juzga por el estado visto desde afuera.
- Tarea 9: el orquestador integra y publica con `freno integrar` y `freno publicar`, nunca con `git merge` en la
  carpeta principal; `gh` (PR, CI) deja de andar adentro.
- Queda abierto: falsificar `respuestas.jsonl` o pedirle a Orca una pestaña sin aislar (ya en «Riesgos»).

## Cómo revertirla
Volver al diseño del plan aceptado: quitar `freno servir` y sus unidades, devolver los montajes de `aislado`
y las Tareas 5, 6 y 9 a su texto anterior. La protección vuelve a ser solo contra un agente que obedece.

## Quién decidió
Fable (8.3), `consultas/1-git-dentro-del-aislamiento-respuesta.md`, sobre la consulta del orquestador. Denis aprobó la
enmienda del plan el 2026-12-20 (`msg_d3c7cd562a9e`, a).
