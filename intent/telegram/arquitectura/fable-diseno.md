# Diseño de Fable: preguntas por Telegram

Medido sin terminal de Orca (`env -i`): `estado --json` tarda 0,7–4 s por proyecto e
`inbox --limit 1 --json`, 0,11 s. `reply` no lo probé: escribe.

## 1. Bot y ciclo de vida
**Elección:** un proceso propio, `supervisar/skills/supervisar/scripts/telegram` (Python 3 sin
dependencias), con una unidad `systemd --user` en los dotfiles que lo arranca con la sesión y lo
reinicia, como `colector` (`supervisar-colector.service`); sin repo nuevo. Su archivo de estado
(`~/.local/state/supervisar/telegram/`, permisos de `colector:380-384`) solo recuerda qué mensaje
corresponde a cada `msg_id`: si se pierde, reenvía las abiertas.
Sin red, reintenta y reconcilia al volver. Sin runtime de Orca no cierra nada, manda un solo aviso
y rechaza los toques; no encola respuestas, porque llegarían vencidas.
**Descarté:** el plugin `supervisar-orca`: vive solo con la app abierta, no declara red
(`orca-plugin.json:10-18`) y lo toca `feat/panel-claridad`.
**Supuesto:** «sin depender de Orca abierto» habla de la ventana, el relay y el bot de Orca; el
runtime es inevitable: ahí viven el inbox y los orquestadores. El spec debería decirlo.

## 2. Contrato de datos
**Elección:** leer como el plugin (`fuentes.ts:27-48`): `orca repo list --json`, exigir
`<git-common-dir>/supervisar/run` y correr `estado --json` en cada raíz, con `estado` como archivo
vecino (`estado:433`) y la salida validada por lista de campos (`fuentes.ts:52-59`). Relee cuando
cambia el id más nuevo del inbox (orden observado, no documentado) y completo cada pocos minutos,
también por los cierres sin mensaje (`estado:333-349`).
Responde con `orca orchestration reply --id <msg_id> --body-file -`: con opciones, la cadena exacta
`options[i]`, como el panel (`panel.tsx:303`), que `answer_label` acepta (`estado:241-261`); sin
opciones, el texto de Denis tal cual.
**Descarté:** rederivar del inbox qué está abierto: duplicaría `estado:264-373`, que panel y
supervisor ya comparten.
**Supuesto:** `reply` funciona sin `ORCA_TERMINAL_HANDLE` (160 de 753 `Re:` tienen remitente
`run:…`). Si no, va desde una terminal temporal, como el plugin (`fuentes.ts:900-903`).

## 3. Resumen de «Más»
**Elección:** un campo opcional `resumen:` en el cuerpo de la `pregunta:`, con la gramática
`clave: valor · ` de siempre; cambia una fila (`SKILL.md:138`): una línea, hasta 500 caracteres,
sin secretos. `estado` suma `summary` al JSON de cada pregunta (vacío si falta), leído hasta la
próxima clave conocida o el final. «Más» edita el mismo mensaje: el aviso de `answerCallbackQuery`
admite 200 caracteres.
Compatibilidad: sin `resumen` no hay botón; un `estado` viejo ignora la clave (`estado:205-238`;
el inbox ya trae 6 claves sueltas); el plugin filtra por lista (`fuentes.ts:52-59`) y el bot de
Orca usa `Question` (`protocol.ts:1-11`).
**Descarté:** que el bot lea el archivo de `contexto:`: mandaría a Telegram un archivo nombrado por
un mensaje. Un quinto asunto rompe «solo estos cuatro» (`SKILL.md:131`).

## 4. Consistencia entre canales
**Elección:** la única verdad es el inbox leído por `estado`; el bot es una proyección, como el
panel. En cada lectura correcta de un proyecto: abierta sin publicar, mensaje con botones;
publicada que pasó a `closed_questions`, se edita con el motivo y sin botones (editar no vence;
borrar, a las 48 h); en `conflicts` o `caidos`, se marca y se reactiva si vuelve a `questions`. Al
revés no hay nada que construir: `estado` cierra lo que recibió un `reply`.
Doble respuesta: un proceso atiende los toques en serie; ante cada uno relee `estado` y responde
solo si el `msg_id` sigue en `questions`, como `worker.ts:274-294`. La carrera restante la resuelve
el protocolo: vale la primera válida, una igual se ignora y una distinta hace repreguntar
(`SKILL.md:173-187`); por eso un toque reentregado no duplica.
El vínculo viaja en `callback_data` (`r:<msg_id>:<índice>`; ids de 12–40 caracteres, entran en 64
bytes), no en el estado local.
**Descarté:** un registro propio de respondidas: se desvía de `estado`. Resolver conflictos con
`definitiva:` sigue en el panel.

## 5. Seguridad y configuración
**Elección:** `~/.config/supervisar/telegram.toml` (0600, fuera del repo y de los dotfiles) con
`token` y `chat_id`; con permisos abiertos, formato inválido o `getMe` fallido, no arranca. El
token no pasa por variables de entorno (lo heredarían `orca` y `estado`), argumentos, unidad ni
logs: como va en la URL, el único envoltorio HTTP registra método y código, nunca la URL. Cada
update se valida al entrar (chat privado, `from.id`, formato de `callback_data`); lo ajeno se
descarta sin contestar.
**Descarté:** `EnvironmentFile` (filtra a los hijos) y aprender el chat del primer `/start`.

## 6. Trabajo en paralelo
No toca `supervisar-orca/src` ni sus tests: solo `estado` (que `feat/panel-claridad` no cambia),
`SKILL.md`, el script nuevo, `supervisar/tests/` y la copia idéntica `supervisar-orca/scripts/estado`
(`tests/supervisar-orca-copia.sh:13-18`). Que el panel muestre el resumen va en otro intent.

## Riesgos
- Preguntas y resúmenes salen a Telegram (chats en la nube).
- Si el bot muere, el silencio parece «sin preguntas»: un comando `/estado`.
- Los agentes pueden leer el token (mismo usuario): regla de permisos en los dos perfiles.
- Quien tome la cuenta de Telegram responde por Denis: verificación en dos pasos.

## Pruebas del plan
1. Antes de construir: un `reply` sin terminal a una pregunta de prueba llega, se aplica y `estado`
   la cierra.
2. Propiedad: agregar ` · resumen: X` a cualquier cuerpo deja iguales `options`, `recommended` y
   `context`.
3. Con Telegram y `orca` falsos: cierre desde otro canal, toque sobre una cerrada, lectura fallida
   que no cierra nada, update repetido, chat ajeno y token ausente de los logs.
4. En real: respuesta simultánea en panel y Telegram, Orca sin ventana (`orca serve`), corte de red
   y celular fuera de casa.

Modelo: claude-fable-5-2 · effort: max
