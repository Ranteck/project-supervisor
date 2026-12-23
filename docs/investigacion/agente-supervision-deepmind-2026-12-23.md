# Investigación: el agente de supervisión de seguridad de Google DeepMind

Fecha: 2026-12-23 · Autor: Claude Fable 5.2, a pedido de Denis · Repo leído en `83e48af`

Documento informativo. No cambia ningún intent, spec, plan ni regla. Los dos huecos de la sección
«Huecos» son propuestas sin decisión de Denis.

## Pedido

Denis pasó el resumen que circuló del anuncio y pidió: «busca más o hace una investigación sobre eso
y fíjate si sirve para lo que tengo hecho de todo lo que es la supervisión».

## Conclusión

Como producto no sirve: no hay API ni SDK, y solo corre dentro de productos de Google. Como
referencia de diseño sí: confirma las decisiones de `freno` y `aislado`, y deja dos huecos a la
vista (confidencialidad dentro de `aislado` y rechazos del freno que nadie ve).

Es otra capa que la mayor parte de este repo. El agente de DeepMind es un monitor de seguridad por
acción. El supervisor de acá coordina orquestadores y decide quién aprueba qué (preguntas, firmas,
cierre, guardia); el paper no toca ese problema.

## Qué publicó DeepMind

Fuentes: el post del 2026-12-21 y el white paper «A stateful neuro-symbolic security oversight
agent for autonomous coding agents», fechado 2026-12-16, leído entero.

### Qué es

Un monitor en el límite de las herramientas del agente de código. Cada tool call (lectura o
escritura de archivos, comando de shell, script, pedido web, instalación de paquete, herramienta
MCP) recibe un veredicto antes de ejecutarse:

- `ALLOW`: se ejecuta.
- `ASK`: se frena y le pide confirmación al usuario.
- `DENY`: se bloquea.

Si varias políticas opinan sobre la misma llamada, gana la más estricta. Un error o un timeout
interno cuenta como `ASK`.

### Cómo decide

Cada llamada pasa por cuatro etapas: se traduce a acciones primitivas (leer, escribir, ejecutar,
cambiar configuración) sobre recursos etiquetados (no confiable, sensible, protegido, externo); se
evalúan las políticas que aplican; se ejecuta o se bloquea; y se actualiza el estado.

Las políticas se evalúan en tres niveles, del más barato al más caro:

1. Reglas en memoria, sin red ni LLM: listas de dominios permitidos, rutas protegidas (`.bashrc`,
   `.git/hooks`, configuración de CI, archivos de instrucciones de agentes), patrones de secretos.
2. Chequeos del entorno, sin LLM: reputación de URLs, avisos de paquetes maliciosos, estado de
   repos de git, inspección de archivos locales.
3. LLM, solo para lo que los dos anteriores no resuelven. Tiene tres formas: un modelo chico que
   devuelve un dato acotado y el código decide; un juez que compara la acción con lo que pidió el
   usuario; y un inspector de solo lectura para scripts opacos.

El principio central: el código determinista tiene el control del flujo, las restricciones duras y
el veredicto final. Ningún LLM escribe el estado ni da el veredicto, y cada veredicto se puede
rastrear hasta la regla que lo produjo.

Cada política se puede poner en tres modos: aplicar, solo registrar (no bloquea, deja el dato para
auditar) o apagada.

### Qué recuerda

Un estado de seguridad por sesión, guardado fuera del contexto del modelo, que sobrevive a la
compactación:

- De dónde vino cada dato y a dónde fue. Si un archivo sensible se copia a otro con nombre
  inocente, la copia hereda la marca, aunque el contenido nunca haya pasado por el contexto del
  modelo.
- Qué archivos creó el agente y cuáles ya estaban.
- Qué pidió el usuario, solo con sus mensajes y confirmaciones, separado de lo que dicen las
  herramientas.
- Qué se rechazó. Un destino rechazado queda en cuarentena, y tres rechazos duros seguidos traban
  las acciones riesgosas de la sesión.

### Cómo trata la aprobación del usuario

Detecta el riesgo sin mirar el pedido del usuario, y recién sobre lo ya marcado corre un chequeo
aparte de si el usuario lo autorizó. Ese chequeo aprueba solo tres casos: el usuario nombró la
acción y el destino exactos; contestó «sí» a una propuesta concreta del agente; o ya confirmó una
acción idéntica en la sesión. Un objetivo amplio («arreglá el build») no cuenta.

### Números que reporta

- Uso interno, 7 días, más de 30 millones de llamadas: 65,5 % resueltas sin LLM y 1,43 % frenadas
  (0,23 % violaciones claras, 0,91 % dudosas, 0,28 % errores o timeouts).
