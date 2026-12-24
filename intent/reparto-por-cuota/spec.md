# Spec: reparto de workers según la cuota del momento (desde intent.md 2026-12-22)
Estado: aceptado

**Despacho:** worker, revisor o consulta lanzado por Orca. **Bolsas:** Codex, Gemini, Claude/GPT de Antigravity, Claude
personal y Claude principal.

## Requisitos
- REQ-1 MUST: el orquestador declara el tipo y si Sonnet alcanza; recibe proveedor, modelo, esfuerzo y motivo,
  fijos al lanzar. Origen: «Reparto según la cuota».
- REQ-2 MUST: ve cuánto queda por bolsa, renovación y hora de lectura. Origen: «cada bolsa por separado».
- REQ-3 MUST: las cuotas se leen fuera de `aislado`, con perfil explícito, nunca de la status line; adentro llegan
  sin credenciales ni cuentas. Origen: «perfil explícito».
- REQ-4 MUST: una lectura fallida o de más de 15 minutos es «desconocida»: se lanza, después de las que alcanzan.
  Una bajo el umbral sigue así hasta renovarse. Origen: «Si una lectura falla».
- REQ-5 MUST: entre las que se pueden lanzar (en segundo plano, solo certificados), orden: Claude
  personal si Sonnet alcanza, Codex, Gemini y Claude/GPT. La principal no se elige sola. Si quien lanza corre en Claude
  personal, esa bolsa pide 35 % de 5 h y 10 % de semana en todo nivel. Origen: «puede ser más rápido»; margen: Denis,
  2026-12-24 (`msg_18d4d5d6b23a`, a).
- REQ-6 MUST: bajo el umbral, prueba otra bolsa; después, nivel bajo si el tipo lo admite; si no, dice cuál se
  renueva primero. Origen: «cantidad de esfuerzo».
- REQ-7 MUST: un modelo fijado por Denis o una regla no se sustituye; si no alcanza, rige lo que prevé su regla o, si
  es tope, no se lanza y Denis recibe una pregunta con lo que queda y lo que gastaría. Origen: «revisar si vale la pena».
- REQ-8 MUST: un concilio recibe Codex y Antigravity; Claude personal reemplaza al que falte; con uno solo, avisa.
  Origen: REQ-1.
- REQ-9 MUST: todo despacho registra tipo, modelo, esfuerzo, duración y resultado (aceptado, con arreglo, fallido,
  cortado por cuota), sin depender del agente. Origen: «Registrar».
- REQ-10 MUST: `metricas` muestra cobertura, cortes y esperas por cuota, y duración por tipo y modelo; el primer
  mes es la base. Origen: Métrica.
- REQ-11 MUST: tabla, cuota, esfuerzo, Sonnet sin cuota y prueba de subagentes se mudan del `CLAUDE.md` global a un
  solo script o skill, que este nombra, con los cambios de REQ-4 a 8. Origen: «script aparte».

## Tipos y umbrales

| Tipo | Nivel | ¿Baja? |
| --- | --- | --- |
| arreglo con causa, concilio chico, mecánico, docs | bajo | - |
| implementar con spec, análisis, otras revisiones | medio | sí |
| sin causa, seguridad, adversario, prueba final | medio | no |
| medio que quedó corto | alto | no |
| arquitectura | fijado (REQ-7) | no |

Claude personal: Sonnet low en bajo, medium en medio; no cubre alto.

| Nivel | Mínimo libre, 5 h | Semana | Gasto medido, 5 h y semana |
| --- | --- | --- | --- |
| bajo | 15 % | 5 % | 11 y 2 (máximo, n 8) |
| medio | 20 % | 5 % | 17 y 3 (9 de cada 10, n 41) |
| alto, tope | 35 % | 10 % | 28 y 5 (Astra, n 2) |

Medido solo en Codex (`medicion.md`). Si falta una ventana, decide la otra. Se revisan con 30 despachos por nivel y OK
de Denis.

## Escenarios
- Elegir (REQ-1, 2, 5): GIVEN Claude personal con 10 % y Codex con 60 % · WHEN se pide implementar y Sonnet alcanza ·
  THEN da Codex; con 60 % ambas, Sonnet; nunca la principal.
- Margen propio (REQ-5): GIVEN Claude personal con 30 % y Codex con 60 % · WHEN lanza un orquestador que corre en la
  personal · THEN da Codex; si corre en la principal, Sonnet.
- Bajar (REQ-6): GIVEN 17 % en la única lanzable · WHEN se pide implementar · THEN da bajo; prueba final, cuándo se
  renueva.
- Leer (REQ-3, 4): GIVEN `aislado`, Gemini ilegible y Codex agotado con lectura vieja · WHEN consulta · THEN no ve
  credenciales, Gemini va última y Codex falta.
- Tope (REQ-7): GIVEN Codex con 20 % · WHEN se pide Astra · THEN Denis recibe la pregunta.
- Concilio (REQ-8): GIVEN segundo plano sin Codex certificado · WHEN se pide · THEN da Claude y avisa.
- Registrar (REQ-9, 10): GIVEN un worker en `aislado` cortado por cuota · WHEN corre `metricas` · THEN figura
  completo y nombra lo no registrado.
- Mudar (REQ-11): GIVEN el recorte · WHEN se busca cada regla · THEN aparece una vez y nada nombra la tabla vieja.

## Quién aplica
Denis: recorta el `CLAUDE.md` global, regenera las copias de Codex y Gemini e instala el lector.

## Concerns
- **Claude primero:** si se llena, se cortan los orquestadores; el margen de REQ-5 lo demora, no lo impide.
- **«99%»:** leído como «queda poca».
- **Subagentes internos:** sin registro.
