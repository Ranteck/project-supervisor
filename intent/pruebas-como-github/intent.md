# Intención: que las pruebas en la PC vean lo que falla en GitHub
Autor: Denis · Estado: aceptado · Fecha: 2026-12-26

## Problema
Denis aceptó abrir este trabajo con estos puntos (`msg_a2fd03d68cb7`, a; `msg_3abac38d97d7`, a):

1. «La prueba final corre solo en tu PC, así que no ve lo que falla en GitHub; por eso main quedó en
   rojo.» En `cb6de2c3`, cinco tests dependían del `orca` y de la identidad de git de la PC.
2. «Al archivar un trabajo no se corre antes el test que revisa los archivos, y eso causó otro
   rojo.» En `6465c1f5`, el test no entendió una línea del `avance.md` recién archivado.
3. «Dos tests pueden llamar al Orca real.» Llegan con datos falsos y pasan igual, así que nadie lo
   nota.

Los dos rojos ya están arreglados; falta que no se repitan.

## Resultado esperado
- Un test que depende de algo que GitHub no tiene (el `orca` o la identidad de git de la PC) falla
  en la prueba final, antes de llegar a `main`.
- Un trabajo archivado que rompe un test se ve en la PC antes del push.
- Ningún test llega al Orca real.
- Medida: repetidos a propósito, los dos rojos de arriba fallan en la PC antes del push.

## Usuarios y sistemas afectados
Denis, que recibe los avisos de `main` en rojo; los orquestadores y el worker de la prueba final;
las skills `supervisar` y `ai-native-sdlc`, que se usan también en otros repos; las pruebas de este.

## Restricciones
- «Los puntos 2 y 3 cambian instrucciones de los agentes, así que ese texto te lo muestro antes de
  aplicarlo»: son los dos primeros de esta lista. El texto exacto va en el plan.
- Primero un control o un test; una regla escrita, solo para lo que ellos no puedan atrapar.
- Se corren todas las pruebas, sin recortes, en partes paralelas.
- Las instrucciones de las skills sirven en cualquier repo, no solo en este.

## Fuera de alcance
- `estado` y `supervisar-orca/`: los cambia a la par `intent/aviso-frenada/`.
- Copiar en la PC el sistema de GitHub entero (Ubuntu, versiones): se cubre lo que causó los rojos.
- Bloquear el merge en GitHub cuando `main` está en rojo.

## Preguntas abiertas
Ninguna.

## Cambios
- 2026-12-27: Denis lo aceptó como está, en la pestaña del orquestador («a) Sí, aprobado»,
  `msg_c55e55ac41d8`).
