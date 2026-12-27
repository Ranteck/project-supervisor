Arreglo de la revisión de código de la línea de tiempo, parte plugin (r_c4b7e41ddd18). Todo dentro de `supervisar-orca/`.
Archivos: `src/{linea.ts,linea-panel.tsx,protocol.ts}`, `test/{linea.test.ts,linea-panel.test.tsx,adversario-linea.test.ts,adversario-linea-panel.test.tsx}` y `README.md`. No toques `scripts/`: la otra mitad cambia `traza`.

Con test que falle antes, salvo donde dice cobertura:
1. Un total de tokens incompleto dice «parcial»: en el detalle, el resumen de tokens lleva «· parcial» cuando `consumo.parcial` y hay número. El costo, igual que hoy. En la línea de un agente, «parcial» va una sola vez, al final, si hay
   algún número. Un «sin datos» nunca lleva «parcial».
2. Un trabajo cerrado se recalcula si cambió desde lo guardado: la copia guarda el `estado` y el `cerrado` de la lista con que se calculó, y solo se saltea si los dos coinciden.
3. Campo nuevo `incompleto` del trabajo (contrato, «Reglas»): booleano opcional, sin él vale falso; otro tipo es `invalid_output`. Con `true`, la fila y el detalle dicen en `warning` «Orca ya no guarda los workers de este trabajo.» y no muestran
   contadores de repetidos ni sin entregar; en el detalle va antes de la lista de agentes.
4. «· sesión entera» solo en una consulta sin título (`titulo` nulo o vacío). Una tarea de consulta con título muestra su título solo.
5. `titulo` se limpia en vez de rechazar el trabajo entero: cada carácter de control pasa a espacio y se corta a 500. Un valor que no es texto ni null sigue siendo `invalid_output`. Volvé a poner el test del título de más de 500
   caracteres que sacó 058080ea..1af3dc6b (está en 08b222c4).
6. Si falla `--recientes` de un proyecto, o la comprobación de su carpeta, sus filas retenidas llevan `error` «No se pudo actualizar: es la última lectura de este proyecto.», y se va en la primera ronda buena. Así también lo dice el detalle.
7. Una excepción inesperada en la ronda no se publica como éxito: `calculado` no avanza, `lastError` es el texto general de siempre, el registro sale `error` con `unexpected_error`, y no queda un rechazo sin manejar.
8. El evento `linea.refresh` permite ubicar la falla: cada error suma `project` (el id de Orca, nunca nombre ni ruta) y, si `traza` los da en stderr, `operation`, `status` y `request_id`. Validá cada uno con un patrón acotado; lo
   que no cumple se omite. Si el id de proyecto puede contener una ruta, no lo pongas y avisá.
9. Cobertura (si uno falla, es un defecto: arreglalo y decilo):
   a. `--recientes` con `intent` `--exportar`, `intent/../x/intent.md`, o un `run` inválido: `invalid_output`, el proyecto nombrado en `Linea.error` y ninguna llamada de detalle;
   b. ronda buena y después `--recientes` con exit 1: la fila y su `trabajo` siguen;
   c. `lineReader` da 60 s a cada proceso (no el valor por defecto) y al vencer la fila dice «El cálculo tardó demasiado y se canceló.»;
   d. cada uno de los cuatro tiempos del detalle, con su etiqueta en la misma fila.
10. Textos: `protocol.ts`, comentario de `calculado` y `error`: «`calculado`: start of the last round that could list the projects, even if some failed. `error`: the Orca command is missing, the project list could not be read, or some project could
    not be read (named).» `linea.ts`, `trazaErrorCode`: que el comentario diga que mira solo la última línea de stderr. `linea.test.ts`, comentario «Wait: request() above ran immediately…»: que diga lo que pasa, sin contar el proceso. En los
    dos tests del adversario, «DEFECT PROBES» pasa a «REGRESSIONS».
11. README: la última sesión del orquestador lleva «última sesión» solo si está en curso; «sesión entera» va en una consulta sin título; el worker recalcula cada 4 minutos mientras el panel pide datos y emite `linea.changed` al terminar cada
    trabajo y al cerrar la vuelta; y lo que cambian los puntos 1, 3 y 6.

No se arregla (riesgo aceptado, no lo toques): dos intents en un mismo run (0 de 18 casos; el flujo crea un run por intent) y lista de proyectos truncada por Orca.

Verificación: en `supervisar-orca/`, `orca plugin check` y `orca plugin test` (sola, con `timeout 580`), exit 0.

Forma de trabajo: hacela vos, sin delegarla. Corré `python3 /home/denis/Proyectos/project-supervisor/supervisar/skills/supervisar/scripts/grafos` en este worktree y esperá a que termine; para ubicar código usá `codegraph explore
"<símbolos>"` antes que grep. Leé antes `intent/observabilidad-panel/decisiones/1-contrato-de-la-linea.md` y `intent/observabilidad-panel/spec.md`. Test primero, visto fallar por el motivo esperado; commits en inglés. No debilites ni borres un
test viejo. Registros sin títulos, nombres de trabajos ni de proyectos, rutas, textos de mensajes ni secretos.

Límites: solo los archivos nombrados; sin dependencias nuevas; sin tocar `intent/` ni `supervisar/orca-catalog.json`; no busques en `~/.config` ni en perfiles del navegador; suites solo con carga menor a 16 (`uptime`); sin push ni merge. Otro worker
hace la otra mitad en otro worktree: no toques sus archivos. Si algo se contradice o no alcanza, preguntá en vez de elegir. `ls` sin argumentos se cuelga en esta PC: usá `command ls`.

Entrega con `worker_done`: SHAs, comandos con su salida, qué test cubre cada punto y el motivo con que falló antes, y qué no comprobaste.
