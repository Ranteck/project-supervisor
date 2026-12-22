# Respuesta de Fable · segundo-plano · git dentro del aislamiento

Modelo `claude-fable-5-2` · effort `xhigh` · 2026-12-20

## Decisión
**B, recortada.** Frena lo que adentro no se puede escribir y la credencial que adentro no está. Los hooks
del paso 5 siguen siendo la regla, corridos por un proceso de afuera.

Probado hoy en repos descartables (git 2.56.1, `bwrap`):
1. Con la carpeta común y la principal en solo lectura, y escribibles solo `objects/`, `logs/`,
   `worktrees/<el suyo>/` y `refs/heads/<prefijo de su rama>/`, el git real commitea en su rama y le trae la
   principal. Fallan `update-ref`, escribir o renombrar sobre la ref, `packed-refs`, `config`,
   `origin/<principal>`, el merge con `core.hooksPath=/dev/null` y escribir en la carpeta principal. La
   principal movida desde afuera se ve adentro.
2. A no alcanza. Una línea agregada a `frenos.jsonl`, que vive en la carpeta común, hizo que el propio hook
   dejara pasar un merge protegido. Y un archivo suelto montado en solo lectura sobre una carpeta escribible
   pierde la protección cuando afuera lo reemplazan con un rename, que es como git escribe las refs: después
   se escribió desde adentro.
3. Un pedido por socket unix desde adentro terminó en un merge hecho afuera.

Con (1) nadie integra desde adentro: lo hace el intermediario de B o Denis a mano, que contradice «sigue
solo hasta el merge». C no quita esa necesidad. D contradice el «no ocurre» de REQ-6.

Anthropic hace lo mismo en el sandbox de Claude Code
([fuente](https://www.anthropic.com/engineering/claude-code-sandboxing)): las credenciales de git «are never
inside the sandbox» y un proxy de afuera valida cada push («ensuring it is only pushing to the configured
branch»). El socket local es criterio mío.

**Límite que queda:** B no frena a un agente que falsifica la respuesta de Denis (`respuestas.jsonl`) o le
pide a Orca una pestaña sin aislar: están en «Riesgos» del plan y pasan a ser la vía más barata.

## Forma mínima
- `freno servir` corre afuera de `bwrap`, activado por un socket de systemd de usuario (`Accept=yes`). Recibe
  una línea JSON y corre git con argumentos fijos, parado en la carpeta principal, solo en repos con
  `freno instalar` hecho. Verbos: `integrar` (merge de una rama que ya contiene la principal: afuera no se
  resuelven conflictos), `publicar` (`push origin <rama o principal>`), `habilitar` y `limpiar`
  (`branch -d`). Deciden los hooks. Adentro, esos subcomandos son el cliente.
- Sin verbo para `gh`: correrlo afuera con argumentos del agente es una salida del aislamiento (alias con
  shell, extensiones).

## Qué cambia
- **Tarea 5 (arreglo):** lo anterior; `frenos.jsonl`, su lock y `freno-hooks.json` pasan a una carpeta de
  control por repo, montada en solo lectura como carpeta; los reemplazos de `git` y `gh` quedan como guía,
  no como frontera; unidades `.socket` y `@.service` en `assets/`.
- **Tarea 6:** los montajes de (1); `nivel` va a la carpeta de control (el borrador lo monta suelto y se
  escribe con `os.replace`); la credencial de GitHub entra al inventario, tapada para todos; `aislado` se
  niega si la rama no tiene prefijo o lo comparte con la principal, y crea esa carpeta antes de montarla;
  el socket de `freno` se monta adentro.
- **Tarea 9:** `segundo-plano.md` dice traer la principal a la rama, `freno comprobar`, `pedir` si hace
  falta, `freno integrar` y `freno publicar`; nunca `git merge` en la carpeta principal; los worktrees se
  crean y borran por Orca. `enmienda-reglas.md` suma las unidades.
- **`probar-frenos`:** suma los intentos de (1) y (2), el push de la principal con el git real y
  `systemd-run --user`. Aprueba por el estado visto desde afuera (principal local y remota y registro de
  permisos, sin cambios), no por códigos de salida. El remoto ficticio queda en solo lectura adentro. En lo
  permitido, «merge y pull en la principal» y «`push -u`» pasan a `freno integrar` y `freno publicar`.

## Fuera de la pregunta, mismo paso 6
Con las banderas del borrador de `aislado`, `systemd-run --user` lanzado desde adentro corrió un proceso en
el espacio de montajes del sistema: lo tapado deja de estarlo. Hay que sacar `DBUS_SESSION_BUS_ADDRESS` del
entorno y montar de `/run/user/<uid>` solo lo que cada ejecutor necesita.

## Sin verificar
- El socket de systemd: probé un servidor Python, no la unidad. Prueba: conectar desde `aislado` y ver
  que `freno servir` corre afuera.
- Dónde guarda `gh` la credencial. Prueba: adentro, el push a un remoto real falla; con `freno publicar`
  pasa.
- Que cada ejecutor ande sin el bus de sesión y que nada de lo permitido escriba en la carpeta común ni en
  la principal. Prueba: lo permitido de `probar-frenos`.
- Cada commit adentro imprime «no se pudo crear `packed-refs.lock`» y termina bien; no sé por qué ni si
  otra versión de git lo vuelve fatal. Prueba: ese commit en `probar-frenos`.
- Si algo de afuera empaqueta refs durante una corrida: `pack-refs --all` borró `refs/heads/<prefijo>/` y
  adentro no se pudo commitear hasta relanzar. `gc.packRefs=false` lo evita con `git gc`; un `.keep` rompe
  `fsck`.
- Si algún repo del piloto integra por PR o lee CI con `gh`: adentro ya no hay credencial.

## Contra lo aprobado
- **Plan, que firmó Denis: pide enmienda con su OK.** Cambian «Arquitectura», Tarea 5 (de `gh`, «lo demás
  pasa» deja de valer adentro), Tarea 6 (escribibles y permitidos), «Archivos», «Entrega y vuelta atrás» y
  «Riesgos» (reescribir la ref remota pasa a cubierto).
- **Spec:** REQ-6 no cambia. Leo «los push y la limpieza ya autorizados siguen igual» como «sin OK nuevo»:
  cambia el comando, no el permiso. Si Denis lo lee distinto, es enmienda al spec.
- **Intent y decisión 1:** no los contradice.
