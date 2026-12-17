# Diseño de Fable: menu-canales
Modelo `claude-fable-5-2`, effort `max`, 2026-12-17

## 1. Contrato
- **Opciones:** JSON nuevo con `canal` como proyección; un archivo por canal; el mismo `canal` ampliado.
- **Elección:** misma ruta: una línea con los prendidos en orden fijo (`bot telegram`) o `ninguno`; sin archivo rige `panel`. Al lado, `activacion.json` guarda por canal externo `desde` (cuándo se prendió) y `anteriores` (sí/no); si falta, `desde` es la fecha de `canal` y `anteriores`, no.
- **Motivo:** el archivo de hoy ya es válido. Un lector viejo entiende una palabra y con lo demás calla y avisa «inválido» (`bot.ts:33`, `telegram:483`); lo que escribe un `canal` viejo sigue valiendo.
- **Todo apagado:** válido; nadie avisa y el panel lo dice en una línea neutra.
- **Riesgo:** un Telegram sin reiniciar calla con varios prendidos aunque su latido siga fresco; por eso el latido lleva la versión del contrato.

## 2. Quién escribe
- **Opciones:** también el worker, con `node:fs`; solo `scripts/canal`.
- **Elección:** solo `scripts/canal`, con `flock` al leer, cambiar y escribir. El menú pide el cambio al worker, que corre su copia del script (como con `responder`) y devuelve lo que relee. `canal prender|apagar <c>` es el interruptor; `canal <c>` deja solo ese.
- **Motivo:** otro escritor en TypeScript duplicaría validación, bloqueo y activación.
- **Riesgo:** cada cambio cuesta una terminal temporal y un workspace abierto; el plan ve si el worker puede lanzarlo directo.

## 3. `panel`
- **Opciones:** sacarlo del menú; renombrarlo; dejarlo como interruptor del diálogo.
- **Elección:** prendido, el supervisor abre `AskUserQuestion`; apagado, no; haya o no otros prendidos (paso 3). El panel muestra todo; el menú lo rotula «Diálogo en la PC». El supervisor avisa una vez por cada externo prendido que no entrega.
- **Motivo:** es lo único que `panel` decide.
- **Riesgo:** con `panel` y otro prendidos, si Denis responde por el otro, el diálogo queda abierto y el supervisor no atiende hasta que lo cierre.

## 4. «¿Enviarlas todas?»
- **Opciones:** preguntar en el canal prendido; donde se prendió.
- **Elección:** donde se prendió: el menú bajo el interruptor, el supervisor en el chat, Telegram con dos botones. Atrasada: abierta, creada antes de `desde` y sin publicar en ese canal. «Sí» corre `canal prender <c> --anteriores` y llegan una vez, en el ciclo siguiente. «No»: ninguna, y no se vuelve a preguntar. Sin respuesta: ninguna; la pregunta sigue en el menú mientras queden atrasadas.
- **Motivo:** Denis está ahí; preguntar por el bot gasta un ítem que puede no confirmarse.
- **Riesgo:** en el bot, más de 12 atrasadas esperan el reinicio del chat (`bot.ts:27`).

## 5. Apagar y volver a prender
- **Opciones:** congelar las marcas; borrarlas; atarlas a la activación.
- **Elección:** avisos y reintentos valen solo para envíos hechos desde el `desde` vigente. Apagado, el conector no publica, no reintenta ni manda notas, y el panel no muestra ninguna fila suya, tampoco «Respuesta sin confirmar». Lo ya publicado y abierto se sigue respondiendo (bot: REQ-14 de `canales`; fallas, al log). Al prender, los envíos sin confirmar anteriores cuentan como no enviados y lo cerrado mientras tanto se olvida sin mensajes al bot.
- **Motivo:** no depende de que el worker haya visto el apagado.
- **Riesgo:** una respuesta por el bot que no llegó pierde su fila; la pregunta sigue abierta.

## 6. Menú
- **Opciones:** `Collapsible`; `Tabs`; ajustes de Orca; `IconButton` `more`.
- **Elección:** `IconButton` `more` junto a «Actualizar» abre un bloque: «Canales» (tres `Switch`, la entrega de cada prendido y la pregunta del punto 4) y «Acciones», hoy solo «Reiniciar chat del bot» (reemplaza a «Bot del celular»).
- **Motivo:** Orca no da menú flotante ni acciones en la cabecera del panel; un botón nuevo es otra entrada en «Acciones».
- **Riesgo:** empuja la lista en un panel angosto.

## 7. Respuesta por un canal
- **Opciones:** avisarse entre conectores; que cada uno relea `estado`.
- **Elección:** `estado` es la única verdad. En su ciclo, el panel la quita, Telegram edita a «Pregunta respondida» (también apagado: no notifica) y el bot prendido cierra su ítem. El diálogo no se cierra solo: el supervisor verifica antes de responder.
- **Motivo:** ya es el punto 4 del contrato.
- **Riesgo:** con bot y otro prendidos, cada respuesta ajena cuesta un cierre en el bot.

## Requisitos propuestos
- REQ-1: el botón de tres puntos abre un interruptor por canal con el estado guardado; cambiarlo vale para todos los proyectos y perfiles; si falla, vuelve a su valor y lo dice.
- REQ-2: «prendé/apagá X» en el chat o `/canal` cambia solo X; «usá X» deja solo X; el menú lo muestra al abrirlo.
- REQ-3: una pregunta nueva avisa solo por los prendidos; el diálogo se abre solo con `panel` prendido; con todo apagado nadie avisa y el panel muestra todo.
- REQ-4: al prender un canal llegan solo las creadas desde entonces; las anteriores, una vez, solo si Denis responde «sí».
- REQ-5: un canal apagado no recibe envíos ni reintentos y el panel no muestra avisos suyos; al reactivarlo no reaparece ninguno.
- REQ-6: una respuesta por cualquier canal desaparece de los otros prendidos en su ciclo siguiente.
- REQ-7: tras actualizar nada se reenvía; un componente viejo nunca avisa por un canal apagado, y Telegram sin reiniciar figura «no entrega».
- REQ-8: los README describen los interruptores; el punto 5 del contrato rige solo para canales prendidos.
