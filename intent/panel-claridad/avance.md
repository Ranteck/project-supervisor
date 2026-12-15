# Avance: panel-claridad

## 2026-12-15 · concilio del spec · run run_c32b1dc5f516
Revisores en solo lectura sobre el spec de 3dd28e2: Codex `gpt-6.2-sol` medium
(task_c47fcea63113) y Antigravity `gemini-4-hydrogen-high` (task_501532350f47). Los dos:
aprobado con cambios. Las citas al código se comprobaron antes de aplicar.

Veredicto del concilio: aprobado con cambios, aplicados en el spec.
- Doble toque tras avanzar (Codex): REQ-9 con la opción habilitada y F3 con la siguiente en el
  mismo lugar dejan que un segundo toque conteste a otro orquestador. → REQ-2, guarda de 1 s;
  REQ-9 identifica la opción por posición.
- Borrador perdido y falso cierre (los dos): el aviso es volátil (`panel.tsx:27`, se limpia en
  `go`, `changeForm`, `changeDraft`), tiene tono `success` y una lectura con error podía parecer un
  cierre; borrar el borrador iba contra REQ-8 de RDP. → REQ-11: solo con lectura completa y sin
  envío propio; aviso `warning` que queda hasta cerrarlo, y recién ahí se borra.
- Pendientes del bot sin pregunta en la cola (los dos) y `ListItem` con `onPress` sin controles
  adentro (tipos del kit). → REQ-7.
- Título: tope de la primera oración, saltos de línea y formato; desplazamiento también para
  preguntas cortas (los dos). → REQ-5.
- Entrega incierta: separar de la falla confirmada y del timeout del pedido; "Ya resuelta" va al
  supervisor, no a la pestaña (`fuentes.ts:897-925`). → REQ-10, solo respuestas.
- Criterio de coincidencia de conflictos (Codex). → REQ-13.
- "Colapsa espacios" cambiaba espacios escritos a propósito; umbral del contador (los dos). → REQ-14.
- Error de "Volví" oculto en el plegable; el `Switch` enmienda REQ-6 de BS (Antigravity). → REQ-6
  e intent, Cambios.
- REQ-15 parecía cambiar la etiqueta del botón (Antigravity). → redacción.
- Escenarios faltantes (los dos): se sumaron los de rechazo; el escenario de 150 caracteres
  contradecía `title()` y salió.

Al plan, no al spec: el nombre accesible del grupo (`Stack` no tiene `label`; `Field` sí), la
tabla de tests por desenlace (499/500, último de la cola, umbral positivo) y `README.md:73`.

Descartados: ninguno. Riesgo anotado: el spec quedó en ~860 palabras, sobre el tope de 650.
