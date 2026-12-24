# Respuesta de Fable: sobreajuste
2026-12-24 · `claude-fable-5-2` · I1 e I2 = `.consulta/informe-{1,2}.txt`

**Veredicto: aprobado con cambios.** La segunda viñeta queda. La primera tiene una cita mal usada y un contraste que con
pocas fallas no prueba nada, y le falta la vía del caso de hoy.

## 1. Apoyo en los informes
- **Repetición antes de regla:** se apoya (I1 L429-431; I2 L336, L864-866). El «dos veces» literal viene de las fuentes
  de H12. «Casos distintos» es criterio nuestro: `route.py` pide categoría y resumen parecidos (I2 L910-921, [P]).
- **Control o test antes que regla:** se apoya (I2 L864-884; I1 L205).
- **«Clase de falla (doc. 2, M3)»: mal citado.** M3 es el revisor marcando la clase de bug para cortar rondas
  (I2 L289-290; I1 L177), no el alcance de un arreglo. Los informes piden que la regla diga cuándo aplica y por qué
  (I2 L347, L945). Criterio mío: generalizar a «la clase» desde dos casos ya es sobreajustar.
- **Held-out:** valida clasificadores sobre un año de PRs (I2 L258-259; I1 L82-83); con menos de 20 casos el informe
  manda no decidir (I2 L1028-1029, [P]). Un caso aparte no prueba nada. Con pocos casos sirve que el test falle con
  el culpable y pase con el arreglo (I2 L1009, [P]; es 6.3) y que el control no marque casos sanos (I2 L287-288, [A]).

## 2. Criterio aplicable (mío, para el spec)
- **Un mismo caso:** lo que comparte commit culpable, PR, sesión o tarea, y sus reproducciones. Los cinco despertares
  de la pestaña en blanco son un caso.
- **Casos distintos:** dos fallas registradas de tareas distintas, con la misma causa confirmada y la misma capa que
  debió atraparlas. Síntoma parecido no alcanza; no hace falta otro repo.
- **Contraste:** el arreglo habría atrapado cada aparición registrada y no marca los casos sanos existentes. Una regla
  en prosa no se puede correr: va «sin contrastar».

## 3. Qué frena
Como está, etiqueta «sin contrastar» cada test de 6.3 y deja en duda la falla grave única. En los informes, control y
test entran a la primera aparición, también lo irreversible (I2 L875-878, L912-919; I1 L584-585). Criterio mío: una
falla grave que no admite control puede proponer regla con un caso, y lo dice.

## 4. Vías que faltan
- **Causa sin confirmar** (hoy): sin reproducción que falle antes y pase después, no sale regla ni control.
- **Intermitencia:** con 1 falla en 5, tres despertares sanos salen por azar el 51% de las veces; 14 seguidos bajan
  del 5% (criterio mío; pass^k en I2 L1014).
- **Minado de M27:** entre 478 `fix` siempre hay pares parecidos; cuenta la causa (criterio mío).
- **Modelo:** la falla de un solo modelo no hace regla global (I2 L432, L942).

## Texto para el intent
Reemplaza la primera viñeta; la segunda queda, citando «fila del mapa, o informe y línea».

> - Contra el sobreajuste: el control o el test entra con la primera falla y se prueba como pide 6.3. Una regla entra
>   cuando la misma causa, confirmada, aparece en dos tareas distintas y ningún control ni test puede atraparla (H8,
>   H12); dice cuándo aplica y no cubre más que esos casos. Sin causa confirmada no sale regla ni control. Cada
>   propuesta dice contra qué casos se contrastó, o «sin contrastar».
