# Intención: consumo de los trabajos en segundo plano
Autor: Denis · Estado: aceptado · Fecha: 2026-12-24 · Firmó: Denis

## Problema
Los trabajos en segundo plano no informan tokens ni costo: al aislarlos se cortan esos datos. Denis (2026-12-13): "Por ahí estoy
perdiendo tokens en exploraciones que no valen la pena". Sin esto, la línea de tiempo del panel casi nunca tendría consumo.

## Resultado esperado
Un trabajo en segundo plano informa tokens y costo a `traza`, con cada ejecutor certificado.

## Usuarios y sistemas afectados
Denis. El script `aislado` de `supervisar`, el colector local y `traza`, que los lee.

## Restricciones
- Los datos van solo al colector local, sin prompts, respuestas ni secretos, aunque el entorno pida otra cosa.
- `aislado` es ruta protegida: se integra con el permiso de Denis, junto con `cuenta-principal/orq` si sigue pendiente.
- Al instalarlo se repite `probar-frenos` por ejecutor, afuera, antes de lanzar otro trabajo en segundo plano.

## Fuera de alcance
- La vista en el panel (`intent/observabilidad-panel/`).
- Antigravity y lo que ya corrió.

## Preguntas abiertas
Ninguna.
