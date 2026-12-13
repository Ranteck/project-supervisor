# Propuesta de rediseño (borrador para aprobar)
Estado: borrador · 2026-12-12 · consulta a Fable 5.2 sobre c09e524; verifiqué los componentes en los .d.ts de Orca y que la instalación de Claude Code no trae `supervisar/`.


**En corto:** fallaron tres cosas distintas. La mitad de la feature (`estado`) no viajaba con el plugin; el filtro deja pasar preguntas que nadie espera (intent archivado, orquestador caído); y la pantalla mezcla lista y formulario. Medido hoy, el número pasa de 39 (`estado` de `main`, según la consulta) o 6 preguntas + 7 caídos (rama) a 4, de las cuales 2 son las pruebas del panel.

## 1. Arquitectura: el plugin lleva su lector

Qué cuenta como pendiente se decide en `estado`, y el plugin lo busca en una ruta que elige el usuario (`skillPath`) sin saber qué versión hay ahí. Hoy esa ruta es una copia de trabajo que cambia de rama. c09e524 lo empeoró: al aceptar el formato viejo cambió un error visible por una lista mal filtrada con forma válida.

Descartado:
- Leer de la instalación de Claude Code. `installPath` es `~/.claude-personal/plugins/cache/project-supervisor/project-supervisor/1fcf1265a9ef`: una foto del 10/12 que no trae `supervisar/`, con un hash que cambia en cada update.
- Versión de contrato sola. Avisa bien, pero el panel sigue sin andar hasta mergear a `main`.
- Reescribir el filtro en TypeScript: dos implementaciones de la misma regla.

Recomendado: `supervisar-orca/scripts/` trae una copia versionada de `estado` y de `avisos` (que `estado` invoca), y un test del monorepo falla si difieren del canónico (`cmp`, como `tests/espejos.sh`). El worker la ubica con `import.meta.url`; se elimina `skillPath`. Plugin y lector salen del mismo commit: no hay versión que negociar, espejo y catálogo quedan autocontenidos, y el panel se prueba desde su worktree sin mergear a `main` (`msg_02347c6f1f95` deja de ser requisito).

Consecuencia: se borra la compatibilidad con el formato viejo de c09e524 y sus tests, explicando por qué (6.2); la tolerancia a carpetas inexistentes queda.

Riesgo aceptado: supervisor y panel usan cada uno su copia; con versiones distintas pueden listar distinto un tiempo. Lo respondido se sigue cruzando porque viaja en los mensajes.

## 2. Viejas o ya respondidas

Medición con el `estado` de la rama, 2026-12-12 10:20:

| Proyecto | Hoy | Con las reglas |
|---|---|---|
| project-supervisor | 4 preguntas | 4: plan de marketplace, merge a `main`, 2 de prueba |
| trading-engine_v3 | 1 pregunta + 6 caídos | 0; plegado: 1 caído (bots-orca, 6 d) con su pregunta |
| website-personal | 1 pregunta + 1 caído | nada |

Reglas, todas en `estado` para que supervisor y panel coincidan:

| Regla | Saca hoy | Falso positivo | Falso negativo |
|---|---|---|---|
| Intent en `intent/archivo/` (ya lo calcula `proposal()`) | 1 pregunta (diseno, 62 h) y 4 caídos | casi nulo: archivar pide OK | terminadas sin archivar |
| Pregunta de run caído: no cuenta, va plegada con su caído | 1 (bots-orca, 140 h) | ninguno grave: se puede responder desde el plegado | pestaña abierta con agente muerto |
| Caído cuyo run Orca no conoce (`run_not_found`) | 1 (`run_62bad2c16e0f`, 22 d) | nulo | — |
| Caído con alta de más de 7 días | 1 (gestor-autonomo, 25 d) | trabajo pausado: sigue en "Sesiones" del supervisor | — |

La antigüedad nunca oculta una pregunta con orquestador vivo: ahí más vieja es más urgente. Se muestra la edad y, pasadas 24 h, en tono de aviso.

Respondida en la pestaña sin `decisión:`: no hay criterio mecánico. `orca search msg_49b27fbb9239` devuelve frases sueltas (el supervisor, el 9/12: "Con tu respuesta en la pestaña, `msg_49b27fbb9239` ya no queda abierta") y la pregunta siguió abierta 62 h. Un regex sobre eso oculta preguntas vivas, la peor falla de este panel. El detector confiable ya existe: el supervisor corre `orca search` por cada abierta (`supervisar/skills/supervisar/SKILL.md:43-45`). Falta que deje constancia: al comprobarlo, manda `decisión: <msg_id>` a su propio run con la respuesta textual, como hace "Ya resuelta". Es una frase en esa skill.

## 3. Rediseño

```
Te necesitan 2                                    ⟳
project-supervisor
● marketplace · ¿Aprobás el plan de claude-ma…  15 h
● responder-desde-panel · ¿Mergeo feat/resp…    15 h
▸ Sin nadie esperando · 1
```
```
← Pendientes                             1 / 2  ↑ ↓
¿Mergeo feat/responder-desde-panel a main…?
[Te necesita]
Proyecto      project-supervisor
Orquestador   orq-responder-desde-panel · Ir a la pestaña
Contexto      intent/responder-desde-panel/avance.md
┌ texto completo de la pregunta ─────────────────┐
  a) sí, mergeá a main ahora                    ★
  b) no, esperá a Fable y al concilio
[ Respondé o elegí una opción          ] [Enviar]
Ya resuelta
```

