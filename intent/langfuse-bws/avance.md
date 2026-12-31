# Avance: claves de Langfuse en Bitwarden

## 2026-12-31 · traspaso · sesión 75697f02-519d-48ff-bf63-8328f3d62b68

**Hecho:** plan aprobado por Denis (`msg_a6b8752447f3`, a) y sus cinco pasos creados en `run_f6d60be99bee`. Sin código todavía.

**Decisiones:**
- Cambio chico, sin intent propio: el pedido va citado en el plan.
- La unidad recibe las dos claves de exportación en una credencial cifrada, no el token de Bitwarden: menos alcance y
  no depende de internet.
- `LoadCredentialEncrypted` con ruta absoluta: sin ella una credencial faltante no es fatal (`man systemd.exec`).
- `up` con `--env-file /dev/null`, para que un secreto que falte en Bitwarden dé error.
- El MCP de Langfuse queda afuera. Denis eligió a), no la opción de un plan aparte para sus claves.

**Comprobado con valores falsos:** la huella de `docker compose config --hash` es igual con las claves en el `.env` o en el
entorno, sin las tres `LANGFUSE_S3_…`; los comandos de `pasos-denis.md`, también con fallas.

**Sin comprobar:** `systemd-creds encrypt --user` sin permisos de administrador en esta PC. El código de systemd dice que no
los pide. Va primero en el paso 1, con un valor falso.

**Revisión del plan:** `r_add178298d28` (Gemini, aprobado con cambios), aplicada. Descartes: el escape de `$$` (claves
hexadecimales; el paso 2 lo detecta) y otras causas que invalidan la credencial (mismo arreglo). Riesgo aceptado: una
credencial con UTF-8 inválido termina en traceback.

**Para los briefs:** nadie abre el `.env`, lee ni imprime valores, corre `bws run` ni lee el entorno de los contenedores;
nada de buscar en `~/.config` ni en perfiles del navegador, ni otra vía para lo bloqueado. No se cambian contraseñas ni
`ENCRYPTION_KEY`. Repo público: sin ids de Bitwarden. Suites de a una y con carga por debajo de 16.

**Lo próximo:**
1. Paso 1, con un worker.
2. Paso 2: el cambio toca `supervisar-orca/scripts/`, que es ruta protegida; van los audits de Unslop e Impeccable, el
   release en `supervisar/orca-catalog.json`, la revisión de integridad (en ensayo) y pedir turno al supervisor para `main`.
3. Mandarle a Denis los pasos del paso 3 como `pregunta:` después del merge.
4. En el paso 4, el supervisor también relanza `supervisar-langfuse`: coordinar con él.
