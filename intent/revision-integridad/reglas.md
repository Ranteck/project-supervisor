# Regla propuesta para el `CLAUDE.md` global
Estado: borrador

Va en «Skills de proceso (superpowers)», debajo de los puntos de `/code-review` y `/pr-review-toolkit:review-pr`.
Los complementa, no los reemplaza.

```markdown
- Si la revisión de integridad está prendida en el repo (`integridad.py cuenta` de `supervisar` no dice apagado), al
  cerrar un intent y en cada arreglo suelto en rutas protegidas corré además `integridad.py correr --rama <rama>`
  (Codex), con lo de `/code-review` y `pr-review-toolkit` ya arreglado y antes de la prueba final; no los reemplaza.
  Qué hacer con el resultado: paso 8 de `orquestador.md`; sin supervisor, lo que digan `correr` y `freno`.
```
