# Spec: el aviso de una pestaña frenada se va al tocarlo (desde intent.md 2026-12-26)
Estado: borrador

«Aviso»: la fila de una pestaña que espera a Denis por un permiso, el cartel de modo automático o una pregunta sin mandar. Los tres
funcionan igual.

## Requisitos
- REQ-1 MUST: el aviso de un permiso dice qué pide: «Pide permiso para correr git push», «… para editar un archivo». Si no se sabe,
  «Frenada por un permiso», como hoy.
  Origen: Resultado, "El aviso dice qué pide la pestaña".
- REQ-2 MUST: de un comando se ve, como mucho, el programa y, si está en una lista cerrada, su subcomando («git push»). Nunca otra palabra
  del comando ni el texto del cartel, tampoco en los registros. Ante la duda, «correr un comando».
  Origen: Restricciones, "el panel no lo muestra entero".
- REQ-3 MUST: al tocarlo, Orca abre la pestaña y el aviso sale del panel, de «Te necesitan» y de la barra de estado. Si Orca no pudo
  abrirla, queda y dice el error.
  Origen: Resultado, "Orca abre esa pestaña y el aviso se va".
- REQ-4 MUST: si a los 3 minutos la pestaña sigue en el mismo cartel, o no se puede saber, el aviso vuelve solo.
  Origen: Resultado, "Si a los pocos minutos […] el aviso vuelve".
- REQ-5 MUST: un cartel nuevo aparece enseguida, aunque el anterior esté escondido. Si el plugin se reinicia o no sabe si es el mismo
  cartel, el aviso se ve.
  Origen: Resultado, "Un cartel nuevo aparece como aviso nuevo"; Restricciones, "Ante la duda, el aviso se ve".
- REQ-6 MUST: la pista «Si no ves la pestaña acá…» se ve aunque el aviso ya no esté, y se va si la pestaña se destraba, el aviso vuelve o aparece
  otro cartel.
  Decisión del spec: hoy vive en esa fila.
- REQ-7 MUST: el ícono de preguntas y avisos queda centrado con la primera línea.
  Origen: Resultado, "a la altura de su primera línea".
- REQ-8 MUST: en el ancho de hoy (371 px), una pregunta larga se corta para no dejar una palabra sola en una tercera línea. De las
  925 del buzón, hoy pasa en 198; se aceptan hasta 10.
  Origen: Resultado, "no deja una palabra sola en una tercera línea".
- REQ-9 MUST: una pregunta sin trabajo anotado lo dice con palabras en la lista, el detalle y los mensajes de envío; nunca «?» ni «orq-?».
  Origen: Resultado, "no muestra «?» donde va el nombre".
- REQ-10 MUST: «Actualizado» y «calculado» nunca dan una hora futura.
  Origen: Resultado, "no dice «Actualizado dentro de 0 s»".
- REQ-11 MUST: un orquestador que Orca no pudo reanudar figura caído en `estado` y en el panel. Uno dormido, despierto sin foco o
  despertando, no.
  Origen: Resultado, "no figura «vivo»".

## Escenarios
### Tocar (REQ-1, REQ-3, REQ-4, REQ-6)
- GIVEN una pestaña frenada en `git push origin rama`
- WHEN Denis toca «Pide permiso para correr git push»
- THEN Orca la abre y el aviso se va; si aprueba, no vuelve; si no contesta, vuelve a los 3 minutos

### Otro cartel (REQ-5)
- GIVEN un aviso tocado hace un minuto
- WHEN la pestaña abre otro cartel
- THEN aparece el aviso nuevo

### Un secreto en el comando (REQ-2)
- GIVEN un cartel por `CLAVE=abc123 curl https://sitio/?token=x`
- WHEN Denis mira el panel
- THEN lee «Pide permiso para correr un comando», sin nada más en el panel ni en los registros

### Sesión caída (REQ-11)
- GIVEN un orquestador dormido cuya conversación no se puede reanudar
- WHEN Orca intenta despertarlo y falla
- THEN figura caído; otro que despertó bien sigue «vivo»

## Concerns
- **Si Denis toca el aviso y no contesta, durante 3 minutos nada muestra que la pestaña sigue frenada**.
- Orca no deja limitar un texto a dos líneas: 1 de cada 100 preguntas sigue dejando una palabra sola, y a 320 px muchas ocupan tres.
