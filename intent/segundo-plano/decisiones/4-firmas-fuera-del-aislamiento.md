# 4. Firmar desde fuera del aislamiento
Estado: aceptada · Fecha: 2026-12-20 · Firmó: Denis

## Contexto
El orquestador en segundo plano corre dentro de `aislado`, que deja `<común>/supervisar/` en solo lectura. `firma` y
`hallazgo` escriben ahí, así que ningún spec ni plan se podría firmar (`h_182961db16e7`, encontrado por los dos
revisores). Los workers corren en el mismo aislamiento: lo que se pueda escribir adentro lo puede falsificar un worker.

## Opciones
- **A. Los dos archivos escribibles adentro.** Mínima. Un worker podría agregar o truncar firmas de cualquier feature,
  incluida la aprobación del intent, que es la única decisión humana del nivel.
- **B. Los dos por `freno servir`.** Nada se escribe adentro. Le pasa a un proceso de afuera texto libre del agente
  (los hallazgos), que no se puede comprobar contra nada.
- **C. Firmas por `freno servir`, hallazgos escribibles adentro.** Un hallazgo no abre ninguna puerta.

## Elegida y por qué
C. `firma` adentro comprueba y pide `firmar` por el socket; afuera, el `firma` instalado repite las comprobaciones
sobre el commit indicado, sin entrar al worktree del agente, y agrega la línea. La cabecera la escribe el cliente
después del OK del servicio. Contrato, rutas revisadas y pruebas: `consultas/2-registros-desde-aislado-respuesta.md`.

## Consecuencias (enmienda al plan)
- Tarea 4: adentro del aislamiento, `firma intent|spec|plan` pide la firma al servicio; sin socket sale 1 sin registrar.
- Tarea 5: `freno servir` suma el verbo `firmar`; las unidades encuentran `orca`.
- Tarea 6: `supervisar/hallazgos.jsonl` se suma a lo escribible de la carpeta común; `aislado` no lanza en segundo
  plano sin el socket; `probar-frenos` suma firmar de verdad y los intentos de falsificar una firma.
- Queda abierto: un agente que busca la vía puede integrar sin firma algo no protegido (`freno integrar` no la exige)
  o fabricar en Orca la evidencia de una revisión de spec o plan; deja rastro en el run. La del intent no se fabrica.
- Sin verificar: tiempo del servicio con una tanda de cinco y la CLI de Orca desde una unidad de systemd.

## Cómo revertirla
Quitar el verbo `firmar` y el montaje, y devolver las Tareas 4, 5 y 6 a su texto anterior. El segundo plano queda sin
firmas desde el aislamiento, o sea, sin poder activarse.

## Quién decidió
Fable (8.3), sobre la consulta del orquestador, que había elegido C. Denis aprobó la
enmienda del plan el 2026-12-20 (`msg_523bd071d9e5`, a).
