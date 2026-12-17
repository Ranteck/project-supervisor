# Respuesta de Fable a las objeciones de Astra
Modelo `claude-fable-5-2`, effort `max`, 2026-12-17

Acepto las tres. Verifiqué en el código lo que citan; no repetí la corrida de `proyectar`.

## 1. Atrasadas de Telegram al apagar el bot
- **Comprobado:** `telegram:483-487` acepta `telegram\n` y `:610-629` publica toda abierta sin mirar activaciones. Mi línea ampliada deja `telegram\n` al apagar el bot, y un servicio sin reiniciar manda las anteriores sin el «Sí».
- **Cambia:** adopto el punto 1 de Astra. `canales.json` es la verdad; sin él rige la palabra de `canal`; al primer cambio el script la importa y deja `panel\n`. Caen la línea ampliada y `activacion.json`. Entra su prueba de cero envíos con el lector anterior.
- **Costos:** lo que escriba después un `canal` viejo no vale (se avisa), y un supervisor con la skill vieja abre el diálogo aunque `panel` esté apagado.
- **Alternativa descartada:** el JSON en el mismo `canal`. Los viejos callan todos, también ese supervisor, pero muestran «inválido», y Denis pidió esto para que el panel deje de tirarle errores.
- **Se queda:** el latido con la versión del contrato: sin él, un Telegram sin reiniciar queda mudo y figura entregando.
- **No adopto** la verificación conjunta antes de habilitar el menú: con `canal` en `panel` un bot o Telegram viejo no envía, y el plugin no ve la versión de la skill de cada perfil.

## 2. El «Sí» pertenece a una activación
- **Comprobado:** mi «Sí» era `canal prender <c> --anteriores`. Si Denis apagó el canal antes del toque, lo vuelve a prender y manda todo; un botón viejo de Telegram libera las atrasadas de otra activación; y un sí/no no distingue «No» de sin respuesta.
- **Cambia:** la decisión va en `canales.json`, por activación: identificador, instante y `anteriores` pendiente, sí o no. Confirmar es otra orden (`canal anteriores <c> <id> si|no`): vale solo si esa activación sigue vigente y pendiente, y nunca prende nada; si no, responde que venció. «No» queda guardado: no se vuelve a preguntar, tampoco tras reiniciar. Entran sus dos pruebas.
- **Se queda:** preguntar donde se prendió, el corte por `created_at` y que sin respuesta no se manda ninguna.

## 3. Envío sin confirmar en camino
- **Comprobado:** la marca se guarda antes del envío (`bot-worker.ts:613-625`), cada encargo crea un ítem (`bot.ts:141`) y el relé vincula uno por pregunta y lee solo su respuesta (`bot.ts:64-68`, `bot-worker.ts:444`). Mi «cuentan como no enviados» más un «Sí» manda otro encargo; si el primero llega después hay dos ítems y la respuesta en uno no se lee. Con el bot en pausa sería lo habitual si Orca entrega los encargos al reanudarlo (no lo verifiqué).
- **Cambia:** un envío incierto de una activación anterior conserva marca y chat para conciliar, no muestra aviso y queda fuera del reenvío del «Sí»; si su ítem aparece, se vincula y se responde ahí.
- **Se queda:** avisos y reintentos valen solo para la activación vigente, y lo cerrado mientras tanto se olvida sin mensajes al bot.

## Queda abierto
- **Para Denis:** si aquel ítem nunca aparece, la pregunta no llega al bot aunque dijo «Sí». Propongo que el menú lo diga en una línea («N no se reenviaron: envío anterior sin confirmar») con el «Reintentar» de hoy: callarlo esconde un envío fallido de un canal prendido. Es el único aviso anterior que volvería.
- **Con Astra (menor):** exige la revisión vista para los cambios del panel; yo no: `prender|apagar` fija un valor bajo `flock` y repetirlo no cambia nada. Y la verificación conjunta del punto 1.
- En lo demás los diseños coinciden.
