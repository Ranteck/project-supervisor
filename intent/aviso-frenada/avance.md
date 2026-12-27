# Avance: aviso-frenada

## 2026-12-27 · traspaso · sesión 01cb87a1-563f-4b86-914b-b84983253681

Motivo: contexto sobre el umbral, antes de escribir el spec. Nivel foco. Rama sin pushear. Sin workers, preguntas ni gates abiertos.

**Hecho:** intent aceptado por Denis (`msg_6056c3d1ca0c`, respuesta `msg_73294e243707`, a, canal panel) y relevamiento en `relevamiento.md`.

**Decidido, para contárselo a Denis en el spec:**
- El aviso escondido se guarda en el worker del plugin, no en el panel: así la barra de estado y «Te necesitan» cuentan lo mismo.
- Lo que se muestra del pedido lo arma `estado` con el tipo de herramienta y, como mucho, el nombre del programa; nunca `message` ni `toolInput`.
- `orq-?` no cambia en `estado`: la skill `supervisar` lo usa. Se cambia cómo lo muestra el panel.

**Descartado:** esconder el aviso en el panel con un dato guardado (la barra seguiría contándolo); mostrar `message` recortado (lleva el comando).

**Abierto:**
- Reproducir el punto 5 con la pestaña `prueba-permiso`; el método está al final de `relevamiento.md`.
- Fijar el plazo (propuesta: 3 minutos) y dónde va la pista «Si no ves la pestaña acá…» cuando la fila se va.
- Leer cada cuánto actualiza su reloj `RelativeTime`, antes de elegir el arreglo de «dentro de 0 s».

**Lo próximo:** cerrar lo abierto, escribir spec y plan en borrador y mandárselos juntos a Denis como `pregunta:`, con la salvedad primero: si toca el aviso y no contesta, durante el
plazo nada le muestra que la pestaña sigue frenada. Sin tocar código hasta su OK.
