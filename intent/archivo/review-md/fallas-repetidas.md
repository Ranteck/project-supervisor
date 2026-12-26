# Fallas repetidas: project-supervisor y trading-engine

Insumo de `spec.md` (REQ-3 a REQ-5) y de `intent/aprender-de-fallas/`. No aplica nada.

**Caso:** lo que comparte commit culpable, PR, sesión o tarea cuenta una vez; en project-supervisor se usó el
paso o la entrega de la revisión, así que varios casos son del mismo intent (`segundo-plano`).
**Causa vista:** se abrió el código en el commit revisado (o el diff del `fix`), sin reproducirla ni correr
tests. No equivale a la «causa confirmada» de `aprender-de-fallas`.
**Quién miró:** subagentes Sonnet; el orquestador contrastó por muestreo 5 hallazgos y 10 mensajes de commit.

## project-supervisor

Fuente: `.git/supervisar/hallazgos.jsonl` hasta el 2026-12-24 18:23 UTC: 863 hallazgos, 50 descartados.
Código en `review-md/orq` `a1f4c89` y en el commit de cada revisión. De los 813 restantes, 206 son de spec o
plan y 89 quedaron sin clase (8, de release). Las cantidades salen de agrupar por título
(`fallas-asignacion.tsv`, con las letras de la primera agrupación): orientan, no son casos confirmados.

| Clase | Hallazgos (crít. + imp.) | Causa vista en | ¿Dos tareas? | Quién la puede atrapar |
| --- | --- | --- | --- | --- |
| P1. Una prueba o certificación da verde sin haber probado | 84 (59) | `h_ebf98e7b1c9d` ataque que nunca corre; `h_b69d1eb4f423` «exit 0 · FALLA» cuenta como éxito | sí | mutación, en parte; el resto, revisor |
| P2. Lo que falta o no se puede leer sale como cero, vacío o éxito | 72 (39) | `h_ec1c961e7327`, `h_91ba8fa92743`, `h_d69fda0a693f` | sí | test por cada entrada rota, en parte |
| P3. El control exige algo que un camino legítimo no puede dar, y no hay salida | 71 (46) | `h_605fb3c8e37d`, `h_1471c23520ba`, `h_220289a01494`, `h_55ead97d4a47` | sí | revisor |
| P4. Una skill o README contradice al código o a otra skill | 75 (35) | `h_b7757b78e7c4`, `h_405578a79b78`, `h_079655a40038` | sí | `test_skill.py` y `tests/readme.sh`, en parte |
| P5. Escribe sin comprobar qué había o de quién es | 65 (31), con P6 | `h_9952ebdfa7dd`, `h_71eb706bc837` | sí | revisor |
| P6. Varios pasos sin vuelta atrás: un corte deja a medias | con P5 | `h_ad49958af1f1`, `h_859cfcd4dc53` | sí | inyección de fallas, en parte |
| P7. La barrera enumera casos y lo no listado pasa | 40 (22) | `h_d408ef27660c`, `h_9d83f17b695a`, `h_ed1bb859b8c4` (una tarea, `freno`); escape `e_2859ad993824`, arreglo `0088a73` (`aislado`) | sí | fuzzing, en parte |
| P8. Identifica por un dato no único (título, texto, nombre reutilizable) | 29 (21), con P9 | `h_9ee30e368c02`, `h_9a3f4563e3ce`, `h_7ba26febc850` | sí | revisor |
| P9. Da por viva o muerta una pestaña o sesión por una señal que no lo dice | con P8 | `h_8998dd85c8a2`, `h_b75cdf0dba1c`, `h_5a2544b4d688` | sí | test por estado, en parte |
| P10. La letra «a» se toma como sí sin mirar qué dice la opción | 26 (18), con P11 | `h_cc2f0e41874e`, `h_13ab02118276`, `h_1ab14203a1ea` | sí | test, si la lectura pasa por un solo lugar |
| P11. La aprobación no queda atada a la operación, el destino y la versión exactos | con P10 | `h_3d0845e8ef69`, `h_9c11a0c8cf47`, `h_84f74e15a47e` | sí | test, en parte |
| P12. Un estado nuevo de una pregunta no llega a todos los que la leen | 18 (7) | `h_5d497b232213`, `h_605fb3c8e37d`, `h_220289a01494` | sí | revisor; los dos últimos también están en P3 |
| P13. Un solo casillero para varios avisos: el segundo pisa al primero | parte de 38 (16) | `h_c01cdfa92d65`, `h_fb5b8f05f716` | sí | revisor |

**Descartadas:** «avisos que no salen o se duplican» como clase única: `h_a1d9c46e77b0`, `h_a3437f1cd255` y
`h_3b31d1384e13` tienen causas distintas. `h_7b807feb763b` salió de P3: ahí el control se apaga.
**Sin ver:** `h_acd36c8d70bf`; el commit de su revisión no tiene la línea que cita.
**Ya cubierto:** el release sin fijar (8 hallazgos): `CLAUDE.md`, Entrega, y `test_catalogo.py`.

