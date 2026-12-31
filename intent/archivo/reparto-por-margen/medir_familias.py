# Cuántas revisiones y adversarios corrieron en la misma familia que implementó ese paso. Correr desde la raíz.
import collections, sys
sys.path.insert(0, "supervisar/skills/repartir/scripts")
import json, os, despachos
HASTA = "2026-12-30T16:43:53Z"  # mismo corte que simular.py
F = {"claude-personal": "claude", "agy-claude-gpt": "claude", "codex": "gpt", "gemini": "gemini"}
C = json.load(open("supervisar/skills/repartir/assets/reparto.json"))["tipos"]
L = [json.loads(l) for l in open(os.path.expanduser("~/.local/state/supervisar/despachos.jsonl")) if l.strip()]
L = [d for d in L if d.get("evento") == "despacho" and d["hora"] <= HASTA]
def padres():
    padre = {}
    for run in {d["run"] for d in L if d["run"]}:
        try:
            _, tareas = despachos._leer_run(run)
        except Exception as e:  # un run que Orca ya no muestra: se cuenta y sigue
            print("run ilegible", type(e).__name__, file=sys.stderr); continue
        padre.update({t: v.get("parent_id") for t, v in tareas.items()})
    return padre
if __name__ == "__main__":
    padre = padres()
    r = collections.Counter()
    for d in L:
        if d["tipo"] not in ("revision", "adversario"): continue
        p = padre.get(d["tarea"])
        previos = [x for x in L if p and padre.get(x["tarea"]) == p and x["hora"] < d["hora"] and C[x["tipo"]]["implementa"]]
        r[d["tipo"], F[d["bolsa"]], "sin autor" if not previos else
          "misma" if F[d["bolsa"]] in {F[x["bolsa"]] for x in previos} else "otra"] += 1
    for k, v in sorted(r.items()): print(*k, v)
    print(collections.Counter(k[2] for k in r.elements()))
