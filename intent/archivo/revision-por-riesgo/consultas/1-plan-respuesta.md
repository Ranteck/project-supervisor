# Respuesta de arquitectura (8.3) a `1-plan.md`
Fable 5.2 · 2026-12-24 · solo lectura sobre `1551dad`. No abrí trading-engine.

## Dos datos que te faltaban
- **`gc.auto 0` no es del repo.** `git config --show-origin --get gc.auto` lo da como `command line`: lo pone el
  entorno de esta sesión. En la terminal de Denis y en el servicio de `freno` el gc automático corre, y con él
  el vencimiento del reflog.
- **REQ-9 dice «los pipelines».** En project-supervisor lo que corre tampoco puede alcanzar el permiso de
  lectura. La decisión 4 lo plantea solo para trading-engine (ver «Choques»).

## 1. Qué entró en cada integración: a), el reflog
Git escribe la entrada en la misma transacción que mueve la ref; un registro del hook se escribe después, en
`committed`, donde su fallo ya no aborta nada. b) además arranca vacío y habría que cargarlo desde el reflog:
dos fuentes. c) depende de que un agente anote y no cubre los 111 commits directos.

- `freno instalar` pone `never` en `gc.refs/heads/<principal>.reflogExpire` **y** en `.reflogExpireUnreachable`:
  el segundo vence a los 30 días y borra las entradas alrededor de un `reset` (`git help config`). Guarda el
  valor previo en `freno-hooks.json`, como con `gc.packRefs`, y comprueba `core.logAllRefUpdates`.
- Qué entró sale de los SHA previo y nuevo y de la ascendencia; el texto de la entrada, solo para la rama.
- Solo `merge <rama>` y `commit` son integraciones. Lo que entra por otra entrada (`reset`, `pull`, `rebase`,
  `commit (amend)`, `clone`) queda sin resolver, nunca «integrado junto con su causa»: un `pull` junta
  integraciones hechas afuera y la regresión se omitiría sin aviso. Hay uno en el reflog de `main`.
- `metricas` dice desde qué fecha ve (la primera entrada), junto a la aclaración de `Fixes:` de REQ-2.

Lo cambiaría: que la cuenta pase a decidir algo, que el repo se vuelva a clonar, o que se integre desde otra
máquina o por PR en GitHub (trading-engine, si integra así, daría casi todo sin resolver; el spec ya lo lista
«sin medir»). Ahí sí b), escrito por `integrar` del servicio, que conoce la rama, y no por el hook.

## 2. Gravedad: a), el trailer, con la regla en `SKILL.md`
REQ-5 dice «junto al `Fixes:`»: b) no lo cumple. Los valores de `hallazgo` están bien: el mismo agente ya los
escribe en `hallazgo revision`.

- **Lo que no se deshace son la clave y los valores**: quedan en commits. Conjunto cerrado, leído sin distinguir
  mayúsculas ni tildes; un valor desconocido se muestra «sin clasificar» con su texto.
- Se lee con el parser de git (`%(trailers:key=Severity,valueonly)`), en el mismo commit que el `Fixes:`, y vale
  para todos los `Fixes:` de ese commit.
- Sin canal para corregir una gravedad mal puesta: la pregunta de REQ-4 sale al detectar, no del trailer.
- Lugar: «Aceptar», no la 6.5 (otro repo; el spec solo toca la 6.7). Que la línea diga qué hacer si falta: se
  corrige antes de integrar, mientras la rama del worker se puede reescribir. Fuera de un run queda «sin
  clasificar», y REQ-5 lo admite.
- Es una regla de agentes: el OK de Denis se pide solo, no dentro de la aprobación del plan.

Lo cambiaría: que Denis quiera que valga también en foco. Va a la 6.5, con los valores decididos antes del
primer commit que los lleve.

## 3. Pregunta por una importante: sí, con dos ajustes
El asunto no congela: `_es_regresion_critica` (`firma:1004`) exige `regresion critica\b`. La «opción exacta» de
`SKILL.md:70` se extiende a esta.

- **Un solo reconocedor del asunto**, compartido por `firma` y `medidas`, que devuelva `critica`, `importante` o
  nada. Con dos, la congelación y la cuenta pueden discrepar por una tilde.
