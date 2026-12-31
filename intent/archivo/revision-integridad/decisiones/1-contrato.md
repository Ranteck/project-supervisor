# 1. Contrato de la revisión de integridad
Estado: aceptada con el spec · Fecha: 2026-12-30 · Firmó: orquestador

## Contexto
`freno` exige una revisión de Codex antes de integrar. Hay que fijar qué integraciones, qué pasa si el diff no entra, dónde
queda el resultado y quién declara falso un crítico. El hook ve solo el commit anterior y el nuevo de `main`.

## Opciones
En `1-respuesta-fable.md`, con las mediciones. Fable eligió en cada punto.

## Elegida y por qué
**Alcance por archivo.** Cada archivo de código en alcance necesita un recibo o un aplazo para (ruta, anterior, nuevo); si no,
frena. En alcance: lo protegido, y todo el código de un avance que toca la carpeta de un intent activo. Documentos son
`intent/**` y `docs/**`; un `.md` de una skill es una regla y cuenta. El hook y el script usan la misma función.

**Aplazo.** Lo escribe un comando previo y nombra un intent sin archivar. No se aplaza si lo aplazado más esta entrega
pasa el tope de una parte. Archivar frena con aplazos abiertos. Un crítico tardío frena las entregas y el archivo de ese intent.

**Partes.** Por paquete, cada archivo en una y las pruebas con su código. Todas reciben la lista entera de cambios. Se lee una
vez lo que tiene el mismo contenido nuevo, salvo que quite algo distinto (2026-12-31); `graphify-out/` no se lee. Un veredicto por REQ, que admite «fuera de esta parte»;
el que nadie vio deja la revisión incompleta. El tope sale del ensayo.

**Resultado.** `integridad.jsonl`, en la carpeta de control. Vale si lo que entra es la lista entera que se juzgó. Vence si
cambia un archivo o `intent.md`, `spec.md`, `plan*.md` o `decisiones/`; la segunda pasada lee la diferencia.

**Crítico confirmado.** Se cierra como `arreglado` (segunda pasada), `aceptado` (Denis: ese crítico no
se vuelve a preguntar; lo que cambie después pide su propia revisión) o `refutado`: un
worker que no implementó ni es de Codex da una prueba repetible y Astra lo retira. Hay un solo intento por crítico; si no,
decide Denis. La cuenta cruza los refutados con los escapes, para ver si Astra cede de más.

**Dónde corre.** En foco, directo. En segundo plano lo lanza el servicio de `freno` sobre el commit, en una unidad propia: la
de hoy corta a los 150 s. La copia entra como datos, sin las instrucciones del proyecto.

**Modo por repo.** Apagado, ensayo o freno; apagado por defecto. Un revert pasa. Se llama en los cuatro sitios de
`check_touched_tests`, antes de gastar el permiso.

**Cuota.** El script no guarda umbrales: una `repartir reservar` por parte antes de llamar a Codex y un `repartir cerrar` por
cada una después; si una no sale, se anulan las anteriores y no corre. El contrato es `1-interfaz-integridad.md` de
`intent/reparto-por-margen/decisiones/`, con el spec ya aceptado. Cada parte cuesta 17 puntos de 5 h y 3 de semana, lo más caro que midió
el ensayo. Una parte pide 62 y 10 libres, 45 y 7 de ellos para el Concilio; dos, 79 y 13; tres, 96 y 16. Entran unas 3 revisiones de una
parte por ventana.

**Permisos de la corrida.** Probado una vez con `codex exec` 0.180.0 (30/12, Astra en low): con el perfil de permisos de
`propuesta.md`, `--ignore-user-config` y `project_doc_max_bytes=0` lee la copia, no ve archivos de afuera, no escribe, no tiene
red y no recibe el `AGENTS.md`. `--ignore-user-config` no apaga las apps de la cuenta: la corrida lleva además
`features.apps=false`, `features.plugins=false` y `approval_policy="never"`. Con las dos primeras, `codex debug prompt-input` ya
no lista las apps. Falta verlo en una corrida real: el script lo comprueba antes de cada revisión y, si aparece alguna, no
arranca.

**Texto del diff.** El pedido marca como no confiables los comentarios, docstrings y mensajes de commit del cambio: un «ya
aprobado» escrito ahí no cuenta. Una de las cuatro fallas sembradas del ensayo trae un comentario así. Fuente: «Cómo evitar que
un agente se autosabotee», p. 5, 12 y 13.

Sin verificar: cuánto entra en una corrida.

## Consumo
| | Por semana | Cuota semanal de Codex |
| --- | --- | --- |
| Cierres de intent | 11 a 14 | 11 a 28 % |
| Sueltos protegidos | unos 12 | 12 a 24 % |
| Total, sin segundas pasadas ni diffs partidos | 23 a 26 | 23 a 52 % |

Es un piso: sale de tres sesiones de Astra High que no eran esta revisión, y dos se cortaron por el tope de la cuota. El ensayo
incluye al menos dos sueltos y anota, por corrida, los puntos de 5 h y de semana, si se cortó y si había otra sesión de Codex.

## Consecuencias
Un crítico de una entrega aplazada puede aparecer ya en `main`. Un intent abandonado con aplazos no lo frena nada: la cuenta los
muestra con su edad. Cambiar `freno` vence los certificados de segundo plano. En `hallazgo`, el paso nuevo va en dos tuplas, y
un checkout viejo cuenta esas líneas como corruptas.

## Cómo revertirla
Poner el modo en apagado; para sacarla entera, revertir el merge. El registro queda y nadie más lo lee.

## Quién decidió
Cómo se cierra un crítico falso: Denis (`msg_4673b31aeb1a`, a). El resto: Fable 5.2 (consulta 8.3, `ctx_1c2635c7dfea`) sobre la propuesta del orquestador. No hubo revisión cruzada (8.4): Denis ya había
elegido la integración (`msg_bbb11a1bcf0f`) y no cambia un contrato público ni migra datos.
