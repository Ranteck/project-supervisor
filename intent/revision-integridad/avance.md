# Avance: revision-integridad

## 2026-12-30 · traspaso · sesión 4d68b074-a22e-4299-a47b-c596ff125043

**Estado.** Intent aceptado, con dos enmiendas de Denis aplicadas (`msg_4673b31aeb1a`, `msg_f0cb29a32ede` y el alcance de
`msg_c35c7ea104c0`). Spec en borrador, con la pregunta de aceptación retirada. Sin plan ni código. `main` traída en `55757c38`,
con `preguntas-de-producto` adentro.

**Decisiones**
- Contrato en `decisiones/1-contrato.md`, con Fable (8.3, `ctx_1c2635c7dfea`, `r_58c26f0e41d8`). Fable ya se usó para este caso.
- La 8.4 no aplica: Denis ya eligió la integración y no cambia un contrato público ni migra datos.
- Cuota: `repartir reservar` y `repartir cerrar`, de `run_060216e23e36`; su spec está aceptado y todavía no hay código en
  `main`. Del ensayo hay que pasarle, por corrida, puntos de 5 h y de semana antes y después, tokens, si se cortó y si había
  otra sesión de Codex. El 14/2 que usa es provisorio.
- El ensayo incluye al menos dos arreglos sueltos. Un solo intento de refutar cada crítico. Tres pasadas como máximo.

**Descartes**
- Comparar Sol con Astra en los sueltos: el intent pide Astra High y un solo revisor de Codex. Se le ofreció a Denis en la
  pestaña, sin respuesta.
- «Seis regresiones entraron por ramas sueltas» (análisis de Antigravity, `msg_6c8c49cef221`): `metricas --piloto` muestra dos;
  de las otras cuatro no se sabe el origen.

**Abierto**
- `msg_833e0fe60879`: ¿todos los cierres o solo los que tocan rutas protegidas? Detalle en `alcance-investigaciones.md`.
  Denis contestó «Pregúntale a neon, es el respaldo si no está astra» (`msg_22a409ba0aa6`): no elige opción. Consulta a Neon XHigh
  en curso (`ctx_b2c20197f5d5`), también sobre si reemplaza a Astra sin cuota, que hoy el intent no permite. Con su respuesta,
  repreguntar con `reemplaza a msg_833e0fe60879`.
- Resuelto: integridad espera si lo que queda de Codex es del Concilio (`msg_7995e5ed7722`, a, según `run_060216e23e36`).
  `reservar` sale con 3 y la hora de renovación. No cambia el intent, REQ-12 ni el contrato. Falta su aviso de que `reservar` y
  `cerrar` están en `main`.
- Prueba de permisos de `codex exec`: corrida el 30/12 a las 15:59, resultado en `decisiones/1-contrato.md`. Queda ver en una
  corrida real, la primera del ensayo, que apagar las apps y los plugins alcanza.
- Resuelto: las fallas sembradas se repiten en cada evaluación (`msg_41b9a85aebde`, a); ya está en el intent y en REQ-17.

**Lo próximo**
1. Con la respuesta del alcance: pasarla al intent (Resultado 1 y Cambios) y al spec (REQ-1), borrar
   `alcance-investigaciones.md` y volver a pedir la aceptación del spec con `reemplaza a msg_3bcd5509d16b`.
2. Con el spec aceptado, el plan. Va a `intent/revision-integridad/plan.md`. Cambiar reglas pide concilio y un OK aparte.
   Para el plan, Antigravity propuso controles sin modelo: archivos del diff contra «Archivos que cambian», pruebas
   aflojadas y un test por REQ. Hay que ver cuáles ya cubre `pruebas.py`.
