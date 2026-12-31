# Intención: reparto-por-margen (elegir worker por la cuota que queda)
Autor: Denis · Estado: aceptado · Fecha: 2026-12-30

## Problema
La revisión de integridad (`intent/revision-integridad/`) va a gastar la misma cuota de Codex que los workers. Denis:
«habría que bajar la carga de codecs en el uso de los workers. Refuerza el uso de los workers en función del contexto o
cuota que le queda» («codecs» es Codex). Y que lo rutinario no agote la cuota del Concilio de arquitectura.

Hoy `repartir` sigue un orden fijo, con umbrales medidos solo en Codex (`medicion.md`).

## Resultado esperado
- **Prioridad:** primero el Concilio de arquitectura (Fable en Claude personal, Astra Max en Codex), después la revisión
  de integridad y al final lo rutinario, workers incluidos.
- **Reserva por cuenta:** los workers dejan lugar para una revisión cruzada entera y, en Codex, para una de integridad,
  que no arranca si usaría la reserva del Concilio.
- **Elección:** Claude personal primero mientras quede esa reserva; si no, entre las demás según cuánto les queda y cuándo
  se renuevan. Lo decide el código y registra el motivo.
- **Sin cuota para una revisión crítica:** la hace Neon y queda registrado; si tampoco alcanza, o en una cruzada faltan los
  dos, se informa y se espera a Denis.

A las dos semanas (umbrales provisorios del orquestador):
- Codex recibe 14 % de los despachos o menos; hoy, 17 %.
- Su ventana de 5 horas está bajo 35 % el 32 % del tiempo o menos.
- Las esperas por cuota, sin arquitectura, no pasan del 3 %; hoy, 1,5 %.

## Usuarios y sistemas afectados
Denis, todo proyecto que use `repartir` y la revisión de integridad.

## Restricciones
- Cada umbral sale de lo medido en esa cuenta o va como provisorio.
- Claude personal conserva su margen propio.
- No contradice las investigaciones de Denis sobre agentes.
- Siguen igual: un modelo fijado no se sustituye, la dificultad decide si Sonnet alcanza y una lectura fallida es
  «desconocida».
- Va a `main` antes de que la revisión de integridad empiece a frenar.
- Cambia cuatro reglas de agentes (`enmienda-cuotas.md`, punto 5): concilio y OK aparte de Denis, con el texto exacto.

## Fuera de alcance
- Cambiar modelos, niveles o tipos de tarea, o la composición del Concilio.
- Sumar la cuenta principal de Claude.

## Preguntas abiertas
Ninguna: el spec resuelve la reserva, la comparación de bolsas y los concilios comunes.

## Cambios
2026-12-30, aceptados por Denis: el intent (`msg_7969e578f5a2`, a), `enmienda-cuotas.md` (`msg_89d2b54d7c1b`, a),
`enmienda-investigaciones.md` (`msg_7995e5ed7722`, a; `msg_1811b7147041`, a) y `enmienda-respaldo.md` (`msg_2421be98def9`, a).
