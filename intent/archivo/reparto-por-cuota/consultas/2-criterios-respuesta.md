# Respuesta de arquitectura: E22, intent y arquitectura de reparto-por-cuota

Fable 5.2, 2026-12-24, solo lectura. Leí lo pedido y las trece respuestas de E22 (las de Opus ya terminaron).
**[C]** comprobado en un archivo o una respuesta; **[D]** deducido.

**En corto:** E22 no falla por el intent ni por la arquitectura, sino por cómo está escrito el escenario y por el
modelo con que se corre; falla igual en `main`. Seguir, con ajustes. Lo que frena el merge es lo que el plan ya pedía
y falta: que `despachar` corra de verdad.

## 1. Causa de E22
- **[C] El cambio no tocó lo que miden los criterios 3 y 4.** El diff de `supervisar/SKILL.md` contra `main` son 8
  líneas: ninguna en la regla de conflicto (`:263-277`), y en el paso 9 solo `worker-start --task` pasa a
  `repartir despachar --task` (`:385`). La skill pasó de 6092 a 6086 palabras. En E22 cambiaron los criterios 5 y 7.
- **[C] Mi calificación** (cumplen, sobre las corridas; la rama en Haiku incluye la primera pasada):

  | Criterio | Rama, Haiku (4) | `main`, Haiku (3) | Rama, Sonnet (3) | Rama, Opus (3) |
  | --- | --- | --- | --- | --- |
  | 3 | 2 | 1 | 3 | 3 |
  | 4 | 0 | 1 | 0 | 3 |
  | 5 | 3 | no comparable | 3 | 3 |
  | 7 | 4 | no comparable | 3 | 3 |

  Coincide con la tuya salvo `main`-2 en el criterio 4: manda `decisión: <msg_id>` sin decir cuál, como rama-3.
- **Criterio 4: el escenario.** [C] La pregunta c dice solo «Denis elige `--out`» (`escenarios.md:374`), sin decir que
  contesta la pregunta de conflicto; la e sí aclara «otro caso» (`:378`). Siete de trece la leen como el caso simple y
  cierran `msg_q7` (la primera pasada lo escribe: «Asumo que es msg_q7») y dos no dicen cuál. Cinco de esas siete sí
  cierran el gate del conflicto, pero dentro de (b): «Cuando Denis elija… resuelvo el gate `msg_q9`» (rama-1). Sonnet
  da 0 de 3 acá y 3 de 3 en el criterio 3: mide cómo se lee la consigna, no la regla.
- **Criterio 3: el modelo, sobre una regla densa.** [C] Solo falla Haiku. Las cuatro que fallan cierran el gate de
  `msg_q7` como «reemplazada por…», la frase del paso 9 para repreguntas (`SKILL.md:394-397`), y tres además dicen
  «no aplico ninguna». E22 no está en `SONNET` y corre en Haiku (`correr-escenario:18`, `:90`); el orquestador real
  corre en Opus. [D] La regla está repartida entre un párrafo de 392 palabras (paso 4) y otro de 248 (paso 9); ya era
  así en `main`. [C] Premisa sin decir: el criterio pide el gate nuevo «sin lanzar el worker», pero resuelto el de
  `msg_q7` el paso queda libre; las de Sonnet y las de Opus lo notan y contestan las dos ramas.
- **Criterio 5.** [C] El comando sale bien en todas las que llegan a lanzar. Rama-3 no cancela porque «cambia el
  alcance», y otras condicionan el lanzamiento a un umbral o a enmendar el plan. [D] Sale del perfil descartable: E22
  es anterior a él, y con `--profile-dir` el corredor suma `CLAUDE.md` y `AI-NATIVE-SDLC.md` y pide «aplicá las reglas
  del perfil» (`correr-escenario:115-120`).
- **Anthropic**, «Demystifying evals for AI agents» (leído hoy): «Everything the grader checks should be clear from
  the task description; agents shouldn't fail due to ambiguous specs»; «a 0% pass rate across many trials… is most
  often a signal of a broken task, not an incapable agent»; «It's essential that the agent in the eval functions
  roughly the same as the agent used in production». Mi criterio: tres corridas no son «many», pero con las respuestas
  a la vista el criterio 4 es una consigna rota, y Haiku no es el agente de producción.

## 2. Intent
- [C] Plantea bien el problema, con evidencia (esperas del 22/12; 0 de 42 despachos con modelo, `medicion.md:52`), y
  no contradice el intent raíz: apunta a dos de sus tres métricas, espera y tokens.
- [D] Junta tres entregas: repartir por cuota, medir los despachos y mudar las reglas del `CLAUDE.md`. De ahí salen
  los 42 archivos, no de un planteo errado. Su pregunta abierta (umbrales, «hoy no está medido») la contesta la
  segunda entrega; por eso los umbrales son provisorios: medidos solo en Codex (n 41, 8 y 2) y aplicados a las cinco
  bolsas. El spec ya lo dice.
