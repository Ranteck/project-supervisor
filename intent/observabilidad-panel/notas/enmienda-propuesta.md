# Enmienda propuesta, a la espera de Denis
Nada de esto está aplicado. Si Denis elige a), se aplican los dos textos tal cual.

## 1. Línea para `## Cambios` de `intent/observabilidad-panel/intent.md`
- 2026-12-24: la telemetría de `aislado` pasa a `intent/telemetria-aislado/` y va primero. Este intent queda con la vista; su spec se
  escribe cuando haya trabajos aislados con tokens y costo en `traza`. Reemplaza el «acá» de `msg_351cd74493cb`.

## 2. `intent/telemetria-aislado/intent.md`

# Intención: consumo de los trabajos en segundo plano
Autor: Denis · Estado: borrador · Fecha: 2026-12-24

### Problema
Los trabajos en segundo plano no informan tokens ni costo: al aislarlos se cortan esos datos. Denis (2026-12-13): "Por ahí estoy
perdiendo tokens en exploraciones que no valen la pena". Sin esto, la línea de tiempo del panel casi nunca tendría consumo.

### Resultado esperado
Un trabajo en segundo plano informa tokens y costo a `traza`, con cada ejecutor certificado.

### Usuarios y sistemas afectados
Denis. El script `aislado` de `supervisar`, el colector local y `traza`, que los lee.

### Restricciones
- Los datos van solo al colector local, sin prompts, respuestas ni secretos, aunque el entorno pida otra cosa.
- `aislado` es ruta protegida: se integra con el permiso de Denis, junto con `cuenta-principal/orq` si sigue pendiente.
- Al instalarlo se repite `probar-frenos` por ejecutor, afuera, antes de lanzar otro trabajo en segundo plano.

### Fuera de alcance
- La vista en el panel (`intent/observabilidad-panel/`).
- Antigravity y lo que ya corrió.

### Preguntas abiertas
Ninguna.
