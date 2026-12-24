# Lo que llegó después de los dos diseños · segundo-plano

Los dos arquitectos reciben este mismo texto, con los diseños ya cerrados.

## Decisiones de Denis (2026-12-19)
- **Aprobación:** sigue el intent: en segundo plano, spec y plan los aprueba el orquestador (`msg_9ccce512604d`,
  a; anotado en `## Cambios` del intent). «Si Denis firma el spec» queda sin uso.
- **Dos requisitos nuevos para el spec** («Yeah», `msg_84ca745425ca`):
  1. En segundo plano, un revisor con contexto fresco tiene que aprobar cada spec y cada plan;
     nunca los aprueba el orquestador solo.
  2. El resumen de cierre empieza por las decisiones con más probabilidad de estar mal, cada una con
     cómo revertirla.

## Pruebas del aviso al celular (2026-12-19, perfil personal, Haiku)
| Desde dónde | Resultado textual de `PushNotification` |
| --- | --- |
| `claude -p` | «Mobile push not sent (Remote Control inactive).» |
| Sesión interactiva temporal, `systemd-run --user` con `script`, fuera de Orca; aviso a los 20 s | «Not sent — this terminal is active […]» |
| La misma, con aviso a los 110 s | «Terminal notification sent. Mobile push requested.» |

Entonces: un proceso de usuario puede pedir el aviso sin Orca y sin el supervisor, con una sesión
interactiva, Remote Control y un rato sin actividad (entre 20 y 110 s; umbral sin medir). Gasta una
sesión de Claude. Sin verificar: que el aviso llegue al teléfono y cómo se comporta el perfil `~/.claude`.
