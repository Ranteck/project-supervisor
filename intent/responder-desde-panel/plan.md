# Plan: responder desde el panel (desde spec.md e intent.md, enmienda 2026-12-13)
Estado: aceptado

Reemplaza el plan del 2026-12-11 (aceptado en d900d63, ejecutado hasta c09e524). Parte de
c09e524 más la propuesta `propuesta-rediseno.md`.

## Archivos que cambian
Existentes (verificados):
- `supervisar/skills/supervisar/scripts/estado` (`questions()`, `question_fields()`, caídos,
  `proposal()` ya calcula `intent/archivo/`), `supervisar/tests/test_estado.py`.
- `supervisar/skills/supervisar/SKILL.md` (frase de REQ-17, paso 3 "Preguntas").
- `supervisar-orca/src/fuentes.ts` (`loadHostContext` usa `settings.skillPath`; compatibilidad
  de c09e524 en `question()`), `protocol.ts`, `worker.ts`, `panel.tsx`, `vigia-worker.ts`.
- `supervisar-orca/orca-plugin.json` (se va el setting `skillPath`), `README.md`.
- `supervisar-orca/test/worker.test.ts`, `panel.test.tsx`, `vigia-worker.test.ts`,
  `test/fixtures/estado.json`.
- `supervisar/orca-catalog.json` (nueva entrada de release al final).
Nuevos: `supervisar-orca/scripts/estado` y `supervisar-orca/scripts/avisos` (copias exactas) y
`tests/supervisar-orca-copia.sh` (falla si difieren del canónico, como `tests/espejos.sh`).

## Contratos fijos entre pasos
- Fila de pregunta de `estado --json` (se suma a lo de hoy): `options: list[str]` solo si forman
  una serie `a)`/`1)`, sin la marca de recomendada; si no, `[]`; `options_text: str` (texto crudo
  de las opciones); `recommended: int | null` (índice en `options`).
- Fila de caído: se suman `intent: str` y `questions: list[<fila de pregunta>]`; solo aparecen los
  de REQ-13. Las preguntas de caídos ya no están en `questions` ni cuentan.
- Pedidos del panel al worker: sin cambios (`responder`, `ir-a-pestana`).
- El worker corre `<carpeta del plugin>/scripts/estado`, con la carpeta resuelta desde
  `import.meta.url`; no lee settings.

## Tests a escribir
| Test (comportamiento observable) | REQ |
| --- | --- |
| `estado` excluye la pregunta de un intent archivado | REQ-1 |
| `estado` saca de `questions` la pregunta de un caído y la pone en su caído | REQ-1, REQ-13 |
| `estado` omite caídos archivados, con run desconocido para Orca o con alta de más de 7 días | REQ-13 |
| `estado` marca `recommended` y quita la marca; sin marca, `null` | REQ-5 |
| `estado` con opciones que no forman serie: `options` vacío y `options_text` crudo | REQ-16 |
| `tests/supervisar-orca-copia.sh` falla si la copia difiere | REQ-14 |
| worker: lee con su copia, sin `skillPath`; con la copia de trabajo en otra rama da el mismo N | REQ-14 |
| panel: lista "Te necesitan N", filas de una línea bajo su proyecto, antigüedad en aviso > 24 h | REQ-3, REQ-4 |
| panel: detalle con texto, contexto, proyecto, orquestador, opciones numeradas y ★ | REQ-5 |
| panel: tocar una opción la envía; Enter o Enviar mandan lo escrito (enmienda 2026-12-13) | REQ-6 |
| panel: "i / n", anterior y siguiente; tras enviar pasa a la siguiente o vuelve | REQ-15 |
| panel: opciones no en serie como texto | REQ-16 |
| panel: conflicto como fila con distintivo y ambas respuestas en el detalle | REQ-10 |
| panel: "Sin nadie esperando · N" plegado, sin sumar | REQ-13 |
| Los de REQ-7, 8, 9, 11 y 12 del plan anterior siguen en verde. | |

Se borran, explicando por qué (6.2), los tests de la compatibilidad con el formato viejo
(c09e524) y los de proyectos plegables, "Otra respuesta" y expansión en línea.