- **La cuenta aparte no sale del recorrido por feature de `medir_piloto`**: ese recorrido solo ve preguntas de
  runs de features delegadas ya cerradas y las atribuye a quien pregunta, y la regresión la avisa otro
  orquestador o el supervisor después del cierre. Entonces: sacarlas por asunto en el `else` de
  `medidas.py:2732` y contarlas desde `sup_messages`, por el `<slug>` del asunto, sin las reemplazadas
  (`estado._replaced_ids` sobre las dos clases juntas; así una importante que pasa a crítica cuenta una).
- «Una sola pregunta» queda como regla en prosa: antes de mandar, mirar si ya hay una de ese defecto.

Lo cambiaría: más de una importante por feature. Deja de ser una señal y el umbral se revisa con Denis.

## 4. Claves de trading-engine: alcanza para el permiso; para las claves, con condiciones
Los dos trabajos hacen falta: dentro de uno, cualquier código puede sacar el token de la memoria del runner (de
memoria, por el incidente de `tj-actions/changed-files`). Tampoco verifiqué acá que `permissions: {}` deje solo
`metadata` ni que bajar un artefacto de la misma corrida no use el token: que la primera corrida lo pruebe.

1. **El trabajo que copia:** solo `checkout` y `upload-artifact` fijadas por SHA, más `rm` y `tar`. Nada del
   repo se ejecuta ahí; sin submódulos, LFS ni caché.
2. **Copias de las claves en otros archivos** (fixtures, docs, grafos versionados): sacar tres rutas no las
   saca. Una búsqueda única en la PC, antes de publicar, de cada valor en el resto del árbol versionado.
3. **Renombres:** el paso falla si una de las tres rutas no existe.
4. **Caché:** el trabajo que corre puede escribirla y otro workflow con secretos, restaurarla. Sin caché.
5. **El artefacto** es el repo menos las claves: `retention-days: 1`. Subí un `tar` hecho en el trabajo:
   `upload-artifact` descarta los archivos ocultos y pierde los permisos de ejecución (su README).

**Lista de lo que se saca.** La de lo que se incluye falla hacia «una carpeta nueva no corre y queda verde», lo
que el intent quiere eliminar; la otra, hacia «viaja un cuarto archivo con claves», que 2 y 3 acotan y no es
peor que un `install` de hoy en la PC. Lo cambiaría: que 2 encuentre copias o que esos archivos se creen por
patrón (lista de lo que se incluye); si las claves salen del repo, sobra la lista y queda la separación.

## 5. Exclusiones: sí, con una condición y un agregado
Es lo más chico: todas las pruebas Python son `unittest`, así que alcanza con `TestLoader.discover`, filtrar por
id y leer `result.skipped`, sin dependencias. Los `skipIf` por entorno ahorrarían la lista, no el resumen.

- **Condición:** un archivo que no importa no se puede excluir por prueba: `discover` lo devuelve como un único
  `_FailedTest`, sin los ids. El pipeline corre con el Python de la PC (3.14 hoy) y un error de importación es
  rojo, nunca una exclusión. «Python 3.13» deja de ser un motivo.
- **Agregado:** lo que el corredor no descubre (`orca plugin test`, `tests/*.sh`) va en la misma lista como
  suite con su motivo, o corre si pasa. Si no, REQ-8 se cumple solo para Python.
- Las carpetas de pruebas se descubren por patrón: «una nueva entra sola» también vale para una carpeta.

Lo cambiaría: varias exclusiones con la misma causa (`bwrap`). Conviene instalarla en el trabajo.

## Choques con el spec y otra decisión cara
- **REQ-9 en project-supervisor:** la misma forma de dos trabajos. «Tampoco en el historial» habla de las claves
  de trading-engine, así que acá el artefacto puede llevar `.git` sin credenciales; `test_catalogo` lo necesita
  (`git subtree split`). Volvé a medir el 35 de 39 con esa forma.
- **Clave de la cuenta:** leo «una por causa e integración» como causa más integración en la que entra el
  arreglo; el escenario no dice si los dos arreglos entran juntos. Fijalo en el plan con esa lectura.
- No veo otra decisión cara de revertir ni nada que contradiga el intent.
