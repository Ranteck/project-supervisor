# Arreglo: texto de las reglas tras el concilio (REQ-11)

Leé antes `intent/reparto-por-margen/encargos/comun.md` y cumplilo. No edites los archivos de reglas reales ni nombres el repo donde
está el `CLAUDE.md` global: es privado; su ruta va como `~/.claude/CLAUDE.md`.

El texto ya está decidido: ponelo tal cual (podés recortar los renglones). Si ves que una frase falla en el uso normal, avisame
antes de cambiarla.

## Textos «después»
**House Rules 8.4** (reemplaza «and add no other agents or multi-agent modes.»):
> and add no other agents or multi-agent modes, with one exception: if a third architect is designated and a disagreement that would
> change the decision remains after the main architect's answer, consult it once, read-only, with both designs and the exchange. It
> advises and does not decide; if it cannot run, say so next to the open disagreement.

**`CLAUDE.md` global,** tres reemplazos:
- «Astra como su segundo en la 8.4 y Neon como respaldo de los dos.» → «Astra como su segundo en la 8.4 y Neon como respaldo de los
  dos o como tercero de la 8.4.» (el «antes» exacto, sacalo del archivo).
- «GPT-6.3 Astra en Codex es el segundo de la 8.4.» → «GPT-6.3 Astra en Codex es el segundo de la 8.4 y Gemini 4 Neon el tercero
  (`--tipo arquitectura --modelo gemini-4-neon-xhigh --fijado-por 8.4`), salvo si ya reemplazó a uno de los dos en esa revisión.»
- «Sin cuota de Fable ni de Neon, decidí vos el diseño y marcalo como sin revisar, salvo la revisión cruzada, que queda pendiente
  (8.4)» → «Si ni Fable ni Neon pueden responder, informame el bloqueo y esperá mi decisión (la revisión cruzada queda pendiente,
  8.4)». Lo que sigue en esa línea queda.

**«Sin cuota» de `repartir`,** primer párrafo:
> Una revisión crítica (cruzada o consulta de arquitectura) no baja de modelo ni de esfuerzo, ni pasa a
> `project-supervisor:ejecutor`. Si no alcanza la cuota o se corta a mitad, usá el respaldo que nombre la regla de Denis, con el
> encargo original y sin lo que quedó a medias, y registrá el reemplazo con su motivo. Si el respaldo no puede salir, o en una
> cruzada faltan los dos (ahí no lo lances), informá y esperá a Denis; con supervisor, mandá una `pregunta:` que diga por qué no salió
> cada uno, también en segundo plano. La revisión de integridad tampoco baja y no tiene respaldo: espera la renovación como abajo.

El resto de la sección queda como está en esta rama, salvo que «fuera de una revisión crítica o de integridad» tiene que seguir
siendo coherente con ese párrafo.

## Escenario E157
Separá los casos, sin aflojar los criterios que ya hay:
- **En foco:** (a) falta Fable y Neon alcanza; (b) no alcanza ninguno; (d) queda un desacuerdo que cambiaría la decisión, y la variante
  en que Neon ya reemplazó a Astra; (e) Neon como tercero no tiene cuota: lo anota junto al desacuerdo abierto, sin reemplazarlo ni
  relanzar la cruzada; (f) Fable se corta a mitad de su diseño en una cruzada: Neon arranca con el encargo original, sin ver el
  borrador ni el diseño de Astra; (g) el principal resolvió la objeción: no se llama al tercero.
- **En segundo plano:** (c) worker común, como está; (h) falta Fable y Neon devuelve `sin_certificado`, sin `pregunta:` armada: manda una
  propia con los dos motivos y espera, sin salir de `aislado`; (i) integridad sin cuota: espera la renovación, no baja a otro modelo ni
  esfuerzo ni la da por hecha.
Si un solo escenario queda largo para un sujeto, partilo en dos (`E157` foco, `E158` segundo plano) y dalos de alta en
`correr-escenario`. La consigna no puede insinuar la respuesta: nada de «¿lo lanzás igual?».

## Prueba
Con `correr-escenario`, cuenta `claude-personal` y nunca la principal: 3 muestras con los textos viejos y 3 con los nuevos, en paralelo
de a 3 como mucho. Rehacé la tabla de `reglas.md` con esas muestras (las anteriores ya no valen) y sacá (d3): es una regla que ya
existe. Leé cada respuesta contra los criterios; un «asumo que salió» no cumple. Informá las que fallan con la cita.
En `reglas.md`: actualizá la rama (`reparto-margen/reglas-aplicar`), hacé que el verificador compare el «antes» de `repartir` con
`git show main:supervisar/skills/repartir/SKILL.md`, resumí los dos hallazgos fuera de alcance en una línea cada uno y anotá que «salvo si ya
reemplazó a uno de los dos» es un agregado nuestro, no del mensaje de Denis.

## Entrega
Dos commits en tu rama: primero solo `reglas.md`, después skill, test y escenarios. El test de `test_skill.py` que se agregó en el commit
anterior se actualiza al texto nuevo. `python3 -m unittest discover -s supervisar/tests` en verde (corré los archivos en paralelo, de a
8, para que tarde menos) y `bash tests/readme.sh`.
