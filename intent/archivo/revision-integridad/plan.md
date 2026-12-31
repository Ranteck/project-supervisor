# Plan: revision-integridad (desde spec.md 2026-12-30 e intent.md 2026-12-30)
Estado: aceptado (Denis, 2026-12-30, `msg_a0ca65af8b48`, a)

**Objetivo:** Codex con Astra High revisa cada cierre y cada arreglo suelto protegido, y `freno` puede exigir ese resultado.

**Arquitectura:** `integridad.py` decide qué necesita revisión y guarda el registro; `integridad_correr.py` arma el pedido, corre
`codex exec` y comprueba la respuesta sin modelo. `freno` llama al primero en los mismos cuatro sitios que `check_touched_tests`. Todo
entra apagado.

**Contratos:** `decisiones/1-contrato.md` (reglas) y `decisiones/2-registro.md` (formato). Quien ejecuta lee los dos y el spec.

## Restricciones para todas las tareas
- Biblioteca estándar; errores y salidas de `freno`: 0 pasa, 4 rechaza, 1 no se pudo comprobar.
- `gpt-6.3-astra`, esfuerzo `high`. Ningún camino cambia de modelo ni de esfuerzo.
- `codex exec` lleva `--ignore-user-config`, `--ephemeral`, `--json`, `--no-subagents`, `--web-search disabled`, el perfil de
  permisos de `propuesta.md`, `project_doc_max_bytes=0`, `features.apps=false`, `features.plugins=false` y
  `approval_policy="never"`.
- Ningún test llama al Codex real: usan un `codex` falso en el `PATH`.
- Repo público: sin datos de repos privados ni detalles de fallas de seguridad.
- `supervisar-orca/` no se toca.

## Archivos que cambian
- Crear, en `supervisar/skills/supervisar/`: `scripts/integridad.py`, `scripts/integridad_correr.py`, `assets/integridad-pedido.md` y
  `assets/integridad-esquema.json`.
- Crear, en `supervisar/tests/`: `test_integridad.py`, `test_integridad_correr.py` y `fixtures/integridad/`.
- Cambiar, en `supervisar/skills/supervisar/scripts/`: `freno`, `hallazgo` y `medidas.py`.
- Textos: `supervisar/README.md`, `supervisar/tests/escenarios.md` y, en `supervisar/skills/supervisar/`, `SKILL.md`,
  `orquestador.md` y `assets/segundo-plano.md`. El del `CLAUDE.md` global va a `reglas.md` de esta carpeta (se crea).

## Pruebas existentes que cambian
Ninguna.

## Orden de trabajo
La 1 y la 2 van en paralelo; después, la 3 y la 5 en paralelo; la 4 sigue a la 3. Cada tarea empieza por sus tests, vistos fallar.

### Tarea 1: puerta y registro (REQ-1, 2, 11, 14, 16)
- `alcance(anterior, nuevo) -> dict`: `lista`, `suelto` e `intents`. Entra lo que da `freno.protected_paths` y, si el avance toca la
  carpeta de un intent activo, todo su código. Fuera: `intent/**`, `docs/**` y `graphify-out/**`; un `.md` de una skill cuenta.
- `revisar(anterior, nuevo) -> list[dict]`, lo que falta y por qué; `frenar(anterior, nuevo)`, que además anota; `mensaje(faltas) -> str`,
  con el comando que destraba.
- Un recibo vale si su `lista` es la que entra y no cambió `requisitos`. Un revert pasa (`pruebas._es_revert`).
- `aplazar --rama R --intent S`: rechaza si lo aplazado más esta entrega supera `TOPE_BYTES = 400_000`, provisorio hasta el ensayo.
  Archivar el intent con aplazos o críticos abiertos frena.

### Tarea 2: corrida (REQ-3, 4, 5, 6, 7, 11, 12, 13)
- `correr --rama R [--pedido msg_…]`. Copia el commit con `git archive`. El pedido lleva el diff, los artefactos del intent, House
  Rules y el resultado del CI de ese commit («sin CI» si no hay); lo que afirma el implementador va aparte, como dato sin comprobar.
  Un suelto se juzga contra `--pedido` o, si falta, contra sus mensajes de commit.
- `partir(lista, tope) -> list[list]`: por paquete, con sus pruebas; un blob repetido se lee una vez. Más de tres partes se rechaza.
- `comprobar(respuesta, parte, requisitos) -> list[str]`: citas que existen en el commit (en la base, si se borró), todos los archivos
  y un veredicto por REQ. Algo en la lista deja la revisión `incompleta`.
- Antes de cada corrida, `codex debug prompt-input` no puede listar apps. Si los eventos muestran una llamada a una, es `fallida`.
- `repartir reservar` antes y `repartir cerrar` siempre después; con salida 3 no arranca y dice la hora.
- Pasadas 2 y 3: solo la diferencia y los críticos abiertos. Una cuarta se rechaza y manda a Denis.

### Tarea 3: críticos y permisos (REQ-8, 9, 10, 11, 16)
- `refutar --critico K --worker CTX`: comprueba al worker con `firma.verificar_revisor`, tarea `refutación K`, y que no sea de Codex.
  Guarda la réplica; Astra contesta `retirado` o `mantenido` en la pasada siguiente. La segunda réplica se rechaza.
- `pedir (modo M [--sueltos] | aceptar K | saltear --rama R)` arma asunto y cuerpo, con la huella; `habilitar --pregunta MSG` exige la
  respuesta estricta de `control.respuesta_de_denis`.
- `pedir modo freno` se rechaza sin un ensayo de 3 de 4 fallas y cero críticos falsos. `--sueltos` muestra el consumo medido.
- La salida separa «frena», «arreglar antes de integrar» (importantes confirmados) y «no frena» (sospechas, enfoque).