| Referencia | Componente | Sale |
|---|---|---|
| Fila de una línea: punto, título truncado, edad | `ListItem onPress` con `Text tone="warning"`, `Text truncate`, `RelativeTime format="duration"` | igual |
| "Cerrados 4 ›" | `Collapsible` cerrado con los caídos y sus preguntas | igual |
| "← Inicio", título, chip | átomo `selected`; `Button ghost`, `Heading`, `Badge tone="warning"` | igual |
| Metadatos en dos columnas | `KeyValue` y `Link onPress` | parecido |
| Tarjeta con prosa y rutas en código | `Card` con `Markdown` | igual |
| Opciones numeradas con ★ | `ListItem` con `icon="star"` y `current` | parecido |
| Compositor y "1 / 2" ↑↓ | `Input onSubmit maxLength`, `Button`, `Text` (no hay íconos de flecha) | parecido |
| Compositor fijo abajo | `Box height="100%"` con `Box grow scroll="y"` | sin verificar; si no, al final del detalle |
| Avatar, "#8", chip "En respuesta a ×" | — | no: sin imagen remota ni id corto estable; el chip sobra con una pregunta por pantalla |

- Envío: tocar una opción llena el compositor con su texto; se puede editar ("a, pero sin push") y Enter o Enviar manda. Un solo camino reemplaza a `RadioGroup` más "Otra respuesta".
- Recomendada: de 459 preguntas reales, 80 (17 %) marcan una sola opción con "(recomendado)" o "[recomendada]"; ninguna usa ★. El panel detecta la marca, la quita del texto y pone la estrella. Sin marca no inventa.
- Contexto en prosa: ya existe. `contexto:` es prosa en 339 de 459 (74 %) y ruta sola en 119. Se muestra tal cual; la ruta, como código. El protocolo no se toca.
- Opciones que no forman una serie a), b)… o 1), 2)… (56 de 459; hoy `msg_e1e2b47f8615` sale partida en 4 pedazos sin sentido): se muestran como texto y se responde escribiendo.
- Título de la fila: frente e inicio del texto. El último "¿…?" solo da títulos como "¿la acepto?".

## 4. Enmienda al spec

- REQ-1 MUST (amplía): tampoco lista preguntas de intents archivados; una pregunta cuenta solo si su run tiene pestaña viva o sesiones.
- REQ-4 MUST (reemplaza): filas de una línea agrupadas por proyecto con etiqueta; tocar una abre su detalle.
- REQ-5 MUST (reemplaza): el detalle muestra texto completo, contexto, proyecto, orquestador, opciones tocables con la recomendada marcada y el compositor.
- REQ-6 MUST (reemplaza): un compositor de una línea; tocar una opción lo llena.
- REQ-10 MUST (ajusta): un conflicto es una fila más, con distintivo; su detalle muestra ambas respuestas.
- REQ-13 MUST: los caídos van plegados con sus preguntas, sin sumar al número, y solo si el intent no está archivado, Orca conoce el run y el alta tiene menos de 7 días.
- REQ-14 MUST: el plugin lee con su copia de `estado`, idéntica a la de `supervisar` por test; no hay ruta configurable.
- REQ-15 SHOULD: "i / n" con anterior y siguiente; tras enviar pasa a la siguiente o vuelve a la lista.
- REQ-16 SHOULD: opciones no uniformes se muestran como texto.

Sobra: proyectos plegables, recordar el pliegue y expandir en línea (REQ-4); "Otra respuesta" y su aviso (REQ-6); `skillPath`; la compatibilidad de c09e524.

Piden OK de Denis, porque cambian algo que aprobó: el Resultado 6 del intent ("proyectos plegables") y la ampliación del Resultado 1, en `## Cambios` con sus dos frases de hoy; y la `decisión:` del supervisor (sección 2), que el intent deja fuera de alcance.

## 5. Verificar antes de volver a Denis

1. Suites: `python3 -m unittest discover -s supervisar/tests` con casos nuevos (archivado, caído, `run_not_found`, 7 días), `orca plugin test . --json`, `orca plugin check . --json` y el `cmp` de la copia.
2. La falla original: con `~/Proyectos/project-supervisor` en `main`, `orca plugin dev request . pendientes --data '{"refresh":true}'` da la tabla de la sección 2, y `orca plugin logs local.supervisar-orca` muestra un `panel.refresh` sin `failures`.
3. Pantalla: `orca plugin shot local.supervisar-orca --panel pendientes --width 420`, en claro y oscuro, para lista, detalle (`--act '[{"press":{"text":"…"}}]'`), opción tocada, plegado abierto y vacío. Leer cada PNG: una línea por fila, edad a la derecha, estrella, compositor visible.
4. Envío real: una pregunta de prueba nueva respondida con `--act` (tocar opción, Enviar); comprobar el `Re:` en `orca orchestration inbox` y que la fila no vuelve. Cierra los "no verificable" de `avance.md`.
5. Agente en contexto fresco (6.4) con la bandeja real: ninguna pregunta con pestaña viva queda oculta.
6. Retirar las 2 preguntas de prueba viejas con `decisión:`. Denis debe ver "Te necesitan 2".

## Sin verificar
- Que `import.meta.url` del worker sea una ruta de archivo: una llamada con `dev request` antes de construir sobre eso.
- La altura fija del compositor y que `Text truncate` corte dentro de `ListItem`.
