# Avance: preguntas de producto sin opción recomendada

## 2026-12-30 · traspaso · sesión b2f88b02-2b52-46b7-a181-5a2bb5b2fbb1

**Decisiones de Denis**
- Las de producto van sin marca aunque sean fáciles de deshacer (`msg_316b278059e0`, a). Está en el intent.
- Spec aprobado (`msg_19409354b84e`, a). Después comentó «pero dijiste que podría no servir igual»; se le repreguntó y eligió
  hacer la prueba igual (`msg_0c0e567d0523`, a).
- Plan mandado para aprobar en 90ea5709 (`msg_f4609c2bbacc`), sin respuesta al traspasar.

**Decisiones técnicas y por qué**
- Criterio angosto: con «qué quiere Denis del producto» dos lectores coincidían poco (kappa 0,27); con el del spec, 0,60.
- Base 12 de 15 (80 %). La primera cuenta daba 12 de 16 porque un mensaje con dos respuestas entraba dos veces.
- Se mide también la primera opción: con el orden sorteado, tocar siempre la primera baja la preferida sola.
- La medición va fuera de la skill pública y la corre un timer, para que Denis reciba el resultado sin mirar nada.
- No se toca `responder`: obligaría a renovar la copia y el release del plugin de Orca. Cuántas faltan lo dice el supervisor.

**Descartes**
- Orden alfabético: lo sigue decidiendo quien redacta. La preferida dentro del mensaje: puede verse antes de contestar.
- Dejar las fáciles de deshacer con recomendada: quedaban unas 6 preguntas cada dos semanas.

**Revisiones**
- Concilio del spec: Codex y Antigravity, los dos «aprobado con cambios» (`r_226bfadd9216`); lo aplicado está en el spec. El plan
  no lo revisó nadie.
- Sin comprobar: si el hook de traspaso deja pasar el script nuevo y si `aislado` deja escribir el registro. Son tests del plan.

**Lo próximo**
1. Con el plan aprobado: marcarlo aceptado, crear un paso por tarea y despachar las tres en paralelo.
2. Cuando el supervisor avise el turno en `main`: integrar `docs/relevamiento-articulos` por el freno y borrar su worktree y su
   rama. Esta rama ya la contiene.

**Al cerrar la sesión:** ningún worker activo, despertador ni proceso de fondo. Terminal term_8517c748-36fc-402b-8a89-c900d032ce3b.