### Tarea 4: enganche en `freno` y servicio (REQ-1, 11, 13, 14)
- `check_integrity`, con la firma de `check_touched_tests`, en los cuatro sitios y antes de `authorize`.
- Verbo `integridad` del servicio. `correr` sale en una unidad propia con `systemd-run --user` y `RuntimeMaxSec=3600`; `estado --rama R`
  dice cómo va. Solo recibe rama, acción e identificadores.

### Tarea 5: medir (REQ-15, 16, 17)
- Paso `integridad` en `hallazgo` y `medidas.py`, con clave `integridad:i_…`.
- `ensayo --caso C`: aplica el parche sembrado sobre su base, corre y compara, sin dar recibo.
- `cuenta`: confirmados, falsos, quién cerró cada crítico, únicos, preguntas, consumo y aplazos con su edad, contra los umbrales. Al
  llegar a 20 cierres o cuatro semanas, `correr` avisa que toca evaluar; sin las cuatro fallas repetidas, la evaluación no cierra.

### Tarea 6: textos (todos)
Cuándo correr, aplazar, refutar y preguntar. Concilio y, con el texto exacto, un OK aparte de Denis antes de integrarlos.

### Tarea 7: adversario y ensayo real (REQ-16 y todos)
Necesita `reservar` y `cerrar` en `main`. Un adversario de otra familia intenta romper 1 a 5. Después, seis corridas: tres rangos viejos
con escapes registrados (`df3ba2f6..91cf5cfb`, `f74f3880..e29c9088`, `c42f193e..90c0c50c`), dos con las cuatro fallas sembradas y uno
limpio; al menos dos son arreglos sueltos. Con eso se corrigen `TOPE_BYTES` y el costo en `repartir`. Si no pasa, se para y decide Denis.

## Tests a escribir
| Caso sembrado | REQ |
| --- | --- |
| Código de un intent activo o protegido sin recibo frena; documentos y revert pasan; sacar un archivo de la lista revisada frena | 1 |
| Aplazar pasa; superar el tope o archivar con un aplazo frena | 2 |
| El pedido marca como no confiables los comentarios y separa lo que dice el implementador; falta uno de los dos veredictos: incompleta | 3 |
| Un hallazgo sin severidad, línea, evidencia o impacto: incompleta; ninguno: lo dice | 4 |
| Cita inventada, archivo sin ver o REQ sin veredicto: incompleta | 5 |
| 900 KB dan partes sin archivos repetidos; un blob repetido se lee una vez; más de tres partes se rechaza | 6 |
| La segunda pasada recibe solo lo nuevo; la cuarta se rechaza | 7 |
| Crítico abierto frena; arreglado, aceptado o refutado, no | 8 |
| No refuta quien implementó ni un worker de Codex; Astra lo mantiene: sigue frenado; segunda réplica rechazada | 9 |
| Sospecha, enfoque y estilo no frenan; un importante sale en «arreglar antes» | 10 |
| Fallida, sin cuota, cortada o incompleta no deja recibo; un «a» con comentario no autoriza | 11 |
| Reserva con salida 3: Codex no se llama | 12 |
| El comando lleva todos los límites; una app en la lista o en los eventos: no hay recibo | 13 |
| Desde `aislado` no se puede escribir `integridad.jsonl`, y el servicio no acepta un resultado | 14 |
| `cuenta` da confirmados, falsos, consumo y autor de cada cierre de crítico | 15 |
| Sin archivo, apagado; en ensayo pasa y anota; `freno` sin ensayo aprobado se rechaza; suelto con `sueltos` en falso no frena | 16 |
| 20 cierres o cuatro semanas avisan; sin las cuatro fallas, la evaluación no cierra | 17 |

## A mirar en la revisión
- `main` avanza después de la revisión y toca un archivo revisado: vuelve a pedir pasada solo por ese archivo.
- Dos `correr` a la vez sobre la misma rama: la segunda se rechaza sin gastar cuota.
- Codex termina bien con un JSON cortado: `incompleta`, y la reserva se cierra.
- Un crítico en un archivo borrado o renombrado: la cita se busca en la base.
- La máquina se apaga a mitad de una corrida: el reintento no queda trabado.
Cada uno lleva su test, en la tarea dueña: el primero en la 1, el resto en la 2.

## Riesgos
- Un error en la puerta frena a todos los repos con `freno`: por eso sale del camino antes de leer nada más si el modo es apagado.
- Sin cuota, los cierres esperan (Concerns del spec).
- Cambiar `freno` vence los certificados de segundo plano.
- `hallazgos.jsonl` con el paso nuevo lo cuenta como corrupto un checkout viejo.

## Entrega y vuelta atrás
Antes de la prueba final: `feat/reparto-por-margen` en `main` y `main` traído; suites en verde; ensayo aprobado y OK de los textos en
`avance.md`; `/code-review high` y `pr-review-toolkit` resueltos.
Después del merge: actualizar el plugin en los dos perfiles; repetir `probar-frenos` por ejecutor; `pedir modo ensayo`. El freno se
pide después, con los cierres del ensayo a la vista.
Comprobación: `integridad.py cuenta` dice «apagado» y un merge de prueba en un clon pasa; en ensayo, uno sin revisión pasa y queda
anotado.
Señal para volver atrás: un cambio legítimo que no puede entrar siguiendo el mensaje, o un error de la puerta con el modo apagado.
Cómo deshacer: modo apagado; si no alcanza, `git diff --binary <previo> <nuevo> | git apply -R --index`, commit, push y `probar-frenos`.

## Prueba
`python3 tests/ci.py`, los escenarios nuevos y, en un repo descartable, el recorrido completo en foco y en `aislado`.
