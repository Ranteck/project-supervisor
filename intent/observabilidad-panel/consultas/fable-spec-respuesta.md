# Respuesta de Fable: por qué el spec no converge
Fecha: 2026-12-24 · Modelo: claude-fable-5-2 · Solo lectura; no se tocó código, spec ni intent.

## 1. Causa
El spec define la vista por referencia a `traza` (REQ-8, «los valores son los de `traza`») y `traza` nunca se
contrastó con lo que el intent nombra, en los casos que el panel muestra: trabajos abiertos, trabajos aislados y
varios trabajos con un mismo supervisor. Ese inventario no está en el relevamiento, que midió tiempos y datos
faltantes. Cada revisor, al comprobar contra datos reales, corre `traza` en otro trabajo y encuentra otra fila.

Evidencia:
- De los 10 hallazgos `importante`, 8 son «`traza`/`metricas` hoy no calcula lo que el intent nombra» (supervisor,
  «sin causa», repetidos ×2, corte en el último evento, duración de fases, terminales sin agente, qué es una fase)
  y 2 son escenarios sin THEN. Ninguno toca el intent, REQ-1/REQ-2 en su diseño, ni la vista.
- La reserva no se agotó. Dos filas que ninguna revisión levantó y una cuarta encontraría:
  - REQ-4 pide el estado de cada agente; las sesiones del orquestador no tienen estado en el modelo
    (`traza:927-942`; solo las tareas, `traza:1019`) y la tabla de participantes no tiene esa columna.
  - La duración de una sesión es de un alta a la siguiente (`traza:922-926`, `1387-1390`), con o sin telemetría:
    en `dormidas-motivo` la primera sesión figura con 9 h 30 min, que es la noche.
- Los datos contra los que se revisa no tienen el insumo principal. `traza dormidas-motivo`: 27 de 32 participantes
  «cota, sin telemetría»; `revision-por-riesgo`, 18 de 28; `hook-handoff` (anterior a `aislado`), 6 de 37. Sin
  telemetría, una sesión no aporta tiempo trabajado (`traza:1378` exige tarea) y la reacción a un mensaje es una cota
  (`traza:1305-1315`): `dormidas-motivo` da 11 h «quieto» de 15 h 33 min. Lo que se fije hoy para REQ-3 a REQ-7
  cambia cuando REQ-1 entre.
- El tope agrava y no causa: 12 REQ en 649, 649, 645 y 650 palabras. Las definiciones reales están en
  `notas/contrato-preparado.md`, que ningún revisor recibió y que tiene una regla «sin verificar».

## 2. Qué está bien y qué falla
- **Intent:** bien. «Mismos cálculos» se cumple con un solo camino de código; no pide los valores de hoy.
- **`traza` como base:** sirve. Lo lento lo resuelve el plan (caché en el worker, resolver rutas una vez) y lo de
  «en curso» son dos puntos (`traza:1183`, `traza:1199`).
- **Revisión:** los hallazgos son ciertos; falla que no hay criterio de cierre ni lista de lo ya sabido.
- **Falla el spec, en su forma:** junta tres cosas (telemetría de `aislado`, corregir qué calcula `traza`, la vista)
  y pone la semántica de datos en frases sueltas en vez de en el contrato revisado.

## 3. Qué hacer
1. **Partir.** REQ-1 y REQ-2 con su escenario salen a un spec propio y se firman ya: no tienen hallazgos abiertos.
   La vista espera a que haya trabajos aislados con tokens en `traza`. Pide enmienda (texto abajo).
2. **Inventario, una vez, antes de reescribir el spec de la vista.** Tabla en `relevamiento.md`: palabra del intent
   (fase, sesión, worker, estado, duración, bloqueado, tokens, costo, sin entregar, repetido) → qué da `traza` hoy →
   diferencia → decisión. Se corre sobre todos los abiertos y los cerrados de 7 días, con las 8 filas ya halladas y
   las 2 de arriba.
3. **La semántica va al contrato** (`decisiones/1-contrato-de-la-linea.md`), que el revisor recibe junto al spec.
   REQ-8 pasa a: «el panel muestra lo que entrega `traza --json` según el contrato; un solo cálculo, también para el
   Markdown y Langfuse».
4. **Criterio de cierre de la revisión.** `importante` es solo: algo del Resultado o las Restricciones sin REQ, dos
   REQ que se contradicen, o una fila del inventario sin decisión. Una diferencia nueva entre `traza` y los datos
   entra como fila y como test del plan, no como otra ronda. Si con eso la próxima no aprueba, se achica con Denis.

Cambios al contrato, decididos acá:
- Sesiones: `estado` es `en curso` (última alta de un trabajo abierto), `traspasada` o `terminada`. Viva, caída o
  dormida ya lo muestran los grupos del panel y no se repite.
- `duracion_s` de una sesión es su tramo entre altas y el panel la rotula así; no se presenta como trabajo.
- Supervisor: un handle conocido solo por el correo no es agente del trabajo ni suma consumo. Cuenta como consulta
  solo quien corrió en un worktree dedicado del trabajo (`traza:1051-1082`). Reemplaza a la regla que dependía de
  dónde corre su telemetría, que los aislados de hoy no tienen.
- `inicio` del trabajo es su primera alta; las fases anteriores conservan su fecha. Saca la cola previa de «sin
  causa» (hoy 50 h 46 min de 53 h en `revision-por-riesgo`).

## Propuesta de enmienda al intent (para Denis)
En `## Cambios` de `intent/observabilidad-panel/intent.md`:
«- 2026-12-24: la telemetría de `aislado` pasa a `intent/telemetria-aislado/` y va primero. Este intent queda con la
vista; su spec se escribe cuando haya trabajos aislados con tokens y costo en `traza`.»

Intent nuevo, `intent/telemetria-aislado/intent.md`. Resultado esperado: «Un trabajo en segundo plano informa tokens
y costo a `traza`, con cada ejecutor certificado. Va solo al colector local, sin prompts, respuestas ni secretos.»
Fuera de alcance: Antigravity y lo que ya corrió.

Qué pierde Denis: nada del resultado. Suma una firma y la vista llega unos días después del arreglo.
Si no quiere la enmienda: un solo spec, con los pasos 2 a 4; converge igual, pero REQ-1 espera a la vista.

## Descartado
- Cambiar la base por Langfuse u otra: contradice lo elegido y no hace falta.
- Subir el tope de palabras: el problema es dónde viven las definiciones.
- Una cuarta revisión igual a las anteriores: encontraría las dos filas de arriba.
- «Convergencia normal»: los hallazgos no bajan por agotarse, cada ronda muestrea otros trabajos.

## Sin verificar
- La regla nueva del supervisor: no la corrí; puede dejar afuera una consulta lanzada a mano en la carpeta principal.
- Que la duración de un worker (creación a fin de la tarea, `traza:977-978`) incluya espera antes del despacho.
- Telemetría de Codex dentro de `aislado`, y el panel a 390 px.
- No leí el brief de los revisores ni `metricas`; `segundo-plano.md:60` solo fija «dos rondas sin aprobado → preguntar».
- Corrí `traza` en 4 trabajos (`dormidas-motivo`, `revision-por-riesgo`, `observabilidad-panel`, `hook-handoff`) y
  `estado --json`; el resto de las cifras son de las revisiones.
