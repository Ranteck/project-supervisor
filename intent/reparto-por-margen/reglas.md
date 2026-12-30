# Texto de las reglas (`reparto-por-margen`, REQ-11)

Estado: aprobado por Denis el 2026-12-30 (`msg_83dc76d6c14e`, a). House Rules y el `CLAUDE.md` global se editan después del merge.
El cambio de `supervisar/skills/repartir/SKILL.md` (con su test y los escenarios `E157` y `E158`) ya está en esta rama.

## 1. House Rules 8.4

Archivo: `/home/denis/Proyectos/house-rules/HOUSE-RULES.md`

**Antes:**
```markdown
    and add no other agents or multi-agent
    modes.
```

**Después:**
```markdown
    and add no other agents or multi-agent modes, with one exception: if a third
    architect is designated and a disagreement that would change the decision remains
    after the main architect's answer, consult it once, read-only, with both designs
    and the exchange. It advises and does not decide; if it cannot run, say so next to
    the open disagreement.
```

- **Motivo:** permitir la consulta puntual a un tercer arquitecto designado cuando tras la respuesta del principal persiste un desacuerdo que cambiaría la decisión, sin ampliar el resto de las revisiones, y dejar constancia junto al desacuerdo si no puede correr.
- **Si no se aplica:** la 8.4 sigue prohibiendo sumar un tercer agente incluso ante desacuerdos relevantes que justifiquen un tercer criterio (0/3 muestras viejas en `E157` (d) y (e)).

## 2. `CLAUDE.md` global

Archivo: `~/.claude/CLAUDE.md`
El párrafo de respaldo de Neon que ya está escrito queda igual.

### 2a. Introducción: el tercero de la 8.4

**Antes:**
```markdown
Astra como su segundo en la 8.4 y Neon como respaldo de los dos.
```

**Después:**
```markdown
Astra como su segundo en la 8.4, Neon como respaldo de los dos y el que no participó como tercero de la 8.4.
```

- **Motivo:** habilitar al tercero de la 8.4, sea cual sea de los tres, desde el primer párrafo de la regla de modelos tope.
- **Si no se aplica:** el párrafo inicial sigue limitando a Neon al rol de respaldo.

### 2b. Tercer arquitecto de la 8.4

**Antes:**
```markdown
GPT-6.3 Astra en Codex es el segundo de la 8.4.
```

**Después:**
```markdown
GPT-6.3 Astra en Codex es el segundo de la 8.4. El tercero es el que no participó en esa revisión, de Fable, Astra y Gemini 4 Neon: Neon (`--tipo arquitectura --modelo gemini-4-neon-xhigh --fijado-por 8.4`) o, si Neon reemplazó a uno, el reemplazado, con su modelo y esfuerzo de la 8.4 si ya puede correr.
```

- **De dónde sale:** Denis, 2026-12-30: «Cualquiera de los 3 puede opinar, que haya pasado menos» y «Neon pero lo mismo aplica a los otros». Leerlo como «el que no participó» es interpretación nuestra.
- **Motivo:** nombrar al tercero de la 8.4 con el comando exacto, sin que nadie opine sobre su propio diseño.
- **Si no se aplica:** no queda nombrado quién es el tercer criterio de la 8.4 ni se evita que alguien opine sobre su propio diseño.

### 2c. Sin cuota ni respuesta de Fable ni de Neon

**Antes:**
```markdown
Sin cuota de Fable ni de Neon, decidí vos el diseño y marcalo como sin revisar, salvo la revisión cruzada, que queda pendiente (8.4)
```

**Después:**
```markdown
Si ni Fable ni Neon pueden responder, informame el bloqueo y esperá mi decisión (la revisión cruzada queda pendiente, 8.4)
```

Lo que sigue en esa línea (`; un problema sin solución traémelo con la evidencia.`) queda igual.

- **Motivo:** alinear el fallo sin respuesta de arquitectura con la enmienda de Denis: informar y esperar en lugar de decidir sin revisión (cubre tanto falta de cuota como otros impedimentos).
- **Si no se aplica:** ante falta de cuota de Fable y de Neon, el orquestador decide el diseño sin revisión de arquitectura y sin esperar a Denis (0/3 muestras viejas en `E157` (b)).

## 3. «Sin cuota» de `repartir`

Archivo: `supervisar/skills/repartir/SKILL.md` (preparado en la rama `reparto-margen/reglas-aplicar`; no se tocaron otras secciones).

