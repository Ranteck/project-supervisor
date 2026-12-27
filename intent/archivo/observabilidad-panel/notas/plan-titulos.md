# Plan: aire en el recuadro y nombre del proyecto distinto de sus preguntas
Estado: aceptado, b) Preguntas en letra más chica · Firmó: Denis (`msg_7f03d6eff20a`, respuesta `msg_6dbad793c77e`) · 2026-12-26 · imagen: `comparacion-titulos.png` (réplica con las medidas del código de Orca, no el panel real)

Pide Denis: «el borde esta casi sobre el titulo» y «las preguntas tienen el mismo nivel del tamaño de letra que el nombre del proyecto, eso se confunde».

**Medido en el código de Orca:** el título de `Collapsible` y el `Text` de la pregunta son los dos de 14 px (grosor 500 y 400), y el de `Collapsible` no admite otro tamaño. El recuadro tiene 4 px a los costados y 12 arriba.

**Cambios en `supervisar-orca/src/panel.tsx`:**
1. Recuadro, en a) y en b): `paddingX="md"` (12 px) y `paddingY="lg"` (16 px). El relleno `muted` ya está en `3c59ec0f`.
2. Según lo que elija Denis:
   - a) el nombre del proyecto pasa a `Heading level={1}` (16 px, grosor 600), y el plegable de abajo dice «N pendiente(s)»: cuenta preguntas, conflictos y avisos de pestaña, como hoy. Suma unos 24 px de alto por proyecto.
   - b) la pregunta, el trabajo y la hora pasan a 12 px (`size="xs"`). Al implementar se sumaron los avisos de pestaña, que van en la misma lista: a 14 px quedaban más grandes que las preguntas.

**Cambia el spec (REQ-12):** «se leen enteros a 371 y 320 px» pasa a «a 371 px». Por debajo de unos 340 px, «te toca N» de «Dormida» se corta con puntos suspensivos. En la réplica, a 320 px ya le faltan 3 px con lo instalado. Alternativa descartada: 8 px a los costados corta desde unos 331 px y casi no suma aire.

**Orden:** tests primero (espacios del recuadro; nombre y plegable, o tamaño), que fallen; el arreglo; con a), los tests que buscan el plegable como «proyecto · N» pasan a buscarlo dentro del proyecto, sin aflojar lo que comprueban; README si nombra el título; release en `orca-catalog.json`; Impeccable, Unslop y Unslop Anything sobre ese commit; `orca plugin check` y la suite completa con carga menor a 16; SHA al supervisor, que lo une con «Sin arrancar».

**No cambia:** qué entra en cada grupo, el contador, el plegado que se recuerda ni cómo se contesta (REQ-9).
