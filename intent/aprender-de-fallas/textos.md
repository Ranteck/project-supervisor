# Textos propuestos: aprender de las fallas (tarea 1 del plan)
Estado: aceptado por Denis (`msg_bb9fcb1f75b6`, a, sobre `1de18a9`). Requisitos en `spec.md`; falla y apoyo de cada uno en `evidencia.md`.

## 1. `HOUSE-RULES.md`, regla 9.1 (REQ-2, REQ-3)
Se agrega el segundo párrafo y se completa el `Why:`; el primero queda igual.

```text
9.1 Record a constraint as soon as the user agrees to it, in the place that matches its
    scope: the feature's spec or intent, the project's instructions file, the user's
    global instructions file (for how they work) or, otherwise, your memory.
    Ask before editing an instructions file or an approved spec or intent.
    To keep a failure from recurring, act in the strongest layer that can catch it: a
    control that blocks or warns on its own, then a test, then a written rule. On your own
    initiative, propose a new rule only when no control or test can catch the confirmed
    cause and that cause appeared in two separate tasks, or in one if the failure was
    critical (say so); it covers only those cases. Clarifying an ambiguous rule doesn't
    make it a new one.
    Why: compaction drops constraints that exist only in the conversation, and each added
    rule takes up context in every session without guaranteeing that it is followed.
```

## 2. `ai-native-sdlc/SKILL.md`, «Revisión de cierre» (REQ-1, REQ-2, REQ-4)
Reemplaza la viñeta «Causa»:

```text
- **Causa:** debajo de cada falla anotada en `avance.md` va, en un solo renglón que empieza con `causa:`, sin viñeta,
  `causa: <qué la produjo> · capa: <control|test|regla|ninguna|pendiente> · cambio: <qué cambiamos para que no se repita>`;
  si la causa pide trabajo, también va a la deuda.
  - **Capa:** lo más fuerte que podía atrapar la falla: `control` (bloquea o avisa solo), `test`,
    `regla` (obligación escrita que un agente lee) o `ninguna`, con su motivo. El cambio va ahí; si
    va a una más débil, decí por qué.
  - **Causa confirmada:** una reproducción falla antes del arreglo y pasa después; sin test posible,
    citá la evidencia que la muestra. Si falta, no propongas control, test ni regla:
    `causa: sin confirmar, <hipótesis> · capa: pendiente · cambio: <cómo confirmarla>`.
  - **Control o test:** entra con la primera falla. El cambio nombra la corrida que falla antes y
    pasa después, y los casos sanos que no marca.
  - **Regla nueva:** solo si ningún control ni test puede atrapar la causa y esa misma causa, confirmada,
    aparece en dos tareas distintas, sin commit culpable ni PR en común (un síntoma parecido no
    alcanza), o en una sola si es crítica (pierde datos, toca dinero o seguridad, o deja `main`
    inutilizable), y lo aclara. Dice cuándo aplica y cubre solo esos casos; el cambio los cita y
    agrega «sin contrastar». Corregir un texto ambiguo no es una regla nueva.
```

Al final de «Qué revisa»:

```text
  Por cada falla de `avance.md` cuya línea de causa falte o no cumpla «Causa», agregá
  `causa: falta en «<falla>»: <qué falta>`: no frena el cierre, y quien guarda `avance.md` la completa.
```

## 3. `supervisar/SKILL.md`, paso 8 (REQ-1, REQ-3)
Reemplaza la línea «Si falló, debajo va …»:

```text
   Si falló, debajo va, en un solo renglón y como explica «Causa» en `ai-native-sdlc`,
   `causa: <qué la produjo> · capa: <control|test|regla|ninguna|pendiente> · cambio: <qué cambiamos para que no se repita>`.
```

## 4. `turno-noche` (REQ-8)
`assets/informe.md`, entre «Para el usuario» y «Gasto»:

```text
## Problemas del entorno
<!-- Credenciales, permisos, red o herramientas que fallaron. Los límites de tokens van en «Esperas por límites». Si no hubo, dejá solo «No hubo.» -->
- **<qué falló>:** frenó <qué trabajo>. Sigue: <sí | no, cómo se resolvió>
```

`SKILL.md`, fase 3, en la lista de secciones, después de «Para el usuario»:

```text
Problemas del entorno (qué falló, qué frenó y si sigue, o «No hubo.»),
```

## 5. Corrección de la sección 2, tras la verificación (aceptada por Denis, `msg_ba9f33e8a932`, a, sobre `62b077d`)
Motivo: seis de seis agentes nuevos anotaron como capa el lugar del arreglo y no lo que debió atrapar la falla (E133 d, E135 a), y el
adversario mostró que el texto no dice qué anotar en el primer caso ni manda buscar casos anteriores (`r_91852ae1f72f`,
`r_370e65059713`). Con este texto, nueve de nueve agentes lo hicieron bien. El resto de los textos queda igual.

Reemplaza la viñeta «Capa»:

```text
  - **Capa:** lo más fuerte que podía atrapar la falla: `control` (bloquea o avisa solo), `test`,
    `regla` (obligación escrita que un agente lee) o `ninguna`, con su motivo. Es la que debió
    atraparla, no la del arreglo: el cambio va ahí y, si va a una más débil o no hay, la capa queda igual
    y decís por qué.
```

Reemplaza la viñeta «Regla nueva»:

```text
  - **Regla nueva por iniciativa propia:** solo si ningún control ni test puede atrapar la causa y esa
    misma causa, confirmada, aparece en dos tareas distintas, sin commit culpable ni PR en común (un
    síntoma parecido no alcanza), o en una sola si es crítica (pierde datos, toca dinero o seguridad, o
    deja `main` inutilizable), y lo aclara. Buscala antes en los otros `avance.md`, también en
    `intent/archivo/`; si es el primer caso y no es crítica, va `capa: regla · cambio: sin regla, primer caso`.
    La regla dice cuándo aplica y cubre solo esos casos; el cambio los cita y agrega «sin contrastar».
    Corregir un texto ambiguo no es una regla nueva.
```
