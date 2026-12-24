# Plan: saber si lo delegado llega bien a `main` (desde spec.md e intent.md, 2026-12-24)
Estado: borrador

Decisiones y motivos: `consultas/1-plan-respuesta.md` (Fable 5.2, 8.3).

## Archivos que cambian
Existentes, en `supervisar/`: `skills/supervisar/scripts/{medidas.py,metricas,freno,firma}`,
`skills/supervisar/SKILL.md`, `skills/supervisar/assets/segundo-plano.md`, `tests/{test_metricas.py,
test_freno.py,test_firma.py,escenarios.md}`; y `README.md`.
Nuevos: `.github/workflows/chequeos.yml`, `tests/ci.py`, `tests/ci-exclusiones.txt`, `tests/test_ci.py` y
`intent/revision-por-riesgo/encargo-trading-engine.md`. `espejos.yml`, `estado` y `supervisar-orca/` no cambian.

## Tests a escribir
| Test (comportamiento observable) | REQ que cubre |
| --- | --- |
| dos arreglos de una causa cuentan uno; un merge que repite el trailer no suma; causa integrada junto con su arreglo se omite | 1 |
| causa inexistente, feature indeterminable y entrada por `reset`, `pull` o `amend` quedan sin resolver; muestra desde qué fecha ve | 2 |
| con regresiones y sus preguntas, las tres medidas del piloto dan igual que sin ellas | 3 |
| el reconocedor distingue crítica, importante y nada, con y sin tildes; la importante no congela y la crítica sí; una importante reemplazada por crítica cuenta una | 3, 4 |
| `Severity:` ausente o desconocida sale «sin clasificar»; con varias, la más alta | 5 |
| `freno instalar` conserva el reflog de la principal y `desinstalar` restaura lo anterior | 1, 2 |
| `ci.py`: prueba nueva entra sola; excluida o salteada sale con motivo; exclusión inexistente, fallo o error de importación dan rojo | 7, 8 |
| `chequeos.yml`: sin secretos; el trabajo que corre pruebas no tiene permisos ni ejecuta antes código del repo con token | 9 |
| escenario: defecto importante detectado → una pregunta, ninguna al arreglarlo | 4 |
| en GitHub: rojo provocado, aviso recibido por Denis, merge posible | 10, 11 |
| trading-engine: evidencia de su orquestador según el encargo | 6, 8 a 11 |
| la 6.7 está en las tres copias de las reglas | 12 |

## Orden de trabajo
Las tareas 1 y 3 van en paralelo; la 2 sigue a la 1.

### Tarea 1: contar regresiones (REQ-1, 2, 3, 5)
- `freno instalar` pone `never` en `reflogExpire` y `reflogExpireUnreachable` de la principal, guarda el valor
  previo y lo restaura al desinstalar.
- Qué entró sale de los SHA del reflog; el texto da solo la rama. Solo `merge` y `commit` son integraciones.
- Rama → intent por el `alta:`; delegada, por `firmas.jsonl`.
- Clave: causa más integración en la que entra el arreglo.
- `metricas` las muestra por rango y en `--piloto`, aparte. Reconocedor único del asunto en `medidas`, usado por
  `firma`; las preguntas de regresión se cuentan desde el buzón del supervisor, por el slug del asunto.

### Tarea 2: reglas (REQ-4, 5)
- `segundo-plano.md`: la importante sigue los pasos de la crítica sin congelar, con `a) volver a foco
  (recomendada)` y `b) seguir en segundo plano`; antes de mandar, mirar si ya hay una de ese defecto.
- `SKILL.md`, «Aceptar»: el arreglo lleva `Severity: critico|importante|menor` junto al `Fixes:`; si falta, se
  corrige antes de integrar.
- Son reglas de agentes: OK de Denis aparte, sobre el diff.

### Tarea 3: pipeline de project-supervisor (REQ-7 a 11)
- Dos trabajos: uno copia sin guardar credenciales y sube un `tar` con `.git`; otro, sin permisos, instala y corre
  con el Python de la PC. Acciones fijadas por SHA; `push` y `pull_request`, nunca `pull_request_target`; sin caché.
- `ci.py` descubre las carpetas de pruebas y las suites de shell. `bwrap` y lo que se pueda se instala, no se
  excluye. El rojo al azar de `test_grafos` se arregla o se excluye con motivo.
- Con el OK de Denis se publica la rama, se mide en GitHub y se cierra la lista de exclusiones.

### Tarea 4: encargo para trading-engine (REQ-6, 8 a 11)
- Dos trabajos, tres rutas con claves y `.git` afuera, falla si falta una ruta, artefacto de un día; `quality` y
  `test` de los tres paquetes y las pruebas de `scripts/`. Antes de publicar, buscar en la PC copias de las claves
  sin imprimirlas. Se manda al supervisor `run_13ed79ca0644`.

### Tarea 5: verificación
- Adversario (6.4), `/code-review high`, `pr-review-toolkit` y prueba final.

## Riesgos
- El reflog es local: un clon nuevo o integrar por PR deja todo sin resolver.
- Que `permissions: {}` y el artefacto anden juntos está sin probar: lo prueba la primera corrida.
- La suite toca `freno` y `firma`, que frenan a todos los orquestadores.

## Entrega y vuelta atrás
Antes de la prueba final: pipeline en verde en la rama, rojo provocado con aviso recibido, reglas con su OK.
Después del merge: `freno instalar` afuera del aislamiento en cada repo del piloto; avisar a los runs vivos.
Comprobación: `metricas --piloto` cuenta las regresiones conocidas, `chequeos` en verde en `main`, `espejos` publica.
Señal para volver atrás: `freno` o `firma` rechazan algo que antes pasaba, o el pipeline expone una credencial.
Cómo deshacer: `git diff --binary <previo> <nuevo> | git apply -R --index`, commit, push y `freno instalar`.

## Prueba
`tests/ci.py` completo en la PC y en GitHub; `tests/*.sh`; `metricas --piloto` contra el historial real, con las
7 regresiones por causa e integración contadas el 2026-12-24 más las posteriores.
