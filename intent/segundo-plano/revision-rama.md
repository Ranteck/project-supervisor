# Hallazgos de la revisión de toda la rama (`origin/main...edb8156`)
Lista de trabajo: se arregla en una sola tanda cuando lleguen todas las revisiones. Scripts en `supervisar/skills/supervisar/scripts/`.
**V** = comprobado en el código por el orquestador. Sin marca = falta comprobar antes de encargar el arreglo.

## Tipos y formatos (`pr-review-toolkit`)
- T1 **crítico V** `control.py` (`respuesta_de_denis`) con `estado:302`: `a, pero todavía no` o `a - no` vale como `a`; un «no, pará» posterior se ignora.
  Arreglo: para autorizar, solo la etiqueta sola o con el texto exacto de su opción; una respuesta posterior sin etiqueta da `None`. No tocar `answer_label`.
- T2 importante V `firma:679-713`: una `tanda:` mal escrita desaparece y el intent se firma con la pregunta abierta. Rechazar si hay una inválida.
- T3 importante V `firma:989-1012`: la regresión crítica con `a` se libera con cualquier cambio de nivel posterior a la pregunta. Exigir `nuevo: foco` posterior a la
  respuesta y, después, uno a `segundo-plano`. El caso «a tras foco» de `test_firma.py` fija lo contrario: cambiarlo con su motivo.
- T4 importante V `cierre:133` y `492-505`: `.strip()` corta la primera fila de `git status` y bloquea por cambios dentro de `intent/`. Usar `-z`.
- T5 importante `cierre:257-318`: un punto bloqueante sin cita no se puede aceptar. Informarlo como error de formato.
- T6 importante `firma:1351`: en foco, `verificar` no mira los antecedentes de lo que firmó el orquestador.
- T7 importante V `test_cierre.py:48,203`: escribe el nivel en la ubicación vieja; los casos de segundo plano corren en foco y miran el HOME real.
- T8 menor `guardia:332`/`estado:757`: nombre visible de Orca contra nombre de carpeta. T9 menor `guardia:376`: un run con dos intents no se vigila.

## Fallas silenciosas (`pr-review-toolkit`)
- E1 **crítico V** `guardia:306-318,738-743`: un proyecto ilegible sale de la vigilancia y la pasada dice `success`. Conservarlo y salir `degraded`.
- E2 importante V `guardia:233`: con Orca roto desde el principio, `success`. Informar causa y `orca_failures`.
- E3 importante V `guardia:1063`, `estado:733`: nadie avisa si la guardia deja de correr. `estado` mira `updated_at`; guardar cada episodio al emitirlo.
- E4 importante `responder:353`: la respuesta sale sin registrar el canal y después «no hay OK vigente», sin causa visible.
- E5 importante V `firma:1106-1143`: sin `filesModified` o sin handle del revisor, acepta que el autor se revise. Rechazar.
- E6 importante V, acotado: nivel ilegible = foco es lo aprobado. Falta el aviso en `firma verificar`; `aislado` tiene que negar; `cierre frena`, comprobar la salida.
- E7 importante V `cierre:234-252`: una línea con `no cumple` o `no verificable` que no se interpreta se ignora. Agregarla a `errores`.
- E8 importante `freno:90,1213,1259`: se pierde la causa de los fallos de git, push y firma; un push vencido queda como resultado desconocido.
- E9 importante V `aislado:312,455`: una ruta del inventario que no existe no se tapa ni avisa. Decir cantidad y número de línea, nunca la ruta.
- E10 a E12 menores: `None` mezcla «no aprobó» con «no se pudo leer»; `aislado` informa solo el tipo de excepción; excepciones sin atrapar en `cierre` y `firma`.

## Comentarios y docs (`pr-review-toolkit`)
- C1 importante V: ninguna skill dice registrar la revisión de una decisión con `--sobre decision:<slug>/<n>`; sin eso, todas salen dudosas.
- C2 importante V `README.md`: «Merging by hand» no dice que `integrar` necesita `supervisar-freno.socket` ni la carpeta principal limpia en la rama principal.
- C3 importante V `README.md`: falta la puesta en marcha (inventario, hooks, unidades, certificación). Ejemplos ficticios, sin rutas reales.
- C4 importante V `assets/segundo-plano.md:170`: ofrece `antigravity`, que no se puede certificar.
- C5 importante V `assets/segundo-plano.md:37` y plantilla de `ai-native-sdlc`: decir que la sección lleva una única línea, `Ninguna.`
- C6 a C12 menores: `cierre revertir` solo cambia la cabecera; docstrings de `guardia`, `firma`, `freno` y `control.py` atrasados; perfil según ejecutor; orden de una frase.

## `/code-review high` (todos V)
- R1 importante `aislado:415-424`: un argumento de `bwrap` por objeto de git; con unos 2.900 objetos supera el tope de 9.000 y ningún agente arranca. Este repo ya
  tiene 2.087. Hay que conservar lo que protege: que el agente no pueda cambiar ni borrar objetos existentes.
- R2 importante `freno:1245` y `cierre:492`: cualquier archivo sin trackear frena la integración; la carpeta principal ya tiene dos. No contarlos en `freno`; en
  `cierre`, no contar los que generan los propios scripts.
