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
