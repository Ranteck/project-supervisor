# Intención: el aviso de una pestaña frenada se va al tocarlo
Autor: Denis · Estado: aceptado · Fecha: 2026-12-26 · Firmó: Denis (`msg_73294e243707`)

## Problema
Denis (2026-12-26): «Me viene apareciendo esa pregunta que dice frenada por tal cosa, el puntito con el signo de interrogación, que la
mayoría de veces es por un permiso, pero una vez que hice clic no desaparece. Estaría bueno que si lo haga, como las preguntas.»

El aviso tampoco dice qué pide la pestaña. Además, el panel tiene detalles que confunden: «fijate que el ? quedo en un escalon abajo, es
raro o no?».

## Resultado esperado
Denis eligió (`msg_973f9cbb31d3`): «El aviso dice qué pide, al tocarlo te lleva a la pestaña y se va, y vuelve si a los pocos minutos sigue
frenada».

- El aviso dice qué pide la pestaña.
- Al tocarlo, Orca abre esa pestaña y el aviso se va del panel y de la cuenta «Te necesitan».
- Si a los pocos minutos la pestaña sigue en el mismo cartel, el aviso vuelve. Un cartel nuevo aparece como aviso nuevo.

En la misma entrega (`msg_a40817b18d40` y `msg_a2fd03d68cb7`):
- el ícono de cada pregunta queda a la altura de su primera línea;
- una pregunta larga no deja una palabra sola en una tercera línea;
- una pregunta sin trabajo anotado no muestra «?» donde va el nombre;
- la cabecera no dice «Actualizado dentro de 0 s»;
- un orquestador cuya sesión se cayó y Orca no pudo reanudar no figura «vivo».

## Usuarios y sistemas afectados
Denis, en Orca. El plugin `supervisar-orca` (panel) y el script `estado` de `supervisar`, con su copia en el plugin.

## Restricciones
- Lo que pide la pestaña puede llevar secretos: el panel no lo muestra entero.
- Ante la duda, el aviso se ve: una pestaña frenada no puede quedar escondida para siempre.
- La caída del orquestador se reproduce antes de arreglarla.
- Una sola entrega, con tests, captura real antes y después, y los audits de Unslop, Unslop Anything e Impeccable.

## Fuera de alcance
- Botones Sí y No en el panel para contestar el permiso (`msg_973f9cbb31d3`).
- Retomar solo a un orquestador caído.

## Preguntas abiertas
- Cuántos minutos son «pocos minutos»: se fija en el spec.
- Qué parte del pedido se puede mostrar sin exponer secretos: se fija en el spec, mirando qué datos da Orca.

## Cambios
