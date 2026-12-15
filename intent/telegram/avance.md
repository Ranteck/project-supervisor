## 2026-12-15 · paso 1: reply sin terminal

**No funciona en Orca 1.4.310.** Con el entorno limpio y la invocación del
plan, `reply` requiere identificar al remitente. Salió con código 1, el
orquestador quedó sin `Re:` y la pregunta siguió abierta.

### Preparación

Desde el worktree `feat/telegram` guardé la ruta absoluta de `estado`.
Inicialicé un repo Git temporal con rama `main` y un commit con
`intent/prueba/intent.md`. Todos los comandos de la prueba corrieron desde
`/tmp/telegram-reply.BnwLGhwM`.

```sh
shim=$(dirname "$ORCA_CLI_COMMAND")
export PATH="/usr/bin:$shim"
orca repo add --path "$PWD" --kind git --json
orca terminal create --worktree "path:$PWD" --title "Telegram prueba supervisor" --json
orca terminal create --worktree "path:$PWD" --title "Telegram prueba orquestador" --json

sup_term=term_a4463c22-f631-4f7e-8615-23fadbd6cc92
orq_term=term_6c43b95c-7221-408e-ae58-c7a1ecf17336
orca orchestration run-create --from "$sup_term" --objective "Telegram prueba supervisor BnwLGhwM" --json
orca orchestration run-create --from "$orq_term" --objective "intent/prueba/intent.md (Telegram BnwLGhwM)" --json
sup=run_ca54ad58eb5c
orq=run_f8e677c796b0

mkdir -p .git/supervisar
printf '%s\n' "$sup" > .git/supervisar/run
printf '%s\n' "$sup_term" > .git/supervisar/terminal
ORCA_TERMINAL_HANDLE="$orq_term" orca orchestration send --to "run:$sup" \
  --subject 'alta: intent/prueba/intent.md' \
  --body "proyecto: $PWD · rama: main · run: $orq · sesión: telegram-prueba-BnwLGhwM · perfil: claude" \
  --json --full
ORCA_TERMINAL_HANDLE="$orq_term" orca orchestration send --to "run:$sup" \
  --subject 'pregunta: ¿Qué opción elegís para la prueba?' \
  --body 'opciones: a) x · b) y · contexto: intent/prueba/intent.md' --json --full
```

El supervisor recibió en su buzón el alta `msg_28074dec2cd7` y la pregunta
`msg_8e19e01fa663`. Ambos envíos devolvieron `ok: true` con
`recipient_delivery_held`. Las terminales eran shells de prueba, sin un
agente al que Orca pudiera notificar. `estado` leyó el buzón y registró
la pregunta abierta con las dos opciones esperadas.

### Invocación y resultado

```sh
msg=msg_8e19e01fa663
env -i HOME="$HOME" PATH="/usr/bin:$shim" "$estado" --json
printf '%s' 'a) x' | env -i HOME="$HOME" PATH="/usr/bin:$shim" \
  orca orchestration reply --id "$msg" --body-file -
orca orchestration inbox --run "$orq" --terminal "$orq_term" --json --full |
  jq --arg msg "$msg" '[.result.messages[] | select(.thread_id == $msg)]'
env -i HOME="$HOME" PATH="/usr/bin:$shim" "$estado" --json
```

`reply` devolvió por stderr
`error: no_active_sender_terminal: Could not determine the calling terminal for this orchestration command.`
El CLI indicó que necesita `--from` con el handle propio o
`ORCA_TERMINAL_HANDLE` de una terminal activa. El filtro del buzón devolvió
`[]`, también al consultar solo con `--terminal "$orq_term"`.

Proyección de `estado --json` idéntica antes y después:

```json
{
  "questions": [
    {
      "msg_id": "msg_8e19e01fa663",
      "run": "run_f8e677c796b0",
      "options": ["a) x", "b) y"]
    }
  ],
  "closed_questions": {},
  "caidos": []
}
```

### Limpieza y decisión pendiente

`orca terminal close --worktree "path:$PWD" --all --json` confirmó
`closed: 2` y `stopped: 2`. Tras verificar el setup por ruta e ID,
`orca project setup-delete --setup edf7abc0-3dd5-4682-981e-2e843c06c905 --host local --force --json`
retiró el registro de prueba. `--force` hizo falta por los detalles guardados
de ese workspace. Confirmé que desapareció de `repo list` y borré el repo con
`find /tmp/telegram-reply.BnwLGhwM -depth -delete`. El CLI no ofrece cierre ni
archivo de runs. `run-show` confirmó que los dos runs de prueba aún existen.

**Pregunta:** ¿Qué identidad deberá usar Telegram para enviar el `reply`
desde fuera de una terminal de Orca? El resto del plan queda pendiente de esa
decisión y de verificar el cierre de la pregunta con la vía elegida.

### Variante con `--from` (orquestador, 2026-12-15)

El CLI pide el remitente. Con el run del supervisor de prueba como remitente, la misma invocación
funciona:

```sh
printf '%s' 'a) x' | env -i HOME="$HOME" PATH="/usr/bin:$shim" \
  orca orchestration reply --id msg_8e19e01fa663 --from run:run_ca54ad58eb5c --body-file - --json
# {"ok":true,"result":{"messageId":"msg_e3540675ea25"}}
```

El buzón del orquestador recibe `msg_e3540675ea25` con `from_handle: run:run_ca54ad58eb5c`,
`thread_id: msg_8e19e01fa663` y asunto `Re: pregunta: …`. `estado --json` (entorno limpio, repo
temporal con `supervisar/run` = `run_ca54ad58eb5c`) da
`closed_questions.msg_8e19e01fa663 = {reason: answered, answers: ["a) x"]}`.

**Veredicto:** funciona con `--from run:<run del supervisor del proyecto>` (el contenido de
`<git-common-dir>/supervisar/run`). El bot responde en nombre del supervisor, como el panel. Los
pasos 3 y 4 usan esa invocación.
