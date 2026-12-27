# Spec: que las pruebas en la PC vean lo que falla en GitHub (desde intent.md 2026-12-26)
Estado: borrador

## Requisitos
- REQ-1 MUST: el comando de pruebas de este repo corre siempre, en la PC y en GitHub, sin el Orca
  real, sin la identidad ni la configuración de git de la PC y con la carpeta personal vacía.
  Origen: Resultado esperado, «Un test que depende de algo que GitHub no tiene […] falla».
  Se acepta si: los cinco tests de `cb6de2c3`, sin su arreglo, fallan en la PC (ensayado).
- REQ-2 MUST: si un test llama al `orca` del sistema, la corrida sale en rojo y nombra el archivo y
  la llamada, aunque el test pase. Origen: Problema 3, «pasan igual, así que nadie lo nota».
  Se acepta si: los dos tests de hoy, sin arreglar, dan rojo.
- REQ-3 MUST: los dos tests que hoy llegan al `orca` del sistema dejan de llamarlo y siguen
  comprobando lo mismo. Origen: Resultado esperado, «Ningún test llega al Orca real».
  Se acepta si: la corrida completa sale en verde con REQ-2 activo.
- REQ-4 MUST: la prueba final corre, en cada repo con pruebas en GitHub, el mismo comando que corre
  GitHub, completo; si ese comando no aísla lo propio de la PC, lo aísla quien prueba. Origen:
  Problema 1, «La prueba final corre solo en tu PC».
  Se acepta si: la plantilla de la prueba final lo pide y la de este trabajo lo cumple.
- REQ-5 MUST: con el trabajo ya archivado y commiteado, y antes del push, se corren otra vez todas
  las pruebas; si algo falla, se arregla antes de pushear. Vale en foco y en segundo plano. Origen:
  Resultado esperado, «Un trabajo archivado que rompe un test se ve en la PC antes del push».
  Se acepta si: las instrucciones de archivo lo piden y `6465c1f5` falla en la PC (ensayado).
- REQ-6 MUST: las instrucciones nuevas no nombran comandos ni rutas propias de este repo. Origen:
  Restricciones, «sirven en cualquier repo».
  Se acepta si: en un repo sin pruebas en GitHub no piden nada imposible.
- REQ-7 SHOULD: las partes independientes de las pruebas corren a la vez. Origen: Restricciones, «en
  partes paralelas».
  Se acepta si: la prueba final de este trabajo las lanza así y no falta ninguna.

## Capacidades y escenarios
### Entorno igual al de GitHub (REQ-1)
- GIVEN un test que hace un commit sin definir autor, y una PC con identidad de git
- WHEN se corren las pruebas en la PC
- THEN ese test falla, igual que en GitHub

### Llamada al Orca real (REQ-2, REQ-3)
- GIVEN un test que llama a `orca` sin simularlo y pasa igual
- WHEN se corren las pruebas
- THEN la llamada no llega a Orca y la corrida sale en rojo con el archivo y la llamada
- GIVEN un test con su propio `orca` simulado, WHEN se corre, THEN no se marca

### Prueba final y archivo (REQ-4, REQ-5, REQ-6, REQ-7)
- GIVEN un trabajo archivado cuyo `avance.md` tiene una línea que un test no entiende
- WHEN el orquestador sigue las instrucciones de archivo
- THEN ve el rojo en la PC y no pushea hasta arreglarlo
- GIVEN un repo sin pruebas en GitHub
- WHEN se hace la prueba final o se archiva
- THEN se corren las suites del repo

## Concerns
- **REQ-5 depende de una instrucción**, no de un bloqueo: si un orquestador la saltea, el rojo se
  ve recién en GitHub. Bloquear el push obliga a cambiar `freno`, que protege `main` en todos los
  repos, por un rojo menor que GitHub ya avisa. Si se repite, se hace el bloqueo.
- **REQ-5 suma unos minutos** a cada archivo: la parte más lenta tarda unos seis.
- Quedan sin cubrir las diferencias de sistema (Ubuntu, versiones) y las pruebas que GitHub ya
  excluye por falta de herramientas.
