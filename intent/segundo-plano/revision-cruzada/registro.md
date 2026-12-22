# Registro de la revisión cruzada (8.4) · segundo-plano

- **Arquitecto principal:** Fable, `claude-fable-5-2`, effort `max` → `diseno-fable.md`, `respuesta-fable.md`.
- **Segundo arquitecto:** Astra, `gpt-6.3-astra` en Codex, effort `max` → `diseno-astra.md`, `objeciones-astra.md`.
- **Estado:** completa. Diseños independientes, tres objeciones y una respuesta, el 2026-12-19. Los
  dos recibieron `despues-de-los-disenos.md` con los diseños ya escritos.

## Objeciones
| Objeción de Astra | Respuesta de Fable |
| --- | --- |
| El freno tiene que alcanzar a cada ejecutor antes del efecto | Aceptada: credenciales fuera del alcance de los agentes, ejecutor habilitado solo tras la prueba, OK atado a destino y diff |
| La aprobación tiene que valer para la versión exacta, con veredicto | Aceptada: ruta propia sin las skills de superpowers; sin firmante o veredicto no se avanza |
| El aviso no puede depender de relanzar al supervisor | Aceptada: la guardia avisa sola y no relanza |

Matiz que queda: no se promete detectar un efecto «justo antes» dentro de un script; por eso el
límite es el acceso a las credenciales.

## Alternativas descartadas
- Nivel en `~/.config/supervisar/niveles.toml` (Fable) → `<git-common-dir>/supervisar/nivel` (Astra).
- Una sola pregunta con un archivo `tanda.md` (Fable) → varias `pregunta:` en una tanda cerrada (Astra).
- Guardia que relanza al supervisor (Fable) → guardia que solo avisa (Astra).
- Aviso con `claude -p` o tarea en la nube: el primero no manda push sin Remote Control (probado);
  la segunda no ve el estado de la PC.

## Desacuerdos
Ninguno entre los arquitectos.

## Queda para Denis
- El texto de la enmienda de `AI-NATIVE-SDLC.md` y del `CLAUDE.md` global.
- Si un ejecutor no pasa la prueba en trading-engine: resolverlo antes o empezar el
  piloto solo con project-supervisor.
- Si el push no llega al teléfono: aceptar ese caso sin cubrir afuera.
