# Spec: reparto de workers según la cuota del momento (desde intent.md 2026-12-22)
Estado: borrador

**Despacho:** todo worker, revisor o consulta lanzado por Orca. **Bolsa:** cuota que se agota por separado: Codex,
Gemini, Claude/GPT de Antigravity, Claude personal y Claude principal. Datos: `medicion.md`.

## Requisitos
- REQ-1 MUST: el orquestador declara el tipo y si Sonnet alcanza; recibe proveedor, modelo, esfuerzo y motivo,
  fijos al lanzar. Origen: «Reparto según la cuota».
- REQ-2 MUST: ve qué queda por bolsa, su renovación y la hora de lectura. Origen: «cada bolsa por separado».
- REQ-3 MUST: las cuotas se leen fuera de `aislado`, con perfil explícito; adentro llegan sin credenciales ni
  cuentas. Origen: «perfil explícito».
- REQ-4 MUST: una lectura fallida o de más de 15 minutos es «desconocida»: se lanza, después de las que alcanzan.
  Una agotada sigue así hasta renovarse. Origen: «Si una lectura falla».
- REQ-5 MUST: entre las lanzables en foco o segundo plano, el orden es Claude personal si Sonnet alcanza, Codex,
  Gemini y Claude/GPT. La principal no se elige sola. Origen: «puede ser más rápido», «sonnet tab».
- REQ-6 MUST: bajo el umbral, prueba otra bolsa; después, el nivel bajo si el tipo lo admite; si no, dice cuál
  se renueva primero. Origen: «cantidad de esfuerzo».
- REQ-7 MUST: un modelo fijado por Denis o una regla no se sustituye. Si es tope y no alcanza o se desconoce,
  no se lanza y Denis recibe una pregunta con lo que queda y lo que gastaría. Origen: «revisar si
  vale la pena».
- REQ-8 MUST: un concilio recibe dos proveedores distintos o el aviso de que hay uno solo. Origen: ídem REQ-1.
- REQ-9 MUST: todo despacho registra tipo, modelo, esfuerzo, duración y resultado (aceptado, con arreglo, fallido,
  cortado por cuota), sin depender del agente. Origen: «Registrar», «100 %».
- REQ-10 MUST: `metricas` muestra cobertura, cortes y esperas por cuota, y duración por tipo y modelo. El primer mes
  es la base. Origen: Métrica.
- REQ-11 MUST: tabla por tipo, cuota, esfuerzo, Sonnet sin cuota y prueba de subagentes se mudan enteras del
  `CLAUDE.md` global a un solo lugar, que este nombra. Origen: «script aparte».

## Tipos y umbrales

| Tipo | Nivel | ¿Baja? |
| --- | --- | --- |
| arreglo con causa, concilio chico | bajo | - |
| implementar con spec, otras revisiones | medio | sí |
| sin causa, seguridad, adversario, prueba final | medio | no |
| lo que en medio se quedó corto | alto | no |

| Nivel | Queda en 5 h | En la semana | Base |
| --- | --- | --- | --- |
| bajo | 15 % | 5 % | máximo (n 8): 11 y 2 |
| medio | 20 % | 5 % | 9 de cada 10 (n 41): 17 y 3 |
| alto, tope | 35 % | 10 % | supuesto; Astra (n 2): 28 y 5 |

Medido solo en Codex. Si falta una ventana, decide la otra. Se revisan a los 30 despachos por nivel, con OK de Denis.

## Escenarios
- Elegir (REQ-1, 2, 5): GIVEN Claude personal con 10 % y Codex con 60 % · WHEN se pide implementar · THEN da Codex, con
  motivo; con 60 % en ambas, Sonnet; si solo alcanza la principal, no la da.
- Bajar (REQ-6): GIVEN 17 % en la única lanzable · WHEN se pide implementar · THEN da nivel bajo; prueba final, cuándo se
  renueva.
- Leer (REQ-3, 4): GIVEN `aislado`, Gemini ilegible y Codex agotado con lectura vieja · WHEN consulta · THEN no ve
  credenciales, Gemini va última y Codex no aparece.
- Tope (REQ-7): GIVEN Codex con 20 % · WHEN se pide Astra · THEN Denis recibe la pregunta.
- Concilio (REQ-8): GIVEN segundo plano y Codex sin prueba vigente · WHEN se pide · THEN da Claude y avisa.
- Registrar (REQ-9, 10): GIVEN un worker en `aislado` cortado por cuota · WHEN corre `metricas` · THEN figura completo
  y se nombra lo que no tiene registro.
- Mudar (REQ-11): GIVEN el recorte · WHEN se busca cada regla mudada · THEN aparece una vez y nada nombra la tabla vieja.

## Quién aplica
Denis recorta el `CLAUDE.md` global, con el texto listo, e instala el lector de afuera; el resto, este orquestador.

## Concerns
- **Claude primero:** si se llena, se cortan los orquestadores.
- **Simultáneos:** gastan la misma bolsa.
- **«Si me queda 99%»:** leído como «queda poca».
- **Subagentes internos:** sin registro.
