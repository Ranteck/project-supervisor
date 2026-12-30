# Intención: reparto-por-margen (elegir worker por la cuota que queda)
Autor: Denis · Estado: aceptado · Fecha: 2026-12-30

## Problema
La revisión de integridad (`intent/revision-integridad/`) va a gastar la misma cuota de Codex que los workers. Denis:
«al sumar esto, habría que bajar la carga de codecs en el uso de los workers. Refuerza el uso de los workers en función
del contexto o cuota que le queda» («codecs» es Codex).

Hoy `repartir` sigue un orden fijo, aunque a otra bolsa le sobre cuota. Del 25 al 30 de diciembre, la ventana de 5
horas de Codex estuvo el 46 % del tiempo bajo el 35 % que esa revisión necesita (`medicion.md`).

## Resultado esperado
- Los workers dejan cuota de Codex libre para la revisión de integridad, en la semana y en la ventana de 5 horas.
- Entre las bolsas que pueden hacer la tarea, `repartir` elige según cuánto le queda a cada una y cuándo se renueva.
- Lo decide el código, sin gastar tokens, y registra el motivo.

Se mira a las dos semanas (umbrales del orquestador):
- Codex recibe 14 % de los despachos o menos; hoy, 17 %.
- Su ventana de 5 horas está bajo 35 % hasta el 32 % del tiempo.
- Las esperas por cuota, sin contar arquitectura, no pasan del 3 % de los despachos; hoy, 1,5 %.

## Usuarios y sistemas afectados
Denis y todo proyecto que use `repartir`; la revisión de integridad.

## Restricciones
- Cambia el orden que Denis aceptó en `intent/archivo/reparto-por-cuota/` (REQ-5): Claude personal deja de ir siempre
  primero. Conserva su margen propio.
- Siguen igual: un modelo fijado no se sustituye, la dificultad decide si Sonnet alcanza y una lectura fallida es
  «desconocida».
- Va a `main` antes de que la revisión de integridad empiece a frenar.
- Cambia reglas de agentes: concilio y OK aparte de Denis.

## Fuera de alcance
- Cambiar modelos, niveles o tipos de tarea.
- Sumar la cuenta principal de Claude.

## Preguntas abiertas
Para el spec:
- Cuánto se reserva en cada ventana y cómo se combinan para comparar bolsas.
- Si la reserva vale para los concilios, que hoy siempre incluyen a Codex.

Sin frenar: la semana de Codex se renovó cinco veces en cinco días, antes de su fecha, y no se sabe por qué. Si deja de
pasar, habrá más esperas.

## Cambios
- 2026-12-30: Denis aceptó el intent por el bot (`msg_7969e578f5a2`, a).
- 2026-12-30: enmienda propuesta, sin aceptar (`enmienda-cuotas.md`, pregunta `msg_89d2b54d7c1b`). Denis: «Gestionar las cuotas por
  proveedor y cuenta, no como una bolsa común».
