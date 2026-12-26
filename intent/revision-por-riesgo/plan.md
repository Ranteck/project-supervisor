# Plan: saber si lo delegado llega bien a `main` (desde spec.md e intent.md, 2026-12-24)
Estado: aceptado

Motivos: `consultas/1-plan-respuesta.md` (Fable 5.2).

## Archivos que cambian
Existentes, en `supervisar/`: `skills/supervisar/scripts/{medidas.py,metricas,freno,firma}`,
`skills/supervisar/SKILL.md`, `skills/supervisar/assets/segundo-plano.md`, `tests/{test_medidas.py,test_metricas.py,
test_freno.py,test_firma.py,test_grafos.py,escenarios.md}`; y `README.md`.
Nuevos: `.github/workflows/chequeos.yml`, `tests/ci.py`, `tests/ci-exclusiones.txt`, `tests/test_ci.py` y
`intent/revision-por-riesgo/encargo-trading-engine.md`. `espejos.yml` no cambia.

## Tests a escribir
| Test (comportamiento observable) | REQ que cubre |
| --- | --- |
| dos arreglos de una causa cuentan uno; un merge que repite el trailer no suma; causa integrada con su arreglo se omite | 1 |
| causa inexistente, feature indeterminable y entrada por `reset`, `pull` o `amend` quedan sin resolver; muestra desde qué fecha ve | 2 |
| regresiones y preguntas no mueven las tres medidas del piloto | 3 |
| distingue crítica, importante y nada, con y sin tildes; solo la crítica congela; una importante reemplazada por crítica cuenta una | 3, 4 |
| `Severity:` ausente o desconocida da «sin clasificar»; con varias, la más alta | 5 |
| `freno instalar`, también sobre una instalación anterior, conserva el reflog de la principal; `desinstalar` restaura | 1, 2 |
| `ci.py`: prueba nueva entra sola; excluida o salteada sale con motivo; exclusión inexistente, fallo o error de importación dan rojo | 7, 8 |
| `chequeos.yml`: sin secretos; el trabajo con token no ejecuta código del repo; el que corre pruebas no tiene permisos | 9 |
| escenario: defecto importante → una pregunta, ninguna al arreglarlo | 4 |
| en GitHub: rojo provocado, aviso recibido por Denis, merge posible | 10, 11 |
| trading-engine: evidencia de su orquestador | 6, 8 a 11 |
| la 6.7 está en las tres copias | 12 |

## Orden de trabajo
1 y 3 en paralelo; 2 después de 1.

### Tarea 1: contar regresiones (REQ-1, 2, 3, 5)
- `freno instalar` pone `never` en `reflogExpire` y `reflogExpireUnreachable` de la principal.
- Qué entró sale de los SHA del reflog; el texto da la rama. Integran `merge`, `commit` y `cherry-pick`.
- Feature: la que integró la causa, por el `alta:` de su rama; delegada, por `firmas.jsonl`.
- Clave: causa más integración del arreglo.
- `metricas` las muestra por rango y en `--piloto`, aparte. Reconocedor único del asunto en `medidas`, también para
  `firma`; las preguntas salen del buzón del supervisor.

### Tarea 2: reglas (REQ-4, 5)
- `segundo-plano.md`: la importante sigue los pasos de la crítica sin congelar, con `a) volver a foco
  (recomendada)` y `b) seguir en segundo plano`; una sola por defecto.
- `SKILL.md`: la importante entra en cuándo leer ese archivo y en la opción exacta. En «Aceptar», el arreglo lleva
  `Severity: critico|importante|menor` junto al `Fixes:`; si falta, se corrige antes de integrar.

### Tarea 3: pipeline de project-supervisor (REQ-7 a 11)
- Un trabajo copia sin guardar credenciales y sube un `tar` con historial; otro, sin permisos, instala y corre
  con el Python de la PC. Acciones fijadas por SHA; `push` y `pull_request`, nunca
  `pull_request_target`; sin caché.
- `ci.py` descubre por nombre en todo el repo (`test_*.py`, `*test.sh`, `tests/*.sh`), un proceso por carpeta. La
  exclusión lleva ruta, id y motivo; `orca plugin test` va ahí.
- `bwrap` y `systemd-socket-activate` se instalan y el runner habilita namespaces. El rojo al azar de `test_grafos`
  se arregla o excluye.
- La primera corrida en GitHub cierra la lista.

### Tarea 4: encargo para trading-engine (REQ-6, 8 a 11)
- Dos trabajos; tres rutas con claves y `.git` afuera, falla si falta una ruta; artefacto de un día; `git init`
  vacío antes de instalar; `quality` de los tres paquetes y pruebas de `scripts/`.
- Un script busca copias de las claves e imprime solo rutas; si hay, no se publica: se consulta. Va al
  supervisor `run_13ed79ca0644`.

