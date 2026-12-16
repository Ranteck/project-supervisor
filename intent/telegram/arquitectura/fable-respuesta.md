# Respuesta de Fable a las objeciones

## 1. El resumen puede cambiar la decisión
Tiene razón: lo reproduje con `question_fields`. Mi supuesto de que un lector viejo ignora el
resumen era falso para ese caso, y mi regla de lectura («hasta la próxima clave conocida») también
lo dejaba pasar.
**Cambia:** `resumen:` es el último campo y su texto no lleva ` · ` (fila de `SKILL.md:138`). El
`estado` nuevo corta el cuerpo en el primer `resumen:` y saca `opciones` y `contexto` solo de lo
anterior: ahí el resumen no puede tocar la decisión, cumpla o no el orquestador. El plan instala
primero los lectores, incluida la copia del plugin de Orca, y después la fila de `SKILL.md`, y
prueba el caso de Astra con los dos lectores.
**Queda:** el campo opcional en el cuerpo y `summary` en el JSON. Un lector viejo solo falla si
además el orquestador viola la regla de escritura; hoy ninguna de las 455 preguntas del inbox
repite `opciones` o `contexto`.

## 2. Vínculo con el mensaje publicado
**Cambia:** el vínculo lo da el mapa `(chat, mensaje) → (proyecto, msg_id, opciones publicadas)`.
`callback_data` lleva solo acción e índice, y el texto libre vale solo como `reply_to_message` a un
mensaje del mapa. Un toque o un texto sobre una copia sin entrada no emite `reply`: esa copia se
marca vencida. Al tocar, las opciones releídas tienen que ser las publicadas. El archivo de estado
deja de ser un caché: se escribe de forma atómica tras cada publicación y, si se pierde, las copias
viejas quedan inertes y las abiertas se republican.
**Queda:** el archivo JSON, sin SQLite, y la relectura de `estado` antes del `reply`.
**Por qué:** nada acota el largo del id. El plugin acepta 110 (`fuentes.ts:500-502`) y mi 12–40
mezclaba mensajes de sistema; las preguntas miden 16. Un callback falsificado exige la cuenta de
Denis, que ya puede tocar B: lo que se gana es robustez ante un error del bot.

## 3. Quién mantiene Orca sin ventana
**Cambia:** deja de ser un supuesto y pasa a ser una prueba previa a aceptar el spec, con los dos
escenarios de Astra: si el runtime sigue accesible, si la sesión del orquestador sobrevive, si la
pregunta sigue en `questions` y si el `reply` se aplica. Hoy el runtime lo sirve la app de
escritorio (`orca status`: `app.running`) y el anfitrión de terminales es hijo suyo.
**Queda:** el bot no levanta ni gestiona Orca. `orca serve` sale con código 3 si otro Orca sirve el
perfil, así que competiría con la app. Y un runtime nuevo no trae a los orquestadores: `estado` los
da por caídos (`estado:536-557`) y retomarlos pide el OK de Denis (`SKILL.md:69-70`).
**Para Denis:** si la prueba falla, no se arregla en el bot. O la restricción se lee como «Orca
corriendo en la PC, sin su relay ni su bot», o hace falta otro intent que corra Orca sin ventana
como anfitrión de los orquestadores.

Modelo: claude-fable-5-2 · effort: max
