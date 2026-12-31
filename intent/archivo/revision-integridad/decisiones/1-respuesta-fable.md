# 1. Respuesta de Fable: contrato de la revisión de integridad
Fable 5.2 · consulta 8.3 · `task_78e22b82b632` · 2026-12-30 · solo lectura, sin commit

Lo que leí o medí yo está en «Comprobado», al final, por punto; el resto es criterio mío. Las rutas sin carpeta son de
`supervisar/skills/supervisar/scripts/`.

## Va a Denis antes del spec
- **Cuota.** `propuesta.md` dice «22 a 28 % de la cuota semanal» contando solo 11 a 14 cierres. Con los 12 sueltos protegidos
  por semana, C, la más barata, son 23 a 26 corridas: 23 a 52 %, sin partes ni segundas pasadas.
- **Punto 4.** Toda salida que no sea «solo Denis» cambia «Un crítico confirmado no se integra sin el OK de Denis»: se le
  pregunta aparte, no dentro de la aprobación del spec.

## 1. Qué integraciones la exigen: C, con la deuda anotada y un tope
- **Motivo.** A y B gastan 35 a 90 % de la semana, y el intent dice «cada cierre de intent», no cada entrega.
- **Cómo.** El hook no clasifica avances, comprueba archivos: cada archivo de código en alcance necesita un `recibo` o un
  `aplazo` para (ruta, anterior, nuevo); sin ninguno, frena. El `aplazo` nombra un intent con carpeta sin archivar y lo
  escribe un comando previo: el hook no recibe opciones. Sin él, «todo lo suyo sin revisar» no se calcula con dos commits.
- **Tope de deuda, mi respuesta a tu duda sin pasar a B.** No se aplaza cuando lo aplazado del intent más esta entrega ya no
  entra en una corrida: se revisa todo antes de entrar. Son las corridas en que se partiría el cierre.
- **Archivo y alcance.** Mover `intent/S/` a `intent/archivo/S/` frena con aplazos abiertos de S. En alcance: el código en
  ruta protegida y todo el código de un avance que toca la carpeta de un intent activo.
- **Crítico que llega tarde** (confirmado al cierre, en contenido que ya está en `main`). Frena las entregas y el archivo de
  ese intent y va a `hallazgo escape`. Con uno antes de la primera evaluación, se le propone B a Denis.
- **Falla si** un intent se abandona con aplazos (no se archiva y nada lo frena: `cuenta` los muestra con su edad) o si código
  de un intent fuera de ruta protegida entra sin tocar su carpeta.
- **Caso real.** `feat/segundo-plano` entró 5 veces a `main` en la semana 52 y su rango completo son los dos máximos (1,47 y
  1,5 MB): sin tope de deuda, su cierre pasa de tres partes salvo que en una corrida entren 500 KB.

## 2. Si el diff no entra: B, con los requisitos en el esquema
- **Motivo.** C contradice «Fallida, sin cuota o incompleta no cuenta como aprobada». A sola, con el punto 1, lleva el mismo
  diff al cierre; el tope de deuda ya hace lo que A busca.
- **Partes.** Por paquete, cada archivo en una sola y las pruebas con su código; cada parte recibe la lista entera de archivos
  cambiados. El tope sale de los tokens de `turn.completed` en el ensayo. Más de tres partes solo le pasa a una entrega sola:
  se rechaza y se divide, y a Denis va la que no se puede dividir.
- **Requisitos.** Un veredicto por REQ que admite «fuera de esta parte»; el REQ que ninguna parte vio deja la revisión
  incompleta. La pregunta sobre el objetivo va a una sola parte.
- **Qué se saca, por contenido y no por rutas.** `graphify-out/`, y de dos archivos cambiados con el mismo contenido nuevo se
  lee uno: las nueve copias, mientras sean idénticas. El hook y el script usan la misma función de alcance.
- **Falla si** un defecto se reparte entre dos partes. **Caso real:** `1af269209` y `ff9a15123`, de 1,5 MB cada uno.

## 3. Dónde se guarda y a qué contenido vale: B, en archivo propio y con la lista entera
- **Motivo.** A lo escribe quien implementa y C obliga al hook a consultar Orca en cada avance. Va en `integridad.jsonl` y no
  en `pruebas-tocadas.jsonl`: una línea que no conoce se lo deja ilegible a las versiones del código que ya lo leen.
- **Recibo por archivo, validez por lista.** Cada revisión guarda la lista de (ruta, anterior, nuevo) que juzgó y el hook
  exige que lo que entra sea esa lista entera: si no, sacar un archivo del cambio (resolver un conflicto con el lado de
  `main`) pasa con recibos viejos. La segunda pasada lee solo la diferencia. También vence si cambian `intent.md`, `spec.md`,
  `plan*.md` o `decisiones/`.