**Descartes que se repitieron:** «el texto ya lo manda» (`h_16f0dad4a85f` y `h_4083b846e08f`, un solo
paso de `segundo-plano`; `h_e16a0e05d763`, de `aprender-de-fallas`: la regla está en otra skill); el spec o
el plan aprobado ya resuelve una redacción (`h_ba57172adf25`) o no pide la función que falta (`h_2cda2be715c5`). Afuera,
por ser de una sola tarea: decisión del spec sin cita del intent (`h_58449ba44615`, `h_3d30b0b5e86d`) y test que ya
estaba en rojo en `main` (`h_a637e7e2aa89`).
**Saltear:** `supervisar-orca/scripts/`, copias que compara `tests/supervisar-orca-copia.sh`.

### Líneas de la hoja

| Línea de `REVIEW.md` (primeras palabras) | Clase o cita |
| --- | --- |
| An approval that covers… | P10, P11 |
| A way around `freno`… | P7 |
| A write that loses… | P5, P6 |
| A guard that blocks… | P3 |
| A check or certification… | P1 |
| What other option, spelling… | P7 |
| Which exact operation… | P11 |
| Can another option, or an answer… | P10 |
| Can every legitimate path… | P3 |
| What comes out when… | P2 |
| If a question gains a state… | P12 |
| What was there before… | P5 |
| What is left if it dies… | P6 |
| Does it match by id… | P8 |
| What proves the session… | P9 |
| Can a second notice… | P13 |
| What other skill, README… | P4 |
| Can the reader run… | P4, P3 |
| Does it fail when the guard… | P1 |
| `supervisar-orca/scripts/`: copies… | Saltear: copias que compara `tests/supervisar-orca-copia.sh` |
| A missing feature that… | Descarte repetido: `h_ba57172adf25`, `h_2cda2be715c5` |
| A missing rule, until… | Descarte repetido: `h_16f0dad4a85f`, `h_e16a0e05d763` |

## trading-engine

Su registro (clases T1 a T8), el texto de su hoja y el ensayo de su cuenta se guardan en su repo, que es privado; este es
público (Denis, `msg_96b9751e2701`).

## Cómo contar en la revisión del piloto

La hace el supervisor (REQ-10 del spec). Los comandos se corren desde `~/Proyectos/project-supervisor`, en una sola
pestaña de shell, y nada de esto crea scripts en el repo.

**1. Fechas.** Inicio: cuándo entró `REVIEW.md` a la principal de `origin`, por repo (la fecha del commit o del merge
que lo agregó; con un avance fast-forward es la del commit, algo anterior al push). Corte: se fija una vez, al empezar;
junto con las puntas se anota en el resultado y, para repetir la cuenta, se reusa en vez de recalcularlo.

```sh
set -o pipefail
TE=/home/denis/Proyectos/trading-engine_v3
entro() { git -C "$1" log "$2" --first-parent --diff-filter=A --format=%cI -- REVIEW.md | tail -1; }
export INICIO_PS= INICIO_TE= CORTE= TIP_TE= CASOS=
git fetch origin && git -C $TE fetch origin &&
  INICIO_PS=$(entro . origin/main) && INICIO_TE=$(entro $TE origin/develop) &&
  TIP_TE=$(git -C $TE rev-parse origin/develop) && CASOS=$(mktemp -d) && touch $CASOS/ps $CASOS/te &&
  CORTE=$(date -u +%Y-%m-%dT%H:%M:%SZ) &&
  echo "PS=$INICIO_PS TE=$INICIO_TE CORTE=$CORTE TIP_TE=$TIP_TE" || echo "FALLO: no sigas"
```

Con `FALLO` no se cuenta nada hasta resolverlo. Sin `FALLO`, un inicio vacío significa que la hoja de ese repo no entró: se
escribe eso, ese repo no se cuenta y se saltea su paso (el 2 o el 3).

**2. Casos de project-supervisor.** Un hallazgo no tiene fecha: toma la de su revisión (cuándo se registró). Un
escape usa la suya. El desenlace vigente es el del último `cambio` hasta el corte; los `descartado` no salen.

```sh
python3 - "$(git rev-parse --path-format=absolute --git-common-dir)/supervisar/hallazgos.jsonl" <<'PY' | tee "${CASOS:?}/ps"
import json, os, sys
from datetime import datetime
t = datetime.fromisoformat
ini, fin = t(os.environ["INICIO_PS"]), t(os.environ["CORTE"])
r = [json.loads(l) for l in open(sys.argv[1])]
rev = {x["id"]: x for x in r if x["tipo"] == "revision"}
fin_de = {x["id"]: x["desenlace"] for x in r if x["tipo"] == "hallazgo"}
for x in r:
    if x["tipo"] == "cambio" and x["desenlace"] and t(x["fecha"]) <= fin:
        fin_de[x["hallazgo"]] = x["desenlace"]
for x in r:
    if x["tipo"] == "hallazgo":
        v = rev[x["revision"]]
        if ini < t(v["fecha"]) <= fin and fin_de[x["id"]] != "descartado":
            print(x["id"], x["severidad"], v["run"], v["sobre"], v["commit"][:7], x["ubicacion"], x["titulo"], sep=" | ")
    elif x["tipo"] == "escape" and ini < t(x["fecha"]) <= fin and fin_de.get(x["hallazgo"]) != "descartado":
        de = rev.get(x["de"], {"run": "revisión desconocida", "sobre": x["de"]})
        print(x["id"], "escape", x["run"] or de["run"], x["paso"] or de["sobre"],
              "hallazgo=%s" % x["hallazgo"], x["titulo"], sep=" | ")
PY
```

