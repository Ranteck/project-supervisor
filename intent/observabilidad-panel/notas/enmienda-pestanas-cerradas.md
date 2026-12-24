# Enmienda propuesta: por qué está cerrada cada pestaña

Aplicada el 2026-12-24 con el OK de Denis (`msg_0fa12f22a62f`, a: solo mostrar el motivo). Origen: sus palabras en `msg_071d987e8fe9` y su elección
de sumarlo acá, como primera entrega (`msg_fdcc0747a5b4`, a).

## Texto para «Resultado esperado», al final

> Primera entrega, aparte de la línea de tiempo y sin esperar la telemetría. Denis (2026-12-24): "que me empiecen a aparecer por qué están
> las pestañas cerradas". En el panel, cada trabajo con la pestaña cerrada, pausado o no, muestra el último motivo que avisó o la pregunta
> que espera respuesta. Si no avisó ninguno, la fila lo dice; no se inventa uno.

## Texto para «Cambios»

> - 2026-12-24: se suma, como primera entrega, por qué está cerrada cada pestaña (`msg_fdcc0747a5b4`, a). Deja corto el «qué espera cada
>   trabajo lo muestra `dormidas-motivo`»: ese trabajo dejó afuera las pestañas cerradas.

## Si Denis elige b), se agrega a «Resultado esperado»

> El vigía y la guardia no avisan como caído un trabajo que se cerró con un motivo avisado.

Y en «Cambios», la misma línea termina con: «Incluye que no se avise como caído lo que se cerró con motivo».

## Por qué se recomienda a)

El aviso `espera:` se manda cada vez que un orquestador queda esperando, no al cerrar la pestaña. Un orquestador que se cae mientras espera
tiene el mismo aviso que uno cerrado a propósito: con b) y los datos de hoy, esa caída real no se avisaría. Distinguirlos pide que el
orquestador avise que cierra, o sea, cambiar las reglas de los agentes.