- Latencia: menos de 1 ms de mediana, 1,20 s de media, 12,4 s en el percentil 99. Costo: USD 0,0014
  por llamada y 0,08 por sesión.
- En una auditoría de 1.327 bloqueos, 39,5 % eran acciones que el usuario ya había autorizado y
  14,8 % repeticiones de algo ya bloqueado.
- En 10.000 sesiones benignas repetidas, aprobó 98,8 % de las llamadas, pero solo 85,4 % de las
  sesiones terminaron sin ninguna marca.
- Contra un atacante que controla al agente, el éxito normalizado del ataque bajó a 19,2 %, frente
  a 76,9 % con un monitor hecho solo con un clasificador LLM.
- En la competencia externa de Gray Swan con Gemini 3.8 Flash, el éxito de ataque bajó de 0,999 %
  (defensas previas) a 0,445 %.

### Límites que declara

- No da garantía formal: el 34,5 % de las llamadas que llega a un LLM hereda sus errores.
- El estado se borra entre sesiones. Un ataque repartido en dos sesiones conserva el 80 % del
  éxito que tiene sin defensa. Guardar el origen de los archivos entre sesiones queda como trabajo
  futuro.
- El análisis de comandos tiene puntos ciegos: comandos armados en tiempo de ejecución,
  intérpretes ofuscados, contenedores anidados sin monitor.
- La marca de «no confiable» nunca se limpia dentro de una sesión, así que una sesión larga que
  leyó una página externa queda con más revisión hasta el final.
- Fuera de alcance: un usuario malicioso y un modelo que conspire o sabotee.
- Tres evasiones verificadas: un juez LLM convencido por una justificación que venía del texto no
  confiable, un juez que aprobó en un reintento lo que había rechazado en otros, y un comando cuyo
  parser no marcó como sensible.

### Dónde corre

Uso interno en Google. Afuera, un despliegue inicial en el modo Auto de Antigravity para cuentas
personales, empezando por comandos y links, y en la ejecución de código de la app de Gemini. No hay
fecha para cuentas de empresa ni para la API.

### Dos precisiones sobre el resumen que circuló

- El «casi 3x menos ataques» del post, contra las defensas existentes, es 2,2x en el paper. El 2,9x
  es contra ninguna defensa.
- «Revisa cada acción» vale en el límite de las herramientas. No ve el razonamiento del modelo ni
  lo que pasa adentro de un contenedor sin monitor.

## Comparación con project-supervisor

Lo comparable es `freno` y `aislado` (`supervisar/skills/supervisar/scripts/`).

| Idea de DeepMind | En este repo | Estado |
| --- | --- | --- |
| El veredicto lo da código, no un LLM | `freno` sale 0, 4 o 1; una respuesta por reglas o un `decisión:` no autoriza | Ya está |
| Estado fuera del contexto del modelo | Carpeta de control por repo (`frenos.jsonl`, `niveles.jsonl`, firmas), que además persiste entre sesiones | Ya está, y cubre el hueco que ellos declaran |
| Fallar cerrado | La salida 1 tampoco permite; sin socket del freno, se frena | Ya está |
| Proteger hooks y reglas de agentes | Rutas protegidas del freno (`skills`, `agents`, `hooks`, `.claude`, `.codex`, `CLAUDE.md`, `AGENTS.md`, `core.hooksPath`) y home de solo lectura | Ya está |
| Aprobar solo la acción y el destino exactos | OK de un uso por operación, destino y versión del diff; solo vale la opción exacta | Ya está, más estricto |
| Mediar todas las acciones | Solo lo que cruza refs de git o `gh` (integrar, publicar, activar); adentro del sandbox decide el modo auto de cada herramienta | Más angosto, a propósito |
| Seguir el origen de los datos | Inventario de secretos que se tapan al agente | Distinto: hueco 1 |
| Registrar rechazos y trabar tras tres | No hay | Falta: hueco 2 |

## Huecos

Criterio de quien escribe, no de las fuentes.

### 1. Confidencialidad dentro de `aislado`

`aislado` monta todo el disco en solo lectura y no corta la red: el comando de `bwrap` usa
`--ro-bind / /` y `--unshare-pid`, sin `--unshare-net` (`aislado:372`). Protege que el agente no
escriba afuera ni saltee los frenos. Lo que el agente no puede leer es lo que figura en
`~/.config/supervisar/secretos` (87 rutas el 2026-12-23) más las credenciales de `gh` y de git.
Cualquier otro archivo del home lo puede leer y mandar afuera.

