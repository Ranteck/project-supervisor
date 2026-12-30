# Enmienda de cuotas al intent
2026-12-30 · Estado: propuesta; vale cuando Denis conteste `a` a la pregunta que figura en `intent.md`.

## Texto de Denis (textual, recibido por el supervisor)
> ENMIENDA: PRIORIDAD Y RESERVA DE CUOTAS
>
> Quiero evitar que las revisiones rutinarias del CI agoten las cuotas de los modelos necesarios para el Concilio de arquitectura.
>
> Priorizar el consumo en este orden:
> 1. Concilio de arquitectura y decisiones críticas: Fable y Astra Max, manteniendo las revisiones independientes definidas en House Rules. Neon Extra como tercer criterio cuando exista una discrepancia relevante que justifique consultarlo.
> 2. Revisión de integridad del código: Astra High como configuración habitual para cambios relevantes.
> 3. Validaciones rutinarias: priorizar pruebas y controles deterministas, evitando revisiones redundantes con LLM.
>
> Gestionar las cuotas por proveedor y cuenta, no como una bolsa común. Medir el consumo real del Concilio y del CI antes de definir umbrales de reserva. No establecer porcentajes arbitrarios ni asumir que todas las revisiones consumen lo mismo.
>
> Si la cuota disponible no permite realizar una revisión crítica con el nivel de calidad requerido, informar el bloqueo y esperar una decisión humana. No degradar silenciosamente el modelo, omitir controles obligatorios ni activar consumo adicional facturado sin autorización.
>
> El objetivo no es reducir tokens a cualquier precio, sino reservarlos para las decisiones donde aportan mayor valor. No modificar la composición del Concilio ni ampliar el CI a tres revisores obligatorios sin evidencia que lo justifique.

## Qué cambia en el intent
1. **Prioridad:** primero el Concilio de arquitectura (Fable en Claude personal, Astra Max en Codex), después la revisión
   de integridad y al final los workers y las validaciones rutinarias.
2. **Reserva por cuenta:** en cada una, los workers dejan lugar para una revisión cruzada entera; en Codex, además, para
   una revisión de integridad. La de integridad no arranca si usaría la reserva del Concilio.
3. **Costos por cuenta:** cada umbral sale de lo medido en esa cuenta. Los que todavía no lo están, y las tres métricas
   de `intent.md`, van como provisorios.
4. **Claude personal sigue primero** mientras quede esa reserva; si no, se elige por cuota entre las demás. Reemplaza la
   restricción «Claude personal deja de ir siempre primero».
5. **Suma al alcance las cuatro reglas que el texto de Denis contradice.** Su texto exacto va aparte, con concilio y otro
   OK de Denis; hasta entonces no se tocan:
   - House Rules 8.4 y `CLAUDE.md` global: cuándo se consulta a Neon como tercer criterio.
   - `CLAUDE.md` global, sin cuota de Fable: informar y esperar a Denis, en lugar de decidir sin revisar.
   - `repartir`, «Sin cuota»: avisar el bloqueo de una revisión crítica y no bajar la calidad.
   - `reparto.json`: que `concilio` y `revision` digan cuando salen con un nivel más bajo.
