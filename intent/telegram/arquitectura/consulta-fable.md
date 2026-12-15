# Consulta para Fable (arquitecto principal, revisión cruzada 8.4)

Repo: /home/denis/orca/workspaces/project-supervisor/telegram (rama feat/telegram). Trabajo de SOLO
LECTURA salvo tu archivo de respuesta. Si existe graphify-out/graph.json, usá `graphify` antes de grep.

1. Leé `intent/telegram/arquitectura/consulta.md` y seguila. No leas otros archivos de
   `intent/telegram/arquitectura/` salvo `relevamiento.md`, `consulta.md` y este.
2. Escribí tu diseño en `intent/telegram/arquitectura/fable-diseno.md`, con una última línea
   `Modelo: <id> · effort: <nivel>` con lo que realmente usaste.
3. Avisá al orquestador:
   `orca orchestration send --to run:run_dc122bacdcce --subject "fable: diseño listo" --body "intent/telegram/arquitectura/fable-diseno.md"`
4. Quedate abierto: después te va a llegar (en esta pestaña) un archivo con hasta tres objeciones del
   segundo arquitecto para que respondas una vez.
