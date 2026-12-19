# 003 · README y ajustes que no dicen lo que hace el plugin
Estado: aceptado (Denis, 2026-12-19: «Fix them all») · Blocking: ninguno (sin `REQUIRES-APPROVAL`, sin `TOUCHES-DS`)
Origen: auditoría del 2026-12-19 sobre `64512c4` (criterio, «Truth» de `unslop-anything`).

## Problema y resultado
| Dónde | Hoy | Debe decir |
| --- | --- | --- |
| `supervisar-orca/README.md`, «Instalación» | «Requiere Orca 1.4.260 o posterior» | 1.4.306, como `engines` del manifiesto (subió en `3af65c4`) |
| ídem | incluye `estado`, `avisos` y `responder` | sumar `canal` (usa `canales.py`) |
| README, línea 7 | «después de tocar **Confirmar**» | **Sacar sin avisar** (`src/panel.tsx`, REQ-1 de `panel-claridad`) |
| README, tabla «Permisos» | falta `workspace:write` | agregarlo; antes, confirmar su uso en `92dbb29` (entró con «Ir a la pestaña») |
| `orca-plugin.json`, `settings` | tres ajustes sin descripción; «Solo registrar despertares» viene prendido y nada avisa que así el vigía no despierta a nadie | una `description` por ajuste (Orca la acepta: `orca plugin validate` sobre una copia) |

Descripciones propuestas:
- `thresholdMinutes`: «Minutos que espera el vigía antes de avisar.»
- `dryRun`: «Con esto prendido, el vigía anota los avisos en el registro y no los manda.»
- `botName`: «Nombre del bot de Orca que recibe las preguntas.»

## Pasos
1. Confirmar cada fila contra el código y editar el README y `orca-plugin.json`.
2. Volver a fijar `supervisar/orca-catalog.json`.

## No tocar
El valor por defecto de `dryRun` ni ningún permiso.

## Verificación
`orca plugin validate supervisar-orca`, `orca plugin check supervisar-orca --json` y, tras actualizar, mirar los tres
ajustes en **Configuración → Plugins → Supervisar**.
