# Relevamiento: etapas del proceso habitual, el flujo y el plugin `engineering`
Fecha: 2026-12-16 · Plugin `engineering` 1.2.1 (Anthropic), leídas sus 10 skills completas.

«Fuera del producto» = está solo en el `CLAUDE.md` global o en las house rules de Denis, o en otro
plugin. Quien instale `project-supervisor` no lo recibe.

| Etapa (qué es) | Qué hace hoy el flujo | Skill de `engineering` | Veredicto |
| --- | --- | --- | --- |
| 1. Requisitos: qué se quiere y por qué | `intent.md` y `spec.md` con REQ y escenarios (`ai-native-sdlc`) | system-design §1 | Cubierto |
| 2. Diseño: cómo, y las decisiones caras de revertir | `plan.md`; consultas 8.3/8.4 fuera del producto; registros sueltos sin formato (`arquitectura.md`, `registro.md`) | architecture (ADR), system-design | **Falta un formato fijo (ADR)** |
| 3. Estrategia de pruebas: qué probar y con qué tipo de test | Tabla «Tests a escribir» REQ → test en `plan.md` | testing-strategy (pirámide, qué no testear) | Cubierto en lo esencial; la guía de tipos es un extra menor |
| 4. Construcción | Pasos del plan con workers de Orca (`supervisar` §7) y `orquestar` | — | Cubierto |
| 5. Revisión de código antes de integrar | `/code-review` y `pr-review-toolkit` antes del merge, fuera del producto | code-review | Para Denis se superpone (Claude Code ya trae `/code-review`); el producto no lo pide |
| 6. Depuración | House rule 6.3 y `superpowers:systematic-debugging`, fuera del producto | debug | Para Denis se superpone; el producto no lo pide |
| 7. Verificación final | Prueba final en carpeta limpia y revisión de cierre contra el intent (`supervisar` §8) | deploy-checklist «Pre-Deploy» | Cubierto, más estricto que el plugin |
| 8. Entrega (release) | El README describe pins y catálogos (`supervisar/README.md:166-176`); ningún paso lo pide; faltó el repin en `panel-claridad` y en `feat/project-supervisor` | deploy-checklist | **Falta checklist de entrega, con rollback** |
| 9. Documentación | README por carpeta; `technical-writer` en el perfil, fuera del flujo | documentation | Se superpone |
| 10. Operación e incidentes | Vigía (caído o quieto), Langfuse y `traza`; nada tras una falla | incident-response (SEV, comunicación, postmortem) | Severidades y comunicación no aplican a una herramienta local; un informe breve tras una falla es candidato menor |
| 11. Seguimiento del avance | `estado`, `traza` y el panel | standup | Cubierto |
| 12. Mantenimiento y deuda técnica | Nada | tech-debt (categorías, prioridad = (impacto + riesgo) × (6 − esfuerzo)) | **Falta revisión periódica** |

Búsqueda en las skills del flujo (`ai-native-sdlc`, `supervisar`, `orquestar`, `handoff-clear`,
`turno-noche`, `apagado-seguro`, `despertador-limite`, README y CLAUDE.md, 2026-12-16): sin
apariciones de rollback, revert, deuda, postmortem ni ADR. `code-review` aparece solo en
respuestas archivadas de pruebas.
