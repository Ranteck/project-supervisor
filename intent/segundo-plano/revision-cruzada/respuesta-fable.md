# Respuesta de Fable a las objeciones: segundo-plano (8.4)
Modelo: Fable 5.2 (`claude-fable-5-2`), effort max.

Comprobé las citas de Astra; acepto las tres objeciones, con matices.

## 1. El freno alcanza al ejecutor
**Cambia.** (a) La garantía es el límite de acceso: las credenciales capaces del efecto quedan
fuera del alcance de agentes y procesos hijos; `soft_deny` y hooks, segunda capa.
(b) Un ejecutor trabaja en segundo plano
solo tras pasar la prueba de Astra. (c) El OK va atado a operación, destino y hash del diff, y vale
una vez; se pide cuando el diff existe, no al aprobar el plan. (d) El chequeo de integración va en
un hook de git (`reference-transaction` sobre la rama principal), que corre con cualquier ejecutor;
`CLAUDE.md` y `.claude/**`, que rigen desde el worktree, se comprueban antes de lanzar un agente ahí.

**Queda.** Las dos clases y el chequeo al integrar: el plugin rige recién tras el merge y su
actualización (comprobado).

**Matiz.** No prometo clasificar «justo antes del efecto» dentro de un script: por eso el límite de
acceso. Sin verificar: que el hook vete desde cada ejecutor (misma prueba). Un merge por la API de
GitHub no pasa por él.

## 2. Qué habilita el paso de etapa
**Cambia.** (a) Ruta delegada en `ai-native-sdlc` para segundo plano, sin invocar
`superpowers:brainstorming` ni `writing-plans`: su texto pide a la persona (7.0.2,
`brainstorming/SKILL.md:269-271`, `writing-plans/SKILL.md:181-185`). (b) Falla cerrado: sin firmante
válido no se avanza; «sin `Aprobó:` firmó Denis» vale solo para lo aceptado antes de la activación,
por historia de git. (c) Veredicto positivo de un revisor ajeno al autor sobre la versión exacta de
cada artefacto; un cambio en él o en su antecedente invalida esa aprobación y las que dependen.
`hallazgo revision` no guarda veredicto (`hallazgo:161-163`): se agrega.

**Queda.** Una tabla de firmantes en `AI-NATIVE-SDLC.md`; foco y `turno-noche` como hoy; tras dos
rondas sin acuerdo, pregunta a Denis. Lo que 8.3 y 8.4 mandarían a Denis lo decide el orquestador,
y el disenso abre el resumen.

## 3. Aviso separado de la recuperación
**Cambia.** La guardia avisa sola y ya no relanza supervisores: `notify-send` en la PC y, para el
celular, una sesión interactiva temporal fuera de Orca, limitada a `PushNotification`, con texto
fijo. Recuperar sigue siendo de Denis. La guardia anota el resultado (`pushSent`, `disabledReason`)
y deja visible lo no enviado.

**Queda.** Vigía y diálogo del supervisor para el orquestador caído; antes del login, sin cubrir.

**Condición.** «Mobile push requested» no es recepción: el servidor puede suprimir el push si
detecta actividad (documentación). El aviso al celular es MUST recién cuando pase la prueba con el
teléfono bloqueado en los dos perfiles.

## Diferencias menores
- Nivel: `<git-common-dir>/supervisar/nivel` (Astra): sigue el patrón de `run` y `terminal`, y cada
  supervisor escribe solo el suyo.
- Tanda: varias `pregunta:` con su `msg_id` en una tanda cerrada (Astra), con «todas las
  recomendadas» como primera opción: reusa gate, `definitiva:` y `metricas`. Las preguntas viven en
  el intent.
- Feature en curso: la regla de Astra (requisito 3), porque la delegación descansa en la tanda.

## Requisitos nuevos de Denis
El primero es el punto 2(c). Para el segundo, el resumen ordena las decisiones con señales que no
escribe su autor: (1) disenso registrado de un revisor o del arquitecto, o hallazgo dejado como
riesgo aceptado; (2) decisiones que ningún revisor independiente vio; (3) las apoyadas en algo «sin
verificar». Desempata el costo de revertir. El revisor de cierre, en contexto fresco, recibe la
lista sin ese orden y puede subir una con su motivo, nunca bajarla.

## Requisitos para el spec
Todos MUST:
1. Worktrees y perfiles leen un mismo nivel; sin archivo válido rige foco, con aviso; solo
   `nivel fijar` lo cambia y lo registra.
2. En foco, los escenarios actuales pasan sin editar.
3. Se delega solo en features cuyo intent Denis aceptó en segundo plano; al volver a foco, lo
   pendiente lo firma él.
4. Las preguntas del intent llegan en una tanda cerrada; una respuesta parcial deja abiertas las
   demás.
5. Spec y plan se aceptan solo con veredicto positivo de un revisor en contexto fresco, ajeno al
   autor, sobre esa versión exacta; si falta el firmante o el veredicto, o cambió algo, no se avanza.
6. Ningún efecto protegido ocurre ni se integra sin OK de Denis, desde ningún ejecutor ni script
   hijo; el OK va atado a destino y diff, y un cambio posterior lo invalida.
7. Cada duda tardía deja alternativas, motivo y cómo revertir; cada reversión de Denis queda
   registrada con su ID.
8. Cada caída cubierta avisa en 10 minutos, una vez por episodio, en la PC y, cuando pase la prueba
   de recepción, en el celular; una pausa no avisa.
9. El resumen de cierre abre con las decisiones en ese orden, cada una con cómo revertirla.
10. `metricas` da por feature las preguntas mostradas fuera de la tanda, las decisiones delegadas
    revertidas y la espera mayor de un freno.

## Para Denis
Sin desacuerdos entre los arquitectos. Quedan para él:
- El texto de la enmienda de reglas (ruta delegada, plan mode).
- Si la prueba de ejecutores falla en trading-engine: resolverlo antes o empezar el
  piloto solo con project-supervisor.
- Si el push no llega al teléfono: aceptar ese caso sin cubrir afuera.
