# 002 · «Sin nadie esperando»: decir qué intent se cayó
Estado: aceptado (Denis, 2026-12-19: «Fix them all») · Blocking: ninguno (sin `REQUIRES-APPROVAL`, sin `TOUCHES-DS`)
Origen: auditoría del 2026-12-19 sobre `64512c4` con `unslop-anything` (`template-punctuation`, confirmado en la
captura del panel real) y `unslop` (canon `public-2026.11.06-1`, KR-20, criterio).

## Problema
`supervisar-orca/src/panel.tsx:874-879`. Si el orquestador caído no tenía preguntas, su fila son solo ids. Hoy se lee
«project-supervisor · run_e92cedd7132d · db372b4a-ebd3-4092-b3f3-d4406b97da4d · claude-personal»: no dice que es
`menu-canales`, aunque `item.intent` ya llega al panel (`src/protocol.ts:35`).
```tsx
          {(item.questions ?? []).map(question => <Text key={question.msg_id}>{question.question}</Text>)}
          <Text muted size="sm">
            {project.name} · {item.run} · {item.session ?? 'sin sesión'} · {item.profile ?? 'sin perfil'}
          </Text>
```

## Resultado
Primera línea, en texto normal: el intent (`menu-canales`; en el intent raíz, el nombre del proyecto). Después, las
preguntas y la línea de datos como hoy: Denis decidió no quitar ningún dato (F10 de
`intent/archivo/responder-desde-panel/critica-panel.md`).

## Pasos
1. Test nuevo en `supervisar-orca/test/panel.test.tsx`, con el armado del que está en `:960`: con
   `intent: 'intent/menu-canales/intent.md'` y sin preguntas, al desplegar aparece `{ type: 'Text', text: 'menu-canales' }`;
   con `intent: 'intent/intent.md'`, el nombre del proyecto. Tiene que fallar primero. El fixture de `:1140` no trae
   `intent`: agregárselo, porque el contrato lo exige.
2. En `panel.tsx`, antes de las preguntas:
   ```tsx
   <Text weight="medium">{item.intent.replace(/^intent\//, '').replace(/\/?intent\.md$/, '') || project.name}</Text>
   ```
3. Volver a fijar `supervisar/orca-catalog.json` (`CLAUDE.md`, «Entrega»).

## No tocar
La línea de datos, el título del plegable, ni agregar un botón para retomar (sería una función nueva).

## Verificación
`orca plugin test supervisar-orca`, `orca plugin check supervisar-orca --json` y una captura con
`orca plugin shot local.supervisar-orca --width 390` después de actualizar.
