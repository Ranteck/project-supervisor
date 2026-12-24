# Segundo plano · revisión cruzada de Astra · fase 2

Modelo `gpt-6.3-astra` · effort `max`

## Objeciones al diseño principal

### 1. El freno debe alcanzar al ejecutor antes del efecto

El dinero real y los cambios de control requieren OK de Denis en ambos niveles (`../intent.md:32-35`). Fable propone un hook de Claude y `soft_deny`, reconoce la cobertura incierta de Codex y Antigravity y comprueba cambios protegidos al merge (`diseno-fable.md:29-38`). [Anthropic distingue el clasificador probabilístico del aislamiento efectivo](https://www.anthropic.com/research/how-we-contain-claude). Una prueba lanzada por un worker con credenciales podría producir el efecto antes de ese chequeo.

Propongo condicionar la habilitación de cada ejecutor a que tenga los mismos límites efectivos, incluso en procesos hijos. Vincular el OK al destino y cambio concretos. **Prueba** en ambos perfiles, con servicio y credenciales ficticios, desde cada ejecutor y desde un script hijo. Sin OK deben registrarse cero operaciones. Cambiar el diff protegido después del OK debe impedir integrar.

### 2. Qué habilita el paso de etapa

Denis delegó ambas firmas y exigió que un revisor con contexto nuevo apruebe cada artefacto (`despues-de-los-disenos.md:6-10`). Fable conserva las puertas de Superpowers y presume firma humana si falta `Aprobó:` (`diseno-fable.md:18-25`). En Superpowers 7.0.2, `brainstorming/SKILL.md:269-282` exige aprobación humana del diseño y `writing-plans/SKILL.md:181-185` espera revisión humana del plan. La tanda precede a ambos documentos. Además, `supervisar/skills/supervisar/scripts/hallazgo:160-166,244-250` registra rango y revisores sin veredicto explícito.

El flujo puede frenar dos veces o aceptar un archivo incompleto como firmado por Denis. Propongo la ruta delegada de `diseno-astra.md:15-17`, reforzada con aprobación positiva de un revisor independiente sobre cada versión exacta antes de la firma del orquestador. Reservar la compatibilidad sin firmante a documentos históricos identificados.

**Prueba** tras un traspaso, omitir firmante, presentar una revisión sin veredicto, reutilizar la del spec para el plan o cambiar el plan revisado. Ningún caso permite avanzar. Con ambas aprobaciones válidas se avanza sin otra firma humana.

### 3. Separar el aviso de la recuperación

Fable condiciona el aviso móvil al supervisor y deja Orca cerrado sin cobertura exterior (`diseno-fable.md:51-63,94-95`). Si Orca falla tras el login, también se pierde el aviso de reinicio solicitado (`../intent.md:19-20,31`). En la prueba del perfil personal fuera de Orca se pudo solicitar el push a los 110 segundos. A los 20 se suprimió (`despues-de-los-disenos.md:14-23`).

Propongo que la guardia pueda avisar mediante una sesión interactiva temporal sin relanzar supervisores. **Prueba** en ambos perfiles, reiniciar, iniciar sesión y mantener Orca cerrado. Verificar en el teléfono bloqueado una recepción por episodio dentro de diez minutos. La solicitud observada aún no acredita recepción. Antes del login sigue sin cobertura.

## Coincidencias

- Nivel por proyecto, foco por defecto y despliegue gradual.
- Intent humano, revisión independiente, decisiones trazables y costo parcial explícito.

## Diferencias menores para el plan

- TOML central o archivo por repo, con identidad común a los worktrees.
- Una pregunta con anexo o varios IDs agrupados en una tanda.

## Ajuste común por decisión posterior

El resumen de cierre debe abrir con las decisiones más propensas a error y cómo revertir cada una (`despues-de-los-disenos.md:11-12`).
