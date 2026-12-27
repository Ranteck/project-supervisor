Arreglo de la Tarea 5: lo que encontraron la revisión, los audits y el adversario en la sección «Línea de tiempo».
Archivos: `supervisar-orca/src/{linea-panel.tsx,linea.ts,panel.tsx,panel.check.ts}`, `supervisar/skills/supervisar/scripts/traza` y su copia idéntica en `supervisar-orca/scripts/traza`, sus tests, los tres del adversario y `supervisar-orca/README.md`.

Con test que falle antes, cada uno:
1. Con `data.error` y sin filas: solo el aviso. Ni «No hay trabajos en curso…», ni «Calculado hace…», ni «· 0» en el título. Con `data.error` y filas, las filas y la hora siguen.
2. El aviso de `data.error` dice la frase una sola vez: el texto va como título del `Callout`, sin cuerpo.
3. Si el panel se cierra a mitad de un pedido, al volver a montarlo la sección pide de nuevo: `lineLoading` se limpia al abortar y, si la sección había quedado abierta, `setupLine` pide.
4. «bloqueado …» no se corta nunca: sin `truncate` en `StateLine`. Tampoco en el título de un agente ni en el nombre de una fila sin datos. El nombre de una fila que abre el detalle sigue con `truncate`.
5. «aproximada» va en «Trabajando» del detalle (`tiempos.aproximado` marca el trabajo estimado), no en la duración total. La del agente queda igual.
6. Un costo `null` dice «sin datos», sin «parcial». «parcial» acompaña solo a un número.
7. Una fase «pendiente» o «no aplica» no muestra duración ni «sin datos». Una «aceptada» o «en curso» con duración `null` sigue diciendo «sin datos».
8. `formatDuration(59.6)` da «1 min» y 999.500 tokens, «1 M».
9. Un error de una fila que conserva su `trabajo` va en `warning`, como en el detalle; sin `trabajo`, en `danger`.
10. Si falla el pedido y ya había filas, el aviso suma «Mostrando la última lectura.», como en `panel.tsx`.
11. Un `titulo` vacío cuenta como sin título.

Sin test propio:
12. El nombre del trabajo en `LineDetail` va en `Heading level={1}`; «Fases» y «Agentes» quedan en 2.
13. Sacá los tres escenarios `linea-*` de `panel.check.ts`: la sección arranca plegada y `check` no la abre, así que no la dibujan. La cubren los tests con `ui.warnings` y `ui.errors`: sumá ahí un caso con
    nombres y títulos largos, dos proyectos y las dos insignias juntas.
14. README: sumá «abandonado hace…»; aclarar que una fila con error conserva su último cálculo si ya tenía uno; decir que «última sesión» y «sesión entera» van en el nombre, y «entre altas», junto a
    la duración del orquestador; que «aproximada» marca el tiempo trabajando o la duración de un agente sin telemetría.

## Del adversario
La rama trae sus tests (`supervisar/tests/test_adversario_linea.py`, `supervisar-orca/test/adversario-linea.test.ts` y `adversario-linea-panel.test.tsx`), 16 en rojo. Son la prueba de cada punto: no los edites, salvo los
cuatro de «No se arregla».

`traza` (después, copiarla igual a `supervisar-orca/scripts/traza` y correr `tests/supervisar-orca-copia.sh`):
15. Un `cierre:` solo cuenta si es posterior al alta del trabajo, con el mismo criterio que `listar_recientes`.
16. `_cargar_telemetria`: un `OSError` a mitad de un archivo da `TrazaError` `telemetry_read_failed`, como al abrirlo. Una línea con bytes o fecha ilegibles se cuenta en `lineas_invalidas` y se sigue con las demás.
17. `_fases_git` fija los prefijos en el propio comando de git: ni `diff.noprefix` ni `diff.mnemonicPrefix` cambian el resultado.

Plugin:
18. Si falla la lectura de los proyectos, `calculado` conserva el valor anterior (`null` si no hubo). Con un solo proyecto que falla, sigue avanzando como hoy.
19. `LineDetail` muestra, al lado de «Volver», «Te necesita 1» o «Te necesitan N» en `warning` si hay algo pendiente, con el mismo contador y los mismos textos que la cabecera del panel, y se actualiza solo. Sin
    pendientes, nada.
20. Si el trabajo del detalle ya no está en la lista, la selección se olvida: si vuelve, no se abre solo.

No se arregla:
- Ruta que es un archivo o con un archivo en el medio: se omite y se cuenta en `missing`, como se pidió. Corregí esos dos tests para que exijan eso.
- Carpeta borrada entre la lista y el detalle (se corrige en la vuelta siguiente) y título de más de 500 caracteres (el más largo real tiene 80): riesgos aceptados. Sacá esos dos tests y nombralos en la entrega.

Verificación: `python3 tests/ci.py supervisar/tests/test_traza.py supervisar/tests/test_adversario_linea.py`, `tests/supervisar-orca-copia.sh`, y en `supervisar-orca/` `orca plugin check` y `orca plugin test`, exit 0. La salida de
`traza <intent> --json` de tres trabajos reales tiene que ser igual antes y después, salvo lo que cambien estos puntos.

Forma de trabajo: hacela vos, sin delegarla. Antes de escribir, leé enteros en este worktree `intent/observabilidad-panel/plan.md`, `intent/observabilidad-panel/spec.md` y
`intent/observabilidad-panel/decisiones/1-contrato-de-la-linea.md`. Corré
`python3 /home/denis/Proyectos/project-supervisor/supervisar/skills/supervisar/scripts/grafos` en este worktree y esperá a que termine; para ubicar código usá
`codegraph explore "<símbolos>"` antes que grep. Test primero, visto fallar por el motivo esperado; commits con mensaje en inglés. No debilites ni borres un test viejo. Registros
sin títulos, nombres de trabajos ni de proyectos, rutas, textos de mensajes ni secretos.

Límites: solo los archivos de la tarea; sin dependencias nuevas; sin tocar `intent/`, `supervisar/orca-catalog.json` ni otros scripts; no busques en `~/.config` ni en perfiles
del navegador; suites solo con carga menor a 16 (`uptime`); sin push ni merge. Si algo se contradice o no
alcanza, preguntá en vez de elegir. `ls` sin argumentos se cuelga en esta PC: usá `command ls`.

Entrega con `worker_done`: SHAs, comandos con su salida, qué test cubre cada punto, el motivo con que falló cada uno antes de implementar y qué no comprobaste.
