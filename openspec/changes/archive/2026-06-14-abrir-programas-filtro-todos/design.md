## Context

`ProgramListV4._abrir_dialogo` chama `QFileDialog.getOpenFileNames` com a string
de filtros `"Programas CNC ({_CNC_EXTS});;Todos os arquivos (*.*)"`. O Qt
seleciona o **primeiro** filtro por padrão.

## Goals / Non-Goals

**Goals:**
- Abrir o diálogo já em "Todos os arquivos".

**Non-Goals:**
- Remover o filtro "Programas CNC" (continua como opção).
- Mudar as extensões reconhecidas na varredura de pastas (`_CNC_EXTS`).

## Decisions

- Inverter a ordem na string de filtros: `"Todos os arquivos (*.*);;Programas
  CNC ({_CNC_EXTS})"`. Um caractere de ordem — mudança mínima e sem risco.

## Risks / Trade-offs

- Nenhum risco relevante; o usuário pode arrastar arquivos não-CNC, mas isso já
  era possível ao trocar o filtro manualmente.