### Tarea 5: verificación (REQ-12)
- Adversario, `/code-review high`, `pr-review-toolkit` y prueba final.

## Riesgos
- Reflog local: un clon nuevo o integrar por PR deja todo sin resolver.
- Sin probar hasta la primera corrida: `permissions: {}` con artefactos y los namespaces.
- `freno` y `firma` frenan a todos los orquestadores.

## Entrega y vuelta atrás
Denis: OK de las reglas (sobre el diff), de publicar cada pipeline y del freno al integrar; activa los avisos de
GitHub, corre el script de claves y `freno instalar`.
Antes de la prueba final: pipeline verde en la rama, rojo provocado con aviso, reglas con su OK.
Después del merge: `freno instalar` en cada repo del piloto, afuera del aislamiento; avisar a los runs vivos.
Comprobación: `metricas --piloto` cuenta las conocidas, `chequeos` verde en `main`, `espejos` publica.
Señal para volver atrás: `freno` o `firma` rechazan algo que antes pasaba, o el pipeline expone una credencial.
Cómo deshacer: `freno desinstalar` en cada repo; `git diff --binary <previo> <nuevo> | git apply -R --index`, commit,
push y `freno instalar`.

## Prueba
`tests/ci.py` completo en la PC y en GitHub; `metricas --piloto` contra el historial real: las 7 regresiones
contadas el 2026-12-24 más las posteriores, ninguna delegada.

## Enmienda 2026-12-25: el supervisor toma los rojos de `main` (REQ-11)
Estado: aceptado

**Archivos:** en `supervisar/`, `skills/supervisar/scripts/guardia`, `skills/supervisar/SKILL.md`, `README.md`,
`tests/test_guardia.py` y `tests/test_skill.py`. No toca `estado` ni el plugin de Orca.

### Tarea 6: avisar el rojo al supervisor
- `guardia`, que ya corre sola cada 3 minutos, consulta con `gh` la última corrida terminada de `chequeos` en `main`, solo
  las de `push`. Lo hace a la par de `estado`, con tope de tiempo, para seguir debajo del minuto por pasada.
- Vigila los proyectos cuya configuración local de git tenga `supervisar.chequeos`. Se pone solo en project-supervisor.
- Si no terminó en `success`, manda un mensaje al run del supervisor con el resultado, el commit y el enlace. Es uno por
  corrida: se anota en `guardia.json` recién cuando Orca confirma el envío; si falla, reintenta en la pasada siguiente.
- Si no puede leer el estado dos pasadas seguidas, o no hay corridas, manda un solo aviso que lo dice, hasta que vuelva a leer.
- Una falla de `gh` o del envío no corta la vigilancia de caídas.
- `SKILL.md`, una regla: ante ese mensaje, el supervisor delega el arreglo sin preguntarle a Denis, al orquestador vivo del commit
  o, si no hay, a uno nuevo; no lo arregla él. Es una excepción a «Pedí aprobación para lanzar o redirigir».

| Test (REQ-11) |
| --- |
| corrida roja: un mensaje con commit y enlace; la misma corrida no repite; otra roja sí avisa |
| verde: nada; una en curso no tapa la última terminada |
| cancelada o vencida por tiempo: avisa con su resultado, no cuenta como verde |
| `gh` ausente, sin red, colgado o con salida inválida: un aviso a la segunda pasada, ninguno más, y las caídas se siguen avisando |
| envío fallido: no se anota y se reintenta |
| proyecto sin `supervisar.chequeos`: no consulta ni avisa |
| `guardia.json` anterior a este cambio se sigue leyendo |
| `SKILL.md` tiene la excepción |

**Orden:** arranca cuando entren `fix/panel-oculta` y «Sin arrancar», que también cambia `SKILL.md`. Después sigue la tarea 5, sobre todo
el intent.

**Riesgos**
- `guardia` corre fuera de una pestaña y Orca le exige un remitente: usa la pestaña del supervisor. Probado el 2026-12-25 que el
  mensaje llega; falta ver que despierte a una sesión quieta.
- Con la PC apagada, Orca cerrado o el supervisor caído, el aviso sale cuando vuelven. El correo de GitHub a Denis no cambia.
- Un corte de internet de más de 3 minutos genera un aviso de «no se pudo leer».

**Entrega y vuelta atrás**
Antes de la prueba final: tests en verde; OK de Denis sobre el diff de `SKILL.md`.
Después del merge: `git config supervisar.chequeos chequeos.yml` en la carpeta principal; avisar al supervisor que recargue la skill.
Comprobación: una pasada real lee la última corrida; con una respuesta de `gh` simulada en rojo, el supervisor, quieto, recibe un solo
mensaje de prueba y despierta.
Señal para volver atrás: `guardia` falla, pasa el minuto o repite avisos.
Cómo deshacer: `git config --unset supervisar.chequeos` lo apaga; el código se revierte como en la entrega de arriba.