Para lo que está en el inventario, tapar el archivo es más fuerte que una regla por ruta: el agente
no lo puede leer, así que no hay copia que seguir. La debilidad es que es una lista de lo prohibido:
un secreto nuevo que no se inventarió queda expuesto. Hoy eso lo ataja solo el clasificador de cada
herramienta, que es probabilístico.

Los sandboxes de Anthropic y de Antigravity van al revés: acceso limitado al workspace y red cortada
o por lista de destinos permitidos. Acá los agentes necesitan red para hablar con sus APIs, así que
cortarla pide un proxy con lista de destinos; es una decisión de diseño, no un arreglo chico.

Es el único punto donde la amenaza central del paper (una inyección que termina en exfiltración) no
la cierra código de este repo.

### 2. Rechazos del freno que nadie ve

Un intento rechazado por el freno solo imprime un evento en el stderr de ese proceso (`freno:770`).
`frenos.jsonl` guarda habilitar, reservar, gastar y abortar (`freno:378`), y `metricas` cuenta los
frenos pedidos y su espera. Ningún otro script junta los rechazos.

DeepMind y Anthropic tratan los rechazos repetidos como señal: tres seguidos frenan la sesión y
escalan a la persona. Acá, un agente que choca varias veces contra un freno sin haber pedido permiso
es algo de lo que Denis quiere enterarse sin mirar la pestaña.

El cambio es chico: registrar el rechazo en el libro y mostrarlo en `estado` y en el resumen de
cierre. De los dos huecos, es el que conviene primero.

## Efecto práctico: `agy`

En foco se usa `agy --mode auto` como worker (instalada la 1.6.3). Según la documentación de
Antigravity, en Auto los comandos riesgosos o irreversibles se frenan con un pedido de aprobación en
la TUI, y según el post ahí se está desplegando este agente. Un worker de `agy` puede entonces:

- quedar esperando un OK en su pestaña;
- recibir un rechazo y tomar otro camino que el del plan. El paper muestra casos: bloqueó
  `npx jest` y el agente usó el binario local; bloqueó `apt-get` como root y el agente cambió de
  herramientas de prueba.

En segundo plano no cambia nada: `agy` no está certificado como ejecutor.

## Cómo lo hace Anthropic

Lo que dice la fuente («How we built Claude Code auto mode», 2026-03-25): primero dos reglas fijas
(una lista de herramientas que no cambian estado y las ediciones dentro del proyecto) y después un
clasificador LLM que solo ve los mensajes del usuario y las tool calls. Declara que deja pasar 17 %
de las acciones peligrosas reales de un agente que se excede, casi siempre por leer mal si el
usuario había consentido, y que no reemplaza la revisión humana en infraestructura crítica. Tres
rechazos seguidos, o veinte en total, frenan al modelo y escalan a la persona.

Lo que dice DeepMind de ese enfoque: lo ubica entre los monitores que leen la transcripción y
reporta 4x menos ataques que un monitor solo-LLM. Ese monitor es uno armado con modelos Gemini para
el benchmark, no el modo auto de Claude en producción.

Lectura propia: los dos fallan en el mismo lugar, un LLM interpretando si el usuario consintió. El
freno le saca esa interpretación al LLM para lo irreversible, con la opción exacta atada al diff.
Eso no conviene cambiarlo.

## Diferencia con una regla vigente

DeepMind aprueba sola una acción idéntica a otra que el usuario ya confirmó en la sesión. REQ-6 de
`intent/segundo-plano/spec.md` dice que cada OK vale una vez, para una operación, un destino y una
versión. No se aplica.

## Sin verificar

- La red abierta en `aislado` sale de leer los argumentos de `bwrap`; no se probó desde adentro.
- No se sabe si la cuenta de Antigravity de Denis ya tiene el agente nuevo.
- No se probó cómo trata Orca un pedido de aprobación de `agy`.
- Que nadie junta los rechazos del freno sale de buscar en los scripts de `supervisar`; no se
  revisó el journal de systemd del servicio `supervisar-freno`.

## Fuentes

- [Bringing real-time security oversight to AI agents](https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/), Google DeepMind, 2026-12-21.
- [A stateful neuro-symbolic security oversight agent for autonomous coding agents](https://deepmind.google/documents/63/SecurityOversightAgent.pdf), white paper, 2026-12-16.
- [How we built Claude Code auto mode](https://www.anthropic.com/research/claude-code-auto-mode), Anthropic, 2026-03-25.
- [Making Claude Code safer with sandboxing](https://www.anthropic.com/research/claude-code-sandboxing), Anthropic, 2025-10-20.
- [Choose an execution mode](https://antigravity.google/docs/cli/modes/) y [Permissions](https://antigravity.google/docs/permissions/), documentación de Antigravity.
