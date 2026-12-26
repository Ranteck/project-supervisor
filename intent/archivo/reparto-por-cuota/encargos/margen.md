# Encargo: margen propio en la cuenta personal (REQ-5)

Denis aprobó (`msg_18d4d5d6b23a`, a): si el orquestador que lanza corre en la cuenta personal, no se lanzan workers en esa bolsa con menos
de 35 % libre de las 5 h o 10 % de la semana. Si corre en la principal, rige el mínimo normal de cada nivel. No hay margen para otra bolsa.

Archivos tuyos, en `supervisar/`: `skills/repartir/scripts/repartir`, `skills/repartir/assets/reparto.json`, `skills/repartir/SKILL.md` y
`tests/test_repartir.py`.

1. **Dato** en `reparto.json`: la bolsa `claude-personal` suma su mínimo propio (`"minimo_propio": {"5h": 35, "semana": 10}`). Ningún número en
   el código.
2. **`Cuotas.estado`**: el mínimo de cada ventana es el mayor entre el del nivel y el propio, cuando la bolsa lo tiene y quien lanza corre en
   ella. Corre en la personal si el último componente de `CLAUDE_CONFIG_DIR` es `.claude-personal` (con o sin `/` final); sin la variable o con
   otra carpeta, no. Al estar en `estado`, vale igual para `elegir`, `despachar`, `cuotas`, un modelo fijado y `--terminal`.
3. **Motivo visible:** `<repartir> tabla` muestra el mínimo propio y, si se rechaza la bolsa por ese margen y no por el del nivel, el
   mensaje de `sin_cuota` lo dice en pocas palabras. No cambies códigos de salida ni las claves del JSON.
4. **`SKILL.md`**: una oración donde habla de umbrales o de «Sin cuota».

**Tests, primero en rojo:** personal con 30 % y Codex con 60 %, Sonnet alcanza: con `CLAUDE_CONFIG_DIR` personal da Codex; con el de la
principal o sin variable, Sonnet. Borde: 35 % y 10 % justos alcanzan. La semana sola también frena (9 %). Bajar a nivel bajo no saltea el
margen. Una lectura desconocida se sigue lanzando. Un modelo fijado y `--terminal` respetan el margen. Los tests que ya existen no pueden depender
del `CLAUDE_CONFIG_DIR` de quien los corre: fijalo en el entorno del test. No aflojes ninguno.

## Reglas
- Biblioteca estándar, el cambio más chico. No toques `intent/`, `aislado`, `freno` ni otros archivos.
- Antes de leer código, corré `python3 /home/denis/Proyectos/project-supervisor/supervisar/skills/supervisar/scripts/grafos` en tu carpeta, esperá a
  que termine y usá `codegraph explore "<símbolos>"` o `graphify query "<pregunta>"`; leé directo solo lo que falte.
- Los tests no usan red, cuentas, Orca ni agentes reales, con `HOME` temporal. No escribas en `~/.local/state`.
- Corrés sin `aislado`: no abras ningún `settings.json`, credenciales ni las rutas que lista `~/.config/supervisar/secretos`.
- Corré `test_repartir.py`, `test_skill.py` y `test_despachos.py` (`cd supervisar/tests && python3 -m unittest …`), en paralelo.
- Hacé la tarea vos, sin delegarla. Un commit en tu rama, en inglés (`feat(repartir): …`), sin push. No commitees `__pycache__`.

## Entrega (`worker_done`)
SHA, por punto el test que lo cubre (rojo antes, verde después), comandos con su resultado y lo que quedó dudoso.
