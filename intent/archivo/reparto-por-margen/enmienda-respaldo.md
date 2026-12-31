# Enmienda: Neon como respaldo del Concilio
2026-12-30 · Estado: aceptada por Denis (`msg_2421be98def9`, a) y pasada a `intent.md` y `spec.md`.

**El choque.** Hoy a las 16:21 el `CLAUDE.md` global pasó a decir (`3b313fb` en los dotfiles): «Si Fable o Astra no tiene cuota o
no está disponible, lo reemplaza Gemini 4 Neon con el mismo encargo […]. En la 8.4 reemplaza a uno solo; si faltan los dos, la
revisión cruzada queda pendiente. Registrá el reemplazo y el motivo». El intent aceptado dice: «Sin cuota para una revisión
crítica: se informa y se espera a Denis, sin bajar de modelo en silencio».

**Propuesta,** seguir la regla nueva:
- `intent.md`, Resultado esperado: «**Sin cuota para una revisión crítica:** la hace Neon y queda registrado; si tampoco alcanza,
  o en una cruzada faltan los dos, se informa y se espera a Denis».
- `spec.md`, REQ-7, se agrega: «Quien lanza usa antes el respaldo Neon de la regla de Denis; la pregunta es para cuando no
  alcanza». `repartir` sigue sin cambiar de modelo por su cuenta.
- La revisión de integridad queda igual: Astra High o esperar.

**Costo.** Neon gasta la cuota de Gemini, la misma de los workers y los adversarios. No hay ningún gasto de Neon medido, así
que no se le reserva nada: se mide desde el primer uso.

**Alternativa.** Esperar siempre: el intent queda igual y hay que corregir el `CLAUDE.md` global.
