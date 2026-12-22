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

## Pendientes de llegar
`pr-review-toolkit` tests, `/code-review high`, adversario (`task_99056a687f34`) y suites completas.