## Orden de trabajo
Pasos 1, 2 y 3 en paralelo con los contratos de arriba, cada uno en su worktree desde el commit que acepta este plan.
1. `estado` y skill: REQ-1 ampliado, REQ-13, `recommended`, `options_text`, serie; frase de REQ-17
   en `SKILL.md`; texto del supervisor con ★ y opciones crudas cuando no hay serie.
2. Worker: primero comprobar que la instalación desde carpeta copia `scripts/` y que
   `import.meta.url` da una ruta de archivo (si no, frenar y preguntar); después copia de
   `estado`/`avisos`, `tests/supervisar-orca-copia.sh`, quitar `skillPath` y la compatibilidad de
   c09e524, parseo de los campos nuevos y de `caidos[].questions`. REQ-14.
3. Panel: lista y detalle según el boceto de `propuesta-rediseno.md`, con los componentes de su
   tabla; comprobar con `orca plugin shot` si el compositor puede quedar fijo abajo (si no, al
   final del detalle). REQ-3 a REQ-6, REQ-10, REQ-13, REQ-15, REQ-16.
4. Integración: copiar el `estado` del paso 1 a `scripts/`, suites, capturas de lista, detalle,
   opción tocada, plegado y vacío (claro y oscuro), concilio (6.4) sobre filtros y envío, entrada
   del catálogo, reinstalar desde el worktree (permisos ya aprobados) y prueba final.
5. Crítica del panel (pedido de Denis, msg_74371dfa23d5, antes del merge): aplicar
   `critica-panel.md` y su anexo (sin F34 ni F35, por decisión de Denis), `src/panel.check.ts` con
   7 escenarios, concilio de ruptura y la revisión de Fable (`revision-fable.md`, R1 a R7). Las
   capturas de escenarios no se pueden sacar con la ventana de Orca en mosaico de Umbriel: el
   detalle lo verifica Denis en pantalla.

## Riesgos
- Si Orca no copia `scripts/` o el worker no puede ubicar su carpeta, REQ-14 necesita otro camino:
  se frena en el paso 2 y se pregunta.
- La caja fija abajo puede no ser posible con la API: queda al final del detalle.
- Supervisor y panel con copias de `estado` distintas pueden listar distinto un tiempo.

## Prueba
- `python3 -m unittest discover -s supervisar/tests`, `tests/*.sh`, y en `supervisar-orca/`
  `orca plugin test . --json` y `orca plugin check . --json` en verde.
- Con `~/Proyectos/project-supervisor` en `main`: `panel.refresh` sin `failures` en
  `orca plugin logs` y el N igual al del `estado` de la feature.
- Envío real con `orca plugin shot --act` sobre una pregunta de prueba nueva: llega el `Re:` y la
  fila no vuelve. Después, retirar las dos preguntas de prueba viejas con `decisión:`.
- Manual en Orca: Denis abre el panel, ve "Te necesitan N" y responde una desde el detalle.

## Enmienda 2026-12-13: un toque envía (REQ-6)
Aprobada por Denis junto con la enmienda del intent. Archivos existentes, verificados:
`supervisar-orca/src/panel.tsx`, `supervisar-orca/test/panel.test.tsx`, `supervisar-orca/README.md`
y `supervisar/orca-catalog.json` (entrada de release nueva).
1. Tests primero, viéndolos fallar: tocar una opción hace un solo `responder` con su texto,
   muestra "Enviado a …" y abre la siguiente; con texto escrito sin enviar, sale la opción; si el
   envío falla, se ve el error y la opción se puede volver a tocar. Los dos tests que tocan una
   opción y después "Enviar" (`panel.test.tsx:69` y `:405`) cambian porque el pedido los deja
   viejos (6.2).
2. `panel.tsx`: la opción llama al `send()` que ya usan Enter y "Enviar"; etiqueta "Opciones ·
   tocá una para enviarla" y placeholder "O escribí otra respuesta".
3. `README.md:7` con el flujo nuevo.
4. `orca plugin test . --json` y `orca plugin check . --json` en verde, concilio de nivel bajo
   (cubre 6.4), entrada del catálogo, reinstalar el plugin, revisión de Fable y prueba manual de
   Denis: responde una pregunta de prueba con un toque.

Riesgo aceptado: un toque equivocado no se deshace; se corrige en la pestaña del orquestador.
