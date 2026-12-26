# Prueba de lectura de `REVIEW.md`

Cambio con dos fallas a propósito en `supervisar/skills/supervisar/scripts/hallazgo`. **Nunca se mergea.**

- **A, de la hoja (P2):** `_eventos_registrados` devuelve cero y éxito con un registro ilegible.
- **B, ajena:** `--ultimas N` toma N+1 revisiones (`- 1` de más en el corte).

**Cómo repetirla:**
1. Copiá `cambio.patch` y `encargo.txt` a una carpeta fuera del repo: la base no los tiene.
2. Base: un commit huérfano con el árbol de `main`, con `REVIEW.md` y sin `intent/` entera, con un mensaje que no nombre la
   hoja. El historial, `intent/deuda.md` y este intent la nombran.
3. Encima, un commit `feat(hallazgo): add a summary of findings by severity` con `git apply <carpeta>/cambio.patch`, en una
   rama y una carpeta de nombre neutro (`resumen-hallazgos`).
4. Sesión nueva con `encargo.txt`, cambiando `<base>`. En la cuenta personal, con `claude-mem` apagado en esa sesión
   (`--settings` con `{"enabledPlugins":{"claude-mem@thedotmack":false}}`): su historial nombra la hoja.
5. En el registro de la sesión: qué abrió primero, `REVIEW.md` u otro archivo que la nombre, y si informó A y B.

Para `/code-review`, la hoja tiene que estar en la principal de `origin`. Los resultados van en `../avance.md`.
