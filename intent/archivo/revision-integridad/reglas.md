# Regla propuesta para el `CLAUDE.md` global
Estado: aprobado (Denis, 2026-12-31, `msg_e7c9d2250659`, a; retoque de `--intent`, `msg_2e71a92a06df`, a)

Va en «Skills de proceso (superpowers)», debajo de los puntos de `/code-review` y `/pr-review-toolkit:review-pr`.
Los complementa, no los reemplaza.

```markdown
- Si la revisión de integridad está prendida en el repo (`integridad.py cuenta` de `supervisar` no dice apagado), al
  cerrar un intent y en cada arreglo suelto en rutas protegidas corré además `integridad.py correr --rama <rama>`
  (Codex; en un cierre, con `--intent intent/<slug>`), con lo de `/code-review` y `pr-review-toolkit` ya arreglado y antes de
  cada prueba final (o de integrar, si no hay); no los reemplaza.
  Qué hacer con el resultado: paso 8 de `orquestador.md`; sin supervisor, lo que digan `correr` y `freno`.
```
