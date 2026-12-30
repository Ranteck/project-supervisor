# Texto propuesto (borrador, sin aplicar)

Punto de partida para el spec, sobre `main` en `d5c74960`. Hoy project-supervisor está en foco, donde rige
`SKILL.md`; `segundo-plano.md` solo vale para features delegadas. Por eso hacen falta los dos cambios.

## 1. `supervisar/skills/supervisar/SKILL.md`, «Formato de una pregunta», debajo de la tabla

> Si la pregunta es sobre qué quiere Denis del producto (qué hace, para quién, qué se ve) y no hay una respuesta
> técnica mejor, no marques ninguna opción: poné en cada una su mejor argumento y ordenalas alfabéticamente. Si te
> pregunta qué harías, decíselo.

## 2. `supervisar/skills/supervisar/assets/segundo-plano.md`, paso 1

Hoy:

> `opciones: a) … (recomendada) · b) … · contexto: intent/<slug>/intent.md · tanda: <slug>@<huella12> <k>/<n>`.

Se agrega a continuación:

> Las de producto van sin marca («Formato de una pregunta» de `SKILL.md`).

## Qué no hace falta tocar

`responder --recomendadas` contesta solo las que traen marca, así que las de producto quedan abiertas hasta que
Denis las conteste. Ya lo cubre `test_tanda_recomendadas_solo_contesta_abiertas_elegibles_de_esa_tanda`
(`supervisar/tests/test_responder.py`).
