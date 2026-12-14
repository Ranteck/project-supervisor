# Consulta a Fable (reenvío 8.3): "Ir a la pestaña" en el detalle de un conflicto

Dato nuevo de Denis (2026-12-13 18:12, por el supervisor, `msg_36de44d2769a`): "conflict questions.
What should I do in this stuff? I only can click [Ir a la pestaña] and lead me into the tab, and
what then? Nothing happens. Ask Fable, here is the tab, to figure out any idea of how we should fix
this." Captura (detalle de `msg_ecf35103f48e`: Supervisor «a», Pestaña «anulada: ...», único botón
«Ir a la pestaña»): `/tmp/orca-paste-1797196251491-174b21a1-5699-41a1-9bbc-85805d3510e3.png`.

Tu revisión final mantuvo REQ-4 ("el detalle muestra las respuestas en desacuerdo con su origen
real cuando se conoce, e «Ir a la pestaña»; el aviso ya no dice que no se responde ahí"). Con
REQ-1, REQ-3 y REQ-7 ese caso se cierra solo o con un toque. Pregunta: ¿cambia REQ-4 o algo más
del spec (`spec.md`, HEAD `fa502bb`, 649 palabras, límite 650) con este dato? P. ej.: el orden o
peso de los botones en el conflicto, qué dice el aviso, si "Ir a la pestaña" se queda. Mi
elección: REQ-4 dice que el detalle ofrece primero responder y "Ya resuelta", e "Ir a la pestaña"
queda secundario; el aviso explica las tres salidas.

Respondé en `intent/descartar-conflictos/fable-respuesta-spec-3.md` (corto) y avisá a
`run:run_2c72f631e57a` con asunto "fable: respuesta spec 3".
