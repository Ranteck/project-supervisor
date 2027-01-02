# 1. Cómo se reconoce una pregunta que no se mandó
Estado: aceptada · Fecha: 2026-12-24 · Firmó: Denis (con el spec, `msg_c5415d5f8b7d`)

## Contexto
El control corre al terminar cada turno del supervisor o de un orquestador y tiene que saber si el texto final
le pide algo a Denis que no está en el panel. Denis eligió que, ante la duda, llegue de más
(`msg_c26cd9a2ea65`). Los números son de `relevamiento.md`.

## Opciones
- **A. Declarar cada fin de turno** (alternativa de `hooks-comprobados.md`): sin `pregunta:`, `espera:` o cierre,
  no termina. Pros: no adivina. Contras: habría frenado el 82 % de los turnos, y el agente puede declarar
  `espera:` y preguntar igual en el texto.
- **B. Mirar el texto final.** Cada pregunta o pedido a Denis tiene que corresponder a una pregunta abierta del
  panel: el mismo texto o su `msg_…` al lado. Pros: frena cerca del 17 % (ver «Sin verificar»), no usa otro modelo y los agentes ya
  suelen citar el id. Contras: se escapa un pedido con una forma que no esté en la lista.
- **C. Que un modelo lea cada texto final** (hook `prompt`). Pros: entiende los pedidos sin «?». Contras: suma una
  consulta por turno en todas las sesiones de los dos perfiles, y dos lecturas iguales pueden dar distinto.

## Elegida y por qué
B. Es la única con el mismo resultado cada vez y un costo bajo. Lo que se le escape sale en la revisión de los siete días, y
la lista de pedidos se amplía con eso.
Pedidos que cuentan sin «?», sin distinguir mayúsculas: `decime`, `avisame`, `confirmame`, `contestame`, `respondeme`,
`necesito tu`, `necesito que`, `falta tu`, `espero tu` y `esperando tu`.
También cuentan, solo como orden al empezar una frase, un ítem de lista o lo que sigue a una coma, dos puntos o «y», y con su tilde:
`corré`, `corrélo`, `corrélos`, `ejecutá`, `abrí`, `entrá a`, `entrá en`, `tocá`, `pegá` y `hacé clic` (Denis, 2026-12-24,
`msg_b8c48455a408`, respuesta `msg_ccda57a2c97b`, a). Frenan unos 18 turnos más de 1.677; «abrí» también puede ser algo que el agente
cuenta que hizo, y en ese caso frena de más.
Sin verificar: la revisión de Fable (8.3), que desde esta cuenta no se puede consultar.
El 17 % es lo medido el 2026-12-24 con `medir.py` (al menos 250 de 1.446 turnos), antes de excluir las negaciones. Denis firmó con
«cerca del 8 %», una estimación por palabras en común.

**Precisión del 2026-12-25** (revisión de Codex, REQ-1): si las dos preguntas traen código en línea, los códigos tienen que ser iguales,
con sus marcas y mayúsculas. Si una no lo trae, se compara como antes. Vale también para lo ya contestado y lo ya frenado.
Costo aceptado: una pregunta con dos códigos, mandada conservando uno solo entre comillas invertidas, se frena de más.

**Ampliación del 2027-01-01** (Denis eligió a en `msg_5bf5638b6eb1`, respuesta `msg_6644de14e1e1`): también cuentan sin «?» `contame`, `mandame`, `fijate`
y `te necesito`; este último no cuenta con un «no» justo antes, como `necesito tu`. La medida de los siete días encontró dos pedidos
que se escaparon con esas palabras y ninguna otra forma. En esa semana habrían frenado 3 turnos más de 1.802: los dos que se escaparon
y uno de más, «b) Algo falla (contame qué)», la opción de una pregunta ya enviada. Quedan afuera `elegí`, `mirá`, `revisá` y parecidas: con ellas,
48 turnos frenados de más. Un pedido con otra forma se sigue escapando.

## Consecuencias
Un agente que hace una pregunta retórica en su texto final recibe un aviso y la reescribe. Si la revisión de los siete días
encuentra muchas escapadas, se reconsidera C solo para los turnos sin «?».

## Cómo revertirla
Sacar el control del plugin; `pregunta:`, el panel y `estado` siguen igual.

## Quién decidió
El orquestador, `run_8c36e1fb7718`; Denis la aprobó con el spec (`msg_c5415d5f8b7d`).