**3. Casos de trading-engine** (commits `fix` posteriores al inicio; un `fix` no tiene desenlace):

```sh
git -C $TE log "${TIP_TE:?}" --no-merges --since-as-filter="${INICIO_TE:?}" --until="${CORTE:?}" --format='%h %cI %s' |
  grep -E '^\S+ \S+ fix[(!:]' | tee "${CASOS:?}/te"
```

**4. Asignar.** Se escribe `intent/archivo/review-md/cuenta-piloto.tsv`, una línea por caso listado:
`repo<TAB>id o sha<TAB>clase<TAB>tarea` (`repo`: `ps` o `te`).

- **Clase:** P1 a P13 o T1 a T7, P por la tabla de este archivo y T por el registro de trading-engine, según la causa vista en el código
  (`git show <commit>:<ruta>`; en trading-engine, `git -C $TE show <sha>`), no según el título.
  Un hallazgo sobre un spec, un plan u otro texto va por lo que pasaría al aplicarlo como está escrito; si solo afecta al
  texto (redacción, una cita que falta), es `afuera`.
- `afuera`: la causa se ve y no es ninguna de esas (incluye T8, que no está en la hoja).
- `dudoso`: no se ve la causa, o cabe en dos clases y el código no decide.
- **Tarea:** un mismo texto para todo lo que comparte commit culpable, PR, sesión o tarea (en project-supervisor,
  la entrega revisada, aunque la hayan mirado varias revisiones). Un escape con `hallazgo=` usa la tarea de ese
  hallazgo. En trading-engine es el merge que trajo el `fix`. Si está directo en `develop`, es su propio sha, salvo que
  otro `fix` directo arregle la misma causa: los dos llevan el sha del más viejo. Con cada `<sha>`:

```sh
trajo() {
  local c; c=$(git -C $TE rev-parse --verify "$1^{commit}") || return
  git -C $TE rev-list --first-parent "${TIP_TE:?}" | grep -x "$c" && echo directo && return
  for m in $(git -C $TE rev-list --first-parent --merges --reverse "$TIP_TE"); do
    git -C $TE merge-base --is-ancestor "$1" $m && echo $m && return
  done
  echo "FALLO: $1 no está en develop"
}
trajo <sha>
```

**5. Contar.** Cada par clase y tarea vale uno, también en `afuera` y `dudoso`. Corta si una línea está mal escrita o si los
casos no son los que listaron los pasos 2 y 3.

```sh
python3 - intent/archivo/review-md/cuenta-piloto.tsv <<'PY'
import collections, os, sys
f = [l.rstrip("\n").split("\t") for l in open(sys.argv[1]) if l.strip()]
assert all(len(x) == 4 and all(x) for x in f), "cada línea lleva cuatro campos"
listados = [(repo, l.split()[0]) for repo in ("ps", "te") for l in open(f"{os.environ['CASOS']}/{repo}")]
dif = set(listados) ^ {(x[0], x[1]) for x in f}
assert not dif and len(f) == len(listados), ("faltan, sobran o se repiten", dif)
casos = {(repo, clase, tarea) for repo, _, clase, tarea in f}
for repo, letra, n in (("ps", "P", 13), ("te", "T", 7)):
    c = collections.Counter(k for r, k, _ in casos if r == repo)
    claves = [f"{letra}{i}" for i in range(1, n + 1)] + ["afuera", "dudoso"]
    assert set(c) <= set(claves), (repo, set(c) - set(claves))
    print(repo, " ".join(f"{k}={c[k]}" for k in claves), "| líneas:", sum(r == repo for r, *_ in f))
PY
```

**Qué queda escrito:** debajo de esta sección, `INICIO` de cada repo, `CORTE`, `TIP_TE` y las dos líneas del paso 5.
Si un repo no tuvo casos, se escribe «ningún hallazgo, escape o `fix` posterior a la hoja», no solo ceros.

### Ensayo del método (no es el resultado)

2026-12-24, con la hoja todavía fuera de la principal de `origin`, así que el inicio se simuló:
`INICIO_PS=2026-12-24T21:11:00Z`, `CORTE=2026-12-24T21:32:00Z`. Se corrieron los pasos 2, 3 y 5 (no el `fetch` del 1); en la
ventana no hubo escapes. El de trading-engine está en su repo.

```
ps P1=0 P2=1 P3=0 P4=0 P5=0 P6=0 P7=0 P8=1 P9=0 P10=0 P11=0 P12=0 P13=0 afuera=2 dudoso=2 | líneas: 10
```