- **Tu duda.** La interacción con lo que entró después la cubren la prueba final (`cierre frena` rechaza código posterior a
  ella) y el CI de cada push, no otra pasada del modelo. Donde `cierre frena` no es puerta, se ve en los escapes.
- **Falla si** el hook y el script calculan distinto el alcance. **Caso real:** el recibo de tests-tocados usa esa clave.

## 4. Quién decide que un crítico confirmado es falso: D, y lo retira quien lo encontró
- **Tres salidas de `abierto`, ninguna por la palabra de quien implementó u orquesta.** `arreglado`: lo confirma la segunda
  pasada. `aceptado`: respuesta exacta de Denis para ese contenido. `refutado`: las dos condiciones que siguen.
- **Refutado.** (1) Un worker que no implementó, comprobado como en `destrabar_worker` y que no sea de Codex («ni sumarle otro
  revisor de Codex»), entrega un comando o una prueba que cualquiera repite. (2) Astra lo ve en su segunda pasada, que ya mira
  los críticos abiertos, y lo retira. Si lo mantiene, o falta (1), va a Denis con las dos posiciones.
- **Por qué (2).** Una prueba que pasa demuestra que pasa, no que contesta el hallazgo, y al worker lo instruye quien
  orquesta. El servicio no ejecuta ese comando, porque corre fuera del aislamiento: la evidencia viaja como texto.
- **Falla si** Astra cede ante cualquier réplica (se mide: refutados que después son escapes) o no retira nunca. **Caso
  real:** en 13 días, 55 críticos aplicados, 2 descartados y 2 como riesgo; ninguno en 47 pruebas finales.

## Falta en el contrato y es caro de cambiar
1. **Quién corre `codex exec` en segundo plano.** Si lo corre quien implementa, el servicio anota datos de la parte revisada.
   Lo lanza el servicio, sobre el commit y no sobre el worktree, y no entra en su unidad de 150 s: pide una unidad propia y
   verbos para pedir y consultar. En foco corre directo.
2. **Modo por repo en la carpeta de control: apagado (por defecto), ensayo o freno.** `freno` rige en cada repo donde está
   instalado y el intent deja fuera «Otros proyectos, hasta la primera evaluación». Cambiarlo pide el OK de Denis.
3. **Un revert pasa sin revisión** (`_es_revert`), o «Deshacer» queda frenado sin cuota. Se llama donde `check_touched_tests`,
   antes de `authorize` (no gasta el permiso) y antes en el servicio, que pierde el mensaje del hook.
4. **El árbol revisado entra como datos.** Copia limpia del commit, sin instrucciones de proyecto (`project_doc_max_bytes=0`).
   Falta probarlo junto con `--ignore-user-config`.
5. **Preguntas y registro.** Autorizar una fallida, sin cuota o incompleta es una pregunta propia a Denis, con la huella de la
   lista y fuera de la de `freno pedir`. El paso nuevo de `hallazgo` va en dos tuplas; el consumo, en `integridad.jsonl`.
6. **Qué es documento** define el volumen: `intent/**` y `docs/**`; un `.md` dentro de `skills/` es una regla y cuenta.

## Sobra
La opción «parcial» en el comando que integra (el hook no la ve), el texto de los hallazgos en el registro de la puerta, «más
de tres partes decide Denis» como camino normal y una lista de rutas para las nueve copias.

## Comprobado
- **1.** 112 avances en el reflog de esa semana; no repetí el reparto 23/10/12/4. Rutas protegidas (freno:87, 287-302),
  `archived()` (245-250), `_carpetas` (pruebas.py:313-324), archivo y abandono (`../orquestador.md`:107-126).
- **2.** En los 46 rangos de `hallazgos.jsonl`: mediana 173.612, percentil 90 de 407.357 y máximo 1.499.387 bytes; detectar
  renombres no los achica. Las nueve copias son idénticas (`cmp`). No comprobé la ventana de Astra.
- **3.** La carpeta de control está fuera del repo (estado:1135-1142) y `aislado` la monta de solo lectura; `hallazgos.jsonl`,
  con escritura (aislado:808-830). Registro (pruebas.py:80-83, 378-419), `cierre`:509-526.
- **4.** Conté los críticos en `hallazgos.jsonl`. pruebas.py:700-746 y 786-809; firma:1044.
- **Falta.** `../assets/supervisar-freno@.service`:12-13; freno:104-110, 636, 658, 1384, 2160-2161; pruebas.py:211-249,
  866-872; contrato de tests-tocados:6; hallazgo:16; medidas.py:1529; `codex-rs/core/src/agents_md.rs` (Codex, por Context7).