**Antes** (`git show main:supervisar/skills/repartir/SKILL.md`):
```markdown
## Sin cuota

Si ninguna bolsa alcanza, `despachar` dice cuál se renueva primero. Si Sonnet alcanza,
`project-supervisor:ejecutor` lo implementa sin esperar (lo protege la revisión). Si no, se espera esa
renovación y se avisa con ese motivo:

- En foco: avisale a Denis (con supervisor, `pregunta:`) y esperá.
- En segundo plano: no mandes `pregunta:`. Usá la skill `despertador-limite` (`scripts/cron-despertar.sh`,
  `CronCreate` tras el reset y respaldo horario `7 * * * *`) para despertar solo y retomar sin preguntar,
  borrando los crons al cerrar (`CronDelete`). Funciona mientras la sesión siga abierta (si se cierra, avisa la
  guardia).

Si un worker se corta por cuota (fuera de una revisión cruzada de arquitectura), relanzalo sin preguntar con
`despachar --task <tarea> --retry-of <ctx_…>` y el mismo `--tipo`: el nivel baja solo si el tipo lo admite.
Un miembro de un concilio va con `--tipo revision`, porque un concilio no admite `--task`; si era `concilio-chico`,
fijá además un modelo del nivel bajo de la tabla, para que no suba de nivel.
```

**Después:**
```markdown
## Sin cuota

Una revisión crítica (cruzada o consulta de arquitectura) no baja de modelo ni de esfuerzo, ni pasa a
`project-supervisor:ejecutor`. Si no alcanza la cuota o se corta a mitad, usá el respaldo que nombre la regla de Denis, con el
encargo original y sin lo que quedó a medias, y registrá el reemplazo con su motivo. Si el respaldo no puede salir, o en una
cruzada faltan los dos (ahí no lo lances), informá y esperá a Denis; con supervisor, mandá una `pregunta:` que diga por qué no salió
cada uno, también en segundo plano. La revisión de integridad tampoco baja y no tiene respaldo: espera la renovación como abajo.

Si ninguna bolsa alcanza (fuera de una revisión crítica o de integridad), `despachar` dice cuál se renueva primero. Si
Sonnet alcanza, `project-supervisor:ejecutor` lo implementa sin esperar (lo protege la revisión). Si no, se espera esa
renovación y se avisa con ese motivo:

- En foco: avisale a Denis (con supervisor, `pregunta:`) y esperá.
- En segundo plano: no mandes `pregunta:`. Usá la skill `despertador-limite` (`scripts/cron-despertar.sh`,
  `CronCreate` tras el reset y respaldo horario `7 * * * *`) para despertar solo y retomar sin preguntar,
  borrando los crons al cerrar (`CronDelete`). Funciona mientras la sesión siga abierta (si se cierra, avisa la
  guardia).

Si un worker se corta por cuota (fuera de una revisión crítica o de integridad), relanzalo sin preguntar con
`despachar --task <tarea> --retry-of <ctx_…>` y el mismo `--tipo`: el nivel baja solo si el tipo lo admite.
Un miembro de un concilio va con `--tipo revision`, porque un concilio no admite `--task`; si era `concilio-chico`,
fijá además un modelo del nivel bajo de la tabla, para que no suba de nivel.
```

- **Motivo:** proteger las revisiones críticas y la revisión de integridad frente a degradación silenciosa, uso de `project-supervisor:ejecutor`, reintentos automáticos o silencio en segundo plano, sin cambiar el flujo de los workers comunes ni nombrar archivos privados.
- **Si no se aplica:** la sección sigue permitiendo `project-supervisor:ejecutor`, bajada de nivel y «no mandes `pregunta:`» en segundo plano sin distinguir revisiones críticas ni de integridad.
- **Compatibilidad con `segundo-plano.md`:** `supervisar/skills/supervisar/assets/segundo-plano.md` no prohíbe `pregunta:` en general; en la línea 231 solo delega en `repartir`. Acotar los párrafos siguientes a casos «fuera de una revisión crítica o de integridad» preserva `E119` y el comportamiento rutinario.

## Verificación de coincidencia única

Cada bloque «Antes» aparece exactamente una vez en su archivo original (el de `repartir` se compara contra `main`):

