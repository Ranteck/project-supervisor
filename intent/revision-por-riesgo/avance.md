# Avance: revision-por-riesgo

## 2026-12-24 · spec, primera revisión · run run_963369fe54ed · task_a4c0ff6c3676
- Veredicto sobre `8097475`: con cambios (siete importantes, cuatro menores), todos aplicados.
- Medido con el reflog de `main`: de los 11 commits con `Fixes:`, en 8 la causa ya estaba en `main` y en 3
  entró en la misma integración (`365184f`, `b052858`, `3176a12`). La ascendencia de commits no los
  distingue porque se integra con fast-forward. El reflog es local y empieza el 2026-12-09: el plan decide
  dónde guardar qué entró en cada integración.
- Para el plan: `test_grafos.test_el_hook_no_demora_con_un_comando_colgado` falla al azar con la máquina
  cargada; `pull_request` y nunca `pull_request_target`; el token de copia fuera del alcance de los pasos.
- Codex no tiene prueba vigente de `aislado` (repetir `probar-frenos` está anotado para el 26/12): hasta
  entonces los workers son de Claude.
- `main` en `ee80478`: `test_cierre` en verde (`msg_02075d24075f`); nada fijo en rojo frena el pipeline.
- El registro de la prueba final sigue la plantilla (`<comando> → exit <n>`, uno por línea):
  `test_parser_avance_real_en_intent_archivo` lee los `avance.md` archivados y, si no, deja `main` en rojo.

## 2026-12-24 · spec, segunda revisión · run run_963369fe54ed · task_d8fa0504d7f2
- Veredicto sobre `e9ac28e`: con cambios (uno importante, dos menores), aplicados. Sin tercera pasada: el
  importante tomó la redacción que propuso el revisor.
- Para el plan: el permiso de GitHub vale por trabajo, no por paso. En trading-engine, un trabajo copia el
  repo sin claves ni historial y otro, sin permiso de lectura, instala y corre.
- Para el plan: pedir la gravedad junto al `Fixes:` cambia una regla de agentes y necesita el OK de Denis.

## 2026-12-24 · spec aceptado
- Denis lo aceptó por el panel (`msg_6e35201f1979`, a, sobre `msg_4540068e00c1`), con las dos salvedades a la
  vista: la medida del piloto y el aviso en PR de terceros.

## 2026-12-24 · plan en borrador · run run_963369fe54ed
- Consulta 8.3 a Fable 5.2 (`consultas/1-plan-respuesta.md`), aplicada entera; no contradice nada aprobado.
- Falta: recortar `plan.md` a 750 palabras, revisarlo con contexto fresco y mandar la `pregunta:` a Denis.
