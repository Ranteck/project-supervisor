# 1. Que el aviso por Orca se vea aunque el remitente no tenga pestaña
Estado: aceptada · 2026-12-27 · msg_4cf526e78ce6 · Fecha: 2026-12-27 · Firmó: orquestador

## Contexto
REQ-2 pide que el aviso de caída llegue aunque la pestaña del supervisor no esté viva. Orca acepta
el `send` desde systemd con cualquier `--from` (`avance.md`), pero `estado` cierra como
`missing_tab` una `pregunta:` cuyo remitente no tiene alta ni pestaña viva (`estado`,
`questions()`), y el panel y el bot leen `estado`: el aviso se pierde justo después de un
reinicio. El supervisor lo marcó en `msg_0152964648c7` (mismo caso en otro proyecto, ítem 131).

## Opciones
- **`estado` no oculta por pestaña cerrada una `pregunta:` cuya única opción es `a) Visto`.**
  Pros: no depende de quién manda ni de pestañas; un aviso no necesita a nadie que aplique la
  respuesta; se cierra al contestar o con `reemplaza a`; también hace visibles los avisos del otro
  proyecto sin cambiar su código. Contras: convención implícita en el formato de la pregunta.
- **Excepción por remitente = handle del supervisor (archivo `terminal`).** Pros: explícita.
  Contras: también dejaría abiertas las preguntas propias de un supervisor muerto, que nadie
  aplica; no cubre al otro proyecto.
- **Pestaña corta que manda y se cierra.** Contras: queda oculta al cerrarse (el caso del ítem 131).
- **Mandar directo al bot (`--to bot:`).** Contras: saltea `estado` y el panel, depende de que el
  canal bot esté prendido y se cruza con bot-como-panel.

## Elegida y por qué
La primera: es la condición más chica que cumple REQ-2 para cualquier remitente.
Sin verificar: que el bot publique una pregunta sin run ni pestaña; lo prueba la prueba real.

## Consecuencias
- Cambia una condición de `questions()` en `estado`; no toca `supervisar-orca` ni `SKILL.md`.
- Una pregunta de solo `a) Visto` sin contestar queda en el panel y el bot hasta `a) Visto`.
- Si alguien usa `a) Visto` para algo que sí necesita a quien preguntó, seguirá visible aunque
  esa pestaña muera.

## Cómo revertirla
Revertir el commit que cambia la condición en `estado` y su test.

## Quién decidió
Orquestador de guardia-celular; el supervisor estuvo de acuerdo (`msg_4cf526e78ce6`) y pidió los tests de criterio exacto y de remitente inexistente. Denis la aprueba con el plan.

## Cambios
- 2026-12-27: la revisión mostró que un aviso visible sin run ni pestaña no se podía contestar: Orca rechaza el `reply` a
  un remitente que nunca tomó un run (`terminal_not_found`, comprobado). Se suma `responder` (las dos copias): la respuesta a
  una pregunta de solo `a) Visto` sin run ni pestaña va al run del supervisor. Al revertir, va junto con `estado`.
