# Consulta de arquitectura (8.3) antes del plan de revision-por-riesgo

Solo lectura. Leé `../intent.md` y `../spec.md` (los dos aceptados por Denis: mandan) y `../avance.md`.
Código: usá `codegraph explore` y `graphify query`; `supervisar/skills/supervisar/scripts/{medidas.py,
metricas,freno,firma}`, `supervisar/skills/supervisar/assets/segundo-plano.md`, `.github/workflows/espejos.yml`.
No abras los archivos con claves de trading-engine.

Usan esto Denis, un solo desarrollador, y los agentes que orquesta. Queremos lo más chico que cumpla el spec.

## Datos comprobados
- Se integra con `merge --ff-only` desde el servicio de `freno`, y a veces con commits directos a la principal.
  Tras un fast-forward la causa siempre es ancestro del arreglo: el grafo no dice si ya había entrado.
- El reflog de `main` lo dice: antes, después y, en los merges, la rama (`merge refs/heads/<slug>/orq:
  Fast-forward`). Tiene 203 entradas desde el 2026-12-09; vence a los 90 días por defecto, es local y tiene siete
  `reset: moving to`. `gc.auto` está en 0 acá. trading-engine también lo tiene (`develop`).
- El `alta:` de cada orquestador trae rama e intent. `firmas.jsonl` dice qué intents se delegaron.
- El hook `reference-transaction` de `freno` ya ve cada cambio de la principal, en los repos donde está instalado.
- 16 commits de `main` llevan `Fixes:`. Ninguno declara gravedad. `hallazgo` usa `critico|importante|menor`.
- `medir_piloto` cuenta como «fuera de la tanda» toda `pregunta:` que no sea freno ni tanda.
- `firma` congela con asuntos que empiezan con `pregunta: regresión crítica`; con otro asunto, no.
- Copia limpia de Ubuntu 24.04, Python 3.12: 35 de 39 archivos de test pasan. Lo demás pide `bwrap`,
  `systemd-socket-activate`, Python 3.13, graphify, codegraph u Orca (`orca plugin test`, `orca/testing`).
- En GitHub Actions los permisos del token son por trabajo. trading-engine versiona tres archivos con claves.

## Decisiones
1. **De dónde sale qué entró en cada integración.**
   a) El reflog de la principal, con `gc.<ref>.reflogExpire never` puesto por `freno instalar`; un `reset` o algo
   sin entrada queda «sin resolver». (mi elección: no suma registro ni escritura en un hook crítico)
   b) Un registro nuevo escrito por `reference-transaction` en la fase `committed`.
   c) Los SHA `<previo>..<nuevo>` que cada cierre anota en `avance.md`.
2. **Cómo se declara la gravedad.** Queda en commits que no se editan y la leen varios repos.
   a) Trailer `Severity: critico|importante|menor` al lado de `Fixes:`; con varios arreglos de una regresión vale la
   más alta. (mi elección, con los valores de `hallazgo`)
   b) Un campo nuevo en `hallazgo escape`, que es local y no viaja con el commit.
   ¿Dónde va la regla? Propongo `SKILL.md` de supervisar, en «Aceptar» del paso, y no la 6.5 de house rules, que es
   pública y no sabe de `metricas`.
3. **La pregunta por una importante.** `pregunta: regresión importante: <slug> · <qué se rompió>`, con `a) volver a
   foco (recomendada)` y `b) seguir en segundo plano`, por los mismos pasos que la crítica salvo el congelamiento.
   `medir_piloto` saca de «fuera de la tanda» los asuntos `regresión crítica|importante:` y los cuenta aparte.
4. **Claves de trading-engine en el pipeline.** Un trabajo con `contents: read` copia sin `persist-credentials`,
   saca los tres archivos y `.git`, y sube el resto como artefacto; los demás trabajos, con `permissions: {}`, lo
   bajan, instalan y corren. ¿Alcanza para el REQ-9, o queda un camino a las claves? ¿Lista de lo que se saca o de
   lo que se incluye?
5. **Exclusiones en project-supervisor.** Un corredor en Python que descubre todas las pruebas, saltea las de una
   lista versionada (`id · motivo`), falla si una entrada ya no existe y escribe en el resumen de la corrida todo lo
   que no corrió, también lo que un test saltea solo. ¿Es lo más chico que cumple los REQ-7 y REQ-8?

## Qué contestar
Por cada decisión: tu elección, el motivo y qué dato la cambiaría. Marcá si falta otra decisión cara de revertir y
cualquier choque con el spec. No reescribas el plan. Máximo dos páginas, en
`intent/revision-por-riesgo/consultas/1-plan-respuesta.md` de este mismo worktree, sin commitear. Al terminar:
`orca orchestration send --to run:run_963369fe54ed --subject "respuesta de arquitectura: plan" --body "<ruta>"`.
