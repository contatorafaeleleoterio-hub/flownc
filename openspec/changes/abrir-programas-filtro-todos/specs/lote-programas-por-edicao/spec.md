## ADDED Requirements

### Requirement: Diálogo de adicionar programas abre em "Todos os arquivos"

Ao acionar **"+ Adicionar programa(s)…"**, o diálogo de seleção de arquivos SHALL abrir com o filtro
**"Todos os arquivos (*.*)"** já selecionado por padrão. O filtro **"Programas CNC"** SHALL continuar
disponível como opção, mas NOT SHALL ser o padrão inicial.

#### Scenario: Filtro padrão é "Todos os arquivos"

- **WHEN** o operador clica em "+ Adicionar programa(s)…"
- **THEN** o diálogo abre com "Todos os arquivos (*.*)" selecionado, exibindo arquivos de qualquer extensão

#### Scenario: Filtro "Programas CNC" ainda disponível

- **WHEN** o operador abre a lista de filtros do diálogo
- **THEN** "Programas CNC" aparece como opção para restringir a seleção
