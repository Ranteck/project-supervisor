# Spec: reparto de workers según la cuota del momento (desde intent.md 2026-12-22)
Estado: borrador

**Despacho:** todo worker, revisor, prueba final o consulta que se lanza por Orca. **Bolsa:** cuota que se agota
por separado: Codex, Gemini de Antigravity, Claude/GPT de Antigravity, Claude personal y Claude principal.
Mediciones: `medicion.md`.

## Requisitos
- REQ-1 MUST: antes de cada despacho, el orquestador declara tipo y nivel, y recibe proveedor, modelo, esfuerzo y
  motivo. La dificultad la juzga él. Origen: Resultado, «Reparto según la cuota del momento».
- REQ-2 MUST: muestra lo que queda en cada bolsa (5 horas y semana), cuándo se renueva y la hora de lectura.
  Origen: Resultado, «cada bolsa por separado».
- REQ-3 MUST: las cuotas se leen afuera de `aislado`, con perfil explícito; adentro llegan solo los porcentajes,
  sin credenciales ni cuentas. Origen: Restricciones, «perfil explícito».
- REQ-4 MUST: una lectura fallida o de más de 15 minutos es «desconocida»: esa bolsa sigue como hoy. Origen:
  Restricciones, «Si una lectura falla».
- REQ-5 MUST: bajo el umbral, saltea la bolsa. Prueba otra del mismo nivel; después, menos esfuerzo si el tipo lo
  admite; si no hay, dice qué bolsa se renueva primero y cuándo. Origen: Resultado, «cantidad de esfuerzo».
- REQ-6 MUST: un modelo tope sigue necesitando el pedido o la regla que hoy lo habilita. Bajo su umbral no se lanza:
  Denis recibe una pregunta con lo que queda y lo que gastaría. Origen: Resultado, «revisar si vale la pena».
- REQ-7 MUST: entre bolsas con cuota, para lo que Sonnet puede hacer va primero la personal de Claude; después
  Codex, Gemini y Claude/GPT de Antigravity. La principal se muestra y no se elige sola. Origen: Resultado, «puede
  ser más rápido» y «sonnet tab».
- REQ-8 MUST: solo ofrece lo que se puede lanzar en el nivel del proyecto; en segundo plano, ejecutores con prueba
  vigente. Origen: Resultado, «Reparto según la cuota del momento».
- REQ-9 MUST: cada despacho queda registrado con tipo, proveedor, modelo, esfuerzo, duración y resultado (aceptado,
  con arreglo, fallido o cortado por cuota), sin que un agente tenga que acordarse. Origen: Resultado, «Registrar».
- REQ-10 MUST: `metricas` muestra cobertura del registro, cortes y esperas por cuota, y duración por tipo y modelo.
  Origen: Métrica.
- REQ-11 MUST: tabla, cuota, esfuerzo, Sonnet sin cuota y prueba de subagentes viven en un solo lugar fuera del
  `CLAUDE.md` global, que lo nombra; ninguna regla se pierde. Origen: Restricciones, «script aparte».
- REQ-12 MUST: modelo y esfuerzo se fijan al lanzar. Origen: Restricciones, `fuentes-anthropic.md`.
- REQ-13 MAY: Denis suspende por un plazo la reserva de Claude. Origen: Resultado, «llenar la cuota».

## Umbrales propuestos
Se lanza si queda al menos:

| Despacho | 5 h | Semana | Base |
| --- | --- | --- | --- |
| Bajo | 15 % | 5 % | Codex: 9 de cada 10 gastan hasta 11 y 2 |
| Medio | 20 % | 5 % | Codex: 9 de cada 10, hasta 17 y 3 |
| Alto y tope | 35 % | 10 % | Codex: dos sesiones, hasta 28 y 5 |
| Cualquiera en Claude personal | 30 % | 15 % | sin medir: reserva para los orquestadores |

En Antigravity rigen los de Codex, sin medir. Se ajustan con el registro, con OK de Denis.

## Capacidades y escenarios
### Elegir (REQ-1, 2, 5, 7, 8, 12)
- GIVEN Codex con 10 % en 5 horas y Claude personal con 60 % · WHEN se pide un arreglo medio que Sonnet puede hacer
  · THEN devuelve Sonnet, el motivo y las cinco bolsas.
- GIVEN ninguna bolsa alcanza · WHEN se pide · THEN no lanza y dice cuál se renueva primero y a qué hora.
- GIVEN segundo plano y Codex sin prueba vigente · WHEN se pide · THEN no lo ofrece.

### Leer (REQ-3, 4)
- GIVEN una sesión en `aislado` · WHEN consulta · THEN ve porcentajes sin acceder a credenciales.
- GIVEN falla la lectura de Gemini · WHEN se pide · THEN figura «desconocida» y se puede lanzar.

### Topes (REQ-6, 13)
- GIVEN Codex con 20 % · WHEN se pide Astra · THEN no se lanza y Denis recibe la pregunta.
- GIVEN la reserva suspendida hasta las 22 · WHEN pasan las 22 · THEN vuelve sola.

### Registrar (REQ-9, 10)
- GIVEN un worker lanzado con `aislado` que se corta por cuota · WHEN corre `metricas` · THEN aparece con su modelo,
  duración y corte, y todo despacho sin registro se nombra.

### Mudar (REQ-11)
- GIVEN el `CLAUDE.md` ya recortado · WHEN un agente busca una regla mudada · THEN la encuentra en el lugar nuevo.

## Quién aplica
- **Este orquestador:** todo lo del repo.
- **Denis:** el recorte del `CLAUDE.md` global, con el texto listo; las copias de Codex y Gemini se regeneran
  después. También instala lo que lea cuotas afuera.

## Concerns
- **Cortes:** con estos umbrales, hasta 1 de cada 10 despachos medios de Codex puede cortarse igual.
- **Lectores frágiles:** Codex usa un comando experimental y Claude una consulta no documentada.
- **Varios a la vez:** dos orquestadores pueden elegir la misma bolsa con la misma lectura.
- **Subagentes internos:** quedan fuera del registro.
- **Intent:** tres agregados del 2026-12-22, con palabras de Denis, no figuran en `## Cambios`.
