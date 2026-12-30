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
- Resuelto: revisa todos los cierres (`msg_224433030cd0`, a). Neon recomendó lo mismo (`r_2306440a04b1`) y no reemplaza a Astra acá.
- Resuelto: integridad espera si lo que queda de Codex es del Concilio (`msg_7995e5ed7722`, a, según `run_060216e23e36`).
  `reservar` sale con 3 y la hora de renovación. No cambia el intent, REQ-12 ni el contrato. Falta su aviso de que `reservar` y
  `cerrar` están en `main`.
- Prueba de permisos de `codex exec`: corrida el 30/12 a las 15:59, resultado en `decisiones/1-contrato.md`. Queda ver en una
  corrida real, la primera del ensayo, que apagar las apps y los plugins alcanza.
- Resuelto: las fallas sembradas se repiten en cada evaluación (`msg_41b9a85aebde`, a); ya está en el intent y en REQ-17.

**Lo próximo**
1. Hecho: spec aceptado (`msg_678dd0628e01`, a).
2. Hecho: `plan.md` y `decisiones/2-registro.md`, en borrador. Esperar que Denis acepte el plan (pregunta del 30/12 en el run). Con
   su `a`: los dos pasan a aceptado, crear un paso por tarea y traspasar en `--effort medium`.
3. Las tareas 1 a 6 no dependen de otra rama. La 7 (ensayo real) necesita `reservar` y `cerrar` en `main`: ya están escritos en
   `feat/reparto-por-margen`, sin mergear.
4. Lo que propuso Antigravity: pruebas aflojadas ya las cubre `pruebas.py`; archivos fuera del plan y un test por REQ quedaron
   fuera del plan, porque el spec no los pide.
