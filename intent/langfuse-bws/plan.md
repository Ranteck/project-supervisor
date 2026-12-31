# Plan: claves de Langfuse en Bitwarden
Estado: borrador · 2026-12-31

Pedido: pasar las claves de Langfuse a Bitwarden (`bws`). Denis: «Sí, abrilo ahora y mostrame el plan»
(`msg_f89002984430`, a). Cambio chico, sin intent propio; encaja con el intent raíz y con
`intent/archivo/observabilidad/`. Quien no use Bitwarden sigue con su `.env`.

## Quién lee las claves
| Uso | Hoy | Después |
| --- | --- | --- |
| `docker compose up` (a mano) | `.env` | Denis lo corre con `bws run`, que pasa las claves como variables |
| Contenedores que ya existen, también tras reiniciar la PC | lo que Docker guardó al crearlos | igual: no leen el `.env` ni Bitwarden |
| `traza --exportar`, cada hora y al cerrar un intent | `.env` | una credencial cifrada de systemd con la URL y las dos claves de exportación |

**La unidad no recibe el token de Bitwarden.** Denis saca una vez las dos claves de exportación de Bitwarden y
las guarda cifradas con `systemd-creds --user`; systemd se las entrega a la unidad al arrancar
(`LoadCredentialEncrypted`). Bitwarden es el original; en la PC queda una copia cifrada de esas dos.
Si se cambian, se repite ese paso.

Descartado: darle el token y llamar a `bws` cada hora. También deja un secreto guardado en la PC, con más
alcance que esas dos claves, y ata la exportación a internet.

## Si Bitwarden no responde
- **Exportación:** no se entera.
- **Langfuse:** sigue andando y arranca con Docker. Solo `up` necesita Bitwarden; si `bws` falla, no llega a
  ejecutar compose y no cambia nada.
- **Si falla una exportación por otra causa:** cada una manda la traza entera del intent, así que la siguiente
  la completa. La del cierre se repite a mano.

## Archivos que cambian
- `supervisar/skills/supervisar/scripts/traza` y su copia `supervisar-orca/scripts/traza`: si systemd entregó la
  credencial `langfuse-export`, usa esa; si no, el `.env`, como hoy. Con la credencial incompleta falla, en vez
  de mandar al colector local e informar éxito.
- `supervisar/tests/test_traza.py`: los tests de abajo.
- `supervisar/langfuse/README.md`, `.env.example` y el comentario de `compose.yaml`: el uso con Bitwarden, opcional.
- `supervisar/orca-catalog.json`: el release del panel, por la copia de `traza`.

De la exportación horaria cambia solo el comando que la lanza.

## Pruebas existentes que cambian
Ninguna.

## Tests a escribir
1. Con credencial y `.env`, exporta con la credencial.
2. Con la credencial vacía o incompleta, termina en error y no manda nada al colector.
3. Sin credencial y con solo la URL en el `.env`, da error (ya existe).

## Orden de trabajo
1. Agente: tests, `traza`, README. Ensayo de la credencial con un valor falso en una unidad de prueba. Si no anda sin
   permisos de administrador, freno y traigo otra opción. La primera credencial hace que systemd cree su clave de
   cifrado en la PC.
2. Agente: revisión, audits del plugin, integridad, OK del freno y turno para `main`.
3. Denis: los pasos 1 a 3 de [pasos-denis.md](pasos-denis.md).
4. Agente: relanza `supervisar-langfuse` con la credencial. Exporta al arrancar, así que no se pierde ninguna.
5. Denis, con otra pregunta y no antes de una semana: qué se hace con el `.env`.

## El `.env` de hoy
Queda intacto y sirve para volver atrás. Cuando toque, recomiendo sacarle los secretos y dejar el archivo con la
URL y los usuarios: así `traza` corrida sin credencial falla a la vista, y con el archivo borrado mandaría al
colector sin avisar.

## Riesgos
- Una clave mal cargada en Bitwarden dejaría Langfuse sin acceso a sus datos en el próximo `up`. Por eso el paso 2
  compara todo antes de usarla.
- Al borrar el TPM o reinstalar la PC, la credencial deja de abrir y la unidad no arranca: se repite el paso 3.

## Entrega y vuelta atrás
Antes de la prueba final: tests en verde, las dos copias de `traza` iguales, README con los comandos ensayados.
Después del merge: actualizar y reiniciar el plugin de Orca, pasos 3 y 4, y corregir la memoria del supervisor con el
comando nuevo.
Comprobación: `IGUALES` en el paso 2; la unidad activa con la credencial; tres horas seguidas de
`destino: langfuse, status 200` en el log, y una exportación de cierre.
Señal para volver atrás: la unidad no arranca, o una exportación da error o va a otro destino.
Cómo deshacer: relanzar la unidad con el comando de hoy, que lee el `.env`. Los contenedores no se tocaron. El código
se revierte según `CLAUDE.md`.

## Prueba
`python3 tests/ci.py` y `tests/supervisar-orca-copia.sh`, más la comprobación de arriba.
Los comandos de Denis se ensayaron con valores y programas falsos: carga correcta, un valor mal, una clave faltante y
Bitwarden caído.
