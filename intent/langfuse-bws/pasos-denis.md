# Pasos de Denis (después del merge)

Se corren en tu terminal, donde existe la función `bws`. Ninguno muestra un valor ni reinicia nada. No le
pegues valores a un agente.

## 1. Cargar en Bitwarden
En el proyecto `langfuse`, un secreto por fila, con este nombre exacto y el valor que tiene hoy en
`supervisar/langfuse/.env`:

`POSTGRES_PASSWORD`, `DATABASE_URL`, `SALT`, `ENCRYPTION_KEY`, `NEXTAUTH_SECRET`, `CLICKHOUSE_PASSWORD`,
`REDIS_AUTH`, `MINIO_ROOT_PASSWORD`, `SUPERVISAR_LANGFUSE_PUBLIC_KEY`, `SUPERVISAR_LANGFUSE_SECRET_KEY`.

Las tres claves `LANGFUSE_S3_…` no hacen falta: compose usa `MINIO_ROOT_PASSWORD`.

## 2. Comprobar que quedaron iguales
En una terminal recién abierta: una de estas claves exportada en la terminal taparía una diferencia.

```zsh
cd ~/Proyectos/project-supervisor/supervisar/langfuse
P=<id del proyecto langfuse>
a=$(docker compose config --hash '*' | sort)
b=$(bws run --project-id $P -- "docker compose --env-file /dev/null config --hash '*'" | sort)
if [ -z "$a" ] || [ -z "$b" ]; then echo 'NO SE PUDO COMPARAR'
elif [ "$a" = "$b" ]; then echo IGUALES
else echo DISTINTAS; diff <(echo "$a") <(echo "$b") | grep '^[<>]' | cut -d' ' -f2 | sort -u; fi
```
Con `DISTINTAS`, pasale al agente solo los nombres de servicio que imprime y no sigas. `NO SE PUDO COMPARAR` es que
falló Bitwarden o falta un secreto; el error de arriba dice cuál. Las dos claves de
exportación no entran en esta comparación: las prueba la primera exportación.

## 3. Guardar la credencial de la exportación
```zsh
mkdir -p -m 700 ~/.config/credstore.encrypted
bws run --project-id $P -- ': "${SUPERVISAR_LANGFUSE_PUBLIC_KEY:?}" "${SUPERVISAR_LANGFUSE_SECRET_KEY:?}"; printf "SUPERVISAR_LANGFUSE_URL=http://127.0.0.1:3000\nSUPERVISAR_LANGFUSE_PUBLIC_KEY=%s\nSUPERVISAR_LANGFUSE_SECRET_KEY=%s\n" "$SUPERVISAR_LANGFUSE_PUBLIC_KEY" "$SUPERVISAR_LANGFUSE_SECRET_KEY" | systemd-creds encrypt --user --name=langfuse-export - "$HOME/.config/credstore.encrypted/langfuse-export"' && echo GUARDADA
```
Con `GUARDADA`, avisá: el agente relanza la exportación.

## De ahí en más
Para levantar o recrear Langfuse: `bws run --project-id $P -- docker compose --env-file /dev/null up -d` en
`supervisar/langfuse`. Con `--env-file /dev/null`, si falta un secreto en Bitwarden falla en vez de usar el del `.env`.

Si algún día cambiás las dos claves de exportación: actualizalas en Bitwarden, repetí el paso 3 y avisá para relanzar
la exportación horaria; hasta entonces sigue con las anteriores.
