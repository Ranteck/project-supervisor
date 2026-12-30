# Intención: revision-integridad (Codex revisa cada cierre)
Autor: Denis (borrador de una consulta) · Estado: aceptado · Fecha: 2026-12-30

## Problema
Denis quiere a Astra como «segundo criterio independiente de ingeniería» que complemente, sin reemplazar, a Claude
Code, el CI y House Rules. Ningún paso busca a propósito funciones quitadas, requisitos omitidos,
resultados simulados, errores ocultados o pruebas aflojadas.

## Resultado esperado
- Codex revisa cada cierre de intent, y cada arreglo suelto en rutas protegidas, contra los requisitos, lo aprobado y
  la evidencia, sin creerle al implementador.
- Contesta por separado si el código es correcto y si la solución sirve al objetivo original.
- Cada hallazgo trae severidad, archivo y línea, esperado y observado, evidencia e impacto, y si es confirmado o
  sospecha. Si no hay, lo informa.
- Un crítico confirmado no se integra sin el OK de Denis. Si una segunda pasada confirma el arreglo, o
  si otro agente que no implementó demuestra que es falso y Codex lo retira, solo queda informado.
- Fallida, sin cuota o incompleta no cuenta como aprobada: se reintenta o la autoriza Denis.
- Registra confirmados, falsos positivos y consumo.
- Ensayo sin frenar, seis corridas: detecta al menos 3 de 4 fallas sembradas y ningún crítico falso, o no sigue.
- Con freno, cada 20 cierres o cuatro semanas se compara con las otras revisiones: al menos 4 importantes que
  nadie más vio, hasta 20 % de falsos positivos y hasta una pregunta semanal. Si no cumple, se proponen a Denis
  ajustes con evidencia, incluso sacarla.

## Usuarios y sistemas afectados
Denis; orquestadores y workers; `freno`; `supervisar`; el `CLAUDE.md` global.

## Restricciones
- GPT-6.3 Astra High, Standard. Max, solo con autorización previa de Denis.
- ChatGPT Plus, sin otro plan ni facturación adicional sin su aprobación.
- «Bajar la carga» de Codex en los workers. El cambio de `repartir` va aparte y antes del freno.
- Solo lectura: no modifica ni mergea.
- No presupone intención ni culpa a un proveedor. Los desacuerdos se resuelven con evidencia.
- El estilo no frena.
- Sin repetir el mismo diff ni sumarle otro revisor de Codex.
- Cambia reglas: concilio y OK aparte de Denis.

## Fuera de alcance
- Revisión nativa de GitHub, GitHub Actions y protección de rama.
- Otros proyectos, hasta la primera evaluación.
- Reemplazar `/code-review`, `pr-review-toolkit` o la prueba final.

## Preguntas abiertas
Para el spec:
- Qué hacer si el diff no entra en una revisión.
- Dónde guardar el resultado sin que el implementador pueda escribirlo.
- Quién, que no haya implementado, decide que un hallazgo es falso.

## Cambios
- 2026-12-30: Denis aprobó `propuesta.md` (`msg_bbb11a1bcf0f`, a); el resto lo sumó después (ahí, «sumado»).
- 2026-12-30: Denis aceptó el intent («dale», en la sesión de consulta, `msg_f4750b717604`, a).
- 2026-12-30: un crítico falso puede cerrarse sin su OK si otro agente «lo demuestra y Codex lo retira; si no, decido yo»
  (Denis, `msg_4673b31aeb1a`, a). Contesta la tercera pregunta abierta.
