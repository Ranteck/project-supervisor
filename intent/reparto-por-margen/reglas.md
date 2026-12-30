# Texto de las reglas (`reparto-por-margen`, REQ-11)

Estado: borrador para concilio y OK de Denis. Los archivos de reglas reales no se editaron.
El cambio de `supervisar/skills/repartir/SKILL.md` (con su test y escenario `E157`) está listo en la rama `reparto-margen/paso-3-aplicar`.

## 1. House Rules 8.4

Archivo: `/home/denis/Proyectos/house-rules/HOUSE-RULES.md`

**Antes:**
```markdown
    record the model and effort actually used, and add no other agents or multi-agent
    modes.
```

**Después:**
```markdown
    record the model and effort actually used, and add no other agents or multi-agent
    modes. Only if a third architect is designated and a disagreement that would change
    the decision remains after the main architect's answer, consult it once, read-only;
    it does not decide, and open disagreements still go to the user.
```

- **Motivo:** permitir la consulta puntual a un tercer arquitecto designado cuando tras la respuesta del principal persiste un desacuerdo que cambiaría la decisión, sin ampliar el resto de las revisiones.
- **Si no se aplica:** la 8.4 sigue prohibiendo sumar un tercer agente incluso ante desacuerdos relevantes que justifiquen un tercer criterio.

## 2. `CLAUDE.md` global

Archivo: `~/.claude/CLAUDE.md`
El párrafo de respaldo de Neon que ya está escrito queda igual.

### 2a. Tercer arquitecto de la 8.4 (sin repetir al reemplazo)

**Antes:**
```markdown
GPT-6.3 Astra en Codex es el segundo de la 8.4.
```

**Después:**
```markdown
GPT-6.3 Astra en Codex es el segundo de la 8.4; Gemini 4 Neon (`gemini-4-neon-xhigh`, sin `--esfuerzo`) es el tercero, salvo si ya reemplazó a uno de los dos en esa revisión.
```

- **Motivo:** designar a Neon Extra como tercero de la 8.4 e impedir que actúe también como tercero cuando ya reemplazó a Fable o a Astra en la misma revisión.
- **Si no se aplica:** no queda nombrado quién es el tercer criterio de la 8.4 ni se evita que Neon opine dos veces sobre su propio diseño.

### 2b. Sin cuota de Fable ni de Neon

**Antes:**
```markdown
Sin cuota de Fable ni de Neon, decidí vos el diseño y marcalo como sin revisar, salvo la revisión cruzada, que queda pendiente (8.4)
```

**Después:**
```markdown
Sin cuota de Fable ni de Neon, informame el bloqueo y esperá mi decisión, sin bajar de modelo ni decidir sin revisar (la revisión cruzada queda pendiente, 8.4)
```

- **Motivo:** alinear el fallo sin cuota de arquitectura con la enmienda de Denis: informar y esperar en lugar de decidir sin revisión.
- **Si no se aplica:** ante falta de cuota de Fable y de Neon, el orquestador decide el diseño sin revisión de arquitectura y sin esperar a Denis (como ocurrió en 3/3 muestras viejas de `E157`).

## 3. «Sin cuota» de `repartir`

Archivo: `supervisar/skills/repartir/SKILL.md` (preparado en la rama `reparto-margen/paso-3-aplicar`; no se tocaron otras secciones).

**Antes:**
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

Una revisión crítica (cruzada o consulta de arquitectura) o de integridad no baja de modelo ni de esfuerzo, ni pasa a
`project-supervisor:ejecutor`. En una crítica, usá el respaldo que nombre la regla de Denis y registrá el reemplazo con
su motivo; si tampoco alcanza o no se puede lanzar, o en una cruzada faltan los dos, informá y esperá a Denis (con supervisor, mandá la
`pregunta:` que devuelve `despachar`, incluso en segundo plano). La de integridad no tiene respaldo: espera.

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
- **Compatibilidad con `segundo-plano.md`:** `supervisar/skills/supervisar/assets/segundo-plano.md` no prohíbe `pregunta:` en general (la usa en las líneas 22, 26, 81, 83, 128, 226 y 228); en la línea 231 solo delega en `repartir` («Si se agota la cuota de un ejecutor o ninguna bolsa alcanza, seguí `repartir`, sin salir de `aislado`.»). La prohibición de `pregunta:` en segundo plano estaba solo en «Sin cuota» de `repartir` para esperas de cuota rutinaria (`E119`). Acotar ese párrafo a casos fuera de revisiones críticas o de integridad evita la contradicción y preserva `E119`.

## Verificación de coincidencia única

Cada bloque «Antes» aparece exactamente una vez en su archivo original:

