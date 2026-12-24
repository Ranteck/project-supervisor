# Spec: reparto de workers según la cuota del momento (desde intent.md 2026-12-22)
Estado: borrador

**Despacho:** worker, revisor, prueba final o consulta lanzada por Orca. **Bolsa:** cuota que se agota por
separado: Codex, Gemini, Claude/GPT de Antigravity, Claude personal y Claude principal. Datos: `medicion.md`.

## Requisitos
- REQ-1 MUST: antes de cada despacho, el orquestador declara tipo, nivel y si Sonnet alcanza, y recibe proveedor,
  modelo, esfuerzo y motivo; quedan fijos al lanzar. Origen: Resultado, «Reparto según la cuota».
- REQ-2 MUST: ve lo que queda en cada bolsa, cuándo se renueva y la hora de lectura. Origen: «cada bolsa por
  separado».
- REQ-3 MUST: las cuotas se leen afuera de `aislado`, con perfil explícito; adentro llegan sin credenciales ni
  cuentas. Origen: Restricciones, «perfil explícito».
- REQ-4 MUST: una lectura fallida o de más de 15 minutos es «desconocida» y no frena esa bolsa. Origen:
  Restricciones, «Si una lectura falla».
- REQ-5 MUST: bajo el umbral, saltea la bolsa: prueba otra del mismo nivel; después, menos esfuerzo si el tipo lo
  admite; si no hay, dice cuál se renueva primero y cuándo. Origen: «cantidad de esfuerzo».
- REQ-6 MUST: un modelo tope sigue necesitando lo que hoy lo habilita. Bajo su umbral no se lanza: Denis recibe
  una pregunta con lo que queda y lo que gastaría. Origen: «revisar si vale la pena».
- REQ-7 MUST: el orden es Claude personal si Sonnet alcanza, Codex, Gemini y Claude/GPT de Antigravity. La
  principal se muestra y no se elige sola. Origen: «puede ser más rápido», «sonnet tab».
- REQ-8 MUST: solo ofrece lo que se puede lanzar en el nivel del proyecto. Origen: «Reparto según la cuota».
- REQ-9 MUST: cada despacho registra tipo, modelo, esfuerzo, duración y resultado (aceptado, con arreglo, fallido,
  cortado por cuota), sin depender de que un agente se acuerde. Origen: «Registrar».
- REQ-10 MUST: `metricas` muestra cobertura, cortes y esperas por cuota, y duración por tipo y modelo. Origen:
  Métrica.
- REQ-11 MUST: la lógica del reparto vive en un solo lugar fuera del `CLAUDE.md` global, que lo nombra; ninguna
  regla se pierde. Origen: Restricciones, «script aparte».
- REQ-12 MAY: Denis suspende por un plazo la reserva de Claude. Origen: «llenar la cuota».

## Umbrales: qué debe quedar

| Despacho | 5 h | Semana | Base |
| --- | --- | --- | --- |
| Bajo | 15 % | 5 % | Codex: 9 de cada 10 gastan hasta 11 y 2 |
| Medio | 20 % | 5 % | Codex: 9 de cada 10, hasta 17 y 3 |
| Alto y tope | 35 % | 10 % | Codex: dos sesiones, hasta 28 y 5 |
| Claude personal, bajo o medio | 30 % | 15 % | sin medir: reserva para los orquestadores |

Antigravity usa los de Codex, sin medir. Se ajustan con el registro y el OK de Denis.

## Escenarios
### Elegir (REQ-1, 2, 5, 7, 8)
- GIVEN Codex con 10 % y Claude personal con 60 % · WHEN se pide un arreglo medio apto para Sonnet · THEN devuelve
  Sonnet, el motivo y las cinco bolsas.
- GIVEN ninguna alcanza · WHEN se pide · THEN no lanza y dice cuál se renueva primero.
- GIVEN Codex sin prueba vigente · WHEN se pide · THEN no lo ofrece.

### Leer (REQ-3, 4)
- GIVEN una sesión en `aislado` y Gemini ilegible · WHEN consulta · THEN ve porcentajes sin credenciales y Gemini
  «desconocida», lanzable.

### Topes (REQ-6, 12)
- GIVEN Codex con 20 % · WHEN se pide Astra · THEN no se lanza y Denis recibe la pregunta.
- GIVEN la reserva suspendida · WHEN vence el plazo · THEN vuelve sola.

### Registrar (REQ-9, 10)
- GIVEN un worker en `aislado` cortado por cuota · WHEN corre `metricas` · THEN aparece el corte con su modelo
  y nombra los despachos sin registro.

### Mudar (REQ-11)
- GIVEN el `CLAUDE.md` recortado · WHEN se busca una regla mudada · THEN aparece.

## Quién aplica
- **Este orquestador:** lo del repo.
- **Denis:** recorta el `CLAUDE.md` global con el texto listo, regenera las copias de Codex y Gemini e instala el
  lector de afuera.

## Concerns
- **Cortes:** hasta 1 de cada 10 despachos medios de Codex puede cortarse igual.
- **Lectores frágiles:** Codex usa un comando experimental; Claude, una consulta no documentada.
- **Simultáneos:** dos orquestadores pueden elegir la misma bolsa a la vez.
- **Subagentes internos:** sin registro.
- **Intent:** tres agregados del 2026-12-22 no figuran en `## Cambios`.
