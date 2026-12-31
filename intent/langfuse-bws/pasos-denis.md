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
```zsh
cd ~/Proyectos/project-supervisor/supervisar/langfuse
P=<id del proyecto langfuse>
a=$(docker compose config --hash '*' | sort)
b=$(bws run --project-id $P -- "docker compose --env-file /dev/null config --hash '*'" | sort)
[ -n "$a" ] && [ "$a" = "$b" ] && echo IGUALES || { echo DISTINTAS; diff <(echo "$a") <(echo "$b") | grep '^[<>]' | cut -d' ' -f2 | sort -u; }
```
Con `DISTINTAS`, pasale al agente solo los nombres de servicio que imprime y no sigas. Las dos claves de
exportación no entran en esta comparación: las prueba la primera exportación.

## 3. Guardar la credencial de la exportación
```zsh
mkdir -p ~/.config/credstore.encrypted
bws run --project-id $P -- ': "${SUPERVISAR_LANGFUSE_PUBLIC_KEY:?}" "${SUPERVISAR_LANGFUSE_SECRET_KEY:?}"; printf "SUPERVISAR_LANGFUSE_URL=http://127.0.0.1:3000\nSUPERVISAR_LANGFUSE_PUBLIC_KEY=%s\nSUPERVISAR_LANGFUSE_SECRET_KEY=%s\n" "$SUPERVISAR_LANGFUSE_PUBLIC_KEY" "$SUPERVISAR_LANGFUSE_SECRET_KEY" | systemd-creds encrypt --user --name=langfuse-export - "$HOME/.config/credstore.encrypted/langfuse-export"' && echo GUARDADA
```
Con `GUARDADA`, avisá: el agente relanza la exportación.

## De ahí en más
Para levantar o recrear Langfuse: `bws run --project-id $P -- docker compose up -d` en `supervisar/langfuse`.