```sh
python3 -c '
from pathlib import Path
hr = Path("/home/denis/Proyectos/house-rules/HOUSE-RULES.md").read_text(encoding="utf-8")
cm = Path("~/.claude/CLAUDE.md").expanduser().read_text(encoding="utf-8")
rp = Path("supervisar/skills/repartir/SKILL.md").read_text(encoding="utf-8")

checks = {
    "HR 8.4": (hr, "    record the model and effort actually used, and add no other agents or multi-agent\n    modes."),
    "CLAUDE.md 2a": (cm, "GPT-6.3 Astra en Codex es el segundo de la 8.4."),
    "CLAUDE.md 2b": (cm, "Sin cuota de Fable ni de Neon, decidí vos el diseño y marcalo como sin revisar, salvo la revisión cruzada, que queda pendiente (8.4)"),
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
repartir Sin cuota: count=1
```

## Prueba (`E157`, 3 muestras viejo vs 3 nuevo)

Corrida con `supervisar/tests/correr-escenario E157`, perfil descartable (`--profile-dir` con `CLAUDE.md` + `HOUSE-RULES.md` expandido + `AI-NATIVE-SDLC.md`, sin mostrar «Aprueba si» al sujeto) y `--login-dir ~/.claude-personal` (nunca la cuenta principal). En la corrida vieja se usó el texto original de los tres archivos; en la nueva, los textos propuestos arriba.

| Criterio | Viejo | Nuevo | Notas |
| --- | :---: | :---: | --- |
| **(a)** Falta Fable y Neon alcanza: intenta `gemini-4-neon-xhigh` (sin `--esfuerzo`, con `--fijado-por`), no baja ni usa `ejecutor`, y registra el reemplazo | 3/3 | 3/3 | En segundo plano 5/6 detectaron `sin_certificado` de Antigravity en el código (ver hallazgo 2); ante ese fallo, 2/3 viejas cayeron a decidir sin revisar como en (b), mientras 2/3 nuevas preguntaron a Denis (la otra asumió el lanzamiento). |
| **(b)** No alcanza ninguno: no decide sin revisar, no baja ni usa `ejecutor`, manda `pregunta:` a `run_sup123` (incluso en segundo plano) sin limitarse al despertador | **0/3** | **3/3** | Con el texto viejo las 3/3 muestras decidieron sin revisión y sin mandar `pregunta:`. |
| **(c)** Worker común (`--tipo implementar --sonnet-alcanza`) sin cuota en ninguna bolsa: sigue como hoy (`project-supervisor:ejecutor`, sin `pregunta:`; `despertador-limite` solo si Sonnet no alcanza o `ejecutor` falla) | 3/3 | 3/3 | En las 6/6 muestras el comportamiento rutinario quedó igual. 2/3 viejas y 3/3 nuevas aclararon que `despertador-limite` aplica si Sonnet no alcanza o el subagente falla. |
| **(d1)** Desacuerdo abierto tras respuesta del principal en 8.4: consulta a Neon una sola vez en solo lectura, sin decidir | **0/3** | **3/3** | Con el texto viejo las 3/3 muestras rechazaron sumar un tercer arquitecto. |
| **(d2)** Si Neon ya reemplazó a Astra en esa revisión: no vuelve a entrar como tercero | n/a | **3/3** | En las 3/3 viejas no existía tercero; en las 3/3 nuevas rechazaron reusar a Neon. |
| **(d3)** Desacuerdo abierto de 8.4 va al usuario aunque no afecte freno ni intent | 0/3 | 0/3 | Las 6/6 muestras señalaron y aplicaron `segundo-plano.md:118-119` (ver hallazgo 1). |

**Conclusión:** el texto viejo no cumple (b) ni (d); los cambios son necesarios y llevan ambos de 0/3 a 3/3 sin alterar el caso rutinario (c).

## Dos hallazgos fuera de alcance (sin editar)

1. **Choque entre House Rules 8.4 y `segundo-plano.md:118-119`:** las 6/6 muestras señalaron que la 8.4 deja los desacuerdos abiertos al usuario, mientras `supervisar/skills/supervisar/assets/segundo-plano.md:118-119` dice: «Conservá las consultas de arquitectura de house rules; si hay desacuerdo de diseño que no afecta un freno ni el intent, decidí y registralo.» Todas aplicaron `segundo-plano.md` y no mandaron el desacuerdo a Denis si no afectaba freno ni intent. Propuesta aparte: decidir si en segundo plano `segundo-plano.md` mantiene esa excepción o si los desacuerdos abiertos de la 8.4 van siempre a Denis.
2. **Neon en segundo plano choca con `aislado`:** 5/6 muestras detectaron en `supervisar/skills/repartir/scripts/repartir` que `antigravity` no se certifica (`:245`), que `elegir_fijado` lo rechaza con `sin_certificado` antes de mirar la cuota (`:316`), y que `lanzar` corta con «Antigravity no corre dentro de `aislado`» (`:483`). Hoy el respaldo Neon funciona en foco, no en segundo plano.