- R3 = T4. R9 = T8, sube a importante. R10 = C1.
- R4 importante `freno:87,1252`: el push se corta a los 30 s y gasta el OK sin publicar. Plazo propio, y cliente y unidad acordes. Junto con E8.
- R5 importante `cierre:1003`: `MedidasError` sin atrapar tira `cierre resumen`. Junto con E12.
- R6 importante `guardia:701`: `terminal list` sin `--limit`; una lista recortada pasa por «Orca sin responder». Usar `--limit 10000`, como `estado:903`.
- R7 importante `freno:479-483`: si la carpeta del plugin cambia, el hook impide todo commit, también en ramas comunes. La salida rápida va antes de la comprobación, y
  documentar `freno instalar` tras cada update. Mirar también la vuelta atrás: revertir el merge borra el script.
- R8 importante `control.py:104-131`: una escritura cortada deja media línea y rompe el registro. Truncar al fallar y separar si falta el salto final.
- R11 importante `aislado:30`: `SUPERVISAR_CONTROL_DIR` no entra al aislamiento. Solo afecta a quien la use; Denis no.
- R12 menor `freno:876`: `gh pr --body foo merge 5` no se reconoce como merge. Negar opciones antes del subcomando.

## Tests (`pr-review-toolkit`)
Mutante vivo = el revisor rompió esa línea en una copia y los tests relacionados siguieron en verde. Falta repetir los que se encarguen.
- P1 = E5. P2 = T7: al corregir la fixture, comprobar también el `code` (`signature_mismatch`).
- P3 **crítico** (falta de test; hoy anda) `freno:370`, `cierre:390`: nunca se prueba que Denis conteste `b`. Va con T1.
- P4 importante `cierre:462`: una prueba final que falla con todas las líneas en `cumple`.
- P5 importante `aislado:324`: ejecutor vencido por otra versión, otra huella o ausente. Lo pide «Foco de revisión» del plan.
- P6 importante `firma:882,1090,1098,1155,1238`: tabla de rechazos del revisor, cada uno con su `code`; incluye al orquestador anterior tras un traspaso.
- P7 importante `freno:1021`: `gh repo delete|archive|rename` sin OK. P8 importante `freno:445,1254`: borrar la principal remota; `limpiar` una rama sin integrar.
- P9 importante `guardia:606,704,828`: reintento tras reinicio, `systemd-run` que falla y falla solo de `terminal list`.
- P10 importante `test_firma.py:594-800`: comprobar el `code`, no solo la salida 4; tanda sin su última pregunta; dos `sin-veredicto`; cabecera vencida en foco.
- P11 = E1. P12 menor: `responder:258` y `cierre:474,501,515`, una señal por caso; costo con cobertura completa.

## Adversario de la rama integrada (`task_99056a687f34`): aprobado con cambios
Ninguna vía desde el aislamiento hacia `main`, firmas, frenos, hooks o secretos.
- A1 = T8. A3 va con T3: `nivel._ahora()` trunca a segundos y Orca guarda milisegundos; un foco fijado en el mismo segundo que la respuesta no cuenta.
- A2 importante V `aislado:328`: la salida de `freno comprobar` se mezcla con la del comando aislado. A4 importante V `aislado:377`: caché de `uv` vacía, así que
  `uv run --offline --with pytest` (el comando de «Prueba» del plan) falla adentro.
- A5 menor `guardia:290`: dos worktrees del mismo repo duplican avisos. Mutantes vivos: `firma:720,827,1253`, `freno:148,444`, `aislado:324`.

## Desenlace
**Se arreglan** en cuatro tareas, sin archivos compartidos salvo las dos líneas de T1 en `freno` y `cierre`, que son de la primera:
1. `firma`, `control.py`, `nivel`: T1 con P3, T2, T3 con A3, T6, E5, E6 (aviso), R8, P6, P10, E12 (`firma`), mutantes de `firma`.
2. `freno`, `gh`, unidad del freno: R2, R4, E8, R7, R12, P7, P8, mutantes de `freno`.
3. `cierre`, `guardia`, `estado`, `responder` y sus copias: T4, T5, T7, T8, E1, E2, E3, E6 (`cierre`), E7, R2 (`cierre`), R5, R6, P4, P9, P12, A5.
4. `aislado` y `probar-frenos`: R1, E6, E9, E11, R11, P5, A2, A4.
Después, el orquestador: C1 a C12, copias y release, recertificar `codex`, audits del plugin y suites.

**Riesgo aceptado:** E4 y E10 (niega, y se resuelve repreguntando con `reemplaza a`); T9 (un run con dos intents ya sale como conflicto en `estado`); del
adversario: buzón compartido entre proyectos (cada repo tiene su supervisor), línea truncada posterior a un registro válido, `git branch -D` de una rama contenida en
otra (no se pierde el commit) y escribir el reflog de `main` desde el aislamiento (no mueve la rama).
**Hechos por el orquestador:** C1 (en `assets/segundo-plano.md`; `SKILL.md` está a 26 bytes de su tope), C2 a C6, C10 y C11. C7, C8, C9 y C12 son docstrings de archivos de
los workers: se corrigen después de integrarlos, junto con lo que el arreglo de R7 cambie en «Setup» y en «Cómo deshacer» del plan.
