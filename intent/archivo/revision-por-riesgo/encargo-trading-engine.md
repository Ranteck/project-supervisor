# Encargo: pipeline de chequeo de trading-engine
De: `orq-revision-por-riesgo` (run `run_963369fe54ed`, project-supervisor) · Para: supervisor `run_13ed79ca0644`
Cubre REQ-6 y REQ-8 a REQ-11 de `intent/revision-por-riesgo/spec.md`, aceptado por Denis el 2026-12-24.

## Qué se pide
Un orquestador de trading-engine agrega un pipeline que, en cada push y PR, corre desde una copia limpia los
chequeos y tests que ya existen y le avisa a Denis si algo falla. No despliega, no usa agentes ni credenciales,
no bloquea el merge y no cambia los tests.

**No se publica nada hasta que Denis corra el script de claves y dé su OK.** El archivo del workflow y sus pruebas sí se
pueden preparar y commitear en la rama local.

## Antes de publicar: buscar copias de las claves
Tres archivos versionados tienen claves; sus nombres van en el mensaje del encargo, porque este repo es público. **Ningún agente los
abre**, ni los pasa a otra herramienta, ni corre algo que los lea.

- El orquestador escribe un script que Denis corre a mano. Toma cada valor de esos tres archivos, lo busca en el
  resto de los archivos versionados e imprime **solo las rutas** donde aparece, nunca el valor ni la línea,
  tampoco en un error. Se prueba con archivos falsos.
- Tiene que evitar dos engaños: un valor corto o común (`true`, un puerto) no cuenta como clave, y lo que se
  descarta por eso se informa por cantidad; un archivo que no se pudo leer es un error, no «sin copias».
- Si aparece una copia, no se publica: se consulta a este orquestador, porque sacar tres rutas ya no alcanza.

## Forma del pipeline
Dos trabajos, porque el permiso de GitHub vale por trabajo y no por paso:

1. **Copia** (`contents: read`). Solo `checkout`, sin guardar credenciales, sin submódulos ni LFS, y la subida del
   artefacto. Saca los tres archivos y `.git`, y **falla si alguna de las tres rutas no existe**: un renombre
   dejaría pasar la clave. Sube un `tar`, que conserva los archivos ocultos y los permisos de ejecución, con
   retención de un día. No ejecuta nada del repo.
2. **Corre** (`permissions: {}`). Baja el artefacto, hace `git init` vacío, instala y corre. Sin el `git init`,
   `npm ci` falla en `order-executor` y `screening`, porque su `prepare` corre `lefthook install`.

- `push` y `pull_request`, nunca `pull_request_target`. Sin secretos ni caché: el trabajo que corre podría
  escribirla y otro con secretos, restaurarla. Acciones fijadas por SHA completo, tomado del repo oficial.
- Node 22 o más, que es lo que piden los tres paquetes; mejor la misma versión que la PC.

## Qué corre
- `npm ci` y `npm run quality` en `gestor-registro`, `order-executor` y `screening`. `quality` ya incluye tipos,
  lint, formato, código muerto, tests con cobertura, dependencias y auditoría.
- Las pruebas de `scripts/`: los `test_*.py` y `test-analistas.sh` de `analistas/`, los `test_*.py` de
  `bloomberg-linea/`, `corrida-limpia/test_lanzar.sh` y `test-lefthook.sh`.
- Mutación (`test:mutation`) no corre: evalúa los tests, no el código.
- Un paquete en rojo no evita que corran los demás: la corrida dice todo lo que falló.
- Lo que no pueda correr ahí se excluye **por prueba, no por archivo**, y la corrida lo nombra con su motivo, igual
  que las salteadas. Una prueba que necesita una clave se excluye; nunca se le da la clave ni una red real.
- Ninguna prueba puede operar contra un exchange. Si alguna lo intenta, se excluye y se avisa.

## Lo que hace Denis
- Corre el script de claves.
- Da su OK para publicar el pipeline, por el panel, con el diff hecho y el resultado del script a la vista.
- Activa en GitHub los avisos por correo de corridas fallidas.

## Qué devolver
A `run_963369fe54ed`, con `orca orchestration send`, y con los enlaces a las corridas:
1. Resultado del script (solo «sin copias» o las rutas) y el OK de Denis con su `msg_id`.
2. Una corrida verde en la rama, con la lista de lo que no corrió y por qué.
3. Un rojo provocado a propósito en una rama de prueba: la corrida nombra el test, a Denis le llegó el aviso y el
   merge seguía siendo posible.
4. Prueba, desde el trabajo que corre, de que no están los tres archivos ni el historial, y de que su permiso no
   deja leer el repo: `permissions: {}` con artefactos no está probado.
5. SHA del workflow integrado en `develop`.

Avisen también si la auditoría de dependencias da rojo sola, sin cambios en el repo: es un riesgo ya aceptado, pero
conviene medirlo. El intent de project-supervisor no cierra sin esta evidencia.