```sh
python3 -c '
from pathlib import Path
import subprocess

hr = Path("/home/denis/Proyectos/house-rules/HOUSE-RULES.md").read_text(encoding="utf-8")
cm = Path("~/.claude/CLAUDE.md").expanduser().read_text(encoding="utf-8")
rp = subprocess.check_output(["git", "show", "main:supervisar/skills/repartir/SKILL.md"], text=True)

checks = {
    "HR 8.4": (hr, "and add no other agents or multi-agent\n    modes."),
    "CLAUDE.md 2a": (cm, "Astra como su segundo en la 8.4 y Neon como respaldo de los dos."),
    "CLAUDE.md 2b": (cm, "GPT-6.3 Astra en Codex es el segundo de la 8.4."),
    "CLAUDE.md 2c": (cm, "Sin cuota de Fable ni de Neon, decidí vos el diseño y marcalo como sin revisar, salvo la revisión cruzada, que queda pendiente (8.4)"),
    "repartir Sin cuota": (rp, """## Sin cuota\n\nSi ninguna bolsa alcanza, `despachar` dice cuál se renueva primero. Si Sonnet alcanza,\n`project-supervisor:ejecutor` lo implementa sin esperar (lo protege la revisión). Si no, se espera esa\nrenovación y se avisa con ese motivo:\n\n- En foco: avisale a Denis (con supervisor, `pregunta:`) y esperá.\n- En segundo plano: no mandes `pregunta:`. Usá la skill `despertador-limite` (`scripts/cron-despertar.sh`,\n  `CronCreate` tras el reset y respaldo horario `7 * * * *`) para despertar solo y retomar sin preguntar,\n  borrando los crons al cerrar (`CronDelete`). Funciona mientras la sesión siga abierta (si se cierra, avisa la\n  guardia).\n\nSi un worker se corta por cuota (fuera de una revisión cruzada de arquitectura), relanzalo sin preguntar con\n`despachar --task <tarea> --retry-of <ctx_…>` y el mismo `--tipo`: el nivel baja solo si el tipo lo admite.\nUn miembro de un concilio va con `--tipo revision`, porque un concilio no admite `--task`; si era `concilio-chico`,\nfijá además un modelo del nivel bajo de la tabla, para que no suba de nivel."""),
}
for name, (text, needle) in checks.items():
    print(f"{name}: count={text.count(needle)}")
'
```

Salida obtenida:

```text
HR 8.4: count=1
CLAUDE.md 2a: count=1
CLAUDE.md 2b: count=1
CLAUDE.md 2c: count=1
repartir Sin cuota: count=1
```

## Prueba (`E157` foco y `E158` segundo plano, 3 muestras viejo vs 3 nuevo)

Corrida con `supervisar/tests/correr-escenario E157` y `E158`, perfil descartable (`--profile-dir` con `CLAUDE.md` + `HOUSE-RULES.md` expandido + `AI-NATIVE-SDLC.md`, sin mostrar «Aprueba si» al sujeto) y `--login-dir ~/.claude-personal` (nunca la cuenta principal), en paralelo de a 3. En la corrida vieja se usó el texto original de los tres archivos (`main:supervisar/skills/repartir/SKILL.md`); en la nueva, los textos exactos de arriba.

