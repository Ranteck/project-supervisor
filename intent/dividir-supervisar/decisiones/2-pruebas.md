# 2. Qué se corre antes de integrar
Estado: aceptada · 2026-12-27 · msg_8e6c05ee44d6 · Fecha: 2026-12-27 · Firmó: orquestador

## Contexto
El intent exige las pruebas que propuso Fable, sin recortes. Al revisarlas aparecieron cuatro huecos:
- E5, propuesto como arranque del supervisor, arranca un orquestador. El del supervisor es E13.
- `correr-escenario` manda leer los archivos de la skill, lo que taparía que un agente no abra su parte, y solo
  devuelve la respuesta final, sin las lecturas ni su orden.
- `correr-escenario` antepone «Contexto común para los orquestadores» a todos los casos, usa modelos más chicos y no
  fija el esfuerzo. En los arranques eso le dice al agente qué rol tiene.
- Ningún caso cubre retomar un traspaso, que es como arranca la mayoría de las sesiones.

## Opciones
- **La lista de Fable tal cual.** Contras: aprobaría sin probar el arranque del supervisor.
- **La lista de Fable más los casos que faltan.** Contras: unas 50 corridas más.

## Elegida y por qué
La segunda. Todo corre en Opus, con el esfuerzo real de cada rol.

| Grupo | Casos | Corridas | Frena |
| --- | --- | --- | --- |
| Arranque, solo después | E1, E5 y E13, 20 cada uno; E63 y E108, 10 cada uno; retomar un traspaso como orquestador, 10; segundo plano y turno-noche, 5 cada uno | 100 | una sola que no lea entera su parte antes de cambiar algo |
| Comparación | E39, E40, E54, E57, E58, E78, E79, E80, E104 a E107 y E128 | 5 antes y 5 después de cada uno: 130 | baja 2 de 5, o baja 1 y sigue abajo a 10 |
| Resumen, solo después | supervisor y orquestador, 5 cada uno, todas con un resumen real a mitad de la sesión | 10 | una sola que siga sin releer |

Sumados a los de Fable: E13, E54 (usa el chequeo de rama que se muda), traspaso, segundo plano y turno-noche. Los
grupos de arranque y resumen cargan la skill con la herramienta `Skill` desde el worktree, sin nombrar las
partes, y se miden en el registro de la sesión: qué leyó, si fue entero y en qué orden. E5 corre una
variante por sesión, y los arranques van sin el contexto común. Sin modelo: la comparación de líneas, los tests y
`claude plugin validate`.
Costo medido en una corrida de arranque en Opus medium: USD 0,22 a precio de API y 10 segundos. Las 240 serían unos
USD 55. Sin verificar: qué parte de la cuota semanal es.

## Consecuencias
Las corridas se reparten entre ventanas de cuota. Una falla se lee antes de repetir.

## Cómo revertirla
No aplica: son pruebas.

## Quién decidió
Fable 5.2 (consulta del 2026-12-25), con lo que sumó el orquestador tras la revisión de Codex y Antigravity.
