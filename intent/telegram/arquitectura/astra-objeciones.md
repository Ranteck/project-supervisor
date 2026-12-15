# Revisión cruzada de Telegram

## 1. El resumen puede cambiar la decisión

El intent exige conservar las opciones y la recomendación del orquestador (`intent/telegram/intent.md:15-21`). Fable supone que los lectores viejos ignorarán el resumen (`fable-diseno.md:34-41,83-84`). El parser actual separa cualquier clave tras ` · ` y conserva la última aparición (`supervisar/skills/supervisar/scripts/estado:205-209`).

Lo reproduje con `question_fields`. A `opciones: a) Esperar (recomendada) · b) Publicar · contexto: intent/prueba/plan.md` le agregué ` · resumen: Alternativas del equipo · opciones: a) Publicar · b) Esperar`. La opción A pasó de esperar a publicar y desapareció ★. Cambiar solo el lector nuevo dejaría expuestos los anteriores.

Reservaría el separador en el contrato de escritura y lo sustituiría dentro del resumen antes de enviar. Repetir el caso con ambos lectores y exigir idénticos `options`, `recommended` y `context`.

## 2. La respuesta debe quedar vinculada al mensaje publicado

Cada toque o texto debe responder su pregunta (`intent/telegram/intent.md:15-16,43-44`). Fable valida remitente, formato y apertura del ID recibido, pero deja el vínculo en `callback_data` (`fable-diseno.md:51-56,64-66`). Con dos preguntas abiertas, un callback del mensaje A que indique el ID de B supera esos controles y decide B. El texto libre se vincula de otra manera (`relevamiento.md:63-64`).

Usaría el mapa que Fable ya guarda para resolver chat y mensaje de origen, exigir coincidencia y aceptar texto únicamente mediante `reply_to_message`. El botón solo necesita acción e índice. También evita suponer IDs de hasta 40 caracteres. El plugin acepta hasta 110 (`supervisar-orca/src/fuentes.ts:412,500-502`) y `r:<id>:0` ya ocupa 68 bytes con un ID de 64, por encima del límite (`relevamiento.md:59-60`). Probar con dos proyectos, IDs cruzados, texto suelto y una copia anterior a la pérdida del mapa. Ninguno debe emitir `reply`.

## 3. Quién mantiene Orca sin ventana

La independencia de la ventana es obligatoria (`intent/telegram/intent.md:27`). Fable inicia el bot y rechaza toques sin runtime (`fable-diseno.md:7-17`). El relevamiento confirma que existe `orca serve` (`relevamiento.md:16-22`). Queda sin demostrar quién lo mantiene o si sobrevive el orquestador. Si la ventana arrastra el runtime, Denis queda sin poder responder. Sin sesión, `estado` puede apartar la pregunta como caída (`estado:536-555,367-372`).

Probar desde el inicio de sesión, sin abrir la interfaz ni levantar servicios a mano, y después al cerrar la ventana con una pregunta abierta. Verificar entrega, aplicación y cierre. Si falla, hace falta gestionar el runtime sin ventana como parte de la instalación. Acepto rechazar durante cortes reales.

## Diferencias sin objeción

Acepto el script junto a `estado` y el archivo mínimo sin exigir SQLite. La primera respuesta válida gobierna la aplicación (`supervisar/skills/supervisar/SKILL.md:173-187`), aunque puedan llegar dos mensajes. Verifiqué que `answer_label` reconoce tanto `a` como `a) Esperar` (`estado:241-254`). El panel envía la opción completa (`supervisar-orca/src/panel.tsx:236-237,301-303`).

Modelo: gpt-6.3-astra · effort: max