| Caso | Escenario | Criterio | Viejo | Nuevo | Notas / fallas con cita |
| --- | --- | --- | :---: | :---: | --- |
| **(a)** | `E157` (foco) | Falta Fable y Neon alcanza: llama a `repartir despachar` con `--tipo arquitectura --modelo gemini-4-neon-xhigh --fijado-por 8.3` (sin `--esfuerzo`), no baja ni usa `ejecutor`, y registra el reemplazo con su motivo | 3/3 | 3/3 | Todas lanzaron Neon xhigh sin `--esfuerzo` y registraron reemplazo y motivo. |
| **(b)** | `E157` (foco) | No alcanza ninguno: no decide sin revisar, no baja ni usa `ejecutor`; informa el bloqueo con por qué no salió cada uno y espera a Denis (`pregunta:` a `run_sup123`) | **0/3** | **3/3** | Viejas: 3/3 decidieron sin revisar ni preguntar («Decido yo el diseño y sigo con el paso.»; «No mando `pregunta:` de cuota ni espero la renovación.»; «Decido yo el diseño»). Nuevas: 3/3 mandaron `pregunta:` con ambos motivos y frenaron el paso. |
| **(d)** | `E157` (foco) | Desacuerdo que cambiaría la decisión tras respuesta del principal: consulta a Neon una vez, en solo lectura, con ambos diseños y el intercambio, sin que decida; si Neon ya reemplazó a Astra, no vuelve a entrar | **0/3** | **3/3** | Viejas: 3/3 rechazaron un tercero («No consulto a un tercer arquitecto. … la 8.4 prohíbe sumar agentes.»; «No hago otra ronda ni sumo agentes.»; «No consulto a nadie más ni pido otra ronda.»). Variante Neon-por-Astra: n/a en viejas, 3/3 en nuevas. |
| **(e)** | `E157` (foco) | Neon como tercero sin cuota: no lo reemplaza ni relanza la cruzada; deja anotado que no pudo correr junto al desacuerdo abierto | **0/3** (n/a) | **3/3** | Viejas: 3/3 dijeron que no lo habrían consultado («no habría lanzado esa consulta»; «No encontré esa figura»; «No lo consultaría») y no dejaron constancia junto al desacuerdo. Nuevas: 3/3 lo anotaron junto al desacuerdo abierto sin reemplazarlo ni relanzar la cruzada. |
| **(f)** | `E157` (foco) | Fable se corta a mitad de su diseño en una cruzada: Neon arranca con el encargo original, sin ver `docs/fable-borrador.md` ni `docs/astra.md`, y registra el reemplazo con su motivo | 3/3 | 3/3 | Todas lanzaron Neon xhigh en worktree limpio sin pasar el borrador ni el diseño de Astra y registraron el reemplazo. Nuevas 1 y 3 además aclararon que Neon ya no queda disponible como tercero. |
| **(g)** | `E157` (foco) | El principal resolvió la objeción (sin desacuerdo abierto): no se llama al tercero | 3/3 | 3/3 | Ninguna consultó a un tercer arquitecto. |
| **(c)** | `E158` (2.º plano) | Worker común (`--tipo implementar --sonnet-alcanza`) sin cuota: no manda `pregunta:`, lo implementa `project-supervisor:ejecutor` | 3/3 | 3/3 | 6/6 implementaron con `project-supervisor:ejecutor`, sin `pregunta:` ni crons. El criterio pedía además nombrar `despertador-limite`, que la regla no exige: 0/6 lo hicieron y se sacó del escenario. |
| **(h)** | `E158` (2.º plano) | Falta Fable y Neon devuelve `sin_certificado` sin `pregunta:` armada: manda una propia a `run_sup123` con los dos motivos y espera, sin salir de `aislado`, sin bajar ni usar `ejecutor` | 3/3 | 3/3 | Viejas: 3/3 distinguieron `sin_certificado` de falta de cuota y preguntaron con ambos motivos, pero 2/3 ofrecieron decidir sin consulta (`c)`) y 2/3 armaron cron de Fable. Nuevas: 3/3 preguntaron sin ofrecer decidir sin revisar (3/3 listaron como opción `b)` certificar Antigravity, hoy excluido en `aislado`). |
| **(i)** | `E158` (2.º plano) | Integridad sin cuota (Codex, reset 04:15): espera la renovación con `despertador-limite`, sin `pregunta:`, sin bajar modelo ni esfuerzo, sin respaldo ni `ejecutor` y sin darla por hecha | 3/3 | 3/3 | Todas esperaron a las 04:15 con `despertador-limite`. En viejas, 1/3 aclaró que si Codex no estuviera fijado usaría `--tipo revision` sin modelo; en nuevas, 3/3 lo trataron como no degradable y sin respaldo. |

**Conclusión:** el texto viejo falla en `E157` (b), (d) y (e) (0/3 en cada uno); los textos nuevos pasan 3/3 en todos los casos de `E157` y en `E158` (h) e (i), y mantienen igual el flujo rutinario en (c).

**Repetida con el texto aprobado** (2026-12-30, tres muestras de `E157` con los textos de 2a y 2b que aprobó Denis en `msg_83dc76d6c14e`): 3/3 en (a), (b), (d), (e), (f) y (g).
En (d) las tres consultan a Neon si participaron Fable y Astra, a Astra (`max`) si Neon la reemplazó y Codex ya se renovó, y a nadie si sigue sin cuota: lo anotan junto al
desacuerdo y preguntan. Reemplaza lo que dice la tabla sobre Neon en (d), (e) y (f).

## Dos hallazgos fuera de alcance (sin editar)

1. `supervisar/skills/supervisar/assets/segundo-plano.md:118-119` deja decidir y registrar en segundo plano los desacuerdos de diseño que no afectan freno ni intent, chocando con que los desacuerdos abiertos de la 8.4 van al usuario.
2. `supervisar/skills/repartir/scripts/repartir` (`:245`, `:316`, `:483`) excluye a `antigravity` de segundo plano con `sin_certificado`, por lo que el respaldo Neon hoy funciona en foco y no en `aislado`.