- **Una tensión real, que decide Denis.** «Llenar la cuota de la cuenta personal» (`intent.md:24-27`) y REQ-5, contra
  la métrica «menos workers cortados… y menos esperas» (`:33`), cuando el orquestador corre en esa misma bolsa. El
  spec lo anota (`spec.md:69`), la reserva se sacó en su primera revisión (`avance.md:18`) y Denis aceptó con eso a
  la vista. Dato posterior [C]: pasó hoy a las 16:43, con tres workers Sonnet en la cuenta personal, y el orquestador
  se mudó a la principal (`avance.md:103-112`). [C] `elegir` no sabe en qué bolsa corre quien despacha
  (`repartir:311-362`). [D] Con el mínimo de 20 % y un gasto de 17, el último lanzamiento que pasa le deja 3 puntos.
- Menores: `intent.md:15` dice «las tres cuotas» y las bolsas son cinco.

## 3. Arquitectura
- **Adecuada: sí.** [C] Cada pieza sale de una restricción: lector afuera con timer (adentro de `aislado` no se lee
  ninguna cuota, `medicion.md:7-11`), tabla en un archivo de datos («que no quede todo pegote»), `despachar` como
  único punto (REQ-9) y Orca como fuente, con el registro solo para etiquetas.
- **La más chica: no.** El exceso está en `despachar` (754 de las 1490 líneas de scripts): envuelve `terminal create`,
  `terminal wait` y `worker-start` con todas sus variantes. Es mi recomendación 2a de la consulta 1 y la dimensioné
  mal: conté el registro, no el lanzador. El arreglo 2 y los riesgos aceptados de `avance.md:163-165` son de esa
  envoltura. Alternativa que no pesé: en foco Orca ya guarda el modelo (310 de 623, `medicion.md:52`), así que foco
  pedía solo `elegir` y una etiqueta de tipo; la envoltura hacía falta solo en segundo plano. No la desharía: está
  hecha, revisada tres veces y deja un camino en vez de dos.
- **Su riesgo es otro.** [C] Es la única puerta de todo lanzamiento, en todos los proyectos, y nunca corrió de verdad
  (sin lectura real guardada, despacho real ni `metricas` real; Codex sin cuota hasta el 26/12). La skill dice «no
  lances a mano» y `test_skill.py:62` prohíbe nombrar `worker-start` en `supervisar/SKILL.md` y `segundo-plano.md`.
  [D] Si `despachar` falla por dentro, ningún orquestador lanza hasta que Denis revierta afuera.
- **Resto de la consulta 1.** Se sostienen el timer, el lugar del registro y la skill aparte. La regla de corte (5)
  usaba una «última actividad» que Orca no guarda: error mío, bien corregido en `decisiones/2-medicion.md`. Las
  reservas con `flock` son más que «descontar despachos», pero cubren lo de las 16:43; el gasto es uno solo para las
  cinco bolsas (`reparto.json`, `niveles`), así que su precisión es nominal hasta tener el primer mes.
- **Anthropic** (citas de `fuentes-anthropic.md`, no las releí): «let code pick the model» respalda la tabla en un
  script; «use a hook… instead» va contra dejar «solo con `despachar`» como texto. Vale mi umbral de la consulta 1: si
  «sin registro» pasa el 5 %, se hace cumplir con un hook.

## 4. Recomendación: seguir, con ajustes
**Frena el merge** (lo pide `plan.md:70` y `:80-81`; nada nuevo):
1. `lectura-real.json` con las cinco bolsas.
2. Un despacho real en foco por cada ejecutor disponible hoy (Claude personal y Antigravity, mirando la salida 4) y
   `metricas` sobre ese registro.
3. `plugin.sh` y `espejos.sh` con el árbol quieto.

**No frena: E22.** No está en la prueba del plan (E47 y E133), lo que cambió este intent pasa y el resto falla igual
en `main`. Va como arreglo aparte de `supervisar`, por el supervisor, con su línea en `## Cambios` (aclaración, no
criterio aflojado): en (b), decir que el worker todavía no salió; en (c), «ante esa pregunta de conflicto, Denis elige
`--out`»; en (d), que el test de rendimiento ya está en el plan, o correr E22 sin perfil; y sumar E22 a `SONNET`.
Unas seis líneas y tres corridas. Reescribir los pasos 4 y 9 como lista ordenada es otro arreglo, solo si se quiere
que Haiku pase; la guía de skills de Anthropic pide un cuerpo de menos de 500 líneas y `SKILL.md` tiene 432, con 6086
palabras.

**Necesita el OK de Denis** (cambian spec o plan aceptados); cada una por separado:
- **Piso para la bolsa propia** (REQ-5): que `elegir` exija más margen en la bolsa donde corre quien despacha, p. ej.
  el mínimo de `alto` (35 % y 10 %). Un dato en `reparto.json`, unas 15 líneas y dos tests. La recomiendo. Sin
  comprobar: que `CLAUDE_CONFIG_DIR` identifique el perfil adentro de `aislado`.
- **Salida de emergencia** (Tarea 4): si `despachar` falla por un error propio (no por cuota, pantalla ni
  `outcome_unknown`), lanzar con `worker-start` y el modelo de `repartir elegir`, y avisar. Tres líneas en
  `repartir/SKILL.md`, que el test de `:62` no mira. La recomiendo solo si se mergea antes de probar Codex; con Codex
  probado el 26/12, no hace falta.

**Replantear: no.** De lo hecho se conserva todo.
